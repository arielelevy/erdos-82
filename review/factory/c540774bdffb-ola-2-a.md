# Ola 2 · ramas R y V de #82 · frente teorema-A-2 · 23/12/2026

## Estado por rama

| Rama | Estado | Gate G | Informe |
|---|---|---|---|
| R | **PROBADO** | pasa, un agente (teorema-A, Opus 5.6) | `review/2026-12-23/ramas_RV/RAMA_R.md` |
| V | **PROBADO** | pasa, un agente (teorema-A, Opus 5.6) | `review/2026-12-23/ramas_RV/RAMA_V.md` |

Dictamen: `review/2026-12-23/ramas_RV/GATE_RV.md`.

- R: con diversidad de Bukh–Sudakov, casi toda k-tupla tiene todas sus combinaciones módulo p lejos de cada
  constante. Fourier da T de tamaño t con todos los residuos.
- V: las bolas grandes dan grupos de tamaño [b, 2b) cuyos cruces son casi constantes, con densidad de error
  ≤ 8θ/α. Se aplica E₁.
- Ninguna atribuye novedad.
- Criterios sellados sin cambios. No quedan ramas en el ranking: T y P se cortaron en la ola 4.

## Alcance, según el gate

- Bajo F ≤ K ln m las dos son vacuas para m grande. Ninguna acerca una tasa para F(n).
- R vale para hom ≤ C ln m.
- V informa sólo cuando ln b · min{…} supera a ln m.

## Límites y desvíos

- Gate de un solo agente, no multiagente. R y V no salen del repo sin ése.
- Un solo frente hizo R y V, y leyó las dos ramas. No hubo autor por rama ni adversario cruzado.
- El autor es Claude Sonnet 5.6, no `claude-opus-5-6` ni `claude-fable-5-2`.
- El autor tomó la cita de diversidad de GATE_P §3; el gate cotejó el enunciado en las fuentes.
- Sin cómputo pesado, sin VM, sin suite, sin escrituras Git.

Ideas: un segundo revisor antes de usar R o V fuera del repo.

LOGRO: 1 | review/2026-12-23/ramas_RV/GATE_RV.md
LOGRO: 2 | review/2026-12-23/ramas_RV/RAMA_R.md
LOGRO: 4 | review/2026-12-23/ramas_RV/RAMA_R.md
LOGRO: 6 | review/2026-12-23/ramas_RV/GATE_RV.md
LOGRO: 8 | review/2026-12-23/ramas_RV/GATE_RV.md

PRUEBA: python review/2026-12-23/ramas_RV/gate_rv_controles.py
rc 0, fallas 0, unos 2 s.
FALLA: review/2026-12-23/ramas_RV/gate_rv_controles.py | una cota de cruce, de h_W, de contracción o de residuos falsa en casos chicos

ARCHIVO: review/2026-12-23/ramas_RV/
ARCHIVO: review/factory/c540774bdffb-ola-2-a.md
ARCHIVO: AGENTS.md
ARCHIVO: MAPA.md
RESUMEN: primeros lemas de R y V probados, con gate de un agente; no acercan una tasa.
DOCUMENTO: review/2026-12-23/ramas_RV/GATE_RV.md
VEREDICTO: probado

ESTADO: ramas R y V listo para integrar
