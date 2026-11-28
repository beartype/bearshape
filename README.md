# bearshape

[![Python 3.11-3.14](https://raw.githubusercontent.com/beartype/bearshape/main/docs/assets/images/python_versions_badge.svg)](https://www.python.org/)
[![Docs](https://img.shields.io/badge/docs-live-526CFE?style=flat-square&logo=readthedocs&logoColor=white&labelColor=1F2937)](https://beartype.github.io/bearshape/)
[![CI](https://github.com/beartype/bearshape/actions/workflows/ci.yml/badge.svg)](https://github.com/beartype/bearshape/actions/workflows/ci.yml)

Runtime shape and dtype checking for NumPy, JAX, PyTorch, CuPy, and
tree-structured containers, powered by
[beartype](https://github.com/beartype/beartype).

[Read the documentation](https://beartype.github.io/bearshape/).

```python
from beartype import beartype
from bearshape import N, C
from bearshape.numpy import F32


@beartype
def normalize(x: F32[N, C]) -> F32[N, C]:
  return x / x.sum(axis=1, keepdims=True)
```

bearshape turns annotations such as `F32[N, C]`, `F32Like[~B, C]`,
`F32[Value("size")]`, and `Tree[F32[N], T]` into runtime-validated contracts.
Named dimensions are shared within a function call, so mismatched shapes fail at
the boundary instead of later in array code.

## Installation

bearshape requires Python **3.11+** (tested on 3.11–3.14) and beartype
**0.23.1** or a later 0.23.x release:

```bash
python -m pip install bearshape numpy
```

Install your backend explicitly; the root import loads none. See the
[installation guide](https://beartype.github.io/bearshape/getting-started/installation/)
for uv, JAX, Torch, CuPy and OpTree instructions.

**Known limitation:** named dimensions bound inside a union alternative that
fails can leak into later checks of the same call. See
[composition and limitations](https://beartype.github.io/bearshape/features/composition/).

## What It Checks

- strict array type, dtype, and shape contracts
- backend-aware `Like[...]` conversion checks
- scalar-like values and constrained runtime `Value(...)` dimensions
- tree leaf and structure annotations through JAX or OpTree
- annotation syntax exercised by pyright, mypy, ty, and pyrefly consumer
    fixtures

## Public Surface

Import dimensions, `Value`, `Scalar`, `DtypeSpec`, `check`, and `check_context`
from `bearshape`.

Import backend aliases from backend modules:

```python
from bearshape.numpy import F32, F32Like
from bearshape.jax import Tree
from bearshape.torch import I64
```

The root package does not import NumPy or any backend. Backend modules require
their own runtime dependencies.

## Development

```bash
uv sync --locked
uv run --locked prek install
uv run --locked prek run -a
uv run --locked pytest tests/ --ignore=tests/test_typecheck.py -n auto
uv run --locked pytest tests/test_typecheck.py -q
```

Use uv 0.13.0. See
[CONTRIBUTING.md](https://github.com/beartype/bearshape/blob/main/CONTRIBUTING.md)
for setup and the release process. CuPy runtime tests require CUDA hardware. The
[static typing guide](https://github.com/beartype/bearshape/blob/main/docs/features/static-typing.md)
distinguishes checker-supported annotations from runtime-only shape expressions.
