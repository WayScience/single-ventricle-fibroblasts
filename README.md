# single-ventricle-fibroblasts

Cell Painting of patient-derived single ventricle cardiac fibroblasts.

See [PROJECT_CARD.md](https://github.com/WayScience/single-ventricle-fibroblasts/blob/main/PROJECT_CARD.md) for the project summary (design, samples, imaging, data location, contacts, open questions).

## Repository layout

- `src/svf/`: the project's Python package (`svf`), with a command line interface (`single-ventricle-fibroblasts`).
- `metadata/`: platemaps and plate barcode tables, one subfolder per dataset (`pilot/`).
- `tests/`: tests for the package.
- `docs/`: documentation sources.
- `.agents/` and `AGENTS.md`: guidance for coding agents.

## Development

The environment is managed with [uv](https://docs.astral.sh/uv/), and tasks are run with [poethepoet](https://poethepoet.natn.io).
Run `uv run poe` to list the available tasks (defined in `pyproject.toml`).

| Task                             | What it does                                                        |
| -------------------------------- | ------------------------------------------------------------------- |
| `uv run poe build-platemap <hs>` | Write the platemap and barcode table from the plates' assay layouts |
| `uv run poe plot-platemap`       | Draw the plate layout figure from the platemap                      |
| `uv run poe test`                | Run the tests                                                       |
| `uv run poe lint`                | Run the pre-commit hooks                                            |
| `uv run poe pipeline`            | Run the lint hooks, then the tests                                  |
