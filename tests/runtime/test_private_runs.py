"""Use only short-lived local fixtures to exercise live-eval controls."""

import json
import os
from pathlib import Path
import sys

import pytest
import yaml

from cogsecskills.cli import main
from cogsecskills.runtime.process import MAX_STREAM_BYTES, run_process
from cogsecskills.runtime.reporting import format_report
from cogsecskills.runtime_eval import run_live_eval
from tests.runtime.test_runtime_eval import _copy_fixture, PASSING_TRANSCRIPT

CASE = ("sat-ach-safe",)


def _commands(program):
    return {"local": (sys.executable, "-c", program, "{prompt}")}


def test_template_error_does_not_repeat_command_arguments(tmp_path):
    with pytest.raises(ValueError, match="placeholder") as exc:
        run_live_eval(
            tmp_path, harness="local", commands={"local": ("fixture", "PRIVATE_MARKER")}
        )
    assert "PRIVATE_MARKER" not in str(exc.value)


@pytest.mark.parametrize("exit_code", [0, 1])
def test_report_only_keeps_checks_and_no_raw_streams(tmp_path, exit_code):
    root = _copy_fixture(tmp_path)
    commands = _commands(
        "import sys; print('PRIVATE_MARKER'); print('PRIVATE_DIAGNOSTIC',file=sys.stderr); "
        f"print({PASSING_TRANSCRIPT!r}); sys.exit({exit_code})"
    )
    regular = run_live_eval(root, harness="local", scenario_ids=CASE, commands=commands)
    assert regular.to_dict()["retention"] == "full"
    assert Path(regular.results[0].transcript_path).is_file()
    result = run_live_eval(
        root, harness="local", scenario_ids=CASE, commands=commands, report_only=True
    )
    assert result.ok == regular.ok == (exit_code == 0)
    assert result.results[0].checks == regular.results[0].checks
    assert result.results[0].auto_rubric == regular.results[0].auto_rubric
    out = Path(result.output_dir)
    report = out / "report_local.yaml"
    assert list(out.iterdir()) == [report]
    assert yaml.safe_load(report.read_text()) == result.to_dict()
    assert result.to_dict()["retention"] == "report-only"
    assert (
        result.results[0].transcript_path is None
        and result.results[0].stderr_path is None
    )
    assert "PRIVATE_" not in report.read_text() + format_report(result)
    assert "transcripts under" not in format_report(result)
    if os.name == "posix":
        assert report.stat().st_mode & 0o077 == 0
    with pytest.raises(ValueError, match="already exists"):
        run_live_eval(
            root,
            harness="local",
            scenario_ids=CASE,
            output_dir=out,
            commands=commands,
            report_only=True,
        )


@pytest.mark.parametrize(
    "program,reason",
    [
        ("import time;print('PRIVATE_MARKER',flush=True);time.sleep(5)", "timed out"),
        (
            f"import sys;sys.stderr.write('PRIVATE_MARKER'+'x'*{MAX_STREAM_BYTES})",
            "output exceeded",
        ),
    ],
)
def test_report_only_applies_to_failed_runs(tmp_path, program, reason):
    result = run_live_eval(
        _copy_fixture(tmp_path),
        harness="local",
        scenario_ids=CASE,
        commands=_commands(program),
        report_only=True,
        timeout_seconds=2,
    )
    assert not result.ok and reason in result.results[0].checks[0].detail
    out = Path(result.output_dir)
    assert list(out.iterdir()) == [out / "report_local.yaml"]
    assert "PRIVATE_" not in (out / "report_local.yaml").read_text()


def test_cli_environment_allowlist_and_explicit_limit(tmp_path, capsys):
    root = _copy_fixture(tmp_path)
    program = (
        "import os,sys; assert 'HOME' not in os.environ; assert os.environ.get('PATH'); "
        "assert not sys.stdin.read(); print('PRIVATE_MARKER'); "
        f"print({PASSING_TRANSCRIPT!r})"
    )
    (root / "cogsecskills.yaml").write_text(
        yaml.safe_dump({"runtime_eval": {"harness_commands": _commands(program)}})
    )
    argv = [
        "--root",
        str(root),
        "eval-live",
        "--harness",
        "local",
        "--max-scenarios",
        "1",
        "--report-only",
        "--pass-env",
        "PATH",
        "--json",
    ]
    assert main(argv) == 1
    assert "max_scenarios" in capsys.readouterr().err
    assert not (root / ".live-evals").exists()
    assert main([*argv, "--scenario", CASE[0]]) == 0
    output = capsys.readouterr().out
    assert "PRIVATE_MARKER" not in output
    assert json.loads(output)["environment"] == "allowlist"


