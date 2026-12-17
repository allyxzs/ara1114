# ARA 1114 · Plano de Movimento Diário

[English](README.md) · **Português** · [Español](README.es.md)

![ARA 1114 Plano de Movimento Diário demo](assets/demo.gif)

<img src="assets/logo.svg" alt="ARA 1114 logo" width="96" align="left">

**Degraus semanais graduais de onde você está até onde quer chegar — sem saltos, sem culpa.**

O ARA 1114 monta planos graduais para movimento diário: informe os minutos atuais por sessão, sua meta, quantas semanas e dias por semana e o ritmo de aumento. Ele devolve uma escada semana a semana (gentil +5%, moderado +10% ou acelerado), semanas leves planejadas a cada quarta semana, minutos totais do plano, estimativa de semanas até a meta e minutos semanais na meta. A página desenha a escada em azul e roxo. Tudo roda na sua máquina: sem conta, sem telemetria, sem rede externa, zero dependências (só biblioteca padrão do Python).

<br clear="left">

![Página trilíngue](assets/print.png)

## O que faz

- **Escada semanal** — minutos por sessão a cada semana, com aumentos pequenos e limitados — nunca um salto brusco.
- **Semanas leves planejadas** — a cada quarta semana um passo atrás de propósito (exceto no ritmo acelerado), porque recuperação faz parte do plano.
- **Estimativas honestas** — minutos totais, semanas estimadas até a meta (simulado até dois anos), minutos semanais na meta.
- **Página em escada** — dashboard escuro azul/roxo; as barras do herói redesenham a partir do seu plano, semanas leves em roxo claro.
- **Interface trilíngue** — UI completa em inglês (padrão), português e espanhol, com seletor EN/PT/ES visível e preferência salva.

![Gráfico gerado pelo agente](assets/grafico.svg)

## Exemplo real (demo determinística)

```console
$ ./bin/ara1114 demo
ARA 1114 Daily Movement Plan — demo (fictional plan) (2026-12-17)
Start 10 min/session x 5 days/week -> final week 24 min · peak 24 min
Total plan minutes: 920 · est. weeks to goal: 16 · weekly minutes at goal: 150
  Week  1:  10 min x 5 (build)
  Week  2:  11 min x 5 (build)
  Week  3:  12 min x 5 (build)
  Week  4:  11 min x 5 (deload)
  Week  5:  13 min x 5 (build)
  Week  6:  15 min x 5 (build)
  Week  7:  16 min x 5 (build)
  Week  8:  14 min x 5 (deload)
  Week  9:  18 min x 5 (build)
  Week 10:  19 min x 5 (build)
  Week 11:  21 min x 5 (build)
  Week 12:  24 min x 5 (build)
General gradual-activity planning only — not medical advice.
```

Analise sua própria entrada a partir de um arquivo JSON (veja `exemplo/plano.json`):

```console
$ ./bin/ara1114 plan exemplo/plano.json
```

## Como rodar

```console
$ ./bin/ara1114 serve
```

Depois abra http://127.0.0.1:11140 — interface completa em inglês (padrão), português e espanhol, com seletor EN/PT/ES visível e preferência salva em `localStorage`.

## API local

- `GET /api/health` → `{"ok":true,"agente":"ara1114","porta":11140}`
- `GET /api/demo` → gradual plan for the fictional demo input
- `POST /api/plan` → JSON plan input in, week-by-week staircase out

## Testes

```console
$ python3 -m unittest discover -s tests -v
$ make check
```

## Privacidade

Tudo roda localmente em `127.0.0.1:11140`. Sem conta, sem telemetria, sem rede externa, sem CDN, zero dependências (só biblioteca padrão do Python). Seus dados nunca saem da sua máquina.

## Limites honestos

Isto é um planejador geral de atividade gradual, **não é aconselhamento médico, diagnóstico nem prescrição**. Aumente só conforme tolerar; pare e procure orientação profissional se sentir dor, desconforto no peito, tontura ou falta de ar incomum, ou se uma condição de saúde afetar o exercício. Os percentuais são heurísticas de planejamento, não um programa de treino.

## Licença

MIT © 2026 allyxzs. Veja [LICENSE](LICENSE).
