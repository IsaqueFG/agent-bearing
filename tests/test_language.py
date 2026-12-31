import json
import subprocess

import pytest

from agent_bearing.rules import language

DETECT = language.detect  # the real one, before each test replaces it


@pytest.mark.parametrize(
    "tag, expected",
    [("pt-BR", "pt-BR"), ("pt_PT.UTF-8", "pt-BR"), ("en-US", "en"), ("fr_FR", "en"), ("", "en")],
)
def test_system_tag_maps_to_a_supported_language(tag, expected):
    assert language.match(tag) == expected


def test_macos_reads_the_preferred_language(monkeypatch):
    answer = subprocess.CompletedProcess([], 0, stdout='(\n    "pt-BR",\n    "en-US"\n)\n')
    monkeypatch.setattr(language.subprocess, "run", lambda *a, **k: answer)
    monkeypatch.setenv("LANG", "en_US.UTF-8")
    assert language.system_tag("darwin") == "pt-BR"


def test_macos_falls_back_to_the_environment(monkeypatch):
    def missing(*args, **kwargs):
        raise OSError

    monkeypatch.setattr(language.subprocess, "run", missing)
    monkeypatch.delenv("LC_ALL", raising=False)
    monkeypatch.delenv("LC_MESSAGES", raising=False)
    monkeypatch.setenv("LANG", "pt_BR.UTF-8")
    assert language.system_tag("darwin") == "pt_BR.UTF-8"


def test_linux_follows_the_locale_precedence(monkeypatch):
    monkeypatch.delenv("LC_ALL", raising=False)
    monkeypatch.setenv("LC_MESSAGES", "pt_BR.UTF-8")
    monkeypatch.setenv("LANG", "en_US.UTF-8")
    assert language.system_tag("linux") == "pt_BR.UTF-8"


def test_rules_follow_the_system_language(repo, run, monkeypatch):
    monkeypatch.setattr(language, "detect", lambda: "pt-BR")
    assert "# Regras ativas" in run("context", "rules")[1]


def test_saving_settings_does_not_freeze_the_language(repo, run, home):
    assert run("client", "add", "acme")[0] == 0
    assert "language" not in json.loads((home / "config.json").read_text())


def test_explicit_choice_beats_the_system(repo, run, monkeypatch):
    monkeypatch.setattr(language, "detect", lambda: "pt-BR")
    run("language", "en")
    assert "# Active rules" in run("context", "rules")[1]


def test_detection_maps_the_system_tag(monkeypatch):
    monkeypatch.setattr(language, "system_tag", lambda: "pt_PT.UTF-8")
    assert DETECT() == "pt-BR"
