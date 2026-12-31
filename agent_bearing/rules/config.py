"""The user's own settings. Clients and projects live here, never in the plugin."""
from __future__ import annotations

import os
from pathlib import Path

from agent_bearing import files
from agent_bearing.errors import UserError
from agent_bearing.rules import language

LANGUAGES = ("en", "pt-BR")


def home() -> Path:
    custom = os.environ.get("AGENT_BEARING_HOME")
    return Path(custom) if custom else Path.home() / ".config" / "agent-bearing"


def load() -> dict:
    data = files.read_json(home() / "config.json")
    data.setdefault("rules", {})
    data.setdefault("clients", {})
    return data


def active_language() -> str:
    """The user's choice, or the system's language when there is none."""
    return load().get("language") or language.detect()


def save(data: dict) -> None:
    files.write_json(home() / "config.json", data)


def client(data: dict, name: str) -> dict:
    if name not in data["clients"]:
        raise UserError(f"unknown client: {name}. Add it with `client add {name}`.")
    return data["clients"][name]


def add_client(name: str) -> None:
    data = load()
    data["clients"].setdefault(name, {"rules": {}, "projects": {}})
    save(data)


def add_project(client_name: str, name: str, path: str) -> None:
    data = load()
    projects = client(data, client_name)["projects"]
    project = projects.setdefault(name, {"rules": {}})
    project["path"] = str(Path(path).expanduser().resolve())
    save(data)


def scope(data: dict, client_name: str | None, project: str | None) -> dict:
    """The rule switches of the global, client or project level."""
    if not client_name:
        if project:
            raise UserError("--project needs --client")
        return data["rules"]
    entry = client(data, client_name)
    if not project:
        return entry["rules"]
    if project not in entry["projects"]:
        raise UserError(f"unknown project: {project}")
    return entry["projects"][project]["rules"]
