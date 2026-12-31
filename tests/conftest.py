import io
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from agent_bearing import cli  # noqa: E402
from agent_bearing.rules import language  # noqa: E402


@pytest.fixture(autouse=True)
def home(tmp_path, monkeypatch):
    """Every test gets its own configuration folder."""
    path = tmp_path / "home"
    monkeypatch.setenv("AGENT_BEARING_HOME", str(path))
    for name in ("CLAUDE_PROJECT_DIR", "GROK_WORKSPACE_ROOT"):
        monkeypatch.delenv(name, raising=False)
    monkeypatch.setattr(language, "detect", lambda: "en")  # not the machine's
    return path


def git(path, *args):
    identity = ["-c", "user.email=t@example.com", "-c", "user.name=t"]
    subprocess.run(["git", "-C", str(path), *identity, *args], check=True)


@pytest.fixture
def repo(tmp_path, monkeypatch):
    path = tmp_path / "my project"  # the space in the name is deliberate
    path.mkdir()
    git(path, "init", "-q", "-b", "main")
    (path / "README.md").write_text("# Sample\n\nA sample project.\n")
    git(path, "add", ".")
    git(path, "commit", "-qm", "start")
    monkeypatch.chdir(path)
    return path


@pytest.fixture
def run(monkeypatch, capsys):
    def invoke(*argv, stdin=""):
        monkeypatch.setattr("sys.stdin", io.StringIO(stdin))
        code = cli.main(list(argv))
        out = capsys.readouterr()
        return code, out.out, out.err

    return invoke
