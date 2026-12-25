# 153 · Mapa de `Part023.lean`

Un agente, 24/12/2026, sin gate. Leído entero en `~/howe82/Conjectures/Erdos/P82/Part023.lean` (1333 líneas). Los
números sueltos son líneas de ese archivo; `Part0NN:l` es otra parte. Notación: `H[·]` entropía, `I[·:·]` información
mutua, `d[X;Y]` distancia de Ruzsa entrópica (`rdist`), `H_M` la constante de `Marton.exists_ggmt` (512).

## 1. Qué hace el archivo

1. Es la biblioteca de **distancia de Ruzsa entrópica** de la prueba de Marton/PFR en torsión acotada, sin grafos.
2. Define `d[X;Y] = H[X'−Y'] − H[X]/2 − H[Y]/2` (copias independientes) y sus versiones condicionadas.
3. Prueba continuidad, simetría, no negatividad, triangular, Kaimanovich–Vershik, y Balog–Szemerédi–Gowers entrópico.
4. Prueba el caso rígido: `d = 0` obliga a que la variable sea uniforme en una coclase de un subgrupo.
5. Cierra con el puente (1301–1332) entre la entropía de medidas y la de funciones reales `Ent.H`/`dist`.

## 2. Definiciones y lemas principales (20)

| Línea | Nombre | Enunciado |
|---|---|---|
| 15 | `continuous_measureEntropy_probabilityMeasure` | La entropía es continua en las probabilidades de un espacio finito discreto. |
| 45 | `rdist` (def.) | `d[X;Y] = H[x−y bajo la ley producto] − H[X]/2 − H[Y]/2`. |
| 58 | `continuous_rdist_restrict_probabilityMeasure` | `d` es continua en el par de leyes (`G` finito). |
| 179 | `IndepFun.rdist_eq` | Si `X, Y` son independientes, `d[X;Y] = H[X−Y] − H[X]/2 − H[Y]/2`. |
| 196 | `rdist_symm` | `d[X;Y] = d[Y;X]`. |
| 224 | `diff_ent_le_rdist` | `abs(H[X] − H[Y]) ≤ 2 d[X;Y]`. |
| 258 | `rdist_nonneg` | `d ≥ 0`. |
| 265 | `rdist_add_const` | `d[X;Y+c] = d[X;Y]`. |
| 291 | `ent_of_diff_le` | Si `(X,Y) ⊥ Z`: `H[X−Y] ≤ H[X−Z] + H[Z−Y] − H[Z]`. |
| 335 | `rdist_triangle` | `d[X;Z] ≤ d[X;Y] + d[Y;Z]`. |
| 366, 496 | `condRuzsaDist`, `condRuzsaDist'` (defs.) | Distancia condicionada en los dos lados, o sólo en el segundo. |
| 629 | `condRuzsaDist'_eq_integral` | `d[X;Y│W]` es la media en `w` de `d[X;(Y│W=w)]` (518 y 550: la misma, como suma). |
| 664 | `condRuzsaDist_of_indep` | Con `(X,Z) ⊥ (Y,W)`: `d[X│Z;Y│W] = H[X−Y│Z,W] − H[X│Z]/2 − H[Y│W]/2`. |
| 776 | `condRuzsaDist'_of_copy` | La distancia condicionada depende sólo de las leyes (701: versión de dos lados). |
| 828, 882 | `kaimanovich_vershik`, `kaimanovich_vershik'` | Con `X,Y,Z` independientes: `H[X+Y+Z] − H[X+Y] ≤ H[Y+Z] − H[Y]`; y la versión con restas. |
| 901 | `ent_bsg` | `E_z d[(A│A+B=z);(B│A+B=z)] ≤ 3 I[A:B] + 2 H[A+B] − H[A] − H[B]`. |
| 1033, 1076 | `condRuzsaDist_le`, `condRuzsaDist_le'` | `d[X│Z;Y│W] ≤ d[X;Y] + I[X:Z]/2 + I[Y:W]/2`; y con un solo condicionamiento. |
| 1094 | `symmGroup` (def.) | Subgrupo de los `x` con `X + x` de la misma ley que `X`. |
| 1217, 1237 | `exists_isUniform_of_rdist_self_eq_zero`, `exists_isUniform_of_rdist_eq_zero` | Si `d[X;X] = 0` (o `d[X;X'] = 0`), hay `H` y `U` uniforme en `H` con `d[X;U] = 0` (y `d[X';U] = 0`). |
| 1316, 1324 | `rdist_real`, `real_uniform` | `rdist` coincide con `Ent.dist` de las funciones de masa; la ley uniforme es `uniform V`. |

