# Primeiros passos

## 1. Instalar
No Claude Code, veja o [início rápido](../../README.pt-BR.md#início-rápido-claude-code). Para outros agentes, clone este repositório e siga [Agentes](agents.md). Nos comandos abaixo, `agent-bearing` significa `python3 /caminho/do/agent-bearing/scripts/agent_bearing.py`.

## 2. Criar a memória do projeto
```bash
agent-bearing init
```
Cria `.agent-bearing/` no repositório e nunca sobrescreve o que já existe.

| Arquivo | Para quê |
|---|---|
| `map/1..4-*.md` | Quem somos, onde estamos, o que está decidido, o que fazemos |
| `memory/MEMORY.md` | Uma linha por memória, no máximo 200 linhas |
| `baton.md` | Trabalho em andamento. A seção `## Status` é sempre carregada primeiro |

Revise os arquivos gerados e faça commit como qualquer outro. Não coloque segredos neles.

## 3. Manter pequeno
Cada arquivo fica abaixo de 9.500 caracteres. Rode `agent-bearing check-caps` num hook de pre-commit ou na CI para garantir.

## 4. Escolher as regras
```bash
agent-bearing rules list
```
Veja [Regras, clientes e projetos](rules.md).
