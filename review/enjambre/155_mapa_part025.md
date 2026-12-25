# 155 · Mapa de `Part025.lean`

24/12/2026. Un agente (`claude-opus-5-6`), sin subagentes. **Sin gate.** Fuente: `~/howe82/Conjectures/Erdos/P82/`, sólo
lectura. Leí `Part025.lean` entero (1452 líneas). De `Part026.lean` leí los tramos que usan sus lemas; de los demás
archivos, sólo las líneas citadas. Notación: `H` entropía, `d[X;Y]` distancia de Ruzsa (`rdist`), `D[X]` multidistancia.

## 1. Qué hace

1. Define la **multidistancia** de `m` variables con valores en un grupo abeliano, `D[X] = H(ΣXᵢ) − (1/m)ΣH(Xᵢ)`, con
   las `Xᵢ` independientes, y su versión condicional.
2. La compara con la distancia de Ruzsa en cuatro desigualdades (I a IV), con constantes explícitas en `m`.
3. Prueba que `D[X] = 0` obliga a cada `Xᵢ` a ser, a distancia cero, uniforme en un subgrupo.
4. Prueba la regla de la cadena para `D` bajo un homomorfismo, su forma condicional y su iteración por una torre.
5. Es una pieza del teorema de Marton con torsión acotada (`Part020`–`Part026`). No aparecen grafos, `n` ni `C`.

## 2. Definiciones y lemas principales

| Línea | Nombre | Enunciado en una frase |
|---|---|---|
| 20 | `multiDist` | `D[X] = H(ΣXᵢ) − m⁻¹ΣH(Xᵢ)` bajo la medida producto |
| 25 | `multiDist_copy` | `D` depende sólo de la ley de cada `Xᵢ` |
| 55 | `multiDist_indep` | si las `Xᵢ` ya son independientes en un espacio común, `D` se calcula ahí |
| 97 | `multiDist_nonneg` | `D ≥ 0` (grupo finito) |
| 110 | `multiDist_of_perm` | `D` no cambia al permutar índices |
| 311 | `multidist_ruzsa_I` | `Σ_{j≠k} d[Xⱼ;−X_k] ≤ m(m−1)·D[X]`, `m ≥ 1` |
| 340 | `multidist_ruzsa_II` | `Σⱼ d[Xⱼ;Xⱼ] ≤ 2m·D[X]`, `m ≥ 2` |
| 457 | `multidist_ruzsa_III` | si las `Xᵢ` tienen la misma ley, `D[X] ≤ m·d[X_{i₀};X_{i₀}]`, `m ≥ 2` |
| 481 | `multidist_ruzsa_IV` | si son independientes, `d[ΣXᵢ;−ΣXᵢ] ≤ 2·D[X]`, `m ≥ 2` |
| 710 | `multidist_eq_zero` | `D[X] = 0` y `m ≥ 2` dan, para cada `i`, `H` subgrupo y `U` uniforme en `H` con `d[Xᵢ;U] = 0` |
| 737 | `condMultiDist` | `D[X∣Y]`: promedio de `D` sobre las fibras `Yᵢ = yᵢ`, con peso producto |
| 743 | `condMultiDist_of_inj` | no cambia si se aplica una inyección a las `Yᵢ` |
| 774 | `condMultiDist_of_const` | condicionar por constantes devuelve `D[X]` |
| 802 | `condMultiDist_nonneg` | `D[X∣Y] ≥ 0` |
| 887 | `condMultiDist_eq` | con los pares independientes, `D[X∣Y] = H(ΣXᵢ∣Y) − m⁻¹ΣH(Xᵢ∣Yᵢ)` |
| 1001 | `multiDist_chainRule` | `D[X] = D[X∣πX] + D[πX] + I(ΣXᵢ : (πXᵢ)ᵢ ∣ πΣXᵢ)`, igualdad |
| 1070 | `cond_multiDist_chainRule` | la misma igualdad, condicionada a `Y` |
| 1235 | `iter_multiDist_chainRule` | la igualdad iterada por una torre de cocientes `G_m → … → G_0` |
| 1282 | `iter_multiDist_chainRule'` | si `π₀ = 0`: `D[X] ≥ Σ_d D[π_{d+1}X∣π_dX] + I(ΣXᵢ : (π₁Xᵢ)ᵢ ∣ π₁ΣXᵢ)` |
| 1395 | `condMultiDist_of_hom` | invariante por homomorfismo inyectivo más traslación que depende de `Yᵢ` |

