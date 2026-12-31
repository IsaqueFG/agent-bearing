"""Read-only git queries."""
from __future__ import annotations

import subprocess
from pathlib import Path


def query(repo: Path, *args: str) -> str:
    try:
        result = subprocess.run(
            ["git", "-C", str(repo), *args], capture_output=True, text=True, timeout=10
        )
    except (OSError, subprocess.TimeoutExpired):
        return ""
    return result.stdout.strip() if result.returncode == 0 else ""


def summary(repo: Path) -> str:
    branch = query(repo, "branch", "--show-current") or "(no branch)"
    commits = query(repo, "log", "-5", "--format=%cs %s") or "(none)"
    changed = query(repo, "status", "--short").splitlines()
    lines = [f"branch: {branch}", "recent commits:", commits]
    return "\n".join([*lines, f"changed files: {len(changed)}", *changed[:20]])


def is_main_checkout(repo: Path) -> bool:
    """True inside a repository that is not a linked worktree."""
    folders = query(repo, "rev-parse", "--git-dir", "--git-common-dir").splitlines()
    if len(folders) != 2:
        return False
    return (repo / folders[0]).resolve() == (repo / folders[1]).resolve()
