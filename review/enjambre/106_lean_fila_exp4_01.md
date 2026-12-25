# Encargo 106 · Lean: la fila `exp₄` número 1 de las tablas de umbrales

24/12/2026. Un agente (Opus 5.6), sin subagentes, en dos sesiones: la primera se cortó por límite de uso.
**Sin gate.** `~/howe82` existe y se usó sólo para leer. Rutas `PartNNN` relativas a `Conjectures/Erdos/P82/`.

## Respuesta corta

- **La fila 1 es `Scale.log_power_large p x`, Part003:994** (995 en las tablas):
  `∀ᶠ L in atTop, x ≤ (log L)^p`, con `p ≠ 0` y `x` real.
- **PROBADO (Lean).** Para todo `p ≠ 0` y todo `x` real vale con `N₀ = ⌈exp(exp(max(x,0)^{1/p}))⌉` y `L = log n`.
  Para `x ≥ 0`, ese `N₀` es exacto entre los `n ≥ 3`.
- **Sí es `exp₄`, pero la altura la pone quien llama.** El lema agrega dos exponenciales a `x`. Si `x = exp₂(X)`, el
  umbral es exactamente `⌈exp₄(X − log p)⌉`. Que `x` llegue a altura 2 en `C` es lectura, no Lean.
- **Baja a `exp₃` sólo si baja `x`.** Afinar este lema no alcanza. El cambio está en la profundidad de
  `Ent.choose_depth` (Part008:417), y ya lo hizo el informe 40, que no tiene gate cerrado.

## Lista de filas `exp₄`

Criterio: la tabla de alguno de los dos lectores le pone altura `exp₄`. Las tablas 28 a 33 no aportan ninguna.

| Nº | Línea en las tablas | Lema | Lectores |
|---|---|---|---|
| **1** | Part003:995 | `log_power_large` | 21 (b); 20 (a) la deja paramétrica: `≤ exp₂` en su rango y `exp₄` por dos llamadas de afuera |
| 2 | Part008:946 | `sender_log_small` | 22 y 23 |
| 3 | Part008:1033 | `tilt_window` | 22 y 23 |
| 4 | Part008:1340 | `pattern_uniform` | 22 y 23 |
| 5 | Part008:1356 | `restoration_uniform` | 22 y 23 |
| 6 | Part009:653 | `total_uniform` | 22 y 23 |
| 7 | Part009:1834 | `parameter_window` | 22 y 23 |
| 8 | Part009:1890 | `uniform` | 22 y 23 |
| 9 | Part009:1904 | `choose`, segunda parte | 22 y 23 |
| 10 | Part013:22 | `envelope` | 24 y 25 |
| 11 | Part013:236 | `prior_density` | 24 y 25 |
| 12 | Part013:249 | `prior_depth` | 24 y 25 |
| 13 | Part013:266 | `prior_moment` | 24 y 25 |
| 14 | Part013:274 | `prior_cost` | 24 y 25 |
| 15 | Part013:399 | `eventually_row_bound` | 24 y 25 |
| 16 | Part013:414 | `eventually_prior_bound` | 24 y 25 |
| 17 | Part014:1526 | `Post.parameters` | 26 y 27 |

- **Afuera, por no tener altura decidida en `exp₄`:** Part001:1371 (los dos la dejan SIN DECIDIR; b dice «al menos
  `exp₄`») y Part003:1718 (a: «sería `exp₄`» con un `ε` que nadie usa). Tampoco entran Part014:1200, 1865, 1931, 1933 y
  Part015:1540, que 27 anota `≤ exp₄` y sólo en el camino original, sin el recorte 03.
- La numeración depende de contar Part003:995. Si se la excluye por paramétrica, la 1 sería Part008:946.

## 1. La cuenta del umbral

