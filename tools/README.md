# Repository validation tools

Run these tools from the repository root with the locked uv environment.
`CONTRIBUTING.md` owns the routine workflow. These are repository tools, not
public bearshape APIs.

## Environment and static checks

`uv run --locked python tools/validate_runtime.py cpu` checks that the installed
beartype satisfies bearshape's declared range, that the expected CPU backends
import, and that Torch is a CPU-only build. It prints versions and import paths.
A backend tox name, such as `py311-bt0231-numpy22`, selects its expected
backend.

`uv run --locked python tools/validate_tox_env.py py311-bt0231-numpy22` checks
the factor vocabulary. It does not prove that a dependency combination is
installable. Use `uv run --locked tox list` for the maintained matrix.

`uv run --locked pytest tests/test_typecheck.py -q` is the four-checker entry
point. It checks source and positive consumers, then matches deliberate errors
by file, line and category. The harness gives Pyrefly the explicit consumer root
so cross-file fixtures resolve both in source and copied archive consumers.
Missing engines or crashes fail. Tox selects one checker through its explicit
factor; ordinary runs require all four. Keep each Python target paired with its
own interpreter and compatible dependency stubs.

## Documentation and notebook

```bash
uv run --locked --only-group docs zensical build --clean
uv run --locked --only-group docs python tools/check_docs.py
uv run --locked python tools/check_notebook.py
```

`check_docs.py` needs the freshly built `site/`. It verifies table rows,
admonitions, the favicon and Python 3.11 snippet syntax. It does not execute
those snippets; `tests/test_examples.py` exercises selected real consumers.
Update expected rendered counts deliberately when changing page structure. Also
execute changed runnable snippets (including intended rejections) and inspect
affected pages. Examples requiring a real package or user-defined class need
their consumer fixtures; CUDA-only examples require separate hardware. Review
local links, source-versus-published version notices and API signatures when
changing guides; syntax checks cannot establish those facts.

`check_notebook.py` executes `examples/bearshape_tour.ipynb` in a fresh kernel
using the invoking interpreter, installed bearshape, NumPy and the notebook
group. It writes `build/bearshape_tour-<python>-executed.ipynb`; it does not
edit the source notebook or rely on saved outputs. CI runs both Python
endpoints.

## Runtime performance

```bash
uv run --locked python tools/benchmark_runtime.py --calls 10000 --repeats 5
```

`benchmark_runtime.py` requires NumPy and optree. It reports versions, origins
and repeated timings for strict, Like, Value, nested, Tree and diagnostic paths.
Compare runs on the same idle host and interpreter; timings are not a CI
threshold.
