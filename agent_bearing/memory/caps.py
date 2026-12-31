"""Size limits. Larger hook output is cut off by the agents."""
from __future__ import annotations

from pathlib import Path

from agent_bearing import files
from agent_bearing.memory import paths

PIECE_LIMIT = 9500
INDEX_LINE_LIMIT = 200


def cut(text: str) -> str:
    if len(text) <= PIECE_LIMIT:
        return text
    notice = "\n[cut at the limit; open the file]"
    return text[: PIECE_LIMIT - len(notice)] + notice


def check(repo: Path) -> list:
    watched = [*paths.slices(repo), paths.index(repo), paths.baton(repo)]
    errors = [
        f"{path.name}: more than {PIECE_LIMIT} characters"
        for path in watched
        if len(files.read_text(path)) > PIECE_LIMIT
    ]
    if len(files.read_text(paths.index(repo)).splitlines()) > INDEX_LINE_LIMIT:
        errors.append(f"MEMORY.md: more than {INDEX_LINE_LIMIT} lines")
    return errors