**Leído en la fuente.** La prueba filtra por `log L ≥ max(x, 1)` y usa `y ≤ y^p` para `y ≥ 1`. Con `L = log n`, eso es
`n ≥ exp₂(max(x,1))`. La condición necesita sólo `log L ≥ x^{1/p}`, así que Howe pierde la raíz, no una exponencial.

**Las dos llamadas que la llevan a `exp₄`:**

| Llamada | `p` | `x` | Umbral exacto en `n` si `x = exp₂(X)` |
|---|---|---|---|
| Part008:1037, `tilt_window` | 56 | `6A/η` (o `6A/ρ`, desde `envelope`) | `⌈exp₄(X − log 56)⌉`, `log 56 ≈ 4,03` |
| Part013:238, `prior_density` | 4 | `8·2^{d+1}·a/δ` | `⌈exp₄(X − log 4)⌉`, `log 4 ≈ 1,39` |

**De dónde sale la altura 2 de `x`** (lectura mía de las definiciones; PARCIAL):

- `choose_width` (Part009:1799–1802) toma `T = 2δ/α`, `y = δ/(200(e^T+g))` y `η = y/(4A)`. Entonces
  `6A/η = 4800·A²·(e^T+g)/δ`.
- `g = 2^{j+1}` (Part013:401), con `j` de `choose_depth` y `j > (100H/l)·log(4D'/ε)`, donde `D'` es su argumento `D`.
- `l = capRate = min(ξ/8, σ/4096)/(2(D+1)log 2)` (Part014:1501). Si `1/ξ` tiene altura 1, `1/l` también, y `g` tiene
  altura 2.
- **No rehíce:** que `1/ξ` tenga altura 1 (recorte 03), que `e^T` quede en altura 2 (recorte 02) ni la cuenta de `ρ`.
  Los tomo del informe 16, que usa testigos mínimos: el término Lean elige `j` con `exists_nat_gt`, sin cota superior.

## 2. Qué queda probado

Archivo `review/enjambre/_gate106/Fila.lean`, copiado al final. En todos, `p : ℕ` con `p ≠ 0` salvo donde se indica.
`N₀(p,x) = ⌈exp(exp(max(x,0)^{1/p}))⌉` depende sólo de `p` y `x`.

| Teorema | Enunciado |
|---|---|
| `log_power_large_real` | Para `x`, `L` reales: `L ≥ exp(max(x,0)^{1/p})` implica `x ≤ (log L)^p` |
| **`log_power_large_explicit`** | Para todo `x` real existe `N₀ = ⌈exp(exp(max(x,0)^{1/p}))⌉` tal que todo `n ≥ N₀` cumple `x ≤ (log log n)^p` |
| `log_power_large_again` | El enunciado original, con su mismo tipo (`type_of%`), deducido del umbral explícito |
| `threshold_iff` | Si `x ≥ 0` y `L ≥ 1`: `x ≤ (log L)^p` si y sólo si `L ≥ exp(x^{1/p})` |
| `threshold_iff_nat` | Si `x ≥ 0` y `n ≥ 3`: `x ≤ (log log n)^p` si y sólo si `n ≥ N₀(p,x)` |
| `N0_exp2` | Para todo `X` real: `N₀(p, exp₂ X) = ⌈exp₄(X − log p)⌉` |
| `N0_exp1` | Para todo `X` real: `N₀(p, exp X) = ⌈exp₃(X/p)⌉` (no pide `p ≠ 0`) |
| `N0_le_exp4` | Si `x ≤ exp₂ X`: `N₀(p,x) ≤ ⌈exp₄(X − log p)⌉` |
| `exp4_le_of_valid` | Si `x ≥ exp₂ X` y `N ≥ 3` es un umbral válido, entonces `N ≥ ⌈exp₄(X − log p)⌉` |
| `N0_le_exp3` | Si `x ≤ exp X`: `N₀(p,x) ≤ ⌈exp₃(X/p)⌉` (no pide `p ≠ 0`) |
| `N0_large_power` | Si `x ≤ exp₂ X` y `p ≥ exp X`: `N₀(p,x) ≤ ⌈exp₃(1)⌉`, absoluto |

