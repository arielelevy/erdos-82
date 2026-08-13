# Port de `verificar_TD_sigma_curva.py` a Julia — spec y **objetivos de validación celda por celda**

**2026-08-13.** La medición que decide (TD) —`Σ^{1/k}` completa sobre la curva operativa—
está limitada por cómputo: a `k ≥ 5` quedan **7/8 y 8/8 plantillas sin resolver** en `w=1,2`
y el modo conservador rellena con el máximo, así que la subida a 1,89 es **artefacto de
resolución, no señal** (los puntuales quedan planos en 1,62–1,69). El cuello es Python.

## 1. Por qué Julia acá

El loop caliente es `muestrea_J0` + `perfiles_core`: muestreo de `J₀` y conteo de perfiles
con **operaciones de bits sobre máscaras**. Es el mismo perfil que `medir_kswaps.jl`, donde
Julia rindió **139×** en conteo exhaustivo y **799×** en dinámica. A `k=6` la celda tardó
**7.913 s con 15,3 M draws** y aun así no resolvió: con 100× el presupuesto entra en
minutos y `w=1,2` se resuelven.

⚠ Criterio del proyecto (`CLAUDE.md`): Julia paga donde hay loops escalares sobre máscaras,
**no** en grillas numéricas densas (ahí numpy ya llega a velocidad C). Éste es el primer
caso.

## 2. REGLA DE ACEPTACIÓN — celda por celda, antes de leer ningún número nuevo

El port **no se usa** hasta reproducir, con el **mismo modo `rapido` y las mismas semillas**
(`seed = 4000 + log₂m`), estas celdas ya medidas. Tolerancia: `Σ^{1/k}` y `pt` a **±0,01**;
`A = 2^{1−L/k}` y `Λ₁` a **±0,002** (son deterministas dado el muestreo); `S4` a **±0,02**.

### gnp (`sigma_curva_gnp.log`)

| `m` | `k` | `npl` | `Σ^{1/k}` | `pt` | `A` | `S4` | `Λ₁` | sin resolver |
|---|---|---|---|---|---|---|---|---|
| 2¹² | 3 | 12 | 1,6357 | 1,626 | 1,267 | 1,291 | 0,0255 | `w1: 4/12` |
| 2¹⁴ | 4 | 10 | 1,6878 | 1,689 | 1,310 | 1,288 | 0,0438 | — |
| 2¹⁶ | 5 | 8 | 1,8883 | 1,621 | 1,343 | 1,406 | 0,0180 | `w1: 7/8, w2: 8/8` |
| 2¹⁸ | 6 | 8 | 1,8448 | 1,665 | 1,375 | 1,341 | 0,0201 | `w1: 7/8, w2: 8/8, w3: 1/8` |

`Λ_w` a `k=3`: `0.26 0.03 0.59 1.00` — reproducir el vector completo.

### twin (control; **totalmente resuelto**, por eso es el mejor test)

| `m` | `k` | `Σ^{1/k}` | `pt` | `A` | `S4` | `Λ₁` | sin resolver |
|---|---|---|---|---|---|---|---|
| 2¹² | 3 | 1,8731 | 1,874 | 1,195 | 1,568 | 0,4719 | **ninguna** |
| 2¹⁴ | 4 | 1,9157 | 1,915 | 1,311 | 1,461 | 0,4058 | **ninguna** |
| 2¹⁶ | 5 | 1,9177 | 1,918 | 1,432 | 1,339 | 0,3035 | **ninguna** |

> **Empezar por twin.** Es el único host con 0 plantillas sin resolver en las tres celdas,
> así que `Σ^{1/k}` y `pt` coinciden (1,873/1,874) y no hay modo conservador que enmascare
> una diferencia. Si el port no clava twin, está mal y no hay que mirar gnp.

### spread

