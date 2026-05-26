import importlib.util
from pathlib import Path

_path = Path(__file__).resolve().parent / "Nova pasta" / "calculadora.py"
_spec = importlib.util.spec_from_file_location("calculadora_local", _path)

if _spec is None or _spec.loader is None:
    raise ImportError(f"Não foi possível carregar {_path}")

_module = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_module)

abrir_calculadora = _module.abrir_calculadora
