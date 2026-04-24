from __future__ import annotations

import importlib.util
import sys
import types
from pathlib import Path

_ROOT = Path(__file__).resolve().parent.parent

_LOAD_ORDER = ("bun", "ingredient", "ingredient_types", "burger", "database")


def _register_root_modules_as_praktikum() -> None:
    if "praktikum.bun" in sys.modules:
        return

    pkg = types.ModuleType("praktikum")
    pkg.__path__ = [str(_ROOT)]
    sys.modules["praktikum"] = pkg

    for name in _LOAD_ORDER:
        path = _ROOT / f"{name}.py"
        full_name = f"praktikum.{name}"
        spec = importlib.util.spec_from_file_location(full_name, path)
        if spec is None or spec.loader is None:
            raise ImportError(f"cannot load {path}")
        module = importlib.util.module_from_spec(spec)
        sys.modules[full_name] = module
        spec.loader.exec_module(module)


_register_root_modules_as_praktikum()

import pytest
from unittest.mock import Mock


@pytest.fixture
def mock_bun():
    bun = Mock()
    bun.get_name.return_value = "test bun"
    bun.get_price.return_value = 100.0
    return bun
