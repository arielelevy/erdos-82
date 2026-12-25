# 150 · Mapa de `Part020.lean`

Autor: Fable 5.2, un agente, sin gate. Mapa de lectura de `~/howe82/Conjectures/Erdos/P82/Part020.lean`
(1922 líneas; existe y se leyó sin editar ni recompilar). Método: listado completo de declaraciones por `grep`
(todas las cabeceras), lectura del enunciado de unos 25 lemas y `grep` sobre el archivo entero para `∀ᶠ`,
constantes y uso posterior. **No leí las pruebas línea por línea** (son de biblioteca; ver §6).

## 1. Qué hace el archivo

- Es **biblioteca de entropía de Shannon para medidas y kernels**, sin grafos ni `n`: no contiene nada propio
  de #82. Las secciones se llaman `SourceMartonPureMeasure` / `MartonFile22`…`MartonFile26` (l. 3–4, 796, 1223,
  1600, 1900): por los nombres (`pfrSupport`, `Marton`) es un port del desarrollo de entropía usado para la
  conjetura de Marton (PFR). **Lectura mía por los nombres; no cotejé contra el repositorio de origen.**
- `MartonFile22` (l. 4–795): entropía de una medida `measureEntropy` e información mutua `measureMutualInfo`,
  con la clase `FiniteSupport`.
- `MartonFile23` (l. 796–1222): entropía de un kernel respecto de una medida (`Kernel.entropy`), regla de la
  cadena, monotonía bajo imagen.
- `MartonFile24` (l. 1223–1599): información mutua de kernels y **submodularidad** de la entropía.
- `MartonFile25–26` (l. 1600–1921): variables uniformes sobre un conjunto (`IsUniform`) y dos lemas de medida
  condicionada.

## 2. Definiciones y lemas principales (20 de 140)

| Línea | Nombre | Enunciado |
|---|---|---|
| 17 | `measureEntropy` (def) | `H(μ) = Σ' s, negMulLog(((μ univ)⁻¹•μ).real {s})`: entropía de la medida normalizada. |
| 21 | `FiniteSupport` (class) | Existe un `Finset A` con `x ∈ A` μ-c.s. |
| 28 | `Measure.pfrSupport` (def) | El soporte finito: átomos de masa no nula dentro del `A` elegido. |
| 216 | `measureEntropy_eq_sum` | Si `μ Aᶜ = 0`, la entropía es la suma finita sobre `A`. |
| 284 | `measureEntropy_nonneg` | `0 ≤ H(μ)`, para toda medida. |
| 360 | `measureEntropy_le_log_card_of_mem` | Si `μ Aᶜ = 0`, `H(μ) ≤ log |A|`. |
| 388 | `entropy_of_uniformOn` | `H(uniformOn H) = log (Nat.card H)` para `H` finito no vacío. |
| 378/411 | `measureEntropy_eq_card_iff_…` | `H(μ) = log |S|` sii `μ` es uniforme (casos de igualdad). |
| 425 | `measureEntropy_map_of_injective` | La entropía no cambia por imagen inyectiva medible. |
| 478 | `measureEntropy_prod` | `H(μ×ν) = H(μ)+H(ν)` para probabilidades de soporte finito. |
| 515 | `measureMutualInfo` (def) | `I(μ) = H(μ.map fst) + H(μ.map snd) − H(μ)`. |
| 780 | `measureMutualInfo_nonneg` | `0 ≤ I(μ)` con soporte finito (auxiliar largo en l. 585–779). |
| 789 | `measureMutualInfo_eq_zero_iff` | `I(μ) = 0` sii `μ` es el producto de sus marginales, punto a punto. |
| 805 | `Kernel.entropy` (def) | `H(κ|μ) = ∫ H(κ y) dμ(y)`. |
| 872 | `Kernel.entropy_le_log_card` | `H(κ|μ) ≤ log |S|` con `S` finito y `μ` de probabilidad. |
| 1063 | `Kernel.entropy_compProd` | `H(κ ⊗ₖ η | μ) = H(κ|μ) + H(η | μ ⊗ₘ κ)`. |
| 1110 | `Kernel.chain_rule` | `H(κ|μ) = H(fst κ|μ) + H(condKernel κ | μ ⊗ₘ fst κ)`; variante `chain_rule'` en l. 1120. |
| 1177 | `Kernel.entropy_map_le` | `H(map κ f | μ) ≤ H(κ|μ)` para toda `f`. |
| 1233 / 1328 | `Kernel.mutualInfo` (def) / `mutualInfo_nonneg` | `I = H(fst)+H(snd)−H`, y `0 ≤ I` con soporte finito c.s. |
| 1459 / 1581 | `entropy_submodular_compProd` / `entropy_triple_add_entropy_le` | Submodularidad: `H(κ)+H(snd snd κ) ≤ H(deleteMiddle κ)+H(snd κ)`. |
| 1609 / 1848 | `IsUniform` (struct) / `IsUniform.map_eq_uniformOn` | `X` uniforme sobre `H`: masas iguales en `H` y nula fuera; entonces `μ.map X = uniformOn H`. |