Los otros 22 son auxiliares: `map_of_pi` (36), `multiDist_nonneg_of_indep` (71), `offDiag_sum` (165) y sus ocho reglas
(168–236), `multidist_ruzsa_I_indep` (245), `multidist_ruzsa_III'` (371), `Finset.prod_mul` (827), `mes_of_comap` (843),
`ident_of_cond_of_indep` (849), `prob_nonzero_of_prod_prob_nonzero` (875), `condMultiDist_eq'` (975), `multiDist_of_hom'`
(1335), `multiDist_of_hom` (1369), `multiDist_congr` (1384) y `cond_entropy_indep` (1428).

## 3. Constantes y parámetros

- `m(m−1)` en I (248, 314); `2m` en II (343); `m` en III (375, 460); `2` en IV (484).
- Dentro de las pruebas: `d[Xⱼ;Xⱼ] ≤ 2d[Xⱼ;−X_k]`, triangular (349); `H(W₀+W₁) ≤ 3H(W₀) − H(X_a) − H(X_b)` (518).
- **No elige ningún parámetro.** `m` es libre. Se fija después: `η = 1/(32m³)` en Part026:1822.
- `maxRecDepth 8000` y `maxHeartbeats 4000000` son opciones del compilador, sin contenido matemático.

## 4. `∀ᶠ`

**Ninguno.** El único filtro es un «casi seguramente» (`Eventually.mono`, 1416, para `ℙ[∣Yᵢ = yᵢ]`), que no es un umbral.
Coincide con `review/2026-12-23/m_listado.txt`, que en Part025 lista sólo esa línea.

## 5. Dependencias

**Importa** Part024, y por esa vía toda la cadena. Lo que usa, con su lugar:
`kvm_ineq_I` (Part024:271); `kaimanovich_vershik` (Part023:828), `IndepFun.rdist_eq` (Part023:179),
`exists_isUniform_of_rdist_eq_zero` (Part023:1237), `rdist_symm`, `rdist_nonneg`; `independent_copies'_finiteRange` (Part022:572);
`max_entropy_le_entropy_add`, `_sub`, `_sum` (Part021:1705, 1712, 1719), `condEntropy_comp_self` (Part021:620),
`condMutualInfo_of_inj` (Part021:1024); `iIndepFun.finsets_comp` (Part018:223) y `independent_copies'` (Part018:738).

**Lo usa sólo Part026** (`grep` de todos los nombres sobre los 37 archivos). Los tres principales y los otros de peso:

| Lema | Dónde se usa | Para qué |
|---|---|---|
| `multidist_ruzsa_II` | Part026:1094, 1584 | pasar de `Σd[Xᵢ;Xᵢ]` a `2m·k`, con `k = D[X]` |
| `multidist_ruzsa_III` | Part026:494, 1748 | comparar con `X₀` y con la variable `U` del endgame |
| `iter_multiDist_chainRule'` | Part026:72 | `cor_multiDist_chainRule`, base de la cota de información mutua |
| `multidist_ruzsa_IV` | Part026:1340 (`Q_dist`) | `d[Q_j;−Q_{j'}] ≤ 2k` |
| `multidist_eq_zero` | Part026:1850 | del minimizador con `k = 0` al subgrupo |

Salida de la cadena: `dist_of_X_U_H_le` (Part026:1804) → `entropic_bounded` (1865) → `ggmt : GGMT m (64m³)` (1886) →
Part027:8 (`m = 2`) y Part034:238–335 (primo `q`).

## 6. Dónde se pierde

**No hay exponenciales, factoriales ni logaritmos.** Todo es polinomial en `m`: grado 2 en I, grado 1 en II y III, constante
en IV. La cadena (1001–1332) es de igualdades salvo dos descartes de términos no negativos en 1305–1308 y 1329.

De dónde sale el `m³` de `64m³` (leído en Part026:1715–1800; `k = D[X]`). La condición que cierra es
`3m²(2+η/2)(4m+1)η + 4(m³−m²)η < 1`:

| Término | Origen | Factor de `m` que viene de Part025 |
|---|---|---|
| `≈ 24m³η` | `m·2·3·[m(4m+1)]η` | uno de III (1748) y uno de II (1094); el tercero es el `2m` de Part026:1092 |
| `≈ 4m³η` | `sum_of_conditional_distance_le` (1516) | casi todo de `4·\|i\|` por multiplicar por el entero `i` (Part026, `entropy_of_Z_two_le`) y de IV |

**Margen de II y III por separado** (cuentas mías; no dicen nada de una prueba que no pase por ellas):
- III es ajustada en el primer orden. Con `X` uniforme en `N` generadores independientes de `(Z/q)^N`, `m` fijo, `m ≤ q` y
  `N → ∞`: `D = (m−1)log N + O_m(1)` y `d[X;X] = log N + O(1)`. La razón tiende a `m−1` y el lema da `m`.