@pytest.mark.parametrize(
    "opts",
    [
        {"report_only": "false"},
        {"max_scenarios": 0},
        {"max_scenarios": True},
        {"pass_env": "PATH"},
        {"pass_env": ("BAD NAME",)},
        {"pass_env": ("PATH", "PATH")},
        {"pass_env": ("COGSECSKILLS_TEST_NONEXISTENT_NAME",)},
    ],
)
def test_invalid_controls_fail_before_selection(tmp_path, opts):
    with pytest.raises(ValueError):
        run_live_eval(tmp_path, harness="local", commands=_commands("pass"), **opts)
    assert not list(tmp_path.iterdir())


def test_empty_environment_is_explicit(tmp_path):
    result = run_live_eval(
        _copy_fixture(tmp_path),
        harness="local",
        scenario_ids=CASE,
        pass_env=(),
        commands=_commands("import os;print('PATH' in os.environ)"),
    )
    assert Path(result.results[0].transcript_path).read_text().strip() == "False"


def test_exact_limit_and_concurrent_streams(tmp_path):
    code = f"""
import sys
from threading import Thread
out = Thread(target=sys.stdout.buffer.write, args=(b'a' * {MAX_STREAM_BYTES},))
out.start()
sys.stderr.buffer.write(b'b' * {MAX_STREAM_BYTES})
out.join()
"""
    result = run_process([sys.executable, "-c", code], cwd=tmp_path, timeout_seconds=10)
    assert result.failure is None and result.returncode == 0
    assert result.stdout == "a" * MAX_STREAM_BYTES
    assert result.stderr == "b" * MAX_STREAM_BYTES


@pytest.mark.skipif(os.name != "posix", reason="POSIX pipe multiplexing")
def test_child_closing_both_pipes_does_not_cancel_its_deadline(tmp_path):
    program = "import os,time;os.close(1);os.close(2);time.sleep(5)"
    result = run_process(
        [sys.executable, "-c", program], cwd=tmp_path, timeout_seconds=1
    )
    assert result.returncode is None and "timed out" in result.failure


@pytest.mark.parametrize("expire", [False, True])
def test_file_capture_fallback_reaps_child_and_separates_streams(tmp_path, expire):
    import subprocess
    import tempfile
    import time

    from cogsecskills.runtime.process import _capture_files

    program = (
        "import time;time.sleep(5)"
        if expire
        else "import sys;print('o');print('e',file=sys.stderr)"
    )
    with (
        tempfile.TemporaryFile(dir=tmp_path) as out,
        tempfile.TemporaryFile(dir=tmp_path) as err,
    ):
        with subprocess.Popen(
            [sys.executable, "-c", program],
            cwd=tmp_path,
            stdout=out,
            stderr=err,
            start_new_session=True,
        ) as process:
            stdout, stderr, code = _capture_files(
                process, time.monotonic() + (0 if expire else 10), out, err
            )
            assert process.returncode is not None
    if expire:
        assert code is None
    else:
        assert code == 0
        assert stdout.strip() == b"o" and stderr.strip() == b"e"


def test_cli_empty_environment_with_relative_executable_and_distinct_root(
    tmp_path, capsys
):
    root = _copy_fixture(tmp_path)
    program = (
        "import os;assert 'PATH' not in os.environ;" + f"print({PASSING_TRANSCRIPT!r})"
    )
    commands = {"local": (os.path.relpath(sys.executable), "-c", program, "{prompt}")}
    (root / "cogsecskills.yaml").write_text(
        yaml.safe_dump({"runtime_eval": {"harness_commands": commands}})
    )
    assert (
        main(
            [
                "--root",
                str(root),
                "eval-live",
                "--harness",
                "local",
                "--scenario",
                CASE[0],
                "--clean-env",
                "--report-only",
                "--json",
            ]
        )
        == 0
    )
    assert json.loads(capsys.readouterr().out)["environment"] == "allowlist"
