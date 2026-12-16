"""Exercise the public source readers and text writer on temporary files."""

import os

import pytest

from cogsecskills.core.config import load_config
from cogsecskills.core.outputs import write_text_files
from cogsecskills.core.source_io import read_json, read_source
from cogsecskills.core.yaml_io import read_yaml


def test_read_budget_is_bytes_inclusive(tmp_path):
    source = tmp_path / "input.json"
    source.write_bytes('"é"'.encode())
    assert read_source(source, max_bytes=4) == '"é"'
    with pytest.raises(ValueError, match="exceeds 3 bytes"):
        read_source(source, max_bytes=3)
    with pytest.raises(ValueError, match="positive"):
        read_source(source, max_bytes=0)
    source.write_text('{"scale": 2.5e-1}')
    assert read_json(source) == {"scale": 0.25}


def test_yaml_limits_and_standard_aliases(tmp_path):
    source = tmp_path / "input.yaml"
    source.write_text("first: &first [one, two]\nsecond: *first\n")
    assert read_yaml(source) == {"first": ["one", "two"], "second": ["one", "two"]}
    with pytest.raises(ValueError, match="input.yaml.*exceeds 10 bytes"):
        read_yaml(source, max_bytes=10)
    source.write_text("[" * 95 + "1" + "]" * 95)
    assert isinstance(read_yaml(source), list)
    source.write_text("[" * 96 + "1" + "]" * 96)
    with pytest.raises(ValueError, match="nesting"):
        read_yaml(source)
    source.write_text("- &a item\n" + "- *a\n" * 256)
    assert read_yaml(source) == ["item"] * 257
    source.write_text(source.read_text() + "- *a\n")
    with pytest.raises(ValueError, match="256 aliases"):
        read_yaml(source)
    source.write_text("row: &row [*row]\n")
    with pytest.raises(ValueError, match="recursive YAML alias"):
        read_yaml(source)


@pytest.mark.parametrize(
    "text", ["option: [PRIVATE_MARKER\n", "option: PRIVATE_MARKER\x00"]
)
def test_config_preserves_safe_yaml_diagnostic(tmp_path, text):
    (tmp_path / "cogsecskills.yaml").write_bytes(text.encode())
    with pytest.raises(ValueError, match="invalid YAML") as exc:
        load_config(tmp_path)
    assert "PRIVATE_MARKER" not in str(exc.value)


def test_preflight_checks_every_destination_and_preserves_existing_mode(tmp_path):
    keep = tmp_path / "keep"
    keep.write_text("original")
    keep.chmod(0o600)
    link = tmp_path / "link"
    link.symlink_to(keep)
    for invalid in (tmp_path, link, keep / "child"):
        with pytest.raises(ValueError, match="expected"):
            write_text_files({keep: "changed", invalid: "second"})
        assert keep.read_text() == "original"
    write_text_files({keep: "committed"})
    assert keep.read_bytes() == b"committed"
    if os.name == "posix":
        assert keep.stat().st_mode & 0o777 == 0o600


def test_encoding_failure_leaves_previous_bytes_and_no_temp_file(tmp_path):
    previous = tmp_path / "existing"
    previous.write_bytes(b"any bytes")
    with pytest.raises(UnicodeEncodeError):
        write_text_files({previous: "incomplete \ud800"})
    assert list(tmp_path.iterdir()) == [previous]
    assert previous.read_bytes() == b"any bytes"


@pytest.mark.skipif(os.name != "posix", reason="POSIX mode bits")
def test_rewrite_preserves_original_mode_and_skips_unchanged_output(tmp_path):
    file = tmp_path / "shared"
    file.write_text("initial")
    file.chmod(0o644)
    old_umask = os.umask(0o077)
    try:
        write_text_files({file: "updated"})
    finally:
        os.umask(old_umask)
    assert file.stat().st_mode & 0o777 == 0o644
    info = file.stat()
    write_text_files({file: "updated"})
    assert file.stat().st_ino == info.st_ino
