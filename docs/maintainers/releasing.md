# Releasing bearshape

Releases are automated by `.github/workflows/pypi.yml`, in the same way as
beartype's own release workflow. Pushing a `v`-prefixed tag creates a GitHub
Release and publishes the same tag to PyPI through trusted publishing.

## Steps

1. In a PR, set `version` in `pyproject.toml` (for example `0.1.1`), run
    `uv lock`, and move the `Unreleased` changelog entries under the new
    version. Merge it once `check` passes.

1. Tag the merged commit on `main` and push the tag:

    ```bash
    git checkout main && git pull
    git tag v0.1.1
    git push origin v0.1.1
    ```

1. The workflow fails early if the tag does not equal `v` plus the
    `pyproject.toml` version. Versions such as `0.2.0rc1` are marked as GitHub
    prereleases and published to PyPI as prereleases.

1. `docs.yml` also runs on the tag and deploys the website.

If the PyPI upload fails, fix the cause and re-run the failed job. Never reuse a
version number that already reached PyPI.

## One-time setup

These live in GitHub and PyPI settings, not in the repository:

- **PyPI**: the project <https://pypi.org/project/bearshape/> needs a trusted
    publisher with owner `beartype`, repository `bearshape`, workflow `pypi.yml`
    and environment `pypi`. See
    [PyPI's guide](https://docs.pypi.org/trusted-publishers/adding-a-publisher/).
    No upload token is needed.
- **GitHub environment `pypi`**: create it under Settings → Environments.
    Required reviewers are optional; if set, each release waits for one of them.
- **GitHub environment `github-pages`**: allow tags matching `v*` as well as
    `main`, so tagged releases can deploy the docs.
- **Branch rules for `main`**: require the `check` status from `ci.yml` and
    squash merges.

## Before a release

- `CHANGELOG.md` describes user-visible changes.
- CI on `main` is green, including the beartype prerelease job.
- CuPy runs only on CUDA hardware and is not covered by hosted CI. Test it on a
    GPU machine when a release changes CuPy behavior.