| `m` | `k` | `Σ^{1/k}` | `pt` | `S4` | sin resolver |
|---|---|---|---|---|---|
| 2¹² | 3 | 1,8779 | 1,655 | 1,471 | `w1: 6/12` |
| 2¹⁴ | 4 | 1,7200 | 1,709 | 1,301 | `w1: 1/10` |
| 2¹⁶ | 5 | 1,8926 | 1,615 | 1,381 | `w1: 7/8, w2: 8/8` |
| 2¹⁸ | 6 | 1,8502 | 1,675 | 1,348 | `w1: 8/8, w2: 6/8, …` |

## 3. Además de los números: los controles internos

El script trae `G0` (núcleo), `G1` (`Λ ≤ 1`), `G2` (Krawtchouk), `G3` (vs `TD_curva2`) con
**tolerancia 0** en las identidades. El port debe pasarlos **con los mismos conteos de
fallas** que el Python (hoy: 0). No alcanza con que `Σ^{1/k}` coincida.

## 4. Qué NO hay que portar

Todo el análisis posterior (S1–S7, tendencias, jackknife, tabla final) puede quedarse en
Python leyendo un JSON que emita Julia. **Sólo el muestreo y el conteo de perfiles** son el
cuello. Eso reduce el port a `perfiles_core`, `muestrea_J0`, `estima_x` y `analiza_plantilla`
— unas 200 de las 842 líneas.

## 5. Estado al abrir esta nota

Corriendo con el Python validado: `gnp --vm --celda=16` (`k=5`, el que decide), presupuesto
33× el de `rapido` (`nJ0` 12→40, `ncomp` 80→300, `npl` 8→16). Log:
`resultados_funsearch/sigma_vm_gnp_k5.log`. Si esa celda resuelve `w=1,2`, decide sin port;
si no, el port es el camino.

## 6. ★ La regla prefijada del propio script, y qué dice hoy

`verificar_TD_sigma_curva.py` trae su criterio en el docstring (líneas 101–103), o sea
**fijado antes**, no interpretado después:

> *"si S1 se pasa de la vara se mira `SIGMA_pt` (estimador puntual en todo `w`, sin
> reemplazo): **`SIGMA_pt ≤ VARA` ⟹ NO RESUELTO (falta presupuesto, no violación);
> `SIGMA_pt > VARA` ⟹ FALLA de verdad**."*

Medido en `gnp` sobre la curva:

| `k` | 3 | 4 | 5 | 6 | vara |
|---|---|---|---|---|---|
| `Σ_pt^{1/k}` | 1,626 | 1,689 | 1,621 | 1,665 | **1,947** |

**Los cuatro están 14–17 % debajo de la vara, y planos.** ⟹ por la regla prefijada, las
celdas `k=5,6` son **NO RESUELTO**, **no** fallas — y lo mismo vale para las fallas de P1/P4
de `prediccion_sigma`, que caen justo en esas celdas.

> **Consecuencia para el port**: no es para decidir si (TD) muere. Es para **convertir
> "no resuelto" en "resuelto"** — llevar las plantillas de `w=1,2` a resolución y ver si el
> conservador baja hacia el puntual (que es lo que predice el modelo Krawtchouk) o no.

---

## 8. ►► EL PORT, HECHO Y ACEPTADO — **13/13 celdas con tolerancia 0**

**2026-08-13.** El port está terminado (`sigma_core.jl` + `sigma_celda.jl`) y **pasó la
regla de aceptación de §2 en las 13 celdas, con tolerancia 0 en vez de la ±0,01 que esta
misma nota pedía.** El cambio de estándar viene de una decisión de diseño:

> **`pyrandom.jl`: el Mersenne Twister de CPython replicado en Julia** — `seed(int)` vía
> `init_by_array`, `getrandbits`, `_randbelow` y `sample`. Con el stream de sorteos
> idéntico, **todos los acumuladores enteros** (`SA, SB, T, Q, TpA, TpB, nA, nB, …`) salen
> **bit a bit iguales**, y la aceptación deja de ser un acuerdo estadístico para ser una
> identidad. Validado: `val_pyrandom` 20/20 bloques, incluido el `randrange` **posterior**
> al `sample` — que es el que detecta un desfasaje de una sola palabra.
>
> Lo único que difiere en los últimos bits es `lgamma` (Lanczos g=607/128, ~1e-15
> relativo), y entra sólo como peso `W`.

