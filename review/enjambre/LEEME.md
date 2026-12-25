# Resultados del enjambre en erdos4 · 24/12/2026

Encargos y script: `review/factory/enjambre-vm-2026-12-23/`. Trece sesiones de Claude Code dentro de la VM, cada una
de **un agente y sin gate**. **Nada de esto es un resultado aceptado ni sale del repo.**

> **Tandas 3 a 8 (informes 20 a 169, objetivo `17442acd`, cerradas el 25/12 03:01 UTC):** resultados y etiquetas
> aceptadas en `TANDAS_3_A_8.md`; la línea de estado de cada informe, en `ESTADOS_20_a_169.md`.

## Estado final · 24/12, 12:01 UTC (manda sobre lo de abajo, que es la foto de la madrugada)

Segunda pasada por la VM, de 11:32 a 12:01 UTC, por pedido de Ariel. Los 19 frentes terminaron con `rc=0`.

- **Reanudados** (`enjambre.sh reanudar`, con `claude --continue`): los siete cortados por el cupo (01, 03, 05, 06,
  07, 10 y 13) retomaron su conversación y entregaron. Sus informes de abajo quedaron reemplazados por los finales.
- **Lean de 02 y 03** (`_gate_lean/`): compilan con Lean 4.36.0; `#print axioms` da `propext`, `Classical.choice`
  y `Quot.sound` para `choose_sparse_log`, `weight_forced`, `pool_explicit`, `xi_inv_le` y `target_flat`.
- **Segunda tanda** (`enjambre.sh sumar`): seis gates, cada uno de un agente y del modelo que no escribió lo revisado.

| # | Modelo | Revisa | Veredicto del gate |
|---|---|---|---|
| 14 | fable | Lean de 03 | PROBADO: pasan los cinco puntos; recompiló y cinco mutaciones dejan de compilar. No cubre el umbral `exp₅` de 03 ni el tamaño de `D` en `C` |
| 15 | opus | Lean de 02 | PROBADO: el testigo logarítmico llega compilado al teorema final por dos caminos; nada usa el valor de `α`. La altura `exp₆` es lectura |
| 16 | fable | 02 + 03 juntos | PARCIAL: `exp₄` como lectura, con tabla línea por línea. Tercer cuello `pattern_uniform` (Part008:1339). Refuta la última fila de la tabla de 04. El recorte de 01 no baja nada |
| 17 | opus | barrera de 05 | PARCIAL: T1–T3 valen como teoremas sobre `HasSample`; `rowbound` es un artefacto y la barrera no vale para «la arquitectura» |
| 18 | fable | techo de 13 | PROBADO con sus etiquetas («módulo N»): no hay construcción con `F = o(√n)`, sólo una barrera para etiquetas escalares Lipschitz |
| 19 | opus | `tilt_window` de 01 | PROBADO: `b = b(C)` compila como lema local y `Trials` es uniforme en `(b, M)`. El umbral global sigue siendo lectura |

### Estado aceptado, contra el criterio del objetivo `2f665948`

> Foto del 24/12. Los gates de 04, 05 (resto), 06 y 07 se hicieron después (34 a 37): manda `TANDAS_3_A_8.md`.

El criterio pide que todo PROBADO o REFUTADO tenga gate de un agente distinto del autor. **Varios informes del
enjambre se etiquetan PROBADO sin ese gate.** La coordinadora los acepta sólo con la etiqueta de la derecha:

| Informe | Etiqueta del autor | Gate de otro agente | Etiqueta aceptada |
|---|---|---|---|
| 02, lema y encaje en Lean | PROBADO | 15 | PROBADO (un gate) |
| 03, filas 1 a 3, Lean | PROBADO | 14 | PROBADO (un gate) |
| 03, fila 4, necesidad de `β < 2ξ` | PROBADO en papel | no (sólo la cuenta de normas, rehecha por la coordinadora) | PARCIAL |
| 03, umbral `exp₅`; 02, `exp₆`; 16, `exp₄` | lectura | 16 para la suma | PARCIAL: lectura candidata |
| 01, obstrucción y lema local | REFUTADO / PROBADO | 19 | con gate |
| 04, puntos 1, 2, 3 y 5 (tamaños, `Tiny`, Part028–030, factorial) | PROBADO (cuenta, papel) | **no** | PARCIAL: probado según su autor, sin gate |
| 04, última fila de su tabla | PARCIAL | 16 la refuta | REFUTADO |
| 05, T1 a T3 | PROBADO | 17 | PROBADO **sobre `HasSample`**, no sobre la arquitectura |
| 05, T5 | PROBADO | 17: la aritmética pasa | PROBADO (un gate), como cota de esa construcción |
| 05, T4 y P1 | PROBADO | 17: T4 queda superado; P1 es falso para `1/3 < c < 1` | REFUTADO en esa forma |
| 05, R1, R2, D1 y §4–§5 | PROBADO o PARCIAL | **no**: 17 no los revisó | PARCIAL: sin gate |
| 06, todo (§1 a §5) | PROBADO por partes | **no** | PARCIAL: sin gate |
| 07, todo (órbitas, Toeplitz, composición) | PROBADO por partes, con citas sin leer | **no** | PARCIAL: sin gate |
| 13, U, P, N″, B, B1 y B2 | PROBADO (B «módulo N″») | 18 | con gate, «módulo N» |
| 14, 15, 17 y 19: lemas nuevos en Lean del propio gate | PROBADO (Lean) | **no**: compilan, nadie los cotejó | PARCIAL: compila, sin gate |
| 08, 09, 11 | son gates | — | valen como segundo o tercer gate de H, K, 4.3, N y los enunciados |
| 10 y 12 | PARCIAL | — | PARCIAL |

**Abierto al cierre:** gate de 04, 06 y 07; decidir que ningún `∀ᶠ` supera `exp₄`; calcular `c`; leer la Prop. 4.1
de Alon–Linial–Meshulam; cotejar lo que 10 dice del borrador ajeno; el gate multiagente de H, K, 4.3 y N; la frase
del resumen de la v3 (l. 69–71); la revisión a mano y la compilación de la v3.

**Qué no es esto.** Ningún gate es multiagente. La tasa `F(n) ≥ c·log n·(log₄ n)^{1/5}/(log₅ n)^{6/5}` es lectura
candidata: falta decidir que ninguno de los 249 `∀ᶠ` del proyecto supera `exp₄`, y `c` no está calculada.
La coordinadora no leyó los informes 06, 07, 10, 13 ni 17 a 19 más allá de su veredicto.

**Consumo de la segunda pasada** (medido con `tokens.py`): 346.902 tokens de salida, 3.536.555 de entrada y
26.631.108 leídos de caché, en 13 sesiones. **VM:** 29 minutos, unos 2,4 USD; el día (UTC) suma unos 20,5 USD.

**En la VM quedó:** `~/enjambre82/` completo, las transcripciones y la sesión de Claude de Ariel, sin tocar.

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
