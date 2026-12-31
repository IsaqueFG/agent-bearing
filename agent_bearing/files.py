"""Small file helpers shared by every part."""
from __future__ import annotations

import json
from pathlib import Path

from agent_bearing.errors import UserError


def read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8") if path.exists() else ""


def write_text(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def read_json(path: Path) -> dict:
    """Never silently replaces a file the user broke."""
    try:
        return json.loads(read_text(path) or "{}")
    except ValueError as error:
        raise UserError(f"invalid JSON in {path}: {error}") from error


def write_json(path: Path, data: dict) -> None:
    write_text(path, json.dumps(data, indent=2, ensure_ascii=False) + "\n")