## 3. ¿Se puede bajar a `exp₃`?

**Dentro del lema, no, con `p` fijo.** PROBADO: por `exp4_le_of_valid`, con `x ≥ exp₂ X` ningún umbral válido es menor que
`⌈exp₄(X − log p)⌉`. Cambiar `max(x,1)` por la raíz, o 56 y 4 por otros exponentes fijos, sólo corre `X` en `log p`.

**Cambiando lo que entra, sí.** Hay dos perillas:

1. **Bajar `x` de altura 2 a altura 1.** Es la que recomiendo. PROBADO: `x ≤ exp X` da `⌈exp₃(X/p)⌉`. La definición a
   cambiar es la profundidad `d` de `choose_depth`, hoy `≍ (H/l)·log(D/δ)`. El informe 40 la reemplaza por
   `≍ H·log(D/(lδ))`: `2^{d+1}` pasa a ser polinomial en `D/(lδ)`. Dice que compila y llega al teorema final, y que con
   eso las dos llamadas quedan en `exp₃`, por lectura. **No lo verifiqué**; su gate (169) figura recién arrancado en mi copia.
2. **Hacer crecer `p` con `C`.** PROBADO: basta `p ≥ exp X`, es decir `p ≥ log x`, y el umbral queda absoluto. Pero `p`
   no es libre: en `tilt_window` es `80 − 24`, los exponentes de `tol` y `senders` (Part003:619 y 622). El informe 01
   muestra que el precio pasa a los umbrales en `b`, y la cabecera de `AGENTS.md` anota que ese recorte «no baja nada
   sumado a los otros». No rehíce esa parte.

## Qué no

- **ABIERTO en Lean:** una cota de `6A/η`, `6A/ρ` y `8·2^{d+1}a/δ` en función de `C`. Los testigos salen de `∃` sin tamaño.
- La cota inferior habla de este lema. No es cota inferior para la prueba completa ni para `F(n)`.
- Nada de esto cambia la lectura candidata de la tasa ni decide que ningún otro `∀ᶠ` supere `exp₄`.

## Primer paso que falta

`choose_depth` no exporta cota superior de `j`. Sin ella no se puede escribir `N₀(56, 6A/η)` como función de `C`. El
informe 50 ya compiló una versión con testigo acotado (`choose_depth_explicit`); falta propagarla.

## Siguiente paso concreto

Cerrar el gate de 40. Si pasa, llevar su cota de `2^{d+1}` por `choose_width` hasta `6A/η ≤ exp(poly(D/σ))` y aplicar
`N0_le_exp3 56`: eso convertiría en teorema el `exp₃` de la llamada de `parameter_window`.

## Compilación

`bash review/factory/enjambre-vm-2026-12-23/lean_suelto.sh review/enjambre/_gate106/Fila.lean`

- Dos corridas del mismo archivo, una por sesión: código de salida 0, sin errores ni avisos.
- En las dos, los once `#print axioms` dan `propext`, `Classical.choice` y `Quot.sound`.
- El archivo no contiene `sorry`, `axiom` ni `native_decide` (`grep`).

