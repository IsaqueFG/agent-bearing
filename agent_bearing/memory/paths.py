"""Where the project memory lives inside a repository."""
from __future__ import annotations

from pathlib import Path

FOLDER = ".agent-bearing"


def root(repo: Path) -> Path:
    return repo / FOLDER


def slices(repo: Path) -> list:
    return sorted((root(repo) / "map").glob("*.md"))


def index(repo: Path) -> Path:
    return root(repo) / "memory" / "MEMORY.md"


def baton(repo: Path) -> Path:
    return root(repo) / "baton.md"
