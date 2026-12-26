# Manuscript rendering

Manuscript sources live in `docs/manuscript/`:

- `config.yaml` — paper metadata (`paper.title`, `paper.version`, `authors`, ordered `files`)
- `references.bib` — bibliography
- the Markdown sections listed in `files`
- `figures/` — figure assets or registry

Validate, render, and verify the manuscript offline:

```bash
python scripts/check_manuscript.py --root . --render
python scripts/check_manuscript.py --root . --check-render
```

Rendering writes deterministic Markdown, HTML, and `render_manifest.json` under `output/manuscript/`; that directory is generated and git-ignored. The repository's own manuscript guide is [../manuscript/README.md](../manuscript/README.md).
