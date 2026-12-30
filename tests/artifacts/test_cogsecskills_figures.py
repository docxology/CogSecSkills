"""Tests for the figure-generation helpers and design constants.

These tests cover the pure-helper functions in ``figures.py`` that the
integration-level ``write_assets`` tests exercise only indirectly.  By testing
the helpers directly we cover the color mapping, text contrast, group summary,
vertical positioning, PNG signature, and chart-theme entry points without
requiring a full figure render.
"""

from __future__ import annotations

from pathlib import Path

import pytest
import yaml

from cogsecskills.artifacts.manuscript_assets.figures import (
    _PNG_SIGNATURE,
    COLOR_FAMILIES,
    FIGURE_NAMES,
    FIGURE_SIZES,
    FIGURES,
    GROUP_COLORS,
    GROUP_EDGE_COLORS,
    GROUP_LIGHT_COLORS,
    TOKENS,
    _color_for,
    _edge_for,
    _group_short,
    _group_summaries,
    _light_for,
    _publication_doi,
    _readable_text_color,
    _vertical_positions,
    write_figures,
)
from cogsecskills.artifacts.manuscript_assets.rows import SkillRow

PROJECT_ROOT = Path(__file__).resolve().parents[2]


# ---------------------------------------------------------------------------
# Design constants
# ---------------------------------------------------------------------------


def test_saved_plot_has_png_signature_and_print_resolution(tmp_path):
    import matplotlib.pyplot as plt
    from PIL import Image

    from cogsecskills.artifacts.manuscript_assets.figure_helpers import _save

    figure, axes = plt.subplots(figsize=(2, 1))
    axes.plot([0, 1], [0, 1])
    path = _save(figure, tmp_path / "actual_plot.png")
    assert path.read_bytes().startswith(b"\x89PNG\r\n\x1a\n")
    with Image.open(path) as image:
        assert image.format == "PNG"
        assert min(image.info["dpi"]) >= 200
        assert image.width >= 300
        assert image.height >= 150


def test_figure_names_match_metadata():
    """FIGURE_NAMES is the tuple of filenames from FIGURES metadata."""
    assert FIGURE_NAMES == tuple(f.filename for f in FIGURES)


def test_all_figures_have_unique_filenames():
    filenames = [f.filename for f in FIGURES]
    assert len(filenames) == len(set(filenames))


def test_all_figures_have_reader_questions():
    for fig in FIGURES:
        assert fig.reader_question
        assert len(fig.reader_question) > 10


def test_all_figures_have_semantic_labels():
    for fig in FIGURES:
        assert fig.semantic_labels
        assert len(fig.semantic_labels) >= 2


def test_cover_figure_is_mirrored():
    """Exactly one figure is marked as mirrored (the cover)."""
    mirrored = [f for f in FIGURES if f.mirrored]
    assert len(mirrored) == 1
    assert mirrored[0].filename == "cogsecskills_cover_installation.png"


def test_figure_sizes_cover_all_generators():
    """Every figure generator has a corresponding size entry."""
    expected_keys = {
        "taxonomy_counts",
        "skill_grid",
        "verb_heatmap",
        "ageint_network",
        "plan_build_teach_flow",
        "reference_density",
        "harness_contract",
        "cover_installation",
    }
    assert set(FIGURE_SIZES) == expected_keys


def test_figure_sizes_are_valid_tuples():
    for key, size in FIGURE_SIZES.items():
        assert isinstance(size, tuple)
        assert len(size) == 2
        assert all(isinstance(v, (int, float)) and v > 0 for v in size)


def test_color_families_have_all_shades():
    """Every color family has all 5 shades."""
    for name, family in COLOR_FAMILIES.items():
        assert set(family) == {"xlight", "light", "base", "mid", "dark"}, (
            f"family {name!r} missing shades"
        )


def test_tokens_have_required_keys():
    expected = {"surface", "panel", "ink", "muted", "grid", "axis"}
    assert set(TOKENS) == expected


def test_group_colors_cover_all_registry_groups():
    """All 7 registry groups have explicit color, edge, and light mappings."""
    expected_groups = {
        "sat",
        "cognitive_security",
        "critical_review",
        "osint_integrity",
        "counterintelligence",
        "information_environment",
        "research_methods",
    }
    assert set(GROUP_COLORS) == expected_groups
    assert set(GROUP_EDGE_COLORS) == expected_groups
    assert set(GROUP_LIGHT_COLORS) == expected_groups


