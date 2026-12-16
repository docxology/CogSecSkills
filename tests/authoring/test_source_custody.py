"""Authoring and metadata inputs must be unambiguous and recoverable."""

import json
from pathlib import Path

import pytest

from cogsecskills.authoring.author import (
    author_batch,
    AuthorError,
    load_definition_file,
)
from cogsecskills.artifacts.release_metadata import _read_json
from cogsecskills.core.yaml_io import read_yaml
from tests.authoring.test_cogsecskills_author import (
    _good_def,
    _seed_registry,
    _seed_two_skill_registry,
)


@pytest.mark.parametrize(
    "source",
    [
        '{"id":"first","id":"second"}',
        '{"nested":[{"name":"one","name":"two"}]}',
        '{"score":NaN}',
        '{"score":Infinity}',
        '{"score":-Infinity}',
        '{"score":1e500}',
    ],
)
def test_json_inputs_agree_on_ambiguous_data(tmp_path, source):
    path = tmp_path / "example.json"
    path.write_text(source)
    with pytest.raises(AuthorError, match="example.json"):
        load_definition_file(path)
    with pytest.raises(ValueError, match="example.json"):
        _read_json(path)


def _stage(root: Path, slug="demo", assigned="sat.demo"):
    path = root / "skills" / "sat" / slug / "_def.json"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(dict(_good_def(), id=assigned)))
    return path


def test_unsuccessful_promotion_preserves_definition_and_existing_skill(tmp_path):
    _seed_registry(tmp_path, status="implemented")
    path = _stage(tmp_path)
    before = path.read_bytes()
    workflow = path.parent / "workflow.md"
    workflow.write_text("previous")
    with pytest.raises(AuthorError, match="sat.demo"):
        author_batch(tmp_path)
    assert path.read_bytes() == before
    assert workflow.read_text() == "previous"


def test_batch_requires_folder_identity_and_keeps_invalid_sibling(tmp_path):
    _seed_two_skill_registry(tmp_path)
    right = _stage(tmp_path)
    wrong = _stage(tmp_path, "second_demo", "sat.demo")
    result = author_batch(tmp_path)
    assert result["rendered"] == ["sat.demo"]
    assert "sat.second_demo" in result["failed"]
    assert not right.exists() and wrong.exists()
    assert not (wrong.parent / "skill.yaml").exists()


def test_yaml_diagnostics_keep_location_without_source_excerpt(tmp_path):
    path = tmp_path / "config.yaml"
    path.write_text("options: [PRIVATE_MARKER\n")
    with pytest.raises(ValueError, match="config.yaml") as exc:
        read_yaml(path)
    assert "PRIVATE_MARKER" not in str(exc.value)
    assert "line" in str(exc.value)


def test_registry_comment_is_never_promoted(tmp_path):
    _seed_registry(tmp_path, status="planned")
    source = _stage(tmp_path)
    registry = tmp_path / "registry/skills.yaml"
    comment = "  # - {id: sat.demo, status: stub}\n"
    registry.write_text(registry.read_text() + comment)
    assert author_batch(tmp_path)["rendered"] == ["sat.demo"]
    assert not source.exists()
    assert registry.read_text().endswith(comment)
    assert read_yaml(registry)["skills"][0]["status"] == "implemented"


def test_promotion_rejects_unrelated_text_edit(tmp_path):
    _seed_registry(tmp_path)
    source = _stage(tmp_path)
    registry = tmp_path / "registry/skills.yaml"
    original = registry.read_text().replace(
        "Demo Technique", '"Demo, status: stub, name"'
    )
    registry.write_text(original)
    with pytest.raises(AuthorError, match="only the requested"):
        author_batch(tmp_path)
    assert registry.read_text() == original and source.exists()
    assert not (source.parent / "skill.yaml").exists()


def test_batch_keeps_misplaced_and_nonfile_inputs(tmp_path):
    _seed_registry(tmp_path)
    misplaced = tmp_path / "skills/_def.json"
    directory = tmp_path / "skills/sat/demo/_def.json"
    directory.mkdir(parents=True)
    misplaced.write_text("{}")
    result = author_batch(tmp_path)
    assert not result["rendered"] and len(result["failed"]) == 2
    assert misplaced.exists() and directory.is_dir()


def test_promotion_handles_wrapped_flow_row(tmp_path):
    _seed_registry(tmp_path)
    _stage(tmp_path)
    registry = tmp_path / "registry/skills.yaml"
    before = registry.read_text().replace("group: sat, ", "group: sat,\n     ")
    registry.write_text(before)
    assert author_batch(tmp_path)["rendered"] == ["sat.demo"]
    assert registry.read_text() == before.replace("status: stub", "status: implemented")


def test_dangling_adapter_directory_is_rejected_before_any_output(tmp_path):
    _seed_registry(tmp_path)
    source = _stage(tmp_path)
    directory = source.parent
    (directory / "harness").symlink_to(
        directory / "old-harness", target_is_directory=True
    )
    result = author_batch(tmp_path)
    assert "sat.demo" in result["failed"]
    assert source.exists()
    assert not (directory / "skill.yaml").exists()


def test_unknown_field_survives_failed_canonical_write(tmp_path):
    import yaml
    from cogsecskills.authoring.definitions import definition_path, write_definitions
    from tests.authoring.test_authoring_boundaries import _seed, _definition

    _seed(tmp_path, ("sat.demo", "sat.second"))
    first = definition_path("sat.demo", tmp_path)
    second = definition_path("sat.second", tmp_path)
    first.parent.mkdir(parents=True)
    first.write_text(yaml.safe_dump(_definition()))
    second.write_text(
        yaml.safe_dump(_definition(id="sat.second", reference_notes="preserve"))
    )
    before = first.read_bytes(), second.read_bytes()
    with pytest.raises(AuthorError, match="reference_notes"):
        write_definitions(tmp_path)
    assert (first.read_bytes(), second.read_bytes()) == before
    assert not (tmp_path / "skills").exists()
