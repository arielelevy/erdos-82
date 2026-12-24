# 14 · Gate: el Lean de la extracción simultánea (frente 03)

> **Etiqueta aceptada: ver `review/enjambre/LEEME.md`; lo no revisado por otro agente es PARCIAL.** Vale también para los lemas propios de este gate.

24/12/2026. Gate de **un agente** (`claude-fable-5-2`), distinto del autor de `Flat03.lean` (`claude-opus-5-6`).
No es gate multiagente.

**Veredicto.** Los cinco puntos pasan. `Flat03.lean` prueba lo que las filas 1, 2 y 3 del informe 03 afirman:
`four_at_once` con un solo `ξ`, la cota `xi_inv_le` y el encaje con `PoolLemma` y con el teorema final.
Este gate **no cubre** la fila 5 del informe 03 (umbral `exp₅` en `n`) ni el tamaño de `D` en función de `C`:
ninguna de las dos cosas está en el archivo.

| Punto | Resultado |
|---|---|
| 1. Redefiniciones u ocultamientos | **pasa** |
| 2. `pool_lemma_flat : PoolLemma` y `target_flat` = teorema de Howe | **pasa** (comprobado por Lean) |
| 3. `xi H σ D` es una exponencial en `D/σ`, con el `D` de `const_split` | **pasa**, con una salvedad sobre `D` |
| 4. Hipótesis nuevas o umbrales por encima de `exp₁(D/σ)` | **pasa**, con una precisión sobre el umbral en `n` |
| 5. Recompilación y mutaciones | **pasa** |

## Qué leí y qué doy por bueno

**Leído en la fuente:**
- `review/enjambre/_gate_lean/Flat03.lean`, las 582 líneas.
- El informe 03: resumen, §1 a §3 y el bloque Lean. Ese bloque es idéntico, byte a byte, a `Flat03.lean`.
- En `~/howe82/Conjectures/Erdos/P82/`:
  - Part000:12–26 y 440–560 (`Erdos82.F`, `sign`, `RankLE`, `NormLE`, `error`, `MeanLE`, `RowLE`, `ColLE`, `Crossing`,
    `Family`, `Four`, `Ordinary`, `Conclusion`, `IsRich`, `SplitLemma`, `PoolLemma`);
  - Part014: `HasSplit`, `iter_classes`, `LocalSplits`, `local_splits`, `power`, `err`, `wide`, `Context`,
    `Extraction`, `power_cost`, `error_window`, `get_blocks`, `get_smalls`;
  - Part015: `get_ordinary`, `pool_lemma`, `opRate`, `CappedPiece`, `pieceSize`, `sum_over_pieces` (enunciado),
    `piece_rich_scale`, `choose_piece_cap`, `fixed_piece_rate`, `piece_dichotomy`, `extraction_of_ggmt` (comienzo),
    `pool_of_ggmt`;
  - Part001:1407 (`conditional_limit`), Part017:524–563 (`split_of_trials`, `construct_sample`, `limit_of_trials`),
    Part027:7 (`from_direct`), Part036:253–262 (`direct_trials`, `target`).

**Doy por bueno sin leer:** las pruebas internas de los lemas de Howe que el archivo invoca (`sum_over_pieces`,
`small_bad`, `side_compare`, `wide_lim`, `err_vanishes`, `reassembly_of_ggmt`, `Marton.exists_ggmt`, `direct_trials`).
Están compiladas en `~/howe82` y son parte de la prueba ya recompilada el 23/12. No leí el cuerpo de `get_ordinary`
más allá de su lista de umbrales.

## 1. Redefiniciones — pasa

- El archivo no tiene `set_option`, `instance`, `notation`, `local`, `hiding`, `attribute`, `macro`, `axiom`, `sorry`
  ni `native_decide` (búsqueda por texto, sin resultados).
