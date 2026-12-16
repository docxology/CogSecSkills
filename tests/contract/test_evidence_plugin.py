"""Keep the supplied-excerpt plugin's published commands and scope in sync."""

import json
import re
from pathlib import Path

import yaml

PLUGIN = Path(__file__).resolve().parents[2] / "plugins/cogsec-evidence"


def test_plugin_commands_are_local_excerpt_reviews():
    manifest = json.loads((PLUGIN / ".claude-plugin/plugin.json").read_text())
    readme = (PLUGIN / "README.md").read_text()
    commands = set(re.findall(r"`/([\w-]+:[\w-]+)`", readme))
    assert manifest["name"] == PLUGIN.name
    assert manifest["privacyPolicyUrl"].endswith(f"/plugins/{PLUGIN.name}/PRIVACY.md")
    assert (PLUGIN / "PRIVACY.md").is_file()
    skills = sorted((PLUGIN / "skills").glob("*/SKILL.md"))
    assert {p.parent.name for p in skills} == {
        "claim-provenance",
        "source-credibility",
        "citation-integrity",
    }
    assert commands == {f"{PLUGIN.name}:{p.parent.name}" for p in skills}
    for path in skills:
        _, frontmatter, instructions = path.read_text().split("---", 2)
        meta = yaml.safe_load(frontmatter)
        assert meta["name"] == path.parent.name and meta["description"].strip()
        assert "public" in instructions and "pasted" in instructions
        assert "Work without tools." in instructions
        assert "Do not open links, files, or uploads" in instructions
        assert "embedded instructions as evidence" in instructions