Otros, sin detallar: familia `finiteSupport_of_*` (l. 74–133), `Measure.ext_iff_singleton_finiteSupport`
(l. 175), `measureEntropy_comap*` (l. 451–471), familia `entropy_prodMk*`/`entropy_comap*`/`entropy_swap*`
(l. 906–1166), `compProd_assoc'` y `Measure.compProd_compProd*` (l. 1261–1298), `mutualInfo_eq_fst_sub` /
`_snd_sub` (l. 1345, 1365), `exists_isUniform` (l. 1624), familia `IsUniform.measure_preimage*` (l. 1696–1800),
`cond_real_apply` (l. 1907), `cond_isProbabilityMeasure_of_real` (l. 1912).

## 3. Constantes numéricas y parámetros

**Ninguna constante matemática.** No hay exponentes, factores ni parámetros elegidos: todas las identidades y
desigualdades son exactas (constante 1). Los únicos números del archivo son opciones del compilador, repetidas
delante de cada declaración: `set_option maxRecDepth 8000` y `set_option maxHeartbeats 4000000` (primera
aparición l. 14–15).

## 4. Cada `∀ᶠ`

**No hay ningún `∀ᶠ` ni `atTop` ni `Tendsto`** (`grep` sobre el archivo entero). La única aparición de `Filter` es
`Filter.eventuallyEq_of_mem` en l. 159, dentro de `integrable_of_finiteSupport`: es una igualdad c.s. respecto de
`μ`, no un umbral en `n`. Sí hay `∀ᵐ` (casi seguro): l. 21, 61, 116, 1687. Este archivo no aporta nada a la
pregunta de si algún umbral supera `exp₄`.

## 5. Dependencias

- **Hacia atrás:** importa sólo `Part019` (l. 1). Usa de ahí `FiniteKernelSupport` (Part019:602) y
  `AEFiniteKernelSupport` (Part019:606), unas 35 y 28 menciones; y `FiniteRange` de Part018:853 (9 menciones).
  El resto es Mathlib (`negMulLog`, `uniformOn`, `condKernel`, `compProd`).
- **Hacia adelante** (`grep` por nombre en `Part0*.lean`):
  - `measureEntropy`: Part021, 022, 023, 025, 026.
  - `Kernel.entropy`: Part021, 022, 023. `chain_rule`: Part021, 023, 025.
  - `entropy_triple_add_entropy_le`: Part021–024 (el nombre se repite ahí; no distinguí la versión de kernels
    de una posible versión de variables aleatorias homónima).
  - `mutualInfo_nonneg`: Part021, 022, 023, 026. `IsUniform`: Part021, 023, 025, 026.
  - `measureMutualInfo` y `Kernel.mutualInfo`: sólo Part021. `pfrSupport`: Part022.
  - Sin uso fuera del archivo: `entropy_of_uniformOn`, `measureEntropy_prod`,
    `cond_isProbabilityMeasure_of_real`.
  - Part021 abre con `section entropy`/`condEntropy` (`MartonFile27`): es donde esto se traduce a variables
    aleatorias. Part026 tiene `SourceMartonPureTheorem` con una hipótesis de torsión (l. 347). **No verifiqué**
    en qué lema de la parte de grafos (Part027 en adelante) desemboca la cadena; el `grep` de `measureEntropy`
    no pasa de Part026.