- Abre sólo `Finset`, `Real`, `Ent`, `Pairing`, `Filter` y `open scoped Classical`, igual que las secciones del proyecto.
- `variable {V : Type} [Fintype V] {G : SimpleGraph V}` y `variable {C ρ σ M H : ℝ}` sólo ligan implícitos.
  El proyecto usa `Type*` en las definiciones; el archivo las usa en `Type`, que es el universo de `PoolLemma`.
- Declara 23 nombres nuevos dentro de los espacios `Bounty.Regular82.{Ent,Residue,Pool}` y `target_flat` en la raíz.
  Ninguno existía en esos espacios: Lean rechaza duplicados y compiló. En el proyecto hay otros `cost` (9) y `pick`
  (2) en otros espacios; los nuevos `Pool.cost` y `Residue.pick` sólo se usan dentro del archivo y no aparecen en
  ningún enunciado final.
- Con `pp.fullNames`, los enunciados de `four_at_once`, `const_split`, `pool_explicit` y `pool_lemma_flat` sólo
  mencionan nombres del proyecto (`Pool.Four`, `Pool.Context`, `Pool.power`, `Pool.err`, `Pool.wide`,
  `Pool.HasSplit`, `Pool.Conclusion`, `Rich.IsRich`, `Regular`, `Pool.SplitLemma`, `Ent.GGMT`) más `Pool.xi`.
  En particular `err` resuelve a `Pool.err` y no al `err` de Part002 ni al de Part015:676.

## 2. Tipos — pasa

Lean lo decide; salida en `review/enjambre/_gate14/chk/salida.log`.

- `#check @pool_lemma_flat` da `∀ {H : ℝ}, Pool.SplitLemma → Ent.GGMT 2 H → 1 ≤ H → Pool.PoolLemma`.
- `example … : pool_lemma_flat split hg hH = pool_of_ggmt hg hH split := rfl` compila. `pool_of_ggmt` es la prueba de
  Howe (Part015:1900); la igualdad sólo tipa si los dos tipos son definicionalmente iguales.
- `example : target_flat = Bounty.target := rfl` compila. Mismo argumento: `target_flat` enuncia lo mismo que
  `Bounty.target` (Part036:261), con el mismo `Erdos82.F` de Part000:23.
- `pool_explicit` es `PoolLemma` con `ξ := xi H σ D` en lugar de `∃ ξ`. Desplegado a mano: la componente `four` de
  `Conclusion` pide norma `exp(−ξ·log |R|)`, que es `power n ξ` tras `rw [hR]`; coincide con lo que da `four_at_once`.
- `target_flat` usa las mismas piezas que Howe (`limit_of_trials`, Part017:561): `conditional_limit`,
  `construct_sample hg hH`, `split_of_trials direct_trials` y la `H` de `Marton.exists_ggmt`. Sólo cambia el término
  de tipo `PoolLemma`.

## 3. `xi` y el `D` — pasa, con salvedad

**PROBADO en Lean** (`xi_inv_le`): para todo `H ≥ 1`, `σ > 0` y `D > 0`,
`1/xi H σ D ≤ 128·exp(2 log 2·(100·H·log 8·(1 + 16384·log 2·D/σ) + 1))`.

- `xi H σ D = 1/(128·4^j)`, `j = ⌈100·H·log 8/l⌉`, `l = min(1, σ/(16384·D·log 2))`. Es una función cerrada de tres
  reales; no hay recursión ni elección adentro.
- **Es el mismo `D`.** `four_at_once` hace `obtain ⟨D, hD, hsplit⟩ := const_split …` y devuelve ese `D` sin tocarlo
  (l. 393–394). `pool_explicit` lo pasa igual (l. 553–554) y `pool_lemma_flat` entrega `⟨D, xi H σ D, …⟩` (l. 569).