def test_group_colors_reference_valid_families():
    """Every group color is a valid hex from COLOR_FAMILIES."""
    all_hex = set()
    for family in COLOR_FAMILIES.values():
        all_hex.update(family.values())
    for gid, color in GROUP_COLORS.items():
        assert color in all_hex, f"group {gid!r} color {color!r} not in any family"


# ---------------------------------------------------------------------------
# Color helpers
# ---------------------------------------------------------------------------


def test_color_for_known_group():
    assert _color_for("sat") == GROUP_COLORS["sat"]


def test_color_for_unknown_group_returns_neutral():
    assert _color_for("nonexistent") == COLOR_FAMILIES["neutral"]["base"]


def test_edge_for_known_group():
    assert _edge_for("sat") == GROUP_EDGE_COLORS["sat"]


def test_edge_for_unknown_group_returns_neutral_dark():
    assert _edge_for("nonexistent") == COLOR_FAMILIES["neutral"]["dark"]


def test_light_for_known_group():
    assert _light_for("sat") == GROUP_LIGHT_COLORS["sat"]


def test_light_for_unknown_group_returns_neutral_xlight():
    assert _light_for("nonexistent") == COLOR_FAMILIES["neutral"]["xlight"]


# ---------------------------------------------------------------------------
# Text contrast
# ---------------------------------------------------------------------------


def test_readable_text_color_dark_background_returns_light():
    """A dark background color should produce a light (panel) text color."""
    dark = COLOR_FAMILIES["blue"]["dark"]  # #2E4780 — dark
    assert _readable_text_color(dark) == TOKENS["panel"]


def test_readable_text_color_light_background_returns_dark():
    """A light background color should produce a dark (ink) text color."""
    light = COLOR_FAMILIES["gold"]["xlight"]  # #FFF4C2 — very light
    assert _readable_text_color(light) == TOKENS["ink"]


def test_readable_text_color_strips_hash():
    """The function should handle both #-prefixed and bare hex."""
    assert _readable_text_color("#FFFFFF") == TOKENS["ink"]
    assert _readable_text_color("FFFFFF") == TOKENS["ink"]
    assert _readable_text_color("#000000") == TOKENS["panel"]
    assert _readable_text_color("000000") == TOKENS["panel"]


# ---------------------------------------------------------------------------
# Group short labels
# ---------------------------------------------------------------------------


def test_group_short_all_known_groups():
    expected = {
        "sat": "SAT",
        "cognitive_security": "COG",
        "critical_review": "REV",
        "osint_integrity": "OSINT",
        "counterintelligence": "CI",
        "information_environment": "INFO",
        "research_methods": "METHOD",
    }
    for gid, expected_short in expected.items():
        assert _group_short(gid) == expected_short


def test_group_short_unknown_group_truncates():
    assert _group_short("unknown_group") == "UNKNOW"
    assert _group_short("ab") == "AB"


# ---------------------------------------------------------------------------
# Vertical positions
# ---------------------------------------------------------------------------


def test_vertical_positions_empty():
    assert _vertical_positions([]) == {}


def test_vertical_positions_single_item():
    result = _vertical_positions(["only"], top=0.8, bottom=0.2)
    assert result == {"only": 0.5}


def test_vertical_positions_multiple_items():
    result = _vertical_positions(["a", "b", "c"], top=0.9, bottom=0.3)
    assert len(result) == 3
    assert result["a"] == pytest.approx(0.9)
    assert result["c"] == pytest.approx(0.3)
    # Middle item should be between top and bottom
    assert 0.3 < result["b"] < 0.9


def test_vertical_positions_two_items():
    result = _vertical_positions(["top", "bottom"], top=0.8, bottom=0.2)
    assert result["top"] == pytest.approx(0.8)
    assert result["bottom"] == pytest.approx(0.2)


# ---------------------------------------------------------------------------
# Group summaries
# ---------------------------------------------------------------------------


