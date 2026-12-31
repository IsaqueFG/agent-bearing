# Rules, clients and projects

## Built-in rules

| Id | Default | What it asks |
|---|---|---|
| `protect-uncommitted-work` | on | Never discard uncommitted work. **Also enforced** by the guardrail |
| `evidence-before-claims` | on | Verify behavior before stating it |
| `tests-first` | on | Tests pass before and after every change |
| `complexity-limit` | on | Cyclomatic complexity of 7 or less per function |
| `production-ritual` | on | Rehearse, back up, verify, state the order |
| `no-secrets` | on | No secrets in files, logs or chat |
| `infrastructure-as-code` | off | Database and infrastructure change only through code |

Except for the first, rules are instructions to the agent, not technical locks.

## Register clients and projects
```bash
agent-bearing client add acme
agent-bearing project add acme website --path ~/code/acme-website
```

## Switch rules
```bash
agent-bearing rules disable tests-first
agent-bearing rules enable infrastructure-as-code --client acme
agent-bearing rules disable production-ritual --client acme --project website
```
Order of precedence: project, then client, then global, then the rule's default.

## Write your own
Create `~/.config/agent_bearing/rules/api-style.md`:
```markdown
---
title: API style
default: off
---
Every endpoint has a typed request and response.

<!-- pt-BR -->
Todo endpoint tem requisição e resposta tipadas.
```
The Portuguese part is optional. A file named like a built-in rule replaces it. Agent Bearing follows your system language (Portuguese for `pt` locales, English otherwise). To force one, run `agent-bearing language en` or `pt-BR`.

`AGENT_BEARING_HOME` moves the configuration folder.
