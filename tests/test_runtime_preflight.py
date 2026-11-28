"""The runtime preflight accepts exactly the declared beartype range."""

import importlib.metadata
import runpy
from pathlib import Path

import pytest

_MODULE = runpy.run_path(
  str(Path(__file__).resolve().parents[1] / "tools/validate_runtime.py")
)


@pytest.mark.parametrize(
  "version, accepted",
  [
    ("0.23.1", True),
    ("0.23.2", True),
    ("0.22.9", False),
    ("0.24.0", False),
    ("0.24.0rc1", False),
  ],
)
def test_beartype_preflight_policy(
  monkeypatch: pytest.MonkeyPatch, version: str, *, accepted: bool
) -> None:
  monkeypatch.setattr(
    importlib.metadata, "requires", lambda _name: ["beartype>=0.23.1,<0.24"]
  )
  check = _MODULE["_require_beartype_version"]
  if accepted:
    check(version)
  else:
    with pytest.raises(SystemExit, match="beartype"):
      check(version)


def test_preflight_requires_dependency_metadata(
  monkeypatch: pytest.MonkeyPatch,
) -> None:
  monkeypatch.setattr(importlib.metadata, "requires", lambda _name: None)
  with pytest.raises(SystemExit, match="beartype"):
    _MODULE["_require_beartype_version"]("0.23.1")