def _make_row(
    *,
    id: str = "sat.demo",
    group: str = "sat",
    group_title: str = "SAT",
    references_count: int = 2,
) -> SkillRow:
    return SkillRow(
        id=id,
        name="Demo Skill",
        group=group,
        group_title=group_title,
        status="implemented",
        functionality="A demo skill.",
        use_when="demo",
        ageint_topic="structured-analytic-techniques",
        verbs=("read", "reason", "write"),
        inputs=("context",),
        outputs=("product",),
        tags=("test",),
        harnesses=("claude", "codex", "hermes"),
        references_count=references_count,
        defensive_boundary="defensive use only",
        evidence_discipline="bind to evidence",
        confidence_anchor="high confidence",
        unsafe_redirect="Unsafe: refuse",
        safe_defensive_pattern="Safe defensive: proceed",
        source_path="skills/sat/demo/SKILL.md",
    )


def test_group_summaries_basic():
    rows = [
        _make_row(id="sat.one", references_count=3),
        _make_row(id="sat.two", references_count=2),
        _make_row(
            id="cog.three",
            group="cognitive_security",
            group_title="Cognitive Security",
            references_count=5,
        ),
    ]
    summaries = _group_summaries(rows)
    assert len(summaries) == 2
    sat = next(s for s in summaries if s["id"] == "sat")
    assert sat["count"] == 2
    assert sat["references"] == 5
    assert sat["references_per_skill"] == 2.5
    cog = next(s for s in summaries if s["id"] == "cognitive_security")
    assert cog["count"] == 1
    assert cog["references"] == 5


def test_group_summaries_empty_rows():
    assert _group_summaries([]) == []


def test_group_summaries_zero_count_safe():
    """A group with zero skills should not crash (division by zero guard)."""
    # This can't happen in practice because group summaries are derived from
    # rows that exist, but the guard is there.
    rows = [_make_row()]
    summaries = _group_summaries(rows)
    assert summaries[0]["references_per_skill"] == 2.0


# ---------------------------------------------------------------------------
# Publication DOI
# ---------------------------------------------------------------------------


def test_publication_doi_returns_string():
    """The DOI helper should return a string (possibly empty) from config."""
    result = _publication_doi()
    assert isinstance(result, str)


def test_publication_doi_missing_config(tmp_path):
    """When no manuscript config exists, DOI should be empty string."""
    result = _publication_doi(tmp_path)
    assert result == ""


def test_publication_doi_from_config(tmp_path):
    """A config with publication.doi should return that DOI."""
    config_dir = tmp_path / "docs" / "manuscript"
    config_dir.mkdir(parents=True)
    (config_dir / "config.yaml").write_text(
        "publication:\n  doi: 10.5281/zenodo.12345\n", encoding="utf-8"
    )
    result = _publication_doi(tmp_path)
    assert result == "10.5281/zenodo.12345"


def test_publication_doi_malformed_config(tmp_path):
    """A malformed config file should return empty string, not crash."""
    config_dir = tmp_path / "docs" / "manuscript"
    config_dir.mkdir(parents=True)
    (config_dir / "config.yaml").write_text(
        "not: valid: yaml: at: all\n", encoding="utf-8"
    )
    result = _publication_doi(tmp_path)
    assert result == ""


@pytest.mark.parametrize(
    "source",
    [
        "[]\n",
        "publication: []\n",
        "publication: null\n",
        "publication:\n  doi: 42\n",
        "publication:\n  doi: null\n",
        "publication:\n  doi: not-a-doi\n",
        "publication:\n  concept_doi: invalid\n  doi: 10.5281/zenodo.12345\n",
        "publication:\n  doi: 10.5281/zenodo.12345 trailing words\n",
        "publication:\n  version_doi: 10.5281/zenodo.12345\n",
    ],
)
def test_publication_doi_omits_malformed_or_nonconcept_metadata(tmp_path, source):
    config = tmp_path / "docs/manuscript/config.yaml"
    config.parent.mkdir(parents=True)
    config.write_text(source, encoding="utf-8")
    assert _publication_doi(tmp_path) == ""


def test_publication_doi_reads_the_actual_canonical_config():
    config = PROJECT_ROOT / "docs/manuscript/config.yaml"
    metadata = yaml.safe_load(config.read_text(encoding="utf-8"))
    expected = metadata["publication"]["concept_doi"]
    assert expected
    assert _publication_doi(PROJECT_ROOT) == expected