| host | `k` | `Σ^{1/k}` | `pt` | `A` | `S4` | `Λ₁` | sin resolver | Python | Julia | ×    |
|---|---|---|---|---|---|---|---|---|---|---|
| gnp | 3 | 1,6357 | 1,626 | 1,267 | 1,291 | 0,0255 | `w1: 4/12` | 3 s | 0 s | — |
| gnp | 4 | 1,6878 | 1,689 | 1,310 | 1,288 | 0,0438 | — | 131 s | 3 s | 44× |
| gnp | 5 | 1,8883 | 1,621 | 1,343 | 1,406 | 0,0180 | `w1 7/8, w2 8/8` | 536 s | 7 s | **77×** |
| gnp | 6 | 1,8448 | 1,665 | 1,375 | 1,341 | 0,0201 | `w1 7/8, w2 8/8, w3 1/8` | 7.913 s | 110 s | **72×** |
| twin | 3 | 1,8731 | 1,874 | 1,195 | 1,568 | 0,4719 | ninguna | 15 s | 0 s | — |
| twin | 4 | 1,9157 | 1,915 | 1,311 | 1,461 | 0,4058 | ninguna | 578 s | 6 s | **96×** |
| twin | 5 | 1,9177 | 1,918 | 1,432 | 1,339 | 0,3035 | ninguna | 5.086 s | 41 s | **124×** |
| spread | 3–6 | 1,8779 / 1,7200 / 1,8926 / 1,8502 | ✓ | | ✓ | | ✓ | | 151 s (k=6) | |

Vector completo `Λ_w` de gnp `k=3`: `0.26 0.03 0.59 1.00` — reproducido entero.
Controles internos (§3): `G0` 0 fallas, `G2` identidad 0, `G2` cota 0, `G1` 0 — con los
**mismos conteos** que el Python.

### 8.1 ★★ Lo que el port compró, y es lo que esta nota fue a buscar

`gnp k=5` con presupuesto `vm` (nJ0 12→40, ncomp 80→300, npl 8→16), **329 s en Julia**
contra las ~10 h que costaba en Python:

| | `Σ^{1/k}` conservador | `Σ_pt` | `Λ₁` | sin resolver |
|---|---|---|---|---|
| `rapido` | 1,8883 | 1,621 | 0,0180 | `w1: 7/8`, `w2: 8/8` |
| **`vm`** | **1,8114** | 1,598 | 0,0152 | **`w2: 11/16`** (`w=1` resuelto entero) |

> **El conservador BAJÓ al resolver: 1,8883 → 1,8114.** Es exactamente lo que §6 dejó
> anotado como predicción del modelo Krawtchouk —"ver si el conservador baja hacia el
> puntual"— y ahora está **medido**, no argumentado. La subida a 1,89 era artefacto de
> resolución: confirmado por experimento, no por lectura de la regla.

### 8.1bis ★★★ LA MEDICIÓN, COMPLETA — tres celdas consecutivas **totalmente resueltas**

Subiendo presupuesto hasta que `noresu` queda vacío (lo que Julia hace posible y Python no):

| host | `k` | presupuesto | `Σ^{1/k}` | `Σ_pt` | `S4` | sin resolver | seg |
|---|---|---|---|---|---|---|---|
| gnp | 5 | `rapido` | 1,8883 | 1,621 | 1,406 | `w1 7/8, w2 8/8` | 7 |
| gnp | 5 | `vm` | 1,8114 | 1,598 | 1,348 | `w2 11/16` | 329 |
| **gnp** | **5** | **`bestia`** | **1,6140** | 1,614 | **1,200** | **ninguna** | 6.180 |
| gnp | 6 | `rapido` | 1,8448 | 1,665 | 1,341 | `w1 7/8, w2 8/8, w3 1/8` | 110 |
| **gnp** | **6** | **`vm`** | **1,6549** | 1,655 | **1,208** | **ninguna** | 3.471 |
| gnp | 4 | `rapido` | **1,6878** | 1,689 | 1,288 | **ninguna** | 3 |