- II no puede bajar de `Ω(m/log m)`. Con `Xᵢ` uniforme en `{0,1} ⊂ Z/m`, `m ≥ 3` primo: `d[X;X] = ½ log 2`, y
  `D ≤ H(Bin(m,½)) − log 2 = O(log m)`, así que `Σd/D ≥ c·m/log m`. Queda margen de a lo sumo un `log m`.
  Control numérico (razón contra la cota `2m`): 2,67/6 en `m = 3`; 10,1/122 en `m = 61`; 17,9/254 en `m = 127`.

## 7. Dónde un cambio barato mejora una cota

Todos mejoran constantes de Marton. **Ninguno baja la cantidad de logaritmos ni el exponente 5 de `C`.**

**(a) `64m³` → `30m³ + 1`. Compilado.** Dos holguras, ambas en Part026, al usar III (línea 460):
- `multiTau_min_sum_le` (Part026:467) reemplaza `η` por `1` y paga `2m·η⁻¹`. Sin ese paso queda `(1+η)·m·η⁻¹`, y la
  distancia final pasa de `2/η` a `1/η + 1`.
- `k_eq_zero` (Part026:1715) cierra con holgura: en `m = 2` el lado izquierdo es 0,907 con `η = 1/(32m³)`. Con
  `η = 1/(30m³)` es 0,968 y sigue siendo menor que 1 para todo `m ≥ 2`. Con `1/(29m³)` ya falla en `m = 2` (1,001).

Resultado: `ggmt_fino : 2 ≤ m → GGMT m (30·m³ + 1)`, contra los `.olean` de `~/howe82` (Lean 4.36.0). Sin errores, sólo
`propext`, `Classical.choice` y `Quot.sound`. Control: la misma prueba con 28 en lugar de 30 no compila (falla `linarith`).

Efecto, **como lectura y no como teorema**: en la fórmula de `67_constante_c_de_la_tasa.md` (l. 85), `51200 = 100·H`,
`51300 = 100(H+1)` y `640000 = 100²·64`. Con `H = 241` y `30q³`, `K_∞` se divide por 9,6 y el límite de `c` sube un factor
1,57: de `1,77·10⁻⁶` a `2,79·10⁻⁶`. Hereda todas las salvedades de ese informe. **Falta** propagarlo: cambiar
`entropyConstant` (Part034:220) y `entropyConstant_ge` (223), y recompilar desde ahí; `m = 2` entra por Part027:8.

**(b) Usar una constante propia para `m = 2`.** `H` entra dos veces en `K_∞` (en `depth` y en `P`). La versión en
característica 2 de Gowers–Green–Manners–Tao tiene, **de memoria y sin leer acá**, `d[X₁;U]+d[X₂;U] ≤ 11·d[X₁;X₂]`, o sea
`5,5` en lugar de `512` si `X₁` y `X₂` tienen la misma ley. No es barato: hay que portar otra prueba. Sería el mayor
ahorro en `H`, y tampoco cambia exponentes.

**(c) El factor `4·|i|` al multiplicar por un entero.** `ent_sub_zsmul_sub_ent_le` (Part024:777) cuesta `4|i|`. Una cota
logarítmica en `|i|` (existe en la literatura; **enunciado sin leer acá**) bajaría el término `≈ 4m³η` a `O(m² log m)η`. El
total pasaría de `28m³` a `24m³` en el primer orden. El cubo queda, porque lo pone el otro término.

**Sobre el cubo.** Mejorar II es lo único de este archivo que podría tocarlo, y por §6 daría a lo sumo un `log m` en esa
desigualdad. Bajar el exponente pide cambiar el argumento de Part026, no afinar Part025.

## Qué queda probado

- **PROBADO (compilado, un agente, sin gate):** `GGMT m (30m³+1)` para todo `m ≥ 2`. Código abajo.
- **PROBADO (lectura completa):** Part025 no tiene `∀ᶠ`, no fija parámetros y sólo lo usa Part026.
- **PROBADO (cuenta en papel, §6, sin gate):** el factor `m` de III no puede bajar de `m−1`, y el `2m` de II no puede
  bajar de `c·m/log m`.

## Qué no

- El efecto sobre `c` (PARCIAL) y los puntos (b) y (c) (ABIERTO: no escritos, con fuentes sin leer).
- No revisé línea por línea las pruebas de los lemas de otros archivos que cita Part025; me apoyo en que compilan.

## Primer paso que falta

Propagar `30m³+1` por Part034 en una copia y recompilar hasta Part036.

## Siguiente paso concreto

