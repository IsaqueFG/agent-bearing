"""Creates the memory files from facts read in the repository."""
from __future__ import annotations

from pathlib import Path

from agent_bearing import files, git
from agent_bearing.memory import paths

LAWS = """# Memory laws

- Before pausing or finishing, update `## Status` in `.agent-bearing/baton.md` with the work in progress and the next step.
- One file per subject in `.agent-bearing/memory/`, plus one line `[NNN] (short summary)` in `MEMORY.md` (200 lines at most).
- Record only what changed: a decision, a trap, a command that worked.
"""


def _excerpt(repo: Path) -> str:
    return files.read_text(repo / "README.md")[:1500] or "(no README)"


def _documents(repo: Path) -> str:
    names = sorted(path.name for path in repo.glob("*.md"))
    names += sorted(f"docs/{path.name}" for path in (repo / "docs").glob("*.md"))
    return "\n".join(f"- {name}" for name in names[:40]) or "- (none)"


def _contents(repo: Path) -> dict:
    origin = git.query(repo, "remote", "get-url", "origin") or "(no origin)"
    slices = paths.root(repo) / "map"
    who = f"# Who we are\n\nRepository: {repo.name}\nOrigin: {origin}\n\n{_excerpt(repo)}\n"
    what = f"# What we do\n\nOpen a document when the task needs it.\n\n{_documents(repo)}\n"
    return {
        slices / "1-who-we-are.md": who,
        slices / "2-where-we-are.md": "# Where we are\n\nLive git state is added below on every session.\n",
        slices / "3-what-is-decided.md": LAWS,
        slices / "4-what-we-do.md": what,
        paths.index(repo): "[001] (index created; nothing recorded yet)\n",
        paths.baton(repo): "## Status\n\n(nothing in progress)\n",
    }


def init(repo: Path) -> None:
    """Never overwrites what already exists."""
    for path, text in _contents(repo).items():
        if not path.exists():
            files.write_text(path, text)