- **De qué depende `D`.** `const_split` da `D = D₀·(1 + log(2048/σ))`, donde `D₀` es la constante que `SplitLemma`
  devuelve para `(ρ, σ/4, A = 4(C+1), M+2, τ ≡ σ/2048)` vía `local_splits` (Part014:1143). Depende de `C, ρ, σ, M`.
  No depende de `H`, de `ξ` ni de `n`.
- Es **el mismo término** que el `d` del primer nivel del camino viejo: `get_blocks` con `α = σ/2048` hace la misma
  llamada a `local_splits` (Part014:1866–1875). El `l` nuevo es la mitad del viejo (`σ/(8192·D·log 2)`), como dice
  el informe 03.

**Salvedad (ABIERTO, fuera del archivo).** El enunciado de `pool_explicit` dice `∃ D`; que ese `D` sea el de
`SplitLemma` se ve leyendo la prueba, no el tipo. Y `D₀` es un testigo existencial que sale de `direct_trials`: Lean
no dice nada de su tamaño en función de `C`. Lo de «`D ≍ C⁴ log⁵ C`» es la lectura de `L_contraste.md`, que este gate
no revisó. `H` sale de `Marton.exists_ggmt (m := 2)`: es absoluta, sin valor explícito. Entonces «`1/ξ` es `exp₁` en
`C`» sigue siendo lectura; «`1/ξ` es `exp₁` en `H·D/σ`» está probado.

## 4. Hipótesis y umbrales — pasa, con precisión

**Hipótesis.** `four_at_once` pide `SplitLemma`, `GGMT 2 H`, `1 ≤ H`, los rangos de `C, ρ, σ, M` y, por grafo,
`Context G R n C ρ σ`. El camino viejo (`pool_of_ggmt` → `pool_lemma` → `get_blocks`/`get_smalls`) pide lo mismo, y
además `Extraction`, que acá no se usa. No hay hipótesis nueva. De `Context` usa `size`, `rich` y `bound`, igual que
`get_blocks`.

**Todos los `∀ᶠ` del archivo** (son tres `filter_upwards`; `xi_inv_le` y los lemas combinatorios no tienen ninguno):

| Línea | Condición | Umbral | Depende de |
|---|---|---|---|
| 361 `hsp` (`local_splits`) | `n^{1−σ/16} ≥ N₀`, `n > 1` | `N₀` = umbral de `SplitLemma`, **opaco** | `C, ρ, σ, M` |
| 361 `error_window` | `log log n ≥ 1 + 2 log 2 + √(2^M(3 + log 2000))` | `exp₂` | `M` |
| 362 `power_cost (σ/16384) 6` | `log n ≥ 32768·log 6/σ` | `exp₁` | `σ` |
| 363 `wide_lim` | `n^{1−σ/16} ≥ 4` | constante | — |
| 404 `hsplit` | las cuatro de arriba | | |
| 404 `piece_dichotomy` | `log n ≥ 2 log 2/σ`, `n > 1` | `exp₁` | `σ` |
| 404 `eventually_gt_atTop 1` | `n > 1` | | |
| 405 `power_cost (σ/1024) 4` | `log n ≥ 2048·log 4/σ` | `exp₁` | `σ` |
| 406 `power_cost (2ξ) 6` | `log n ≥ log 6/ξ` | **`n ≥ exp(log 6/ξ)`** | `H, D, σ` |
| 407 `err n M < ρ` | `(log log n)^M > log(1/ρ)` | `exp₂` | `ρ, M` |
| 408 `err n M < 1/1000` | `(log log n)^M > log 1000` | `exp₂` | `M` |
| 555 `h4` | todo lo anterior | | |
| 555 `get_ordinary` | el mismo término que usa `pool_lemma` de Howe | sin cambio | |

- **Precisión.** El único umbral que depende de `ξ` es el de la línea 406: pide `log n ≥ log 6/ξ`. Depende de `1/ξ`
  linealmente, o sea de nada más alto que `exp₁(D/σ)`. Pero leído en `n` es `exp₂(O(H·D/σ))`, no `exp₁`. El informe
  03 ya lo anota así en su tabla («`power_cost` con `ξ`, en `four_at_once`: `exp₂`»). No hay contradicción.
