"""The language to use when the user has not chosen one: the system's."""
from __future__ import annotations

import os
import subprocess
import sys


def match(tag: str) -> str:
    """Maps a system locale such as pt_PT.UTF-8 to a supported language."""
    return "pt-BR" if tag.lower().startswith("pt") else "en"


def system_tag(platform: str = sys.platform) -> str:
    reader = {"darwin": _macos, "win32": _windows}.get(platform)
    return (reader() if reader else "") or _environment()


def detect() -> str:
    return match(system_tag())


def _macos() -> str:
    """The first of the preferred languages; terminals often leave LANG in English."""
    command = ["defaults", "read", "-g", "AppleLanguages"]
    try:
        answer = subprocess.run(command, capture_output=True, text=True, timeout=2, check=True)
    except (OSError, subprocess.SubprocessError):
        return ""
    quoted = answer.stdout.split('"')
    return quoted[1] if len(quoted) > 1 else ""


def _windows() -> str:
    import ctypes
    import locale

    code = ctypes.windll.kernel32.GetUserDefaultUILanguage()
    return locale.windows_locale.get(code, "")


def _environment() -> str:
    names = ("LC_ALL", "LC_MESSAGES", "LANG")
    return next((os.environ[name] for name in names if os.environ.get(name)), "")