Hacer esa copia con el método de `_gate15/rehacer.sh`. Tiene prioridad baja: Part025 no contiene ningún cuello de la
tasa, y el lugar donde el `q³` sí pesa es `log d_q` (Part033:513, Part035:1753).

## Código compilado

Se corre con `LEAN_PATH` apuntando a `~/howe82/.lake/build/lib/lean` y a los paquetes; tarda unos 5 s.
`k_eq_zero_fino` y `dist_of_X_U_H_le_fino` copian las pruebas de Part026 con los cambios de (a).

```lean
import Conjectures.Erdos.P82.Part026
section
open MeasureTheory ProbabilityTheory
set_option maxRecDepth 8000 in
set_option maxHeartbeats 4000000 in
lemma multiTau_min_sum_le_fino {G Ω₀ : Type} [hG : MeasurableFinGroup G] [hΩ₀ : MeasureSpace Ω₀]
    (p : multiRefPackage G Ω₀) (Ω : Fin p.m → Type) (hΩ : ∀ i, MeasureSpace (Ω i))
    (hprobΩ : ∀ i, IsProbabilityMeasure (ℙ : Measure (Ω i))) (X : ∀ i, Ω i → G)
    (hX : ∀ i, Measurable (X i)) (h_min : multiTauMinimizes p Ω hΩ X) :
  ∑ i, (rdist (X i) (p.X₀) (MeasureTheory.volume) (MeasureTheory.volume)) ≤ (1 + p.η) * p.m * p.η⁻¹ * (rdist (p.X₀) (p.X₀) (MeasureTheory.volume) (MeasureTheory.volume)) := by
  have _inst0 := @FiniteRange.ofFinite.{0,0}
  have _inst4 := @ProbabilityTheory.finiteSupport_of_fintype.{0}
  have _inst5 := @MeasureTheory.Measure.pfr_pi_probability.{0,0}
  have hη : p.η > 0 := p.hη
  have hm : p.m > 0 := by linarith [p.hm]
  have hprob := p.hprob
  calc
    _ = p.η⁻¹ * (0 + p.η * ∑ i, (rdist (X i) (p.X₀) (MeasureTheory.volume) (MeasureTheory.volume))) := by simp; field_simp
    _ ≤ p.η⁻¹ * ((multiDist hΩ X) + p.η * ∑ i, (rdist (X i) (p.X₀) (MeasureTheory.volume) (MeasureTheory.volume))) := by
      gcongr
      exact multiDist_nonneg hΩ hprobΩ X hX
    _ ≤ p.η⁻¹ * ((multiDist (fun _ ↦ hΩ₀) (fun _ ↦ p.X₀)) + p.η * (p.m * (rdist (p.X₀) (p.X₀) (MeasureTheory.volume) (MeasureTheory.volume)))) := by
      apply mul_le_mul_of_nonneg_left
      · have ineq := h_min (fun _ ↦ Ω₀) (fun _ ↦ hΩ₀) (fun _ ↦ hprob) (fun _ ↦ p.X₀)
          (fun _ ↦ p.hmeas)
        simp only [multiTau, Finset.sum_const, Finset.card_univ, Fintype.card_fin,
          nsmul_eq_mul] at ineq
        exact ineq
      exact inv_nonneg_of_nonneg (le_of_lt hη)
    _ ≤ p.η⁻¹ * (p.m * (rdist (p.X₀) (p.X₀) (MeasureTheory.volume) (MeasureTheory.volume)) + p.η * (p.m * (rdist (p.X₀) (p.X₀) (MeasureTheory.volume) (MeasureTheory.volume)))) := by
      gcongr
      · have : NeZero p.m := ⟨hm.ne'⟩
        apply multidist_ruzsa_III p.hm (fun _ ↦ hΩ₀) (fun _ ↦ p.X₀) _ (fun _ ↦ p.hmeas)
          (fun _ ↦ p.hprob) _ 0
        · intro _ _
          simpa using .refl p.hmeas.aemeasurable
        intro _; infer_instance
    _ = _ := by
      field_simp
end
section
open MeasureTheory ProbabilityTheory Set
open scoped Pointwise
section
variable {G Ωₒ : Type} [MeasurableFinGroup G] [hΩ₀ : MeasureSpace Ωₒ] {p : multiRefPackage G Ωₒ}
  {Ω : Fin p.m → Type}
  (hΩ : ∀ i, MeasureSpace (Ω i)) {X : ∀ i, Ω i → G} (h_min : multiTauMinimizes p Ω hΩ X)
  (hΩ_prob : ∀ i, IsProbabilityMeasure (hΩ i).volume) (hX_mes : ∀ i, Measurable (X i))
variable {Ω' : Type} {Y : Fin p.m × Fin p.m → Ω' → G}
variable [hΩ' : MeasureSpace Ω'] [hΩ'_prob : IsProbabilityMeasure hΩ'.volume]
  (h_mes : ∀ i j, Measurable (Y (i, j))) (h_indep : iIndepFun Y)
  (hident : ∀ i j, IdentDistrib (Y (i, j)) (X i))
include h_mes h_indep hident h_min hΩ hΩ_prob hX_mes in
set_option maxRecDepth 8000 in
set_option maxHeartbeats 4000000 in
lemma k_eq_zero_fino (hη_eq : p.η = 1 / (30 * p.m ^ 3)) : ((multiDist hΩ X)) = 0 := by
  have _inst0 := @FiniteRange.ofFinite.{0,0}
  have _inst6 := @ProbabilityTheory.finiteSupport_of_finiteRange.{0,0}
  have _inst7 := @MeasureTheory.Measure.pfr_pi_probability.{0,0}
  let hm := p.hm
  let hη := p.hη
  let zero : Fin p.m := ⟨0, by linarith only [hm]⟩
  let δ (w : G) : ℝ :=
    (ProbabilityTheory.mutualInfo (∑ i: Fin p.m, ∑ j, (i:ℤ) • Y (i, j)) (∑ i, ∑ j: Fin p.m, (j:ℤ) • Y (i, j)) (ℙ[|(∑ i, ∑ j, Y (i, j)) ⁻¹' {w}])) + (ProbabilityTheory.mutualInfo (∑ i: Fin p.m, ∑ j, (i:ℤ) • Y (i, j)) (∑ i: Fin p.m, ∑ j: Fin p.m, (-i-j:ℤ) • Y (i, j)) (ℙ[|(∑ i, ∑ j, Y (i, j)) ⁻¹' {w}])) + (ProbabilityTheory.mutualInfo (∑ i, ∑ j: Fin p.m, (j:ℤ) • Y (i, j)) (∑ i: Fin p.m, ∑ j: Fin p.m, (-i-j:ℤ) • Y (i, j)) (ℙ[|(∑ i, ∑ j, Y (i, j)) ⁻¹' {w}]))
  have hδ_int : ∫ w, δ w ∂(Measure.map (∑ i, ∑ j, Y (i, j)) ℙ) ≤ 3*p.m*(4*p.m+1)*p.η*((multiDist hΩ X)) := by
    unfold δ
    rw [integral_add, integral_add] <;> try apply Integrable.of_finite
    simp_rw [←condMutualInfo_eq_integral_mutualInfo]
    calc
      _ ≤ p.m * (4*p.m+1) * p.η * ((multiDist hΩ X)) + p.m * (4*p.m+1) * p.η * ((multiDist hΩ X)) + p.m * (4*p.m+1) * p.η * ((multiDist hΩ X)) := by
        gcongr
        · exact mutual_information_le_t_12 hΩ h_min h_mes h_indep hident
        · exact mutual_information_le_t_13 hΩ h_min h_mes h_indep hident
        exact mutual_information_le_t_23 hΩ h_min h_mes h_indep hident
      _ = _ := by ring
  let : MeasureSpace G := ⟨Measure.map (∑ i, ∑ j, Y (i, j)) ℙ⟩
  have _ : IsProbabilityMeasure (ℙ: Measure G) :=
    (inferInstance : IsProbabilityMeasure (Measure.map (∑ i, ∑ j, Y (i, j)) (ℙ : Measure Ω')))
  let δ' : G → ℝ := fun w ↦ p.m * (2 + p.η / 2) * (δ w) + p.η * ∑ i, (rdist (X i) (∑ i, ∑ j: Fin p.m, (j:ℤ) • Y (i, j)) ℙ (ℙ[|(∑ i, ∑ j, Y (i, j)) ⁻¹' {w}]))
  have main_est {w:G} (hw: ℙ {w} ≠ 0) : ((multiDist hΩ X)) ≤ δ' w := by
    let μ : Measure Ω' := ℙ[|(∑ i, ∑ j, Y (i, j)) ⁻¹' {w}]
    have hμ_prob : IsProbabilityMeasure μ := by
      apply cond_isProbabilityMeasure; convert hw
      symm; apply MeasureTheory.Measure.map_apply (by fun_prop) (MeasurableSet.singleton _)
    obtain ⟨Ω'', hΩ'', U, hΩ''_prob, hU_mes, h_ineq⟩ :=
      @dist_of_U_add_le G inferInstance Ω' ⟨μ⟩ hμ_prob (∑ i: Fin p.m, ∑ j, (i:ℤ) • Y (i, j)) (∑ i, ∑ j: Fin p.m, (j:ℤ) • Y (i, j)) (∑ i: Fin p.m, ∑ j: Fin p.m, (-i-j:ℤ) • Y (i, j)) sum_of_z_eq_zero
      (by fun_prop) (by fun_prop) (by fun_prop) p.m Ω hΩ hΩ_prob X hX_mes (p.η/p.m) (by positivity)
    have h1 : (multiDist (fun _ ↦ hΩ'') (fun i:Fin p.m ↦ U)) ≤ p.m * (rdist U U (MeasureTheory.volume) (MeasureTheory.volume)) := by
      apply multidist_ruzsa_III hm (i₀ := zero) <;> try infer_instance
      · intros; apply IdentDistrib.refl; fun_prop
      fun_prop
    have h2 : ((multiDist hΩ X)) - (multiDist (fun _ ↦ hΩ'') (fun i:Fin p.m ↦ U)) ≤ p.η * ∑ i, (rdist (X i) U (MeasureTheory.volume) (MeasureTheory.volume)) := by
      convert sub_multiDistance_le _ _ h_min _ _ <;> try infer_instance
      all_goals fun_prop
    have h3 : p.m * (rdist U U (MeasureTheory.volume) (MeasureTheory.volume)) + p.η * ∑ i, (rdist (X i) U (MeasureTheory.volume) (MeasureTheory.volume)) ≤
      p.m * (2 + p.η / 2) * (δ w) + p.η * ∑ i, (rdist (X i) (∑ i, ∑ j: Fin p.m, (j:ℤ) • Y (i, j)) ℙ (ℙ[|(∑ i, ∑ j, Y (i, j)) ⁻¹' {w}])) := calc
        _ = p.m * ((rdist U U (MeasureTheory.volume) (MeasureTheory.volume)) + p.η / p.m * ∑ i, (rdist (X i) U (MeasureTheory.volume) (MeasureTheory.volume))) := by field_simp
        _ ≤ p.m * ((2 + p.η / ↑p.m * ↑p.m / 2) * ((ProbabilityTheory.mutualInfo (∑ i: Fin p.m, ∑ j, (i:ℤ) • Y (i, j)) (∑ i, ∑ j: Fin p.m, (j:ℤ) • Y (i, j)) μ) + (ProbabilityTheory.mutualInfo (∑ i: Fin p.m, ∑ j, (i:ℤ) • Y (i, j)) (∑ i: Fin p.m, ∑ j: Fin p.m, (-i-j:ℤ) • Y (i, j)) μ) + (ProbabilityTheory.mutualInfo (∑ i, ∑ j: Fin p.m, (j:ℤ) • Y (i, j)) (∑ i: Fin p.m, ∑ j: Fin p.m, (-i-j:ℤ) • Y (i, j)) μ)) +
              p.η / ↑p.m * ∑ i, (rdist (X i) (∑ i, ∑ j: Fin p.m, (j:ℤ) • Y (i, j)) ℙ μ)) := by gcongr _ * ?_; exact h_ineq
        _ = p.m * ((2 + p.η / p.m * p.m / 2) *
              δ w + p.η / p.m * ∑ i, (rdist (X i) (∑ i, ∑ j: Fin p.m, (j:ℤ) • Y (i, j)) ℙ (ℙ[|(∑ i, ∑ j, Y (i, j)) ⁻¹' {w}]))) := rfl
        _ = _ := by field_simp
    unfold δ'
    linarith only [h1, h2, h3]
  replace main_est : ((multiDist hΩ X)) ≤ ∫ w, δ' w := by
    obtain ⟨w, hwδ, hw⟩ := pigeonhole δ'
    specialize main_est hw; order
  have integ_eq :
      ∫ w, δ' w ≤
        p.m * (2 + p.η / 2) * (3*p.m*(4*p.m+1)*p.η*((multiDist hΩ X))) + p.η * (4 * (p.m^3 - p.m^2)*((multiDist hΩ X))) := by
    unfold δ'
    rw [integral_add, integral_const_mul, integral_const_mul, MeasureTheory.integral_finsetSum] <;>
      try intros; apply Integrable.of_finite
    gcongr
    · exact hδ_int
    convert! sum_of_conditional_distance_le hΩ hΩ_prob hX_mes h_mes h_indep hident with i _
    symm
    exact condRuzsaDist'_eq_integral _ (by fun_prop) (by fun_prop) _ _
  by_contra!
  replace this : ((multiDist hΩ X)) > 0 := by have : ((multiDist hΩ X)) ≥ 0 := multiDist_nonneg _ hΩ_prob _ hX_mes; order
  have h4 :
      1 ≤ p.m * (2 + p.η / 2) * (3 * p.m * (4 * p.m + 1) * p.η) + p.η * (4 * (p.m^3 - p.m^2)) := by
    rw [← mul_le_mul_iff_of_pos_right  this]
    calc
      _ ≤ p.m * (2 + p.η / 2) * (3 * p.m * (4 * p.m + 1) * p.η * ((multiDist hΩ X)))
          + p.η * (4 * (p.m^3 - p.m^2)*((multiDist hΩ X))) := by linarith only [main_est, integ_eq]
      _ = _ := by ring
  have h5 :
      p.m * (2 + p.η / 2) * (3 * p.m * (4 * p.m + 1) * p.η) + p.η * (4 * (p.m^3 - p.m^2)) < 1 := by
    have hM : (2:ℝ) ≤ p.m := by exact_mod_cast hm
    have e0 : 0 < p.η := hη
    have e1 : p.η * (p.m:ℝ)^3 = 1/30 := by rw [hη_eq]; field_simp
    have e2 : p.η * (p.m:ℝ)^2 ≤ 1/60 := by
      have : p.η * (p.m:ℝ)^2 * 2 ≤ p.η * (p.m:ℝ)^2 * p.m := by gcongr
      nlinarith only [this, e1]
    have e3 : p.η ≤ 1/240 := by
      have : p.η * (2:ℝ)^3 ≤ p.η * (p.m:ℝ)^3 := by gcongr
      linarith only [this, e1]
    have e4 : p.η * (p.η * (p.m:ℝ)^2) ≤ 1/240 * (1/60) := by gcongr
    have e5 : p.m * (2 + p.η / 2) * (3 * p.m * (4 * p.m + 1) * p.η) + p.η * (4 * (p.m^3 - p.m^2))
        = 28 * (p.η * (p.m:ℝ)^3) + 2 * (p.η * (p.m:ℝ)^2) + 6 * p.η * (p.η * (p.m:ℝ)^3)
          + 3/2 * (p.η * (p.η * (p.m:ℝ)^2)) := by ring
    rw [e5, e1]
    linarith only [e2, e3, e4]
  order
end
set_option maxRecDepth 8000 in
set_option maxHeartbeats 4000000 in
lemma dist_of_X_U_H_le_fino {G : Type} [AddCommGroup G] [Finite G] [MeasurableSpace G]
    [MeasurableSingletonClass G] {m : ℕ} (hm : m ≥ 2) (htorsion : ∀ x:G, m • x = 0) {Ω : Type}
    [MeasureSpace Ω] [IsProbabilityMeasure (ℙ:Measure Ω)] {X: Ω → G} (hX: Measurable X) :
    ∃ H : AddSubgroup G, ∃ Ω' : Type, ∃ mΩ : MeasureSpace Ω', IsProbabilityMeasure mΩ.volume ∧
      ∃ U : Ω' → G, IsUniform H U ∧ Measurable U ∧ (rdist X U (MeasureTheory.volume) (MeasureTheory.volume)) ≤ (30 * m^3 + 1) * (rdist X X (MeasureTheory.volume) (MeasureTheory.volume)) := by
  have _inst0 := @FiniteRange.ofFinite.{0,0}
  have _inst4 := @ProbabilityTheory.finiteSupport_of_fintype.{0}
  have _inst5 := @MeasureTheory.Measure.pfr_pi_probability.{0,0}
  cases nonempty_fintype G
  let : MeasurableFinGroup G := {
  }
  let p : multiRefPackage G Ω := {
    m := m
    hm := hm
    htorsion := htorsion
    hprob := inferInstance
    X₀ := X
    hmeas := hX
    η := 1 / (30 * m^3)
    hη := by positivity
    hη' := by
      rw [one_div, inv_le_one₀ (by positivity)]; norm_cast; linarith [Nat.pow_le_pow_left hm 3]
  }
  obtain ⟨Ω', mΩ', X', hX'_mes, hΩ'_prob, htau_min⟩ := multiTau_min_exists p
  have hdist : (multiDist mΩ' X') = 0 := by
    let X'' : (q: Fin p.m × Fin p.m) → Ω' q.1 → G := fun q ω ↦ X' q.1 ω
    have := independent_copies'_finiteRange X'' (by fun_prop) (fun q ↦ (mΩ' q.1).volume)
    obtain ⟨Ω'', hΩ'', μ'', Y, hY_prob, hY_indep, hYi⟩ := this
    let : MeasureSpace Ω'' := ⟨μ''⟩
    have hY_mes : ∀ i, Measurable (Y i) := by intro i; specialize hYi i; tauto
    have hY_ident : ∀ i, IdentDistrib (Y i) (X'' i) μ'' ℙ := by intro i; specialize hYi i; tauto
    convert k_eq_zero_fino mΩ' htau_min hΩ'_prob hX'_mes (by fun_prop) hY_indep _ (by rfl)
    intro i j; specialize hY_ident (i,j); simpa
  have hclose : ∃ i, (rdist (X' i) (p.X₀) (MeasureTheory.volume) (MeasureTheory.volume)) ≤ ((1 + p.η)/p.η) * (rdist (p.X₀) (p.X₀) (MeasureTheory.volume) (MeasureTheory.volume)) := by
    by_contra!
    replace : ∑ i:Fin p.m, (1 + p.η) / p.η * (rdist (p.X₀) (p.X₀) (MeasureTheory.volume) (MeasureTheory.volume)) < ∑ i, (rdist (X' i) (p.X₀) (MeasureTheory.volume) (MeasureTheory.volume)) := by
      apply Finset.sum_lt_sum_of_nonempty
      · use ⟨0, by linarith⟩; simp
      simp [this]
    simp only [Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul] at this
    have h' := multiTau_min_sum_le_fino p _ mΩ' hΩ'_prob _ hX'_mes htau_min
    have h'' : ↑p.m * ((1 + p.η) / p.η * (rdist (p.X₀) (p.X₀) (MeasureTheory.volume) (MeasureTheory.volume))) =  (1 + p.η) * ↑p.m * p.η⁻¹ * (rdist (p.X₀) (p.X₀) (MeasureTheory.volume) (MeasureTheory.volume)) := by
      field_simp
    order
  obtain ⟨i, hclose⟩ := hclose
  obtain ⟨H, U, hU_mes, hU_unif, hdist⟩ :=
    multidist_eq_zero hm mΩ' hΩ'_prob _ hdist hX'_mes (inferInstance) i
  replace hclose : (rdist (p.X₀) U (MeasureTheory.volume) (MeasureTheory.volume)) ≤ ((1 + p.η)/p.η) * (rdist (p.X₀) (p.X₀) (MeasureTheory.volume) (MeasureTheory.volume)) := calc
    _ ≤ (rdist (p.X₀) (X' i) (MeasureTheory.volume) (MeasureTheory.volume)) + (rdist (X' i) U (MeasureTheory.volume) (MeasureTheory.volume)) := rdist_triangle hX (by fun_prop) (by fun_prop)
    _ = (rdist (X' i) (p.X₀) (MeasureTheory.volume) (MeasureTheory.volume)) := by simpa [hdist] using rdist_symm
    _ ≤ _ := hclose
  refine ⟨H, Ω' i, mΩ' i, hΩ'_prob i, U, hU_unif, hU_mes, ?_⟩
  convert hclose using 2
  simp [p]; field_simp
end
namespace Bounty.Regular82.Marton
noncomputable section
open Ent MeasureTheory ProbabilityTheory
open scoped Classical
set_option maxRecDepth 8000 in
set_option maxHeartbeats 4000000 in
theorem entropic_bounded_fino {m : ℕ} (hm : 2 ≤ m) : Entropic m (30 * (m:ℝ)^3 + 1) := by
  have _inst0 := @FiniteRange.ofFinite.{0,0}
  have _inst1 := @ProbabilityTheory.finiteSupport_of_finiteRange.{0,0}
  intro G _ _ ht p hp
  letI : MeasurableSpace G := ⊤
  haveI : MeasurableSingletonClass G := ⟨fun _ => trivial⟩
  let μ : Measure G := (pmf hp).toMeasure
  letI : MeasureSpace G := ⟨μ⟩
  haveI : IsProbabilityMeasure (volume : Measure G) := by
    change IsProbabilityMeasure (pmf hp).toMeasure
    infer_instance
  obtain ⟨V, Ω, mΩ, hν, U, hu, hU, h⟩ := dist_of_X_U_H_le_fino hm ht (X := id) measurable_id
  refine ⟨V,?_⟩
  rw [rdist_real, rdist_real] at h
  have hμ : ∀ x : G, ((volume : Measure G).map id).real {x} = p x := by
    intro x
    rw [Measure.map_id]
    exact real_pmf hp x
  simpa only [hμ, real_uniform _ hu hU] using h
theorem ggmt_fino {m : ℕ} (hm : 2 ≤ m) : GGMT m (30 * (m:ℝ)^3 + 1) :=
  gGMT_of_entropic (entropic_bounded_fino hm)
end
end Bounty.Regular82.Marton
#check @Bounty.Regular82.Marton.ggmt_fino
#print axioms Bounty.Regular82.Marton.ggmt_fino
```

ESTADO: PARCIAL — mapa completo de lectura: 39 de 39 lemas y teoremas, más 3 definiciones; además compila `GGMT m (30m³+1)`, sin gate y sin propagar.
