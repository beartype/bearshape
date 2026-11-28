# bearshape agents

bearshape checks runtime array shapes, dtypes and tree constraints through
beartype. Keep the public identity lowercase `bearshape`. `CLAUDE.md` points
here. Setup and commands live in `CONTRIBUTING.md`; releasing lives in
`docs/maintainers/releasing.md`.

## Working rules

- Keep changes small and focused on the request. No speculative features,
    unused abstractions or unrelated cleanup.
- Preserve public annotation syntax and useful errors. Use explicit names,
    simple control flow and the existing 2-space Python indentation.
- Keep runtime behavior and static checker behavior aligned. Passing syntax
    checks, skipped tests and inferred `Any` do not prove support.
- Add positive and negative regressions for changes to memo ownership, frame
    discovery, async contexts, decorator metadata, dtype normalization and
    static aliases.

## Product boundaries

- Root imports must not load NumPy, JAX, Torch, CuPy or optree. Backend
    behavior belongs in its explicit module.
- Preserve named, anonymous, fixed, arithmetic and broadcastable dimensions,
    `Scalar`, `Value(...)`, backend aliases, `Like[...]`, scalar-like types and
    `Tree[...]`. Dimensions are runtime constraints, not static shape proofs.
- Bare `@check` manages memo scope only. Combine it with `@beartype`, or use
    `@check(conf=...)`, to type-check.
- `Value` expressions are trusted developer contracts, not a sandbox.
- Known limitation: a union alternative that fails after binding a named
    dimension can leave that binding behind
    (`docs/features/composition.md`). Do not monkeypatch beartype internals or
    inspect bytecode to work around it.
- pyright, mypy, ty and pyrefly are the supported checkers on Python 3.11–3.14.
    Native CuPy static typing is limited.

## Validation

Use uv 0.13.x and the committed lock:

- Runtime: `uv run --locked pytest tests/ --ignore=tests/test_typecheck.py -n auto`
- Typing: `uv run --locked pytest tests/test_typecheck.py -q`
- Hooks: `uv run --locked prek run -a`
- Workflows: `uv run --locked prek run actionlint -a --stage manual`

Do not lower coverage, suppress diagnostics or remove negative fixtures to get
green checks. CuPy needs real CUDA hardware; CPU skips are not GPU evidence.
Update `CHANGELOG.md` for user-visible changes.