El resto: variantes por copia o suma (129–143, 372–463, 501–610, 647, 701), continuidad (32, 91, 118, 146, 212), `diff_ent_le_rdist'` y
`''` (240, 249), pasos del caso rígido (1122, 1126, 1135, 1187), utilidades de `Fin` y medibilidad (868, 1261–1296) y `entropy_real` (1310).

## 3. Constantes y parámetros

Todas absolutas; el archivo **no elige ningún parámetro** ni menciona `n`, `C`, `log n` o la torsión `m`.

- `1/2`, `1/2`: definición de `d` (47). Factor `2`: 226, 242, 251. Factor `1`: triangular (339).
- `3, 2, −1, −1`: `ent_bsg` (904). Factores `1/2` de `I`: 1037 y 1080.
- `maxRecDepth 8000` y `maxHeartbeats 4000000` son opciones de Lean, no constantes de la prueba.

## 4. Cada `∀ᶠ`

**No hay ninguno**, ni `atTop`. Lo parecido: `Tendsto` con filtro `l` arbitrario (146–174); siete `∀ᵐ` (441, 528, 638,
712, 719, 785, 791) y dos `=ᵐ` (688, 693), que son «casi seguro»; y dos `Eventually.of_forall` (918, 1007), triviales.
Coincide con la fila 022–025 del informe 47.

## 5. Dependencias y uso posterior

- **Importa** sólo `Part022` (cadena lineal). Usa el núcleo `Kernel.rdist`/`rdistm` de Part022, la entropía
  `ProbabilityTheory.entropy` y `entropy_triple_add_entropy_le` (Part021:1180), `ent_of_cond_indep` (Part021:1114) y, en el puente, `Ent.H`, `dist`, `uniform`.
- **Uso directo, por `grep`: sólo Part024, Part025 y Part026.**
  - `ent_bsg`: una vez, Part026:1627 (`dist_of_U_add_le`).
  - `condRuzsaDist_le'`: Part026:881, 1530, 1680.
  - `rdist_triangle`: Part025:350; Part026:529, 1659, 1852 (el de Part022:387 es el homónimo de `Kernel`).
  - `kaimanovich_vershik`: Part024:305, 494, 803 y Part025:578, 619; la versión `'`: Part024:421.
  - `exists_isUniform_of_rdist_eq_zero`: Part025:731. `rdist_real`, `real_uniform`: Part026:1878, 1883.
- **Salida de la cadena:** `ggmt : GGMT m (64·m³)` (Part026:1886) y `exists_ggmt` (1890). Con `m = 2`, `H_M = 512`.
- Sin uso fuera de este archivo según la misma búsqueda: `tendsto_rdist_probabilityMeasure` (146),
  `Fin.cast_surjective` (1275), `Finset.measurable_sum''` (1287), `condRuzsaDist_symm` (472), `condRuzsaDist_nonneg` (481), `diff_ent_le_rdist'` y `''`.

## 6. Dónde se pierde cuantitativamente

**No hay exponenciales, factoriales ni potencias de logaritmo.** Las pérdidas son factores absolutos:

| Línea | Pérdida |
|---|---|
| 954, 965 | `H[A₁,B₂] ≤ H[A]+H[B]` y su gemela: se tira la información mutua entre copias. |
| 977 | `H[A₁−B₂│Z'] ≤ H[A₁−B₂]`: se tira `I[A₁−B₂:Z']`. |
| 1071 | `H[X'−Y'│Z',W'] ≤ H[X'−Y']` en `condRuzsaDist_le`. |
| 904 → Part026:1649–1661 | `ent_bsg` acota `d[A;B]`, pero quien lo usa necesita `d[B;B]` y paga **un factor 2** con la triangular. |

