# 115 · Lean: la fila `exp₄` número 10 de las tablas de umbrales

Autor: un agente (Fable 5.2), **sin gate**. Dos sesiones: la primera se cortó por límite de uso antes de escribir.
`~/howe82` existe y se leyó (sólo lectura). Archivo Lean: `review/enjambre/_gate115/Fila.lean`, **compila**
(Lean del proyecto, `lean_suelto.sh`, ~45 s), sin `sorry`, cuatro `#print axioms` con `propext`,
`Classical.choice`, `Quot.sound` y nada más.

## 0. Cuál es la fila 10

Lista de filas con `exp₄` en la celda de altura, para alguno de los dos lectores (tablas 20 a 33), por archivo
Lean y línea, sin repetir:

| # | Fila | Dónde la marca `exp₄` |
|---|---|---|
| 1 | Part003:995 `log_power_large` | 21:86 («`exp₄` en la peor llamada»); 20:108 la da como paramétrica |
| 2 | Part008:946 `sender_log_small` | 22, 23 |
| 3 | Part008:1033 `tilt_window` | 22, 23 |
| 4 | Part008:1340 `pattern_uniform` | 22, 23 |
| 5 | Part008:1356 `restoration_uniform` | 22, 23 |
| 6 | Part009:653 `total_uniform` | 22, 23 |
| 7 | Part009:1834 `parameter_window` | 22, 23 |
| 8 | Part009:1890 `uniform` | 22, 23 |
| 9 | Part009:1904 `choose` (segundo filtro) | 22, 23 |
| **10** | **Part013:22 `Post.envelope`** | 24:95, 25:17 y 25:88 |
| 11–16 | Part013:236, 249, 266, 274, 399, 414 | 24, 25 |
| 17 | Part014:1526 `Post.parameters` | 26, 27 |

Decisiones de criterio, que mueven el número:
- **Excluí** Part001:1371 `SampleConstruction`: las dos tablas dicen «SIN DECIDIR» (21 agrega «al menos `exp₄`»).
  Si se la incluye, la décima pasa a ser Part009:1904.
- **Incluí** Part003:995, que es paramétrica. Si se la excluye, la décima pasa a ser Part013:236 `prior_density`.
- Excluí las filas «Howe `≤ exp₄`» de 27 (Part014:1200, 1865, 1933; Part015:1540): son cotas superiores, no alturas.
- Las tablas 28 a 33 no tienen ninguna fila `exp₄`.

## 1. El lema y la cuenta del umbral (leído en la fuente)

`Post.envelope` (Part013:21–38): para `1 ≤ A`, `0 < ρ` y `ξ` cualquiera, `∀ᶠ L in atTop, Envelope A L ξ ρ`.
`Envelope` (Part013:10–18) tiene siete campos. El filtro es la intersección de siete:

| Filtro (Part013:24–28) | Qué pide | Depende de |
|---|---|---|
| `eventually_gt_atTop 0` | `L > 0` | nada |
| `eventually_numeric hA` = `Scale.finish_budget A (1/5000)` (Part003:1248) | `numeric A L` | sólo `A`; **umbral no leído** |
| `log L > 0` | `L > 1` | nada |
| `log_power_large 80 4` | `log L ≥ 4` | nada |
| `raw (A·L) 80 ≥ 1` | `(log(AL))^80 ≤ AL` | absoluto (uso `A ≥ 1`) |
| **`CBS.tilt_window hA hρ`** (Part008:1033) | `log L ≥ max(6A/ρ, 1)`, por `log_power_large 56 (6A/ρ)` | **`A/ρ`** |
| `raw L 2198 ≥ 1` | `(log L)^2198 ≤ L` | absoluto |

`ξ` no entra en ningún filtro: el campo `norm` es una identidad (`ring`).

**Cuenta.** Salvo `numeric`, el umbral es `L ≥ exp(max(6A/ρ, K₀))` con `K₀ = 2·2198² = 9 662 408`. Con `L = log n`
es `n ≥ exp₂(max(6A/ρ, K₀))`: **dos exponenciales sobre `A/ρ`**. Que eso sea `exp₄` depende de que `1/ρ` sea de
altura 2 en la llamada de Part014:1546. Eso **no lo verifiqué**: lo tomo del informe 16 (l. 40 y 48, `ρ = σ_f/M`).
Con ese dato, la fila es `exp₄` y no menos, coincidiendo con las dos tablas. Como lema suelto, su altura es
«altura de `1/ρ` + 2».

## 2. Qué queda probado (Lean, `Fila.lean`)

- **PROBADO** `Gate115.tilt_explicit`: si `1 ≤ A`, `0 < η` y `exp(max(6A/η, 1)) ≤ L`, entonces para todo `h` real,
  `|h − senders L/2| ≤ 3·tol A L ⇒ |2h/senders L − 1| ≤ η`. Es `tilt_window` con `N₀` explícito y sin hipótesis extra.