```lean
import Conjectures.Erdos.P82.Part036

/-! Encargo 106: umbral explícito de `Scale.log_power_large` (Part003:994). -/
set_option maxRecDepth 8000
namespace Fila106
open Real Filter
noncomputable section

/-- Umbral en `L`: `exp (x₊^(1/p))`. -/
def L0 (p : ℕ) (x : ℝ) : ℝ := exp ((max x 0) ^ ((1:ℝ)/p))
/-- Umbral en `n`, con `L = log n`. -/
def N0 (p : ℕ) (x : ℝ) : ℕ := ⌈exp (L0 p x)⌉₊

theorem root_pow {p : ℕ} (hp : p ≠ 0) {y : ℝ} (hy : 0 ≤ y) :
    (y ^ ((1:ℝ)/p)) ^ p = y := by
  rw [one_div]; exact Real.rpow_inv_natCast_pow hy hp

/-- Forma puntual en `L` real. -/
theorem log_power_large_real {p : ℕ} (hp : p ≠ 0) {x L : ℝ} (h : L0 p x ≤ L) :
    x ≤ log L ^ p := by
  have hL : 0 < L := (exp_pos _).trans_le h
  have hr : (max x 0) ^ ((1:ℝ)/p) ≤ log L := (Real.le_log_iff_exp_le hL).mpr h
  calc x ≤ max x 0 := le_max_left _ _
    _ = ((max x 0) ^ ((1:ℝ)/p)) ^ p := (root_pow hp (le_max_right _ _)).symm
    _ ≤ _ := pow_le_pow_left₀ (rpow_nonneg (le_max_right _ _) _) hr p

/-- Versión con `N₀` natural explícito, `L = log n`. -/
theorem log_power_large_explicit (p : ℕ) (hp : p ≠ 0) (x : ℝ) :
    ∃ N₀ : ℕ, N₀ = ⌈exp (exp ((max x 0) ^ ((1:ℝ)/p)))⌉₊ ∧
      ∀ n : ℕ, N₀ ≤ n → x ≤ log (log n) ^ p := by
  refine ⟨N0 p x, rfl, fun n hn => log_power_large_real hp ?_⟩
  have h1 : exp (L0 p x) ≤ (n:ℝ) := (Nat.le_ceil _).trans (by exact_mod_cast hn)
  exact (Real.le_log_iff_exp_le ((exp_pos _).trans_le h1)).mpr h1

/-- Mismo tipo que el original, desde el umbral explícito. -/
theorem log_power_large_again : type_of% @Bounty.Regular82.Scale.log_power_large :=
  fun p hp x => (eventually_ge_atTop (L0 p x)).mono fun _ h => log_power_large_real hp h

/-- El umbral es exacto en `L ≥ 1`. -/
theorem threshold_iff {p : ℕ} (hp : p ≠ 0) {x L : ℝ} (hx : 0 ≤ x) (hL : 1 ≤ L) :
    x ≤ log L ^ p ↔ L0 p x ≤ L := by
  refine ⟨fun h => ?_, log_power_large_real hp⟩
  have he : 0 ≤ log L := Real.log_nonneg hL
  apply (Real.le_log_iff_exp_le (by linarith)).mp
  rw [max_eq_left hx]
  exact (pow_le_pow_iff_left₀ (rpow_nonneg hx _) he hp).mp ((root_pow hp hx).le.trans h)

/-- El umbral es exacto en `n ≥ 3`. -/
theorem threshold_iff_nat {p : ℕ} (hp : p ≠ 0) {x : ℝ} (hx : 0 ≤ x) {n : ℕ} (hn : 3 ≤ n) :
    x ≤ log (log n) ^ p ↔ N0 p x ≤ n := by
  have hn' : (3:ℝ) ≤ n := by exact_mod_cast hn
  have h0 : (0:ℝ) < n := by linarith
  have h1 : 1 ≤ log (n:ℝ) :=
    (Real.le_log_iff_exp_le h0).mpr (by linarith [Real.exp_one_lt_d9])
  rw [threshold_iff hp hx h1, Real.le_log_iff_exp_le h0, N0, Nat.ceil_le]

/-- Si `x = exp₂ X`, el umbral es exactamente `⌈exp₄ (X - log p)⌉`. -/
theorem N0_exp2 {p : ℕ} (hp : p ≠ 0) (X : ℝ) :
    N0 p (exp (exp X)) = ⌈exp (exp (exp (exp (X - log p))))⌉₊ := by
  have hp' : (0:ℝ) < p := by exact_mod_cast Nat.pos_of_ne_zero hp
  unfold N0 L0
  rw [max_eq_left (exp_pos _).le, ← Real.exp_mul, Real.exp_sub, Real.exp_log hp', mul_one_div]

/-- Si `x = exp X`, el umbral es exactamente `⌈exp₃ (X / p)⌉`. -/
theorem N0_exp1 (p : ℕ) (X : ℝ) :
    N0 p (exp X) = ⌈exp (exp (exp (X / p)))⌉₊ := by
  unfold N0 L0
  rw [max_eq_left (exp_pos _).le, ← Real.exp_mul, mul_one_div]

theorem N0_mono (p : ℕ) {x y : ℝ} (h : x ≤ y) : N0 p x ≤ N0 p y := by
  unfold N0 L0
  exact Nat.ceil_mono (exp_le_exp.mpr (exp_le_exp.mpr
    (rpow_le_rpow (le_max_right _ _) (max_le_max_right 0 h) (by positivity))))

/-- Cota superior de altura cuatro. -/
theorem N0_le_exp4 {p : ℕ} (hp : p ≠ 0) {x X : ℝ} (h : x ≤ exp (exp X)) :
    N0 p x ≤ ⌈exp (exp (exp (exp (X - log p))))⌉₊ := (N0_mono p h).trans (N0_exp2 hp X).le

/-- Cota inferior de altura cuatro: ningún umbral válido es menor. -/
theorem exp4_le_of_valid {p : ℕ} (hp : p ≠ 0) {x X : ℝ} (h : exp (exp X) ≤ x) {N : ℕ}
    (hN : 3 ≤ N) (hv : ∀ n : ℕ, N ≤ n → x ≤ log (log n) ^ p) :
    ⌈exp (exp (exp (exp (X - log p))))⌉₊ ≤ N :=
  (N0_exp2 hp X).ge.trans ((N0_mono p h).trans
    ((threshold_iff_nat hp ((exp_pos _).le.trans h) hN).mp (hv N le_rfl)))

/-- Con `x ≤ exp X`, alcanza altura tres. -/
theorem N0_le_exp3 (p : ℕ) {x X : ℝ} (h : x ≤ exp X) :
    N0 p x ≤ ⌈exp (exp (exp (X / p)))⌉₊ := (N0_mono p h).trans (N0_exp1 p X).le

/-- Con `p ≥ exp X` y `x ≤ exp₂ X`, el umbral es a lo sumo `⌈exp₃ 1⌉`. -/
theorem N0_large_power {p : ℕ} (hp : p ≠ 0) {x X : ℝ} (h : x ≤ exp (exp X))
    (hpX : exp X ≤ p) : N0 p x ≤ ⌈exp (exp (exp 1))⌉₊ := by
  have hp' : (0:ℝ) < p := by exact_mod_cast Nat.pos_of_ne_zero hp
  refine (N0_le_exp3 p h).trans (Nat.ceil_mono ?_)
  exact exp_le_exp.mpr (exp_le_exp.mpr (exp_le_exp.mpr ((div_le_one hp').mpr hpX)))

end
end Fila106

#print axioms Fila106.log_power_large_real
#print axioms Fila106.log_power_large_explicit
#print axioms Fila106.log_power_large_again
#print axioms Fila106.threshold_iff
#print axioms Fila106.threshold_iff_nat
#print axioms Fila106.N0_exp2
#print axioms Fila106.N0_exp1
#print axioms Fila106.N0_le_exp4
#print axioms Fila106.exp4_le_of_valid
#print axioms Fila106.N0_le_exp3
#print axioms Fila106.N0_large_power
```

ESTADO: PROBADO — `log_power_large` vale desde `N₀ = ⌈exp(exp(max(x,0)^{1/p}))⌉`, exacto para `x ≥ 0` y `n ≥ 3`, compilado con los tres axiomas habituales; que la fila sea `exp₄` en `C` depende de la lectura de la altura de `x`.