El factor `m³` de `64·m³` no nace acá: sale de `η = 1/(32m³)` en Part026:1715 y 1822, y de `2/η` en 1837.

## 7. Cambios baratos

### 7.1. Acotar `d[B;B]` directamente: `64·m³` baja a `32·m³` (compila)

`dist_of_U_add_le` (Part026:1615) necesita `d[T₂;T₂│T₃]`. Usa `ent_bsg` para `d[T₁;T₂│T₃] ≤ δ` y después la triangular,
que da `2δ`. El factor 2 sobra.

**Lema (PROBADO, `ent_bsg_same`).** Para todo grupo abeliano finito `G` y todo par de variables `A, B` en `G`, con `Z = A+B`:
`E_z d[(B│Z=z);(B│Z=z)] ≤ 2(H[A] + H[B] + H[Z]) − 3 H[A,B]`. No hay constantes ocultas.

*Prueba.* Sean `(A₁,B₁)`, `(A₂,B₂)` copias de `(A,B)` condicionalmente independientes dado `Z`, y `D = B₁−B₂ = A₂−A₁`.

1. Submodularidad: `H[B₁,B₂,A₁,A₂,D] + H[D] ≤ H[B₁,B₂,D] + H[A₁,A₂,D] ≤ 2H[B] + 2H[A]`, porque `D` es función de cada par.
2. La entropía conjunta es `2H[A,B] − H[Z]`. Entonces `H[D│Z] ≤ H[D] ≤ 2H[A] + 2H[B] − 2H[A,B] + H[Z]`.
3. Se resta `H[B│Z] = H[A,B] − H[Z]`. ∎

Si `T₁+T₂+T₃ = 0`, el lado derecho es exactamente `δ = I[T₁:T₂] + I[T₁:T₃] + I[T₂:T₃]`. Así, en Part026:

- `(2 + αn/2)` pasa a `(1 + αn/2)` en 1623;
- `k_eq_zero` (1715) vale con `η = 1/(16m³)` en vez de `1/(32m³)`;
- `2/η` da `rdist X U ≤ 32·m³·rdist X X`.

**PROBADO en Lean:** `ggmt_32 : ∀ m ≥ 2, GGMT m (32·m³)`; con `m = 2`, `GGMT 2 256`. Compiló en Lean 4.36.0 contra los
`.olean` de `~/howe82`, sin tocar esa carpeta, sin `sorry` y con `propext`, `Classical.choice` y `Quot.sound`. Sin gate.

**Controles, que no son prueba.** En 6000 leyes al azar sobre `Z/n`, `n ≤ 6`, la cota no falló y el cociente llegó a 0,9947:
el lema casi no admite un factor menor que 1. Cambiar el `3` del enunciado por `4` rompe la compilación.
También la rompen `15` por `16` en `η` y `31` por `32` en la conclusión, pero ahí el guion de prueba está atado a esos
números: esas dos fallas no dicen que las constantes sean óptimas.

**Qué cambia en la tasa: sólo la constante, ningún exponente ni altura.** La constante de Marton entra tres veces en el
`K_∞` del informe 67: en `51200 = 100·512`, en `51300 = 100·(512+1)` y en `640000·q³ = 100·100·64·q³`, vía
`entropyConstant m = 64·m³` (Part034:220), que está escrita a mano y habría que cambiar también.

- `K_∞` se divide por `2·(51300/25700)·2 = 7,984`.
- La `c` límite se multiplica por `7,984^{1/5} = 1,515`: de `1,7723·10⁻⁶` a `2,685·10⁻⁶`.

**PARCIAL:** es una cuenta sobre la fórmula de 67, que no revisé, y hereda sus salvedades. No recompilé Part027–036 con `ggmt_32`.

### 7.2. Afinar `η`: `32·m³` baja a `32·m³ − 2m² + 2`

La desigualdad final de `k_eq_zero` pide, tras 7.1, `m(1+η/2)·3m(4m+1)η + 4(m³−m²)η < 1`. Vale con
`1/η = 16m³ − m² + 1`: multiplicando por `1/η` queda `(12m³+3m²)η/2 < 1`, cierto para `m ≥ 2` porque
`1/η ≥ 15m³` y `(12m³+3m²)/(30m³) ≤ 0,45`. Con `m = 2`, 256 baja a 250.
**PARCIAL:** cuenta a mano más control racional exacto para `2 ≤ m < 2000`; no está en Lean. Gana un 2 %: no vale la pena sola.

