"""Run opt-in harnesses with a deadline and separate, bounded diagnostics."""

from __future__ import annotations

import os
import selectors
import signal
import subprocess
import tempfile
import time
from dataclasses import dataclass
from pathlib import Path
from typing import BinaryIO

MAX_STREAM_BYTES = 4 * 1024 * 1024


@dataclass(frozen=True)
class ProcessResult:
    stdout: str
    stderr: str
    returncode: int | None
    duration_seconds: float
    failure: str | None = None


def _kill_process_tree(process: subprocess.Popen) -> None:
    if os.name == "posix":
        try:
            os.killpg(process.pid, signal.SIGKILL)
        except ProcessLookupError:
            pass
    else:
        process.kill()
    process.wait()


def _drain(
    selector: selectors.BaseSelector, timeout: float, *, final: bool = False
) -> bool:
    """Read one chunk per ready stream, discarding excess while the child runs."""
    events = selector.select(timeout)
    for key, _ in events:
        buf: bytearray = key.data
        data = os.read(key.fd, 65536)
        # Keep one byte of overflow evidence. Do not let a verbose stream
        # starve the other stream, fill disk, or end a successful child early.
        buf.extend(data[: MAX_STREAM_BYTES + 1 - len(buf)])
        if not data or (final and len(buf) > MAX_STREAM_BYTES):
            selector.unregister(key.fd)
    return bool(events)


def _capture_pipes(
    process: subprocess.Popen[bytes], deadline: float, selector: selectors.BaseSelector
) -> tuple[bytes, bytes, int | None]:
    """Do not wait for inherited output handles after the direct child exits."""
    assert process.stdout is not None and process.stderr is not None
    out, err = bytearray(), bytearray()
    with process.stdout, process.stderr:
        try:
            selector.register(process.stdout, selectors.EVENT_READ, out)
            selector.register(process.stderr, selectors.EVENT_READ, err)
            while (code := process.poll()) is None:
                remaining = deadline - time.monotonic()
                if remaining <= 0:
                    break
                if not selector.get_map():
                    try:
                        code = process.wait(timeout=remaining)
                    except subprocess.TimeoutExpired:
                        code = None
                    break
                _drain(selector, min(remaining, 0.05))
        finally:
            _kill_process_tree(process)
        # The parent may have exited between writes and the next poll.
        while selector.get_map() and _drain(selector, 0, final=True):
            pass
    return bytes(out), bytes(err), code


def _capture_files(
    process: subprocess.Popen[bytes], deadline: float, out: BinaryIO, err: BinaryIO
) -> tuple[bytes, bytes, int | None]:
    """Fallback for platforms where selectors cannot monitor process pipes."""
    code: int | None
    try:
        code = process.wait(timeout=max(0, deadline - time.monotonic()))
    except subprocess.TimeoutExpired:
        _kill_process_tree(process)
        code = None
    except BaseException:
        _kill_process_tree(process)
        raise
    out.seek(0)
    err.seek(0)
    return out.read(MAX_STREAM_BYTES + 1), err.read(MAX_STREAM_BYTES + 1), code


def run_process(
    argv: list[str],
    *,
    cwd: Path,
    timeout_seconds: int,
    env: dict[str, str] | None = None,
) -> ProcessResult:
    """Use argv without a shell. Never consume interactive input."""
    started = time.monotonic()
    deadline = started + timeout_seconds

    def start(out: int | BinaryIO, err: int | BinaryIO) -> subprocess.Popen[bytes]:
        return subprocess.Popen(
            argv,
            cwd=cwd,
            stdin=subprocess.DEVNULL,
            stdout=out,
            stderr=err,
            env=env,
            start_new_session=True,
        )

    try:
        if os.name == "posix":
            with selectors.DefaultSelector() as selector:
                process = start(subprocess.PIPE, subprocess.PIPE)
                raw_stdout, raw_stderr, returncode = _capture_pipes(
                    process, deadline, selector
                )
        else:  # pragma: no cover - Windows does not support selectors on pipes
            with tempfile.TemporaryFile() as stdout, tempfile.TemporaryFile() as stderr:
                process = start(stdout, stderr)
                raw_stdout, raw_stderr, returncode = _capture_files(
                    process, deadline, stdout, stderr
                )
    except OSError as exc:
        return ProcessResult(
            "",
            "",
            None,
            time.monotonic() - started,
            f"could not start harness or capture output (OS error {exc.errno})",
        )
    failure = None
    if returncode is None:
        failure = f"timed out after {timeout_seconds}s"
    elif len(raw_stdout) > MAX_STREAM_BYTES or len(raw_stderr) > MAX_STREAM_BYTES:
        failure = f"harness output exceeded {MAX_STREAM_BYTES} bytes per stream"
    return ProcessResult(
        raw_stdout[:MAX_STREAM_BYTES].decode("utf-8", errors="replace"),
        raw_stderr[:MAX_STREAM_BYTES].decode("utf-8", errors="replace"),
        returncode,
        time.monotonic() - started,
        failure,
    )
