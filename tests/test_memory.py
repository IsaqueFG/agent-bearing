import json

import pytest

from agent_bearing.memory.caps import PIECE_LIMIT


def test_init_creates_memory_without_overwriting(repo, run):
    assert run("init")[0] == 0
    baton = repo / ".agent-bearing" / "baton.md"
    baton.write_text("## Status\n\nmine\n")
    run("init")
    assert "mine" in baton.read_text()
    assert len(list((repo / ".agent-bearing" / "map").glob("*.md"))) == 4


def test_context_is_silent_without_memory(repo, run):
    for piece in ("map", "baton", "index"):
        assert run("context", piece)[1] == ""


def test_context_is_sent_once_per_session(repo, run):
    run("init")
    stdin = json.dumps({"session_id": "s1"})
    assert "[001]" in run("context", "index", stdin=stdin)[1]
    assert run("context", "index", stdin=stdin)[1] == ""
    assert "[001]" in run("context", "index", "--force", stdin=stdin)[1]


def test_map_includes_live_git_state(repo, run):
    run("init")
    assert "branch: main" in run("context", "map")[1]


def test_baton_status_section_comes_first(repo, run):
    run("init")
    (repo / ".agent-bearing" / "baton.md").write_text("## Notes\nb\n\n## Status\na\n")
    out = run("context", "baton")[1]
    assert out.index("## Status") < out.index("## Notes")


def test_output_never_exceeds_the_limit(repo, run):
    run("init")
    (repo / ".agent-bearing" / "baton.md").write_text("x" * (PIECE_LIMIT * 2))
    assert len(run("context", "baton")[1]) <= PIECE_LIMIT + 1


@pytest.mark.parametrize("agent,path", [
    ("gemini", ("hookSpecificOutput", "additionalContext")),
    ("antigravity", ("injectSteps", 0, "systemMessage")),
])
def test_context_format_per_agent(repo, run, agent, path):
    value = json.loads(run("context", "rules", "--agent", agent)[1])
    for key in path:
        value = value[key]
    assert "Active rules" in value


def test_snapshot_replaces_previous_snapshot(repo, run):
    run("init")
    run("snapshot")
    run("snapshot")
    text = (repo / ".agent-bearing" / "baton.md").read_text()
    assert text.count("## Automatic snapshot") == 1


def test_check_caps(repo, run):
    run("init")
    assert run("check-caps")[0] == 0
    (repo / ".agent-bearing" / "memory" / "MEMORY.md").write_text("a\n" * 201)
    code, _, err = run("check-caps")
    assert code == 1 and "MEMORY.md" in err
