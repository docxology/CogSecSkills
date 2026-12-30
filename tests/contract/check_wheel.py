"""Compare built metadata to the distribution contract before adding dependencies."""

from datetime import date
from email.parser import BytesParser
from pathlib import Path
import re
import sys
import tomllib
from zipfile import ZipFile

from packaging.requirements import Requirement
from packaging.version import Version


def _wheel_version(source: str) -> str:
    """Preserve canonical CalVer in source and expect its PEP 440 wheel spelling."""
    if re.match(r"[0-9]{4}\.", source):
        parts = re.fullmatch(r"([0-9]{4})\.([0-9]{2})\.([0-9]{2})(?:\.[0-9]+)?", source)
        if not parts:
            raise ValueError(f"invalid source CalVer: {source}")
        date(int(parts[1]), int(parts[2]), int(parts[3]))
        return str(Version(source))
    if str(Version(source)) != source:
        raise ValueError(f"noncanonical source version: {source}")
    return source


def check_wheel(path: Path) -> None:
    project = tomllib.loads(
        (Path(__file__).resolve().parents[2] / "pyproject.toml").read_text(
            encoding="utf-8"
        )
    )["project"]
    with ZipFile(path) as wheel:
        (metadata_file,) = [
            name for name in wheel.namelist() if name.endswith(".dist-info/METADATA")
        ]
        metadata = BytesParser().parsebytes(wheel.read(metadata_file))
    for field in ("name", "version", "requires-python"):
        value = project[field]
        if field == "version":
            value = _wheel_version(value)
        if metadata[field] != value:
            raise ValueError(f"wheel metadata differs from pyproject.toml for {field}")
    expected = {Requirement(dep) for dep in project["dependencies"]}
    declared = {Requirement(dep) for dep in metadata.get_all("Requires-Dist", [])}
    if missing := expected - declared:
        raise ValueError(f"wheel missing runtime dependency declarations: {missing}")


if __name__ == "__main__":
    (wheel_path,) = sys.argv[1:]
    check_wheel(Path(wheel_path))