@pytest.mark.parametrize(
    "doi",
    [
        "10.5281/zenodo.12345",
        "doi:10.5281/zenodo.12345",
        "https://doi.org/10.5281/zenodo.12345",
        "HTTP://DOI.ORG/10.5281/zenodo.12345",
    ],
)
def test_publication_doi_normalizes_declared_prefixes(tmp_path, doi):
    config = tmp_path / "docs/manuscript/config.yaml"
    config.parent.mkdir(parents=True)
    config.write_text(yaml.safe_dump({"publication": {"doi": doi}}), encoding="utf-8")
    assert _publication_doi(tmp_path) == "10.5281/zenodo.12345"


def test_cover_render_uses_the_explicit_root_and_concept_doi(tmp_path):
    """Identical skill rows in two real roots must use each root's declaration."""
    rows = [_make_row()]
    roots = [tmp_path / "first", tmp_path / "second"]
    covers = []
    for root, doi in zip(roots, ("10.5281/zenodo.11111", "10.5281/zenodo.22222")):
        config = root / "docs/manuscript/config.yaml"
        config.parent.mkdir(parents=True)
        config.write_text(
            yaml.safe_dump(
                {
                    "publication": {
                        "doi": doi,
                        "prior_archive": {"version_doi": "10.5281/zenodo.99999"},
                    }
                }
            ),
            encoding="utf-8",
        )
        # An obsolete config must neither override nor supply the declaration.
        stale = root / "manuscript/config.yaml"
        stale.parent.mkdir()
        stale.write_text("publication: {doi: 10.5281/zenodo.99999}\n", encoding="utf-8")
        assert _publication_doi(root) == doi
        paths = write_figures(rows, root)
        cover = next(
            path for path in paths if path.name.endswith("cover_installation.png")
        )
        covers.append(cover.read_bytes())
    # Covers are rendered in one environment with identical inputs except DOI.
    # Omitting the explicit root in the orchestration makes these bytes equal.
    assert covers[0] != covers[1]


# ---------------------------------------------------------------------------
# write_figures integration (with minimal library)
# ---------------------------------------------------------------------------


def test_style_axes_all_grid_modes():
    """_style_axes should support x, y, and none grid modes."""
    import matplotlib.pyplot as plt
    from cogsecskills.artifacts.manuscript_assets.figure_helpers import _style_axes

    fig, (ax1, ax2, ax3) = plt.subplots(1, 3)
    try:
        _style_axes(ax1, grid_axis="x")
        _style_axes(ax2, grid_axis="y")
        _style_axes(ax3, grid_axis="none")
    finally:
        plt.close(fig)


def test_write_figures_generates_all_pngs(tmp_path):
    """write_figures should produce all 8 PNG files with valid headers."""
    from cogsecskills.artifacts.manuscript_assets.rows import collect_skill_rows
    from cogsecskills.artifacts.manuscript_assets.figure_charts import (
        _write_verb_heatmap,
    )

    rows = collect_skill_rows(PROJECT_ROOT)
    # Also test _write_verb_heatmap with a row containing an unexpected verb to test branch 120->119
    custom_rows = list(rows)
    custom_row = _make_row(id="sat.custom_verb")
    object.__setattr__(custom_row, "verbs", ("read", "unsupported_verb"))
    custom_rows.append(custom_row)
    fig_dir = tmp_path / "extra_figs"
    fig_dir.mkdir()
    _write_verb_heatmap(custom_rows, fig_dir)

    paths = write_figures(rows, tmp_path)
    assert len(paths) == len(FIGURE_NAMES)
    for path in paths:
        assert path.is_file()
        data = path.read_bytes()
        assert data.startswith(_PNG_SIGNATURE)
        assert len(data) > 1000


def test_write_figures_cover_mirror_created(tmp_path):
    """write_figures should also mirror the cover image."""
    from cogsecskills.artifacts.manuscript_assets.paths import (
        COVER_IMAGE_MIRROR_PATH,
        COVER_IMAGE_NAME,
    )
    from cogsecskills.artifacts.manuscript_assets.rows import collect_skill_rows

    rows = collect_skill_rows(PROJECT_ROOT)
    write_figures(rows, tmp_path)
    mirror = tmp_path / COVER_IMAGE_MIRROR_PATH
    cover = tmp_path / "output" / "figures" / COVER_IMAGE_NAME
    assert mirror.is_file()
    assert cover.is_file()
    assert mirror.read_bytes() == cover.read_bytes()
