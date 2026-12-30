# Versioning and releases

The development version is `2026.12.30` (unreleased). Use zero-padded
`YYYY.MM.DD` with an optional numeric revision. The date identifies the
development series. Only an authorized release receives a publication date.

Keep the package version in `pyproject.toml`, `src/cogsecskills/__init__.py`,
`CITATION.cff`, `codemeta.json`, and `docs/manuscript/config.yaml` aligned
with the newest numbered heading below `Unreleased`. Before publication use
`## [2026.12.30] (planned)`. The package entry in `uv.lock` may normalize
leading zeros. Regenerate and check the release matrix after metadata edits.

```bash
python scripts/check_versioning.py --root .
uv run --no-sync cogsecskills release-metadata --write
uv run --no-sync cogsecskills release-metadata --check
```

## Published records

The [v1.10.0 publication receipt](../release-1.10.0-publication.md) records
the software release of 2026-12-26. The [tagged citation](../releases/v1.10.0/tag.CITATION.cff)
predates the assignment of the version DOI. The
[published citation](../releases/v1.10.0/CITATION.cff) preserves the follow-up
with DOI `10.5281/zenodo.25669339`. The [tagged Zenodo record](../releases/v1.10.0/zenodo.json)
preserves the metadata submitted for that release. The active
[Zenodo metadata](../../.zenodo.json) tracks the draft version without a
publication date. The concept DOI identifies the software series
on the cover, in `publication.concept_doi` and in the CodeMeta `isPartOf`
record. The current development version has no version DOI.

For an authorized release, use the [release checklist](../release-checklist.md)
and [verification gates](../verification.md). Replace the planned heading with
a dated release heading, refresh the publication metadata and release note,
and record the actual citation and archive identifiers when verified. Never
move published tags or reuse a prior version DOI. Tagging, publication and
Zenodo changes require explicit maintainer authorization.
