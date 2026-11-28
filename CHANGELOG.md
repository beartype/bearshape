# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project follows
[Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

## [0.1.0] - 2026-11-28

Requires Python **3.11+** (tested on 3.11–3.14) and beartype `>=0.23.1,<0.24`.
Named dimensions bound inside a failed union alternative can still leak into
later checks of the same call; see
[composition and limitations](https://beartype.github.io/bearshape/features/composition/).

### Fixed

- Preserve grouping and runtime Value scope in nested arithmetic, reflected
    operators, attributes and powers of negative dimensions.
- Retain strict variadic targets when mixed with broadcastable occurrences,
    including equal-shape transitions and returns. Custom variadic broadcasting
    does not import NumPy.
- Isolate independent public checks inside Tree predicates while preserving
    cross-leaf dimensions, structures and enclosing Value arguments. Check
    suffix constraints along every ragged path, including shallow leaves and
    empty containers, and reject interior/repeated ellipses.
- Validate custom array metadata with nonnegative integer-index axes. Turn
    ordinary property/metadata failures into useful diagnostics while allowing
    cancellation to propagate. Like converters own untrusted input inspection;
    reject malformed results and preserve original arguments.
- Honor each backend's selected Like converter for layouts, byte order, dtypes
    and foreign protocols. Do not retry failures through another backend.
- Release temporary classes from the default Like trust cache with weak keys.
- Keep validation state owned by its active invocation, restore failed atomic
    checks and diagnostic changes, and avoid retaining checked arrays.
- Make `bearshape_this_package()` instrument the calling package's parameters
    and returns. Keep `check(conf=None)` aligned with its public overloads.
- Correct normal-install origin checks for symlinked virtual environments and
    report readable array/tree failures with the owning backend's hint names.

### Performance

- Prepare builtin dtype names and invariant shape traversal once per annotation
    while preserving custom metadata, live scopes and every Tree leaf check.
- Bind runtime arguments only for array annotations containing Value dimensions.
    Reuse owned Tree array validators while retaining all-leaf traversal,
    per-leaf snapshots and independent-check isolation.
- Filter unrelated frames before reading their locals. Preserve matched runtime
    samples, construction costs and artifact identities; timings are not a CI
    threshold. Checked-value and custom dtype metadata remain live; builtin
    dtype class names are prepared once by the later optimization.

### Typing and compatibility

- Check actual positive, negative and inference consumers with pyright, mypy, ty
    and pyrefly across Python 3.11–3.14. Missing required engines fail.
- Accept tested ordinary Like inputs for NumPy, JAX and Torch while retaining
    native results after explicit conversion. Allow nonnumeric NumPy dtypes in
    Shaped annotations.
- Model ordinary typed Tree leaves, lists, tuples, dictionaries and None;
    document runtime-only structure syntax and checker aliases for custom nodes.
- Test native TYPE_CHECKING aliases for complete custom/Structured annotations.
    Preserve NumPy result/dtype inference without claiming static shape or
    structured-field proofs. Native CuPy static support remains explicitly
    limited to the accepted protocol surface.
- Keep JAX jit/vmap/grad, Torch autograd/eager compiler boundaries, scalar/Like
    families, default optree registration and inherited check_context behavior
    covered and documented.

### CI and release tooling

- Upgrade the locked development tools, checkers, documentation and notebook
    tooling, and coordinate uv 0.13.0 across hooks, CI and the build backend.
- Run one CI workflow: hooks, CPU runtime on Linux, macOS and Windows, the four
    checkers, compatibility floors, docs, the tour notebook and a wheel smoke
    test, summarized by a single `check` status.
- Test against the newest beartype prerelease on every PR and weekly.
- Release by pushing a `v<version>` tag: the workflow creates the GitHub Release
    and publishes to PyPI with trusted publishing. Docs deploy on tags.
- Pin GitHub Actions to release tags instead of SHAs, and remove the ExecPlan,
    evidence and upstream-proposal tooling.

### Maintenance

- Complete the lowercase bearshape rename and transfer GitHub/documentation
    identities to `beartype/bearshape` and `beartype.github.io/bearshape`.
    Preserve original authorship and historical evidence; private PyPI trust
    remains a separate verification.
- Align shared agent guidance and contributor commands with current ownership.
- Use the required typing backports on supported interpreters, and build the
    documentation with Zensical while preserving the established site design.

### Documentation

- Document the union limitation and correct public factory, Like and decorator
    examples.
- Add a README docs link and CI badge (from #59), and a short contributor guide
    and release runbook.

## [0.0.1] - 2026-03-31

### Added

- Runtime shape and dtype validation for NumPy, JAX, PyTorch, and CuPy arrays,
    powered by `typing.Annotated` and beartype validators.
- Symbolic dimension syntax including named dimensions, anonymous dimensions,
    `Scalar`, arithmetic dimension expressions, and constrained `Value(...)`
    checks.
- `Tree[...]` validation helpers, explicit `@bearshape.check` support, and
    `check_context()` for shared manual bearability checks.
- Multi-checker typing coverage across pyright, mypy, and ty, with CI, tox, and
    pre-commit validation for runtime and typing behavior.
- A documentation website covering installation, API boundaries, supported
    backends, and practical usage patterns.

### Notes

- The root `bearshape` module intentionally stays lightweight and
    optional-dependency-safe; backend-specific aliases and factories live in
    `bearshape.numpy`, `bearshape.jax`, `bearshape.torch`, and `bearshape.cupy`.
- CuPy support remains optional at install time and requires a compatible CuPy
    environment when used at runtime.
