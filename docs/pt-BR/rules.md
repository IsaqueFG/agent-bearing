# Regras, clientes e projetos

## Regras que vêm prontas

| Id | Padrão | O que pede |
|---|---|---|
| `protect-uncommitted-work` | ligada | Nunca descartar trabalho não commitado. **Também é aplicada** pela proteção |
| `evidence-before-claims` | ligada | Verificar o comportamento antes de afirmar |
| `tests-first` | ligada | Testes passando antes e depois de cada mudança |
| `complexity-limit` | ligada | Complexidade ciclomática de no máximo 7 por função |
| `production-ritual` | ligada | Ensaiar, fazer backup, conferir, declarar a ordem |
| `no-secrets` | ligada | Sem segredos em arquivos, logs ou conversa |
| `infrastructure-as-code` | desligada | Banco e infraestrutura só mudam por código |

Com exceção da primeira, as regras são instruções para o agente, não travas técnicas.

## Cadastrar clientes e projetos
```bash
agent-bearing client add acme
agent-bearing project add acme website --path ~/code/acme-website
```

## Ligar e desligar regras
```bash
agent-bearing rules disable tests-first
agent-bearing rules enable infrastructure-as-code --client acme
agent-bearing rules disable production-ritual --client acme --project website
```
Ordem de prioridade: projeto, depois cliente, depois global, depois o padrão da regra.

## Criar as suas
Crie `~/.config/agent_bearing/rules/api-style.md`:
```markdown
---
title: API style
title_pt: Padrão de API
default: off
---
Every endpoint has a typed request and response.

<!-- pt-BR -->
Todo endpoint tem requisição e resposta tipadas.
```
A parte em português é opcional. Um arquivo com o nome de uma regra pronta a substitui. O Agent Bearing segue o idioma do sistema (português em localidades `pt`, inglês nas demais). Para fixar um, rode `agent-bearing language en` ou `pt-BR`.

`AGENT_BEARING_HOME` muda a pasta de configuração.