### 7.3. No encontré un tercero

Las pérdidas de 977 y 1071 son informaciones mutuas que el resto de la prueba no controla por separado. Recuperarlas pediría
otro argumento, no un cambio barato. **ABIERTO** si se puede bajar el exponente 3 de `m³`; no se decide en este archivo.

## Qué queda probado

- `ent_bsg_same`, `dist_of_U_add_le_one`, `k_eq_zero_16` y `ggmt_32`, compilados (7.1), sin gate.

## Qué no

- La nueva `c` de la tasa, que es una lectura. El afinado 7.2, que no está en Lean.
- No busqué si la mejora de `64m³` a `32m³` ya está en la literatura: no la presento como novedad.
- Los usos de §5 salen de `grep` por nombre. No detecta usos por `simp` o por inferencia de instancias.

## Primer paso que falta

Cambiar `entropyConstant` a `32·m³` en Part034:220 y recompilar Part026–036 en una copia.

## Siguiente paso concreto

Gate de 7.1 por otro modelo (el lema son tres pasos) y sumarlo a los otros recortes de constantes del informe 67. Para bajar de
`exp₄` este archivo no sirve: no tiene umbrales ni pérdidas que dependan de `n` o de `C`.

## Anexo: cómo reproducirlo

En una carpeta propia: guardar `A.lean`, `gen.py` y `run.sh`; correr `python3 gen.py`, que arma `B.lean` con A más las copias
modificadas de Part026:1612–1887, y después `bash run.sh B.lean` (unos 5 segundos; 3 o 4 minutos con el disco en frío). `run.sh` hace `cd` a mi carpeta de trabajo,
que ya borré: hay que cambiar esa ruta. Reproducido así el 25/12, extrayendo los archivos de este informe: compila, con los mismos tres axiomas.

`A.lean`:

