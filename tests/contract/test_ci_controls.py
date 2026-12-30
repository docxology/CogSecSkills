"""Check the real release workflow and the dependency records it relies on."""

from pathlib import Path
import re
import tomllib

import yaml

ROOT = Path(__file__).resolve().parents[2]


def test_ci_uses_read_only_checkout_and_pinned_actions():
    workflow = yaml.safe_load((ROOT / ".github/workflows/ci.yml").read_text())
    assert workflow["permissions"] == {"contents": "read"}
    job = workflow["jobs"]["test"]
    assert job.get("permissions", workflow["permissions"]) == {"contents": "read"}
    assert 0 < job["timeout-minutes"] <= 30
    versions = job["strategy"]["matrix"]["python-version"]
    assert versions == [f"3.{minor}" for minor in range(11, 16)]
    actions = [step for step in job["steps"] if "uses" in step]
    assert all(re.fullmatch(r"[^@]+@[0-9a-f]{40}", step["uses"]) for step in actions)
    (checkout,) = [
        step for step in actions if step["uses"].startswith("actions/checkout@")
    ]
    assert checkout["with"]["persist-credentials"] is False


def test_ci_stages_backend_before_offline_build_and_checks_runtime():
    job = yaml.safe_load((ROOT / ".github/workflows/ci.yml").read_text())["jobs"][
        "test"
    ]
    commands = [
        line.strip()
        for step in job["steps"]
        for line in step.get("run", "").splitlines()
    ]
    sync = [line for line in commands if line.startswith("uv sync ")]
    assert len(sync) == 2 and all("--locked --group build" in line for line in sync)
    assert "--no-install-project" in sync[0]
    assert "--offline --no-build-isolation" in sync[1]
    assert all("--no-sync" in line for line in commands if line.startswith("uv run "))
    assert any(
        line.startswith("uv build --wheel --offline --no-build-isolation")
        for line in commands
    )
    assert any(
        line.startswith("uv export --locked --no-dev --no-emit-project")
        for line in commands
    )
    deps, wheel = [line for line in commands if line.startswith("uv pip install ")]
    assert "--require-hashes" in deps and "runtime.txt" in deps
    assert "--offline --no-deps" in wheel and "*.whl" in wheel
    assert any("tests/contract/check_wheel.py" in line for line in commands)
    assert any(line.startswith("uv pip check ") for line in commands)
    assert any(" -I -m cogsecskills " in line for line in commands)


def test_lock_covers_build_backend_and_runtime_with_wheel_hashes():
    project = tomllib.loads((ROOT / "pyproject.toml").read_text())
    assert project["dependency-groups"]["build"] == project["build-system"]["requires"]
    lock = tomllib.loads((ROOT / "uv.lock").read_text())
    packages = {package["name"]: package for package in lock["package"]}
    source = packages["cogsecskills"]
    deps = source["dev-dependencies"]["build"] + source["dependencies"]
    assert {"setuptools", "pyyaml"} <= {dep["name"] for dep in deps}
    for dep in deps:
        package = packages[dep["name"]]
        assert package["source"] == {"registry": "https://pypi.org/simple"}
        assert package["version"] and package["wheels"]
        for wheel in package["wheels"]:
            assert re.fullmatch("sha256:[a-f0-9]{64}", wheel["hash"])


def test_missing_dependency_metadata_fails_even_when_installed(tmp_path):
    from zipfile import ZipFile

    import pytest

    from packaging.version import Version

    from tests.contract.check_wheel import check_wheel

    project = tomllib.loads((ROOT / "pyproject.toml").read_text())["project"]
    project["version"] = str(Version(project["version"]))
    path = tmp_path / "example.whl"
    header = "".join(
        f"{field}: {project[field]}\n"
        for field in ("name", "version", "requires-python")
    )
    with ZipFile(path, "w") as wheel:
        wheel.writestr("example.dist-info/METADATA", header)
    with pytest.raises(ValueError, match="missing runtime dependency"):
        check_wheel(path)


def test_wheel_metadata_uses_the_exact_pep440_calver():
    import pytest

    from tests.contract.check_wheel import _wheel_version

    assert _wheel_version("2027.01.02") == "2027.1.2"
    assert _wheel_version("2027.01.02.0") == "2027.1.2.0"
    assert _wheel_version("2027.12.20") == "2027.12.20"
    assert _wheel_version("1.10.0") == "1.10.0"
    for invalid in ("invalid", "2027.1.2", "2027.02.29", "2027.01.02.x", "v2027.01.02"):
        with pytest.raises(ValueError):
            _wheel_version(invalid)


def test_wheel_metadata_rejects_a_different_version(tmp_path):
    from zipfile import ZipFile

    import pytest

    from tests.contract.check_wheel import check_wheel

    path = tmp_path / "other.whl"
    with ZipFile(path, "w") as wheel:
        wheel.writestr(
            "example.dist-info/METADATA", "Name: cogsecskills\nVersion: 0.0.0\n"
        )
    with pytest.raises(
        ValueError, match="metadata differs from pyproject.toml for version"
    ):
        check_wheel(path)
