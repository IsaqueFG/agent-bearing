# Agent Bearing

**Memória de projeto, regras de trabalho e proteções para agentes de código com IA.**

[English](README.md)

Agentes esquecem de uma sessão para outra, e um comando descuidado pode apagar trabalho que nunca foi commitado. O Agent Bearing dá três coisas a qualquer projeto:

| | |
|---|---|
| **Memória** | Um mapa curto do projeto, um índice de memórias e um bilhete de passagem ("bastão"), carregados no início da sessão e salvos antes de o contexto ser compactado. |
| **Regras** | Regras de trabalho que você liga ou desliga para tudo, para um cliente ou para um projeto. Crie as suas em Markdown. |
| **Proteção** | Bloqueia comandos git que descartam trabalho não commitado no seu checkout principal. |

Seus clientes, projetos e regras ficam no seu computador, em `~/.config/agent-bearing/`. O repositório não traz nenhum.

## Início rápido (Claude Code)

```bash
claude plugin marketplace add IsaqueFG/agent-bearing
claude plugin install agent-bearing@agent-bearing
```

Depois peça: *"Configure o Agent Bearing neste projeto."* Precisa de Python 3.9+ e git. Sem outras dependências.

As regras seguem o idioma do sistema. Para fixar o português:

```bash
python3 scripts/agent_bearing.py language pt-BR
```

## Agentes suportados

| Agente | Como | Situação |
|---|---|---|
| Claude Code | Plugin | Testado |
| Codex CLI | Plugin | Feito pela documentação do fabricante, ainda não testado |
| Gemini CLI | `connect gemini` | Feito pela documentação do fabricante, ainda não testado |
| Google Antigravity | `connect antigravity` | Feito pela documentação do fabricante, ainda não testado |
| Grok Build | `connect grok` | Feito pela documentação do fabricante, ainda não testado |
| Muse Code | `connect muse` | Documentado só em parte pelo fabricante, ainda não testado |

Qualquer outro agente que leia `AGENTS.md` recebe as regras com `sync-rules`. Veja [Agentes](docs/pt-BR/agents.md).

## Documentação

- [Primeiros passos](docs/pt-BR/getting-started.md)
- [Regras, clientes e projetos](docs/pt-BR/rules.md)
- [Agentes](docs/pt-BR/agents.md)
- [Arquitetura](docs/pt-BR/architecture.md)
- [Como contribuir](CONTRIBUTING.md) e [Segurança](SECURITY.md)

## O que a proteção não é

É uma rede contra enganos, não um isolamento de segurança. Um comando escondido num script ou em `bash -c` passa.

## Serviços e apoio

Ajuda com instalação, regras da equipa e treino: [Serviços](docs/pt-BR/services.md).

## Créditos e licença

A organização da memória é inspirada na técnica [Hipocampo](https://ksmit.com.br/en/blog/hipocampo). Publicado sob a [Licença MIT](LICENSE).