```lean
import Conjectures.Erdos.P82.Part026
open Filter Function MeasureTheory Measure ProbabilityTheory
variable {Ω G : Type} [mΩ : MeasurableSpace Ω] {μ : Measure Ω}
  [hG : MeasurableSpace G] [AddCommGroup G] [Countable G] [MeasurableSingletonClass G]
set_option maxHeartbeats 4000000 in
lemma ent_bsg_same [IsProbabilityMeasure μ] {A B : Ω → G} (hA : Measurable A) (hB : Measurable B)
    [Finite G] :
    (μ.map (A + B))[fun z ↦ (rdist B B (μ[|(A + B) ⁻¹' {z}]) (μ[|(A + B) ⁻¹' {z}]))]
      ≤ 2 * (entropy A μ + entropy B μ + entropy (A + B) μ)
        - 3 * entropy (Proof82Pair A B) μ := by
  have _inst0 := @FiniteRange.ofFinite.{0,0}
  have _inst1 := @FiniteRange.ofPair.{0,0,0}
  have _inst2 := @FiniteRange.ofCompLeft.{0,0,0}
  have _inst3 := @FiniteRange.ofCompRight.{0,0,0}
  have _inst5 := @FiniteRange.sub.{0,0}
  have _inst6 := @ProbabilityTheory.finiteSupport_of_finiteRange.{0,0}
  have _inst7 := @ProbabilityTheory.finiteSupport_of_prod.{0,0}
  have _inst8 := @pfr_prob0_prod.{0,0}
  have _inst9 := @ProbabilityTheory.finiteSupport_of_fintype.{0}
  let Z := A + B
  have hZ : Measurable Z := hA.add hB
  obtain ⟨Ω', _, AB₁, AB₂, Z', ν, _, hAB₁, hAB₂, hZ', hABZ, hABZ₁, hABZ₂, hZ₁, hZ₂⟩ :=
    condIndep_copies' (Proof82Pair A B) Z (hA.prodMk hB) hZ μ (fun (a, b) c ↦ c = a + b)
    .of_discrete (Eventually.of_forall fun _ ↦ rfl)
  let A₁ := fun ω ↦ (AB₁ ω).1
  let B₁ := fun ω ↦ (AB₁ ω).2
  let A₂ := fun ω ↦ (AB₂ ω).1
  let B₂ := fun ω ↦ (AB₂ ω).2
  replace hZ₁ : Z' = A₁ + B₁ := funext hZ₁
  replace hZ₂ : Z' = A₂ + B₂ := funext hZ₂
  have hA₁ : Measurable A₁ := hAB₁.fst
  have hB₁ : Measurable B₁ := hAB₁.snd
  have hA₂ : Measurable A₂ := hAB₂.fst
  have hB₂ : Measurable B₂ := hAB₂.snd
  have hZZ' : IdentDistrib Z' Z ν μ := hABZ₁.comp measurable_snd
  have hD : Measurable (B₁ - B₂) := hB₁.sub hB₂
  have hpt : ∀ ω, A₁ ω + B₁ ω = A₂ ω + B₂ ω := fun ω ↦ congr_fun (hZ₁.symm.trans hZ₂) ω
  have eA₁ : entropy A₁ ν = entropy A μ := (hABZ₁.comp measurable_fst.fst).entropy_congr
  have eA₂ : entropy A₂ ν = entropy A μ := (hABZ₂.comp measurable_fst.fst).entropy_congr
  have eB₁ : entropy B₁ ν = entropy B μ := (hABZ₁.comp measurable_fst.snd).entropy_congr
  have eB₂ : entropy B₂ ν = entropy B μ := (hABZ₂.comp measurable_fst.snd).entropy_congr
  have eZ : entropy Z' ν = entropy Z μ := hZZ'.entropy_congr
  have eAB₁ : entropy (Proof82Pair A₁ B₁) ν = entropy (Proof82Pair A B) μ :=
    (hABZ₁.comp measurable_fst).entropy_congr
  have eAB₂ : entropy (Proof82Pair A₂ B₂) ν = entropy (Proof82Pair A B) μ :=
    (hABZ₂.comp measurable_fst).entropy_congr
  -- la cuádrupla
  have h4 : entropy (Proof82Pair (Proof82Pair B₁ B₂) (Proof82Pair (Proof82Pair A₁ A₂) (B₁ - B₂))) ν
      = 2 * entropy (Proof82Pair A B) μ - entropy Z μ := by
    calc _ = entropy (Proof82Pair (Proof82Pair A₁ B₁) (Proof82Pair (Proof82Pair A₂ B₂) Z')) ν :=
          entropy_of_comp_eq_of_comp _
            ((hB₁.prodMk hB₂).prodMk ((hA₁.prodMk hA₂).prodMk hD))
            (hAB₁.prodMk <| hAB₂.prodMk hZ')
            (fun ((b, d), (a, c), _e) ↦ ((a, b), (c, d), a + b))
            (fun ((a, b), (c, d), _e) ↦ ((b, d), (a, c), b - d))
            (by funext ω; simp [Proof82Pair, hZ₁, A₁, B₁, A₂, B₂]) rfl
      _ = entropy (Proof82Pair (Proof82Pair A₁ B₁) Z') ν
          + entropy (Proof82Pair (Proof82Pair A₂ B₂) Z') ν - entropy Z' ν :=
          ent_of_cond_indep _ hAB₁ hAB₂ hZ' hABZ
      _ = _ := by
          have h1 : entropy (Proof82Pair (Proof82Pair A₁ B₁) Z') ν
              = entropy (Proof82Pair (Proof82Pair A B) Z) μ := hABZ₁.entropy_congr
          have h2 : entropy (Proof82Pair (Proof82Pair A₂ B₂) Z') ν
              = entropy (Proof82Pair (Proof82Pair A B) Z) μ := hABZ₂.entropy_congr
          have h3 : entropy (Proof82Pair (Proof82Pair A B) Z) μ = entropy (Proof82Pair A B) μ :=
            entropy_prod_comp (hA.prodMk hB) _ fun x ↦ x.1 + x.2
          rw [h1, h2, h3, eZ]; ring
  have hs := entropy_triple_add_entropy_le ν (hB₁.prodMk hB₂) (hA₁.prodMk hA₂) hD
  have hb : entropy (Proof82Pair (Proof82Pair B₁ B₂) (B₁ - B₂)) ν ≤ 2 * entropy B μ := by
    calc _ ≤ entropy (Proof82Pair B₁ B₂) ν := by
          have : Proof82Pair (Proof82Pair B₁ B₂) (B₁ - B₂)
              = (fun p : G × G ↦ (p, p.1 - p.2)) ∘ Proof82Pair B₁ B₂ := rfl
          rw [this]; exact entropy_comp_le ν (hB₁.prodMk hB₂) _
      _ ≤ entropy B₁ ν + entropy B₂ ν := entropy_pair_le_add hB₁ hB₂ _
      _ = _ := by rw [eB₁, eB₂]; ring
  have ha : entropy (Proof82Pair (Proof82Pair A₁ A₂) (B₁ - B₂)) ν ≤ 2 * entropy A μ := by
    calc _ ≤ entropy (Proof82Pair A₁ A₂) ν := by
          have : Proof82Pair (Proof82Pair A₁ A₂) (B₁ - B₂)
              = (fun p : G × G ↦ (p, p.2 - p.1)) ∘ Proof82Pair A₁ A₂ := by
            funext ω
            have h := hpt ω
            have : B₁ ω - B₂ ω = A₂ ω - A₁ ω := by
              rw [sub_eq_sub_iff_add_eq_add, add_comm, h]
            simp [Proof82Pair, this]
          rw [this]; exact entropy_comp_le ν (hA₁.prodMk hA₂) _
      _ ≤ entropy A₁ ν + entropy A₂ ν := entropy_pair_le_add hA₁ hA₂ _
      _ = _ := by rw [eA₁, eA₂]; ring
  have hc : condEntropy (B₁ - B₂) Z' ν ≤ entropy (B₁ - B₂) ν := condEntropy_le_entropy _ hD hZ'
  have hB₁Z : condEntropy B₁ Z' ν = entropy (Proof82Pair A B) μ - entropy Z μ := by
    rw [← eAB₁, ← eZ, chain_rule'', hZ₁, entropy_add_right', entropy_comm] <;> assumption
  have hB₂Z : condEntropy B₂ Z' ν = entropy (Proof82Pair A B) μ - entropy Z μ := by
    rw [← eAB₂, ← eZ, chain_rule'', hZ₂, entropy_add_right', entropy_comm] <;> assumption
  calc
    (μ.map Z)[fun z ↦ (rdist B B (μ[|Z ← z]) (μ[|Z ← z]))]
      = (ν.map Z')[fun z ↦ (rdist B₁ B₂ (ν[|Z' ← z]) (ν[|Z' ← z]))] := by
        rw [hZZ'.map_eq]
        refine integral_congr_ae <| Eventually.of_forall fun z ↦ ?_
        have hBB₁ : IdentDistrib B₁ B (ν[|Z' ← z]) (μ[|Z ← z]) :=
          (hABZ₁.comp <| measurable_fst.snd.prodMk measurable_snd).cond
            .of_discrete hZ' hZ
        have hBB₂ : IdentDistrib B₂ B (ν[|Z' ← z]) (μ[|Z ← z]) :=
          (hABZ₂.comp <| measurable_fst.snd.prodMk measurable_snd).cond
            .of_discrete hZ' hZ
        exact (hBB₁.rdist_congr hBB₂).symm
    _ = (ν.map Z')[fun z ↦
          entropy (B₁ - B₂) (ν[|Z' ← z]) - entropy B₁ (ν[|Z' ← z])/2
            - entropy B₂ (ν[|Z' ← z])/2] := by
        apply integral_congr_ae
        apply hABZ.mono
        intro z hz
        exact (hz.comp measurable_snd measurable_snd).rdist_eq hB₁ hB₂
    _ = condEntropy (B₁ - B₂) Z' ν - condEntropy B₁ Z' ν / 2 - condEntropy B₂ Z' ν / 2 := by
        rw [integral_sub, integral_sub, integral_div, integral_div]
        · rfl
        all_goals exact .of_finite
    _ ≤ _ := by
        rw [hB₁Z, hB₂Z]
        linarith
#print axioms ent_bsg_same
```