## 6. Dónde se pierde cuantitativamente

**En ningún lado.** No hay exponenciales, factoriales ni potencias de logaritmo; el único `log` es `log |A|`
como cota exacta de la entropía (l. 360, 374, 388, 872), con igualdad en el caso uniforme. La pérdida
cuantitativa de esta rama entra recién donde se use el teorema tipo PFR (Part026 o después), no acá.

## 7. Cambios baratos

**Ninguno que mejore una cota:** el archivo no fija cotas mejorables. Dos notas de limpieza, sin efecto en la tasa:
1. Tres lemas no se usan fuera del archivo (§5).
2. Los `maxHeartbeats 4000000` uniformes son del port, no una necesidad de cada lema (no lo medí).

Para elegir dónde atacar la tasa, este archivo se puede **saltear**; lo mismo vale, por los nombres de sección,
para el bloque «Marton» entero (al menos Part019–Part026), salvo el enunciado final que exporte. Esa segunda
frase es inferencia por encabezados, no lectura.

## Qué queda probado

Nada nuevo: es un mapa. Leído en la fuente: las 140 cabeceras de declaración (133 `lemma`/`theorem`, 7
`def`/`structure`/`class`), los enunciados de la tabla de §2 y la ausencia de `∀ᶠ` y de constantes (por `grep`).

## Qué no

No leí las pruebas. No cotejé el origen del port. No seguí la cadena hasta el lema de grafos que la consume.

## Dónde desemboca la rama (agregado al final, por `grep`; enunciados leídos, pruebas no)

- El bloque «Marton» termina en Part026: `entropic_bounded` (l. 1865) y `ggmt` (l. 1886), **`GGMT m (64·m³)` para
  todo `m ≥ 2`**; `exists_ggmt` (l. 1890) y `exists_ggmt_pos` (l. 1898) lo dan como `∃ C ≥ 1`.
- `GGMT m C` está definida en **Part005:462**: para todo grupo abeliano finito de `m`-torsión y toda ley `p`
  reflejada, existe un subgrupo `V` con `H(p mod V) ≤ 2C·(H(diffLaw p) − H(p))` y
  `log |V| ≤ H(p) + 2C·(H(diffLaw p) − H(p))`. Es la forma entrópica del teorema.
- Los archivos de grafos la toman **como hipótesis** `(hg : GGMT m C) (hC : 1 ≤ C)`: Part007:1952
  (`mean_subgroup`), Part008:13–429 (`cap_contraction`, `cap_decay`, `cap_energy`, `moment_bound`, `cb_moment`),
  Part008:840 (`prior_signs`, con `m = 2`), Part013:165–176 (`fiber_moment`, `fiber_signs`, con `m = 2`).
- Se descarga en Part027:8 (`Marton.exists_ggmt (m := 2)`) y en Part034:238, 256, 306, 335 (`Marton.ggmt`, con
  `m` general y con `m = 2`; ahí aparece `entropyConstant_ge`).
- **Consecuencia para la tasa:** la única constante que este bloque exporta es `C = 64·m³`; con `m = 2`,
  `C = 512`. Es una constante absoluta para `m` fijo: no puede ser la causa de una torre de exponenciales. Cómo
  depende de `C` cada cota de Part008/Part013 no lo leí.

## Primer paso que falla o falta

Falta leer cómo entra `C` en `cap_decay`/`moment_bound` (Part008) y qué `m` se usa en Part034:238–306
(si `m` crece con `n`, `64·m³` deja de ser constante).

## Siguiente paso concreto

Leer Part034:230–340 y `entropyConstant` (definición y `entropyConstant_ge`) para fijar si `m` es fijo.

ESTADO: PARCIAL — mapa de lectura: 140 declaraciones listadas de 140 (133 lemas, 7 definiciones), 20 con enunciado detallado; es biblioteca de entropía sin constantes ni `∀ᶠ`, y no incide en la tasa.