- **PROBADO** `Gate115.envelope_explicit`: si `1 ≤ A`, `0 < ρ`, `exp(max(6A/ρ, K₀)) ≤ L` **y `numeric A L`**,
  entonces `Envelope A L ξ ρ`, para todo `ξ`. `K₀ = 9662408` es absoluta.
- **PROBADO** `Gate115.envelope_eventually`: de lo anterior más `eventually_numeric` sale el enunciado de Howe.
  Sirve de control de que la versión explícita no es más débil que el original.
- **PROBADO** `Gate115.tilt_necessary`: si `senders L > 0`, `tol A L ≥ 0` y vale la conclusión de `tilt_window` en
  `L`, entonces `6·tol A L ≤ η·senders L`.
- Auxiliares probados: `x^p ≤ e^x` si `x ≥ 2p²`; `raw L p ≥ 1` si `L ≥ exp(2p²)`.

## 3. Qué no

- **PARCIAL**: el campo `num` queda como hipótesis. `finish_budget` (Part003:1248) cuelga de `budget_strict`,
  `edit_scales` y `test_bound`, que no leí. Su umbral depende sólo de `A` (y de `c = 1/5000`), no de `ρ` ni de `ξ`.
  La tabla 25 (l. 88) le atribuye `L ≥ 32A` y `log L ≥ max(4A², 512·5000²·A)`; **no lo cotejé**.
- **Sin verificar acá**: que `1/ρ` sea de altura 2 (informe 16).
- `K₀` no es óptima; es la que sale de `x^p ≤ e^x` para `x ≥ 2p²`.

## 4. ¿Baja a `exp₃` cambiando una constante o una definición?

- **Cambiar el filtro no alcanza (PARCIAL, cuenta en papel sobre un lema Lean).** El código pide `log L ≥ 6A/ρ`
  cuando le basta `(log L)^56 ≥ 6A/ρ`. Con la raíz 56-ésima el umbral sería `n ≥ exp₂((6A/ρ)^{1/56})`. Si `1/ρ` es
  de altura 2, `(1/ρ)^{1/56}` sigue siendo de altura 2 y la fila sigue en `exp₄`. Baja la constante, no la altura.
- **La conclusión misma lo exige.** Por `tilt_necessary`, hace falta `η ≥ 6·tol A L/senders L`. Con
  `senders L ≤ 2·raw L 24` (Part003:650, si `raw L 24 ≥ 2`) eso da `η ≥ 3A·(log L)^24/(log(AL))^80`, o sea
  `log L ≳ (A/η)^{1/56}`. Este último paso está en papel, no en Lean.
- **Lo que sí la bajaría**, ninguna de las dos es «una constante»:
  1. Que `ρ` sea de altura 1 en la llamada (Part012:912–925 vía Part014:1543–1546). Es río arriba, donde nacen `η₀`
     y `σ_w`; es el mismo cuello que `tilt_window` con `η`.
  2. Cambiar las definiciones `tol` (exponente 80) y `senders` (exponente 24, Part003:619–622) para que
     `tol/senders` decaiga como potencia de `L` y no de `log L`. Toca toda la escala; no evalué si el resto de la
     prueba lo tolera. **ABIERTO**.

## 5. Primer paso que falla o falta

Umbral explícito de `numeric A L`: leer `budget_strict`, `edit_scales` y `test_bound` en Part003 y explicitarlos.

## 6. Siguiente paso concreto

1. Explicitar `finish_budget` y quitar la hipótesis `numeric` de `envelope_explicit`.
2. Formalizar `η ≥ 3A·(log L)^24/(log(AL))^80` a partir de `tilt_necessary` y `senders_high`.
3. Cotejar la altura de `1/ρ` contra Part012:912–925 (hoy sólo en el informe 16).

## Para repetir

```
bash review/factory/enjambre-vm-2026-12-23/lean_suelto.sh review/enjambre/_gate115/Fila.lean
```

Salida obtenida:

```
'Gate115.tilt_explicit' depends on axioms: [propext, Classical.choice, Quot.sound]
'Gate115.envelope_explicit' depends on axioms: [propext, Classical.choice, Quot.sound]
'Gate115.envelope_eventually' depends on axioms: [propext, Classical.choice, Quot.sound]
'Gate115.tilt_necessary' depends on axioms: [propext, Classical.choice, Quot.sound]
```

ESTADO: PARCIAL — la fila 10 es `Post.envelope` (Part013:22); compila con los tres axiomas la versión con `N₀ = exp(max(6A/ρ, 9662408))` explícito, pero con `numeric A L` como hipótesis porque el umbral de `finish_budget` no se explicitó; no baja a `exp₃` tocando una constante.