> **Las tres celdas consecutivas de la curva con `noresu = {}`:**
> ```
> k          4        5        6         vara    trivial   piso firmado
> Σ^(1/k)  1,6878   1,6140   1,6549     1,947       2          1,41
> S4          —      1,200    1,208     1,377
> ```
> Conservador y puntual **coinciden** en las tres (no queda relleno), la pendiente en `k`
> es **−0,016**, y `S4` cumple con holgura. El criterio prefijado de `CLAUDE.md` era
> binario: `Λ_w ≍ (C/k)² ∀w ⟹ Σ^{1/k} → 2` y **(TD) muere**; perfil Krawtchouk `⟹ → 1,41`
> y **cierra**. Lo medido son 1,61–1,69 sin tendencia a subir: **es el lado Krawtchouk**.
>
> **Control S6**: `twin` a `k=5` da **1,9054** (`pt` 1,905) pegado a la vara mientras gnp
> da 1,614 ⟹ margen **0,29** contra el 0,10 que S6 exige. (Corriendo `twin --bestia` para
> que el par quede a presupuesto idéntico.)
>
> ⚠ **Etiqueta: Medido, no Probado.** Lo que cambia es el estado del ítem: (TD) pasa de
> *"criterio fallado / nunca medido sobre la curva"* a *"medido con el observable correcto
> y cae del lado donde (TD) sobrevive"*. Sigue en pie que `δ` y la cancelación son la
> misma moneda y que ninguna técnica la regala.

### 8.2 Celda nueva: `k=7` (`m=2²⁰`), que Python nunca alcanzó

`Σ^{1/k}=1,9703` conservador con `Σ_pt=1,577` y `noresu` masivo (`w1..w3` 6/6, `w4` 4/6):
por la regla prefijada de §6, **NO RESUELTO**. Y el puntual sobre la curva ya es
`1,626 · 1,689 · 1,621 · 1,665 · 1,577` para `k=3..7` — **plano y bajando**, 19 % debajo
de la vara 1,947.

---

## 7. ★ Idea lateral con material ya construido: Chuffed para los 4 `m=48`

**2026-08-13, propuesta de Ariel.** Los 4 puntos sin certificar de la grilla
(`idx 95/96/98/99`, `F_previo = 18,18,18,17`) requieren **probar infactibilidad** de
`k = F+1` sobre todo `d`: es **UNSAT puro**. Y el benchmark del 11
(`bench_solver_chuffed_m32_36.log`) dice:

```
SAT     cpsat 0.16s   chuffed 0.51s   ratio 3.16x   (chuffed pierde)
UNSAT   cpsat 3.95s   chuffed 2.68s   ratio 0.68x   <- LA DIRECCION CARA
peor consulta chuffed: 1.10s    indecisos: 0/21    discrepancias: 0
```

⟹ **la única dirección donde Chuffed gana es exactamente la que estos 4 puntos
necesitan.** Y CP-SAT lleva **20 h por punto sin decidir** (los 4 que sí cayeron el 11
tardaron entre 3.745 s y 40.026 s, o sea que éstos ya están 1,7× más allá del peor éxito).

**La pieza ya existe**: `at_least_chuffed` en `codigo/bench_solver_cp.jl`, atacando
**FlatZinc directo** (`fzn-chuffed.exe`) porque MiniZinc.jl no encuentra `libminizinc` en
esta máquina. Validada: **0 discrepancias** contra CP-SAT en las 21 consultas donde ambos
deciden.

**Lo que falta** (chico): envolver `at_least_chuffed` en el bucle de `certified_F` —
recorrer `d` y exigir infactibilidad en `k = F+1` para todos— y alimentarlo con los 4
grafos de `transicion_heterogeneidad.json`.

⚠ **Reserva honesta**: el 1,47× de UNSAT se midió en `m = 32,36`; estos son `m = 48` y el
bloqueo puede ser una sola consulta `(d,k)` dura, donde un factor 1,5× no alcanza. Pero el
costo de probarlo es bajo y la dirección es la correcta — y si Chuffed decide alguna, la
grilla pasa a 105+/108.
