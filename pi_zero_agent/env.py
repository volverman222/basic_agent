"""Lector mínimo de .env (sustituye a python-dotenv)."""

import os
from pathlib import Path


def load_env(path=Path(__file__).parent / ".env"):
    """Carga las líneas KEY=valor del .env en os.environ (sin pisar las que ya existan)."""
    if not path.exists():
        return
    for line in path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, value = line.split("=", 1)
        os.environ.setdefault(key.strip(), value.strip().strip('"').strip("'"))
