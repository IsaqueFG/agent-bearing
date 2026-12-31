"""Which rules apply in a folder: defaults, then global, client and project."""
from __future__ import annotations

from pathlib import Path

from agent_bearing.rules import catalog, config


def _projects(data: dict):
    for client in data["clients"].values():
        for project in client["projects"].values():
            yield client, project


def _contains(root: str, folder: Path) -> bool:
    return str(folder) == root or Path(root) in folder.parents


def locate(data: dict, folder: Path) -> tuple:
    """The deepest registered project that contains the folder."""
    folder = Path(folder).resolve()
    matches = [pair for pair in _projects(data) if _contains(pair[1]["path"], folder)]
    return max(matches, key=lambda pair: len(pair[1]["path"]), default=(None, None))


def switches(data: dict, folder: Path) -> dict:
    client, project = locate(data, folder)
    merged = dict(data["rules"])
    for level in (client, project):
        merged.update(level["rules"] if level else {})
    return merged


def active_rules(folder: Path) -> list:
    state = switches(config.load(), folder)
    rules = catalog.catalog().values()
    return [rule for rule in rules if state.get(rule.id, rule.default)]


def render(folder: Path) -> str:
    rules = active_rules(folder)
    if not rules:
        return ""
    language = config.load()["language"]
    heading = "# Regras ativas" if language == "pt-BR" else "# Active rules"
    blocks = [f"## {rule.title(language)}\n\n{rule.body(language)}" for rule in rules]
    return "\n\n".join([heading, *blocks])
