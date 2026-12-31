import json

import pytest
from conftest import git

from agent_bearing.guard.commands import is_destructive

HARD_RESET = "git reset --hard"


@pytest.mark.parametrize("command", [
    HARD_RESET,
    "git reset HEAD~1 --hard",
    "cd x && git clean -fd",
    "cd x\ngit reset --hard",
    "git -C /tmp/r clean --force",
    "git checkout -- src/a.py",
    "git checkout .",
    "git checkout -f main",
    "git switch --discard-changes main",
    "git restore src/a.py",
    "git restore --staged --worktree a.py",
    "git stash drop",
    "git stash clear",
    "echo a; git reset --hard origin/main",
    "FOO=1 git reset --hard",
])
def test_destructive_commands(command):
    assert is_destructive(command)


@pytest.mark.parametrize("command", [
    "git status --porcelain",
    "git reset HEAD a.py",
    "git clean -n",
    "git checkout -b feat/x",
    "git switch main",
    "git restore --staged a.py",
    "git stash list",
    "echo 'git reset --hard'",
    'git commit -m "line\ngit reset --hard"',
    "echo 'unbalanced",
    "ls",
])
def test_safe_commands(command):
    assert not is_destructive(command)


PAYLOADS = {
    "claude": {"tool_input": {"command": HARD_RESET}},
    "grok": {"toolInput": {"command": HARD_RESET}},
    "antigravity": {"toolCall": {"args": {"CommandLine": HARD_RESET}}},
}


@pytest.mark.parametrize("agent", ["claude", "codex", "gemini", "grok", "muse"])
def test_blocking_agents_use_exit_code_2(repo, run, agent):
    payload = PAYLOADS.get(agent, PAYLOADS["claude"])
    code, _, err = run("guard", "--agent", agent, stdin=json.dumps(payload))
    assert code == 2 and "worktree" in err


def test_antigravity_blocks_with_json(repo, run):
    code, out, _ = run("guard", "--agent", "antigravity", stdin=json.dumps(PAYLOADS["antigravity"]))
    assert code == 0 and json.loads(out)["decision"] == "deny"


def test_linked_worktree_is_free(repo, run, tmp_path):
    worktree = tmp_path / "wt"
    git(repo, "worktree", "add", "-q", str(worktree))
    payload = {"cwd": str(worktree), **PAYLOADS["claude"]}
    assert run("guard", stdin=json.dumps(payload))[0] == 0


def test_disabled_rule_turns_the_guard_off(repo, run):
    run("rules", "disable", "protect-uncommitted-work")
    assert run("guard", stdin=json.dumps(PAYLOADS["claude"]))[0] == 0


@pytest.mark.parametrize("stdin", ["", "not json", "[]", '{"tool_input": 3}'])
def test_bad_payload_is_ignored(repo, run, stdin):
    assert run("guard", stdin=stdin)[0] == 0


def test_outside_git_is_ignored(tmp_path, run, monkeypatch):
    monkeypatch.chdir(tmp_path)
    assert run("guard", stdin=json.dumps(PAYLOADS["claude"]))[0] == 0