`gen.py`:

```python
import os
s=open('A.lean').read()
f1="            (fun ((a, b), (c, d), _e) ↦ ((b, d), (a, c), b - d))\n"
f2="            (fun ((b, d), (a, c), _e) ↦ ((a, b), (c, d), a + b))\n"
if f1+f2 in s:
    s=s.replace(f1+f2,f2+f1).replace("rfl (by funext ω; simp [Proof82Pair, hZ₁])","(by funext ω; simp [Proof82Pair, hZ₁, A₁, B₁, A₂, B₂]) rfl")
    open('A.lean','w').write(s)
L=open(os.path.expanduser('~/howe82/Conjectures/Erdos/P82/Part026.lean')).read().split('\n')
g=lambda a,b:'\n'.join(L[a-1:b])
def rep(t,a,b,n=1):
    assert t.count(a)>=1,(a[:60],t.count(a)); return t.replace(a,b)
i=next(k for k,l in enumerate(L) if l.startswith('lemma dist_of_U_add_le'))-1   # 1613
d='\n'.join(L[i-0-1:1711])
# h1: de la cota nueva directo a <= delta
a=d.index("  have h1 := ent_bsg "); b=d.index("  have h₁₂ :")
d=d[:a]+"  have h1 := ent_bsg_same (μ := ℙ) hmes₁ hmes₂\n"+d[b:]
a=d.index("  change\n"); b=d.index("  have h2 (i:Fin n)")
d=d[:a]+"""  change
    ∫ x, (fun z ↦ (rdist T₂ T₂ (ℙ[|(T₁ + T₂) ⁻¹' {z}]) (ℙ[|(T₁ + T₂) ⁻¹' {z}]))) x ≤ _ at h1
  replace h1 : ∫ (z : G), (rdist T₂ T₂ (ℙ[|(T₁ + T₂) ⁻¹' {z}]) (ℙ[|(T₁ + T₂) ⁻¹' {z}])) ≤ δ := by
    refine h1.trans ?_
    dsimp [δ]
    linarith only [h₁₂, h₁₃, h₂₃, h₃_neg, h₁₃_eq, h₂₃_eq]
"""+d[b:]
d=rep(d,"(2 + α * n / 2)","(1 + α * n / 2)")
d=rep(d,"∫ (z : G), F z ≤ 2 * δ +","∫ (z : G), F z ≤ δ +")
d=rep(d,"dist_of_U_add_le","dist_of_U_add_le_one")
k=g(1712,1800)
k=rep(k,"k_eq_zero","k_eq_zero_16"); k=rep(k,"1 / (32 * p.m ^ 3)","1 / (16 * p.m ^ 3)")
k=rep(k,"dist_of_U_add_le","dist_of_U_add_le_one")
k=rep(k,"(2 + p.η / 2)","(1 + p.η / 2)"); k=rep(k,"(2 + p.η / ↑p.m * ↑p.m / 2)","(1 + p.η / ↑p.m * ↑p.m / 2)")
k=rep(k,"(2 + p.η / p.m * p.m / 2)","(1 + p.η / p.m * p.m / 2)")
a=k.rindex("    calc\n      _ ≤ p.m * (2 + (1/32) / 2)"); b=k.rindex("  order")
k=k[:a]+"""    have hm2 : (p.m : ℝ) ≥ 2 := by exact_mod_cast hm
    rw [hη_eq]
    have hp : (0:ℝ) < p.m := by linarith
    rw [← sub_pos]
    have e : 1 - ((p.m:ℝ) * (1 + 1 / (16 * (p.m:ℝ) ^ 3) / 2) * (3 * p.m * (4 * p.m + 1) * (1 / (16 * (p.m:ℝ) ^ 3)))
        + 1 / (16 * (p.m:ℝ) ^ 3) * (4 * ((p.m:ℝ)^3 - (p.m:ℝ)^2)))
        = (32 * (p.m:ℝ)^3 - 12 * p.m - 3) / (512 * (p.m:ℝ)^4) := by
      field_simp; ring
    rw [e]
    apply div_pos _ (by positivity)
    nlinarith [mul_pos hp hp, mul_nonneg (mul_nonneg hp.le (by linarith : (0:ℝ) ≤ p.m - 2)) (by linarith : (0:ℝ) ≤ p.m + 2)]
"""+k[b:]
x=g(1802,1857); x=rep(x,"dist_of_X_U_H_le","dist_of_X_U_H_le_32"); x=rep(x,"64 * m^3","32 * m^3")
x=rep(x,"η := 1 / (32 * m^3)","η := 1 / (16 * m^3)"); x=rep(x,"k_eq_zero","k_eq_zero_16")
z=g(1859,1887); z=rep(z,"entropic_bounded","entropic_bounded_32"); z=rep(z,"64 * (m:ℝ)^3","32 * (m:ℝ)^3")
z=rep(z,"dist_of_X_U_H_le","dist_of_X_U_H_le_32"); z=rep(z,"theorem ggmt ","theorem ggmt_32 ")
out=s.replace("#print axioms ent_bsg_same\n","").replace("variable {Ω G : Type} [mΩ","section BSG\nvariable {Ω G : Type} [mΩ").replace("open Filter Function MeasureTheory Measure ProbabilityTheory\n","",1).replace("section BSG\n","section BSG\nopen Filter Function MeasureTheory Measure ProbabilityTheory\n")
out+="end BSG\n"+g(1100,1108)+"\n"+g(1124,1126)+"\n"+d+"\n"+k+"\nend AnalyzeMinimizer\n"+x+"\nend MartonFile42\n"+z+"""
end
end Bounty.Regular82.Marton
#print axioms ent_bsg_same
#print axioms Bounty.Regular82.Marton.ggmt_32
example : Bounty.Regular82.Ent.GGMT 2 256 := by
  have h := Bounty.Regular82.Marton.ggmt_32 (m := 2) le_rfl
  norm_num at h; exact h
"""
open('B.lean','w').write(out)
```