- El umbral `N₀` de `SplitLemma` es opaco en Lean. Es compartido con el camino viejo, que además lo invoca con otros
  `τ`. Su altura (`exp₃` según el informe 03) no se decide acá.
- Los umbrales en `M` y `ρ` no dependen de `D` ni de `ξ`.
- Los lemas `∀ᶠ` del proyecto se leyeron en la fuente; las condiciones de la tabla son las que escriben sus pruebas.

## 5. Recompilación y mutaciones — pasa

Lean 4.36.0 (commit `611c117b`), contra los `.olean` de `~/howe82`, con `lean_suelto.sh`. Copia con el mismo
`sha256` que el original (`acd75fe5…`).

| Carpeta en `_gate14/` | Cambio | Resultado |
|---|---|---|
| `orig` | ninguno | `rc=0`, 6 s; axiomas de `pool_explicit`, `xi_inv_le`, `target_flat`: `propext`, `Classical.choice`, `Quot.sound` |
| `chk` | controles del punto 2 agregados al final | `rc=0`; mismos tres axiomas para `four_at_once`, `const_split`, `pool_lemma_flat` |
| `m1` | `xi`: exponente `2*depth` → `1*depth` | **falla**: l. 345 (`xi_inv_le`) y l. 532 (`e1` de `four_at_once`) |
| `m2` | `xi`: `128` → `64` | **falla**: l. 318 y l. 532 |
| `m3` | `depth`: `100` → `50` | **falla**: l. 334 y l. 402 (`hj`) |
| `m4` | `capL`: `σ/4096` → `σ/2048` | **falla**: l. 330–331 y l. 399 (`hlc`) |
| `m5` | `xi_inv_le`: `16384` → `8192` en la cota | **falla**: l. 318; el resto compila |

Las mutaciones m1 a m4 rompen `four_at_once` además de `xi_inv_le`: el valor de `ξ`, de `j` y de `l` está atado a la
prueba de la norma (l. 532), de la dicotomía (l. 402) y del tamaño (l. 399). La prueba no es vacía. Es un control
chico: muestra que esas constantes se usan, no que sean óptimas.

Script (corrido desde la raíz de la copia del repo):

