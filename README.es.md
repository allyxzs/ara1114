# ARA 1114 · Plan de Movimiento Diario

[English](README.md) · [Português](README.pt-BR.md) · **Español**

![ARA 1114 Plan de Movimiento Diario demo](assets/demo.gif)

<img src="assets/logo.svg" alt="ARA 1114 logo" width="96" align="left">

**Escalones semanales graduales desde donde estás hasta donde quieres llegar — sin saltos, sin culpa.**

ARA 1114 crea planes graduales para el movimiento diario: indica tus minutos actuales por sesión, tu meta, cuántas semanas y días por semana y el ritmo de aumento. Devuelve una escalera semana a semana (suave +5%, moderado +10% o rápido), semanas suaves planificadas cada cuarta semana, minutos totales del plan, estimación de semanas hasta la meta y minutos semanales en la meta. La página dibuja la escalera en azul y morado. Todo se ejecuta en tu máquina: sin cuenta, sin telemetría, sin red externa, cero dependencias (solo biblioteca estándar de Python).

<br clear="left">

![Página trilingüe](assets/print.png)

## Qué hace

- **Escalera semanal** — minutos por sesión cada semana, con aumentos pequeños y limitados — nunca un salto brusco.
- **Semanas suaves planificadas** — cada cuarta semana un paso atrás a propósito (excepto ritmo rápido), porque la recuperación es parte del plan.
- **Estimaciones honestas** — minutos totales, semanas estimadas hasta la meta (simulado hasta dos años), minutos semanales en la meta.
- **Página en escalera** — panel oscuro azul/morado; las barras principales se redibujan desde tu plan, semanas suaves en morado claro.
- **Interfaz trilingüe** — UI completa en inglés (predeterminado), portugués y español, con selector EN/PT/ES visible y preferencia guardada.

![Gráfico generado por el agente](assets/grafico.svg)

## Ejemplo real (demo determinista)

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

Analiza tu propia entrada desde un archivo JSON (ver `exemplo/plano.json`):

```console
$ ./bin/ara1114 plan exemplo/plano.json
```

## Cómo ejecutarlo

```console
$ ./bin/ara1114 serve
```

Luego abre http://127.0.0.1:11140 — interfaz completa en inglés (predeterminado), portugués y español, con selector EN/PT/ES visible y preferencia guardada en `localStorage`.

## API local

- `GET /api/health` → `{"ok":true,"agente":"ara1114","porta":11140}`
- `GET /api/demo` → gradual plan for the fictional demo input
- `POST /api/plan` → JSON plan input in, week-by-week staircase out

## Pruebas

```console
$ python3 -m unittest discover -s tests -v
$ make check
```

## Privacidad

Todo se ejecuta localmente en `127.0.0.1:11140`. Sin cuenta, sin telemetría, sin red externa, sin CDN, cero dependencias (solo biblioteca estándar de Python). Tus datos nunca salen de tu máquina.

## Límites honestos

Esto es un planificador general de actividad gradual, **no es consejo médico, diagnóstico ni prescripción**. Aumenta solo según toleres; detente y busca orientación profesional si sientes dolor, molestia en el pecho, mareo o falta de aire inusual, o si una condición de salud afecta el ejercicio. Los porcentajes son heurísticas de planificación, no un programa de entrenamiento.

## Licencia

MIT © 2026 allyxzs. Ver [LICENSE](LICENSE).
