# Contributing

bearshape supports Python **3.11–3.14** and beartype **>=0.23.1,\<0.24**. The
known limitation with named dimensions inside union alternatives is described in
[composition and limitations](docs/features/composition.md).

## Workflow

1. For a bug, open an issue or draft PR with the smallest reproducer, the
    expected and actual behavior, and your Python, bearshape, beartype and
    backend versions. Agree on scope before changing public behavior.
1. Work in a feature branch from current `main` (fork first if you lack write
    access). Keep independent changes in separate PRs.
1. Add a failing regression first when practical, then make the smallest fix.
    Preserve annotation syntax, useful errors and backend import boundaries.
    The code uses two-space indentation.
1. Run the checks below, update affected docs and examples, and add a
    `CHANGELOG.md` entry for user-visible changes.
1. Open a PR against `main`. It merges by squash once the `check` status passes.

## Local development

Install Git and [uv](https://docs.astral.sh/uv/) **0.13.x**, then:

```bash
uv sync --locked
uv run --locked prek install
uv run --locked prek run -a
uv run --locked pytest tests/ --ignore=tests/test_typecheck.py -n auto
uv run --locked pytest tests/test_typecheck.py -q
```

The default dependency groups install CPU NumPy, JAX, Torch and optree, the four
static checkers (pyright, mypy, ty, pyrefly), docs and notebook tools. The
typing suite runs all four checkers against positive, negative and inference
consumers in `tests/typing/` and `tests/typing_negative/`. CuPy tests need real
CUDA hardware and skip on CPU machines.

## Repository map

- `src/bearshape/`: the lightweight root API, shared validators and the explicit
    backend modules. The root import must not load NumPy or any backend.
- `tests/`: runtime and typing regressions.
- `docs/`: the website; `examples/bearshape_tour.ipynb` is its executable tour.
- `tools/`: small validation scripts, described in
    [tools/README.md](tools/README.md).
- `.github/workflows/ci.yml`: everything CI runs. Its final `check` job is the
    single required status.

## Compatibility floors

`tox.toml` tests the oldest and newest supported backend and checker versions.
Environment names follow `{python}-{beartype}-{backend}` or
`{python}-{beartype}-type-{checker}`:

```bash
uv run --locked tox list
uv run --locked tox run -e py311-bt0231-numpy22
uv run --locked tox run -e py313-bt0231-type-mypy119
```

When adding a version, update `tox.toml`, `tools/validate_tox_env.py`, `uv.lock`
and `ci.yml` together. CI also runs the suite against the newest beartype
prerelease, weekly and on every PR, to catch upstream changes early.

## Documentation

```bash
uv run --locked --only-group docs zensical build --clean
uv run --locked --only-group docs python tools/check_docs.py
uv run --locked python tools/check_notebook.py
```

The site is <https://beartype.github.io/bearshape/>. `docs.yml` builds it on
every push to `main` and deploys it on release tags or a manual run.

## Releasing

See [docs/maintainers/releasing.md](docs/maintainers/releasing.md). In short:
bump the version, update the changelog, merge, then push a `v<version>` tag.