```bash
G=review/enjambre/_gate14; S=review/enjambre/_gate_lean/Flat03.lean
mkdir -p $G/orig $G/chk $G/m1 $G/m2 $G/m3 $G/m4 $G/m5
cp $S $G/orig/Flat03.lean
cat > /tmp/chk_tail.lean <<'E'

-- ===== controles del gate 14 =====
example : target_flat = Bounty.target := rfl
example (split : Bounty.Regular82.Pool.SplitLemma) {H : ℝ} (hg : Bounty.Regular82.Ent.GGMT 2 H) (hH : 1 ≤ H) :
    Bounty.Regular82.Pool.pool_lemma_flat split hg hH
      = Bounty.Regular82.Pool.pool_of_ggmt hg hH split := rfl
set_option pp.fullNames true
#check @Bounty.Regular82.Pool.pool_lemma_flat
#check @Bounty.Regular82.Pool.pool_explicit
#check @Bounty.Regular82.Pool.four_at_once
#check @Bounty.Regular82.Pool.const_split
#check @Bounty.Regular82.Pool.xi_inv_le
#check @target_flat
#check @Bounty.target
#print Bounty.Regular82.Pool.xi
#print Bounty.Regular82.Pool.depth
#print Bounty.Regular82.Pool.capL
#print axioms Bounty.Regular82.Pool.four_at_once
#print axioms Bounty.Regular82.Pool.pool_lemma_flat
#print axioms Bounty.Regular82.Pool.const_split
E
cat $S /tmp/chk_tail.lean > $G/chk/Flat03.lean
sed 's|128 \* (2:ℝ) ^ (2 \* depth H σ D))|128 * (2:ℝ) ^ (1 * depth H σ D))|' $S > $G/m1/Flat03.lean
sed 's|def xi (H σ D : ℝ) : ℝ := 1 / (128 \*|def xi (H σ D : ℝ) : ℝ := 1 / (64 *|' $S > $G/m2/Flat03.lean
sed 's|⌈100 \* H \* log 8 / capL σ D⌉₊|⌈50 * H * log 8 / capL σ D⌉₊|' $S > $G/m3/Flat03.lean
sed 's|def capL (σ D : ℝ) : ℝ := min 1 (σ/4096 / (4 \* D \* log 2))|def capL (σ D : ℝ) : ℝ := min 1 (σ/2048 / (4 * D * log 2))|' $S > $G/m4/Flat03.lean
sed 's|(100 \* H \* log 8 \* (1 + 16384 \* log 2 \* (D / σ)) + 1)) := by|(100 * H * log 8 * (1 + 8192 * log 2 * (D / σ)) + 1)) := by|' $S > $G/m5/Flat03.lean
for d in orig chk m1 m2 m3 m4 m5; do ( s=$(date +%s)
  bash review/factory/enjambre-vm-2026-12-23/lean_suelto.sh $G/$d/Flat03.lean > $G/$d/salida.log 2>&1
  echo "rc=$? segundos=$(( $(date +%s)-s ))" >> $G/$d/salida.log ) & done; wait
```

Cada mutación cambia exactamente una línea (verificado con `diff`).

## Qué queda probado

- **PROBADO** (Lean, recompilado por este gate): `four_at_once`, `xi_inv_le`, `pool_explicit`,
  `pool_lemma_flat : PoolLemma` y `target_flat`, sólo con los tres axiomas estándar.
- **PROBADO** (Lean, `rfl`): `target_flat` y `Bounty.target` tienen el mismo enunciado; `pool_lemma_flat` tiene tipo
  `PoolLemma`.
- **PROBADO** (lectura): el `D` de `ξ` es el de `const_split`, igual al `d` del primer nivel del camino viejo; no hay
  hipótesis nuevas; `ξ` entra en un solo umbral, `log n ≥ log 6/ξ`.

## Qué no

- **ABIERTO:** el tamaño de `D₀` (y de `H`) en función de `C`. Es un existencial de `SplitLemma`; el archivo no lo acota.
- **ABIERTO:** el umbral `N₀` de `SplitLemma` y los de `get_ordinary`. Son los mismos términos que usa Howe; no los medí.
- **Sin revisar:** la fila 5 del informe 03 (`N(C) ≤ exp₅`) y su fila 4 (necesidad de `β < 2ξ`, en papel).
  Tampoco que `M` y `B` sean números fijos en `exclude` (Part001:1380), que el informe 03 usa para sus tablas.

## Primer paso que falla o falta

Ninguno dentro del archivo. Lo primero que falta para bajar la lectura de `exp₇` es externo: una cota explícita de
`D₀` en `C`, que hoy sólo existe como lectura en `L_contraste.md`.

## Siguiente paso concreto

Gate de las tablas de umbrales de §3 del informe 03, empezando por la constante de `SplitLemma`: leer
`Update.Trials`/`direct_trials` y decidir si `D₀` es polinomial en `C` y `1/σ`. Con eso, «`1/ξ = exp₁(O(C⁵ log⁶ C))`»
pasaría de lectura a enunciado con gate.

ESTADO: PROBADO, los cinco puntos pasan: `Flat03.lean` prueba la extracción simultánea con `1/ξ ≤ exp₁(O(H·D/σ))` y encaja con el teorema de Howe; el tamaño de `D` en `C` y el umbral `exp₅` quedan fuera de este gate.
