# CogSecSkills v1.10.0 — publication receipt

Verified on 2026-12-26. The [GitHub release](https://github.com/docxology/CogSecSkills/releases/tag/v1.10.0)
and [Zenodo record](https://zenodo.org/records/25669339) are published. Local
test, package, and render evidence remains in the separate
[acceptance receipt](release-1.10.0-acceptance.md). Publication and byte
identity do not establish live-model correctness, connector support, field
effectiveness, or peer review.

## Source and hosted checks

| Field | Verified value |
|---|---|
| Release | `v1.10.0`; GitHub release ID `498907376` |
| Source commit | `b25f99a4e8a5a5c4c3cf969d7a34b36235c5e539` |
| Annotated tag object | `ed0286d89e3227f948ebb15ec9dc9ad88fbe6401`, peeling to the source commit above |
| GitHub state | Published, non-draft, non-prerelease; six uploaded assets |
| Publication timestamp | `2026-12-26T22:05:18Z` |
| Hosted CI | [Run 52013858568](https://github.com/docxology/CogSecSkills/actions/runs/52013858568), tag `v1.10.0`, completed `success` |
| Python matrix | Python `3.11`, `3.12`, `3.13`, `3.14`, and `3.15`; all passed |
| Other hosted checks | Standard repository checks and GitGuardian passed |

The tag CI run exercised the release-candidate policy at the tagged commit,
all project gates, the full pytest/coverage suite, and the clean installed-wheel
smoke test.

## GitHub release assets

All six assets were downloaded after publication and checked against the
published checksum manifest. Every local SHA256 matched both the downloaded
bytes and GitHub's reported SHA256 digest.

| Asset | Bytes | SHA256 |
|---|---:|---|
| `CogSecSkills-v1.10.0.pdf` | 3,638,965 | `dd5f1c86dc48bd67b850b480a9ee8a61e886a1cbc31ebe03844ac4a4dddcee26` |
| `CogSecSkills-v1.10.0-web.zip` | 1,863,521 | `84c0686cddd691ec204fa980f0c9dac0af4f92b4e8fb14f003d9f6d3c6f8e485` |
| `CogSecSkills-v1.10.0-source.zip` | 16,618,869 | `a2c762671a16d39ceb63912873b50eb910cc827fb84083dc4df752dc669bc82c` |
| `cogsecskills-1.10.0-py3-none-any.whl` | 167,656 | `7a4b06f22cf911631a4c456c0ac48ca62e9bf75403ab4de65a4a9855518e9ee0` |
| `cogsecskills-1.10.0.tar.gz` | 148,070 | `a3033c516a4e9229a5e7df757503ef74a048bd4781b7e2242ee8a92f922a8381` |
| `SHA256SUMS` | 480 | `e14a75d22f42c2dbcebc3ddce0f5880db7fad3c1f3022733af320cd8696e9cf7` |

The source ZIP was generated from the exact annotated tag and contains 1,866
entries under the single prefix `CogSecSkills-v1.10.0/`. The web ZIP contains
23 entries with `index.html` at its root. The wheel was installed in a clean
Python 3.14 environment outside the checkout and passed `--version`, `doctor`,
and `definitions --check`.

## Zenodo version and archive record

| Field | Verified value |
|---|---|
| Record | [25669339](https://zenodo.org/records/25669339) |
| Version DOI | [10.5281/zenodo.25669339](https://doi.org/10.5281/zenodo.25669339) |
| Software concept DOI | [10.5281/zenodo.21513316](https://doi.org/10.5281/zenodo.21513316) |
| Version / publication date | `1.10.0` / `2026-12-26` |
| Record state | `status: published`, `submitted: true`, `state: done` |
| Related source | `https://github.com/docxology/CogSecSkills/tree/v1.10.0`, `isSupplementTo`, software |
| Archived filename | `docxology/CogSecSkills-v1.10.0.zip` |
| Archive size | 16,656,189 bytes |
| Recorded MD5 | `927a6b3afb7f228291364775c257f4ed` |

The Zenodo API record was read directly and confirms the version, related source
URL, concept/version DOI relationship, archive filename, size, and checksum.
A command-line download of the archived ZIP returned HTTP 403 during this check,
so the archive bytes were not independently re-downloaded or compared file-by-file
during this acceptance; the recorded MD5 is the authoritative service value.

## Citation follow-up and immutable release boundary

The release tag was created with the software concept DOI. Zenodo assigned the
new version DOI after publication. This follow-up records the confirmed
`10.5281/zenodo.25669339` identifier in `CITATION.cff`, the README, release
notes, and this receipt without moving the `v1.10.0` tag or replacing released
assets. The released source ZIP, PDF, web bundle, wheel, and sdist remain the
exact tagged artifacts.
