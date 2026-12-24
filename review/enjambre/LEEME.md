# Resultados del enjambre en erdos4 · 24/12/2026 · sin commitear

Encargos y script: `review/factory/enjambre-vm-2026-12-23/`. Trece sesiones de Claude Code dentro de la VM, cada una
de **un agente y sin gate**. **Nada de esto es un resultado aceptado ni sale del repo.**

## Qué corrió
- Arranque 03:08:28 UTC; el último frente terminó antes de las 03:29. Entre 6 y 13 minutos por frente.
- La cuenta de Claude estaba al 97 % de su ventana de 5 horas: siete frentes se cortaron con «You've hit your 5-hour
  limit · resets 6:40am (UTC)». No se retomaron: la VM se apagó sola a las 06:30:51 UTC, antes de la renovación.
- VM prendida de 02:46:28 a 06:30:51 UTC: 3 h 44 min, unos 18,1 USD (21,7 con los 44 min del 23/12; tope 30).
- Informes traídos a las 03:29 UTC. Registros en `_logs/`.

| # | Modelo | Fin | Informe | Lo que dice (sin verificar, salvo nota) |
|---|---|---|---|---|
| 01 | fable | cortado | 20 líneas, borrador | — |
| 02 | fable | completo | 212 | `e^T` de `choose_width` pasa a polinomial cambiando el testigo de `choose_sparse`; lectura candidata `exp₆` |
| 03 | opus | cortado | 737 | extracción simultánea en lugar de `get_smalls`, con Lean pegado (588 líneas); lectura candidata `exp₅` |
| 04 | opus | completo | 287 | con los tres recortes el piso es `exp₄`, no `exp₃`, por `prior_density`; el factorial no es el cuello |
| 05 | fable | cortado | 17, borrador | — |
| 06 | fable | cortado | 326 | reducciones reescritas bajo `F(G) < n^c` |
| 07 | opus | cortado | 7, borrador | — |
| 08 | fable | completo | 270 | gate a ciegas: 4.1, K1 y 4.3 pasan |
| 09 | fable | completo | 330 | gate a ciegas: N pasa; falla la frase del resumen de la v3 (l. 69–71) |
| 10 | opus | cortado | 8, borrador | — |
| 11 | opus | completo | 327 | los enunciados formales de P82 y Q₀ son fieles; declara ceguera imperfecta |
| 12 | fable | completo | 270 | Barvinok–Hartigan 1.4 e Isaev–McKay 4.4, 4.5 y 4.9 coinciden; McKay–Wormald sin leer |
| 13 | opus | cortado | ninguno | — |

## Qué cotejó la coordinadora
- **02:** el enunciado de `choose_sparse` en las fuentes locales (`Part009`) es existencial en `α`, con testigo
  `d = 4000A/δ`, como dice el informe; y la cuenta del testigo nuevo (`d = log(1+4000A/δ)`, `α = δ/(20000d)`) cierra
  en papel. **No** cotejé la compilación ni que lo de aguas abajo use sólo la existencia.
- **Sin cotejar:** todo lo demás. En particular, el Lean del 03 no se recompiló: la VM está apagada.

## Qué quedó en la VM sin traer
La carpeta `_lean/` del clon del frente 03, las transcripciones de las trece sesiones y la sesión de Claude iniciada
por Ariel, que sigue guardada en el disco.

## Siguiente paso
Recompilar en la VM el Lean de 02 y 03 contra `~/howe82` (segundos), con otro agente como gate; después, releer los
umbrales contra `exp₅` en vez de `exp₇`. Las alturas de torre son **lecturas candidatas**, no teoremas sobre `F(n)`.
