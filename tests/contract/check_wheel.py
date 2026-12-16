"""Compare built metadata to the distribution contract before adding dependencies."""

from email.parser import BytesParser
from pathlib import Path
import sys
import tomllib
from zipfile import ZipFile

from packaging.requirements import Requirement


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
        if metadata[field] != project[field]:
            raise ValueError(f"wheel metadata differs from pyproject.toml for {field}")
    expected = {Requirement(dep) for dep in project["dependencies"]}
    declared = {Requirement(dep) for dep in metadata.get_all("Requires-Dist", [])}
    if missing := expected - declared:
        raise ValueError(f"wheel missing runtime dependency declarations: {missing}")


if __name__ == "__main__":
    (wheel_path,) = sys.argv[1:]
    check_wheel(Path(wheel_path))