`run.sh`:

```bash
P=$HOME/howe82/.lake
export LEAN_PATH=$P/build/lib/lean:$(ls -d $P/packages/*/.lake/build/lib/lean | paste -sd:)
cd $HOME/enjambre82/frentes/153_mapa_part023/_tmp153 && time timeout 900 /home/azureuser/.elan/toolchains/leanprover--lean4---v4.36.0/bin/lean -j4 "$1"
```

Control numérico:

```python
import random
from math import log
from fractions import Fraction as Q
random.seed(1)
H=lambda p:-sum(x*log(x) for x in p if x>1e-15)
def dirich(k,a):
    v=[random.gammavariate(a,1) for _ in range(k)]; s=sum(v) or 1; return [x/s for x in v]
mn=9;mx=0;casos=0
for t in range(6000):
    n=random.randint(2,6); J=dirich(n*n,random.choice([.05,.2,1]))   # ley conjunta de (A,B) en Z/n
    if abs(sum(J)-1)>1e-9: continue
    casos+=1
    pa=[0]*n;pb=[0]*n;pz=[0]*n;c=[[0]*n for _ in range(n)]
    for a in range(n):
        for b in range(n):
            w=J[a*n+b];pa[a]+=w;pb[b]+=w;pz[(a+b)%n]+=w;c[(a+b)%n][b]+=w
    L=0
    for z in range(n):
        if pz[z]<1e-14: continue
        q=[x/pz[z] for x in c[z]];d=[0]*n
        for x in range(n):
            for y in range(n): d[(x-y)%n]+=q[x]*q[y]
        L+=pz[z]*(H(d)-H(q))
    R=2*(H(pa)+H(pb)+H(pz))-3*H(J)
    mn=min(mn,R-L)
    if R>1e-9: mx=max(mx,L/R)
print(casos,"casos; min(cota-LHS) =",mn,"; max LHS/cota =",mx)
for m in range(2,2000):
    e=Q(1,16*m**3); assert m*(1+e/2)*(3*m*(4*m+1)*e)+e*4*(m**3-m**2)<1
print("h5 con eta=1/(16 m^3): vale exacto para m=2..1999")
```

ESTADO: PARCIAL — mapa de lectura con el archivo leído entero: 61 de 61 lemas o teoremas y 4 de 4 definiciones cubiertos, 20 filas en la tabla; además compila `GGMT m (32·m³)`, sin gate.
