import json

from agent_bearing.rules.catalog import catalog
from agent_bearing.rules.resolve import active_rules


def ids(path):
    return [rule.id for rule in active_rules(path)]


def test_builtin_rules_exist_in_both_languages(home):
    rules = catalog()
    assert "protect-uncommitted-work" in rules
    for rule in rules.values():
        assert rule.body("en") and rule.body("pt-BR")


def test_defaults_are_active_everywhere(repo):
    assert "protect-uncommitted-work" in ids(repo)
    assert "infrastructure-as-code" not in ids(repo)


def test_project_overrides_client_which_overrides_global(repo, run):
    run("rules", "disable", "tests-first")
    run("client", "add", "acme")
    run("project", "add", "acme", "site", "--path", str(repo))
    assert "tests-first" not in ids(repo)
    run("rules", "enable", "tests-first", "--client", "acme")
    assert "tests-first" in ids(repo)
    run("rules", "disable", "tests-first", "--client", "acme", "--project", "site")
    assert "tests-first" not in ids(repo)


def test_client_settings_do_not_leak_to_other_folders(repo, tmp_path, run):
    run("client", "add", "acme")
    run("project", "add", "acme", "site", "--path", str(repo))
    run("rules", "enable", "infrastructure-as-code", "--client", "acme")
    assert "infrastructure-as-code" in ids(repo / "src")
    assert "infrastructure-as-code" not in ids(tmp_path)


def test_user_rule_is_added_and_can_replace_builtin(repo, home):
    folder = home / "rules"
    folder.mkdir(parents=True)
    (folder / "house-style.md").write_text("---\ntitle: House style\n---\nUse tabs.\n")
    (folder / "tests-first.md").write_text("---\ntitle: Mine\n---\nMy version.\n")
    rules = {rule.id: rule for rule in active_rules(repo)}
    assert rules["house-style"].body("pt-BR") == "Use tabs."
    assert rules["tests-first"].body("en") == "My version."


def test_unknown_rule_client_and_project_are_rejected(run):
    for argv in (
        ("rules", "enable", "nope"),
        ("rules", "enable", "tests-first", "--client", "nope"),
        ("project", "add", "nope", "x", "--path", "."),
    ):
        code, _, err = run(*argv)
        assert code == 2 and "nope" in err


def test_language_setting(repo, run, home):
    assert run("language", "pt-BR")[0] == 0
    assert json.loads((home / "config.json").read_text())["language"] == "pt-BR"
    assert "Regras ativas" in run("context", "rules")[1]


def test_rules_list_marks_state(repo, run):
    out = run("rules", "list")[1]
    assert "[x] protect-uncommitted-work" in out
    assert "[ ] infrastructure-as-code" in out
