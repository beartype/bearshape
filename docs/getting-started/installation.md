---
description: Install bearshape with your preferred array backend.
---

<!-- markdownlint-disable-file MD046 -->

# Installation

## Requirements

bearshape requires **Python >= 3.11** and **beartype >= 0.23.1, < 0.24**. CI
tests Python **3.11–3.14** with beartype **0.23.1**, and also runs against the
newest beartype prerelease.

## Install with pip

In an activated Python 3.11+ virtual environment, install bearshape and your
chosen backend:

```bash
python -m pip install bearshape numpy
```

Contributors should instead follow
[the locked development setup](https://github.com/beartype/bearshape/blob/main/CONTRIBUTING.md).

The distribution name and import package are both `bearshape`. There are no
backend extras such as `bearshape[numpy]`; install backend packages explicitly
in the same environment:

=== "NumPy"

    ```bash
    python -m pip install numpy
    ```

=== "PyTorch"

    ```bash
    python -m pip install numpy torch
    ```

=== "JAX"

    ```bash
    python -m pip install numpy jax
    ```

=== "CuPy"

    Install NumPy and the CuPy distribution matching your CUDA environment. Follow
    [CuPy's installation guide](https://docs.cupy.dev/en/stable/install.html) to
    select the wheel. The plain `cupy` distribution builds from source; do not
    install it alongside a CUDA-specific CuPy wheel.

=== "NumPy + OpTree"

    ```bash
    python -m pip install numpy optree
    ```

    Use `bearshape.optree.Tree`, or install JAX and use `bearshape.jax.Tree`.

!!! note

    `bearshape.jax`, `bearshape.torch`, and `bearshape.cupy` require `numpy`
    alongside the backend. The lightweight root import `import bearshape` does not.
    Choose GPU-enabled JAX/Torch builds using their own installation instructions;
    the repository's development environment deliberately uses CPU packages.

## Install in a uv project

```bash
uv add bearshape numpy
```

Development inside bearshape itself uses `uv sync --locked`.

## Optional dependencies

| Package  | Purpose                                                      |
| -------- | ------------------------------------------------------------ |
| `numpy`  | NumPy array aliases, `ScalarLike`, and backend dtype helpers |
| `torch`  | PyTorch tensor aliases and Torch `Like` types                |
| `jax`    | JAX array aliases, JAX `Like` types, and JAX `Tree`          |
| `cupy`   | CuPy array aliases and CuPy `Like` types                     |
| `optree` | Explicit OpTree backend via `bearshape.optree.Tree`          |

## Import boundaries

The root package is designed to stay optional-dependency-safe:

```python
import bearshape

print(bearshape.__version__)
print(bearshape.N, bearshape.C)
```

That works even in a plain source checkout without installed package metadata.
In that case `__version__` falls back to a non-empty string such as `0+unknown`.

Backend modules are stricter:

- `bearshape.numpy` needs `numpy`
- `bearshape.jax` needs `jax` and `numpy`
- `bearshape.torch` needs `torch` and `numpy`
- `bearshape.cupy` needs `cupy` and `numpy`
- `bearshape.optree` needs `optree`

## Verify installation

```python
import bearshape

print(bearshape.__version__)
```

Then verify the backend you actually plan to use:

```python
from bearshape import N, C
from bearshape.numpy import F32
```

## Known limitations

The [composition guide](../features/composition.md) explains the one known
limitation with named dimensions inside union alternatives.
