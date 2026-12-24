# Encargo 02 · Tasa: el peso exponencial de `choose_width`

24/12/2026. Autor: frente 02 del enjambre (`claude-fable-5-2`), un solo agente, sin gate. Fuente: `~/howe82`
(existe; sólo lectura, no se editó ni recompiló nada ahí). Rutas relativas a `Conjectures/Erdos/P82/`.

**Respuesta corta.** Sí. `e^T` se puede reemplazar por `(1 + 4000A/δ)^{40000}`, polinomial en `A/δ`, cambiando
**sólo el testigo** de `Support82.choose_sparse` (Part009:1142). El enunciado de ese lema no cambia, así que ningún
lema aguas abajo se rehace. La exponencial no venía del peso: venía de que `choose_sparse` usa `e^{−d} ≤ 1/d` y por
eso elige `α ≍ δ²/A`, cuando alcanza `α ≍ δ/log(A/δ)`. Con ese cambio solo, la lectura candidata del umbral baja de
`exp₇` a `exp₆`.

## Qué queda probado

### 1. Qué cantidad acota `e^T` (leído en la fuente)

`Q = e^T` es el peso de una cota de Markov sobre el grado de un polinomio multilineal. La cadena, leída entera:

- `Transform.regClip_loss` (Part010:996). Para `b, c : J → ℂ` con `‖b_j‖, ‖c_j‖ ≤ 1`, coeficientes `|a_U| ≤ 1`,
  todo `r ∈ ℕ`, todo `Q ≥ 1` y todo `δ' ≥ 0`:
  `‖Σ_U a_U·monomial b c U − regClip b c r δ' a‖ ≤ ∏_j (Q‖c_j‖ + ‖b_j‖) / Q^{r+1} + #{U : |U| ≤ r}·δ'`.
  El primer sumando es la masa de los monomios de grado `> r`: cada uno pesa a lo sumo su término en
  `∏(Q‖c_j‖+‖b_j‖)` dividido por `Q^{r+1}`. `markClip_loss` es lo mismo con `|H| ≤ 3` bloques.
- `Arc.generating_bound` (Part009:704): `∏_j (Q‖c_j‖ + ‖b_j‖) ≤ exp(Q·width q S)`, con
  `width q S = Σ_j |2q_j − 1| + √(|J|·S)` (Part009:934).
- `Arc.Parameters` (Part009:942), campos que consumen `Q`:
  `weight : 1 ≤ Q`, `regular : exp(Q·width q S)/Q^{r+1} + countShort J r·δ' ≤ η'`,
  `marked : exp(Q·width q S)^u/Q^{r+1} + (countShort J r)^u·δ' ≤ η'`.
- `Arc.tune` (Part009:1010) los instancia con `Q = e^T`, `δ' = e^{−X}`, `η' = e^{−X/2}`, `X = δL`, `r = ⌊αL⌋`,
  `u ≤ 3`. Pide (`term_tuning`, Part009:982): `2X ≤ (r+1)T` y `e^T·width ≤ X/4`.
- `Arc.choose_width` (Part009:1793) cumple las dos con `T = 2δ/α` y `width ≤ yL`, `y = δ/(200(e^T+g))`,
  `σ = y²/(8A)`, `η = y/(4A)`. `Arc.sender_estimates` (Part010:1229–1293) es el único consumidor de `regular`, `marked` y
  `weight`; `Q` **no aparece** en la conclusión `SenderEstimates`.

**PROBADO (lectura):** `e^T` no acota ninguna cantidad del grafo. Es un parámetro libre de Chernoff, interno a
`Arc.sender_estimates`; lo único que se le pide es `(r+1)·T ≥ 2X` y `e^T·width ≤ X/4`.

### 2. La cota es ajustada para el `α` del código, y el `α` del código no es ajustado

**PROBADO (Lean, `weight_forced` abajo).** Para todo `Q ≥ 1`, `W ≥ 0`, `c ≥ 0`, `r ∈ ℕ`, `X ∈ ℝ`: si
`exp(QW)/Q^{r+1} + c ≤ e^{−X/2}`, entonces `(r+1)·log Q ≥ X/2`. Con `X = δL` y `r = ⌊αL⌋` da
`T ≥ δL/(2(αL+1)) → δ/(2α)`. El código usa `T = 2δ/α`: ajustado salvo el factor 4. **Dado `α`, la exponencial en
`δ/α` es forzosa** en esta formulación; no hay cota mejor del mismo campo.

**PROBADO (lectura):** el `α` sale de `Support82.choose_sparse` (Part009:1142), único lugar que lo acota por arriba:
`∃ α > 0, ∀ L ≥ 0, ∃ d ≥ 0, 2AL·e^{−d} + 10⌊αL⌋·d ≤ δL/1000`. El código toma `d = 4000A/δ` y acota
`e^{−d} ≤ 1/d` (línea 1150): de ahí `α = δ/(20000d) = δ²/(8·10⁷A)` y `T = 1,6·10⁸·A/δ`. Esa desigualdad tira una
exponencial entera.

**PROBADO (Lean, `choose_sparse_log` abajo; elaborado contra el proyecto compilado, axiomas `propext`,
`Classical.choice`, `Quot.sound`).** Para todo `A > 0`, `δ > 0`: con `d = log(1 + 4000A/δ)` y `α = δ/(20000d)`
vale **el mismo enunciado** de `choose_sparse`, y además `exp(2δ/α) = (1 + 4000A/δ)^{40000}`.
Cuenta: `e^{−d} = δ/(δ+4000A) ≤ δ/(4000A)`, así que `2AL·e^{−d} ≤ δL/2000`; y `10⌊αL⌋d ≤ 10αLd = δL/2000`.

Constantes nuevas, todas explícitas, sin hipótesis extra (`A > 0`, `δ > 0`, igual que el original):

| | código | con el testigo nuevo |
|---|---|---|
| `α` | `δ²/(8·10⁷A)` | `δ/(20000·log(1+4000A/δ))` |
| `T = 2δ/α` | `1,6·10⁸·A/δ` | `40000·log(1+4000A/δ)` |
| `e^T` | `exp(1,6·10⁸·A/δ)` | `(1+4000A/δ)^{40000}` |
| `1/η = 800A(e^T+g)/δ` | exponencial en `A/δ` | polinomial en `A/δ` y `g` |

No se trata de un contraejemplo a la cota del peso (criterio REFUTADO): con `α` fijo la exponencial es real; lo que
sobra es la pequeñez de `α`.

### 3. Lemas aguas abajo: ninguno se rehace

**PROBADO.** `choose_sparse_log` implica literalmente el enunciado de `choose_sparse`. `α` sólo se propaga por
existenciales: `choose_budget` (Part009:1189, `∃ α u`), `ScaleCB.choose` (Part009:1900, `∃ δ α u`),
`Arc.parameter_window` (Part009:1832, `∃ T σ`), `ScaleCB.uniform` (`∃ W η₀`) y `Post.parameters` (Part014:1524,
campos `α`, `W`, `η` de `Post.Parameters`). Ningún enunciado menciona el valor de `α` ni de `T`. Basta cambiar las
líneas 1145–1160 de Part009; el resto compila igual. No recompilé el proyecto con el cambio: lo que elaboré es el
lema nuevo en un archivo aparte que importa `Part009`.

Consumidores cuantitativos, es decir los `∀ᶠ L` que reciben `α`, `T`, `σ` o `η` (leídos uno por uno):

| Dónde | Condición en `L` | Antes | Con el cambio |
|---|---|---|---|
| `choose_budget`, Part009:1195 | `L ≥ 2/α` | `L ≥ poly(1/δ)` | igual, mejor |
| `gap_window` con `σ`, Part009:1775 | `σL ≥ 64(log L)^27` | `L ≳ e^{2T}` | `L ≳ poly(A/δ, g)` |
| `tilt_window` con `η`, Part008:1032 | `(log L)^56 ≥ 6A/η` | `log L ≳ e^{T/56}` | `log L ≳ poly(A/δ, g)` |
| `eventually_sampling` con `η₀ = σ`, Part012:1155 → `far_global_cost` (1068), `far_constants` (912) | `ρ = σ'/M`, `σ' ≍ ξ²σ²/M³`; `rounds`, `budget` (942–961): `L ≳ poly(1/ρ)` | `1/ρ = poly(e^T)` | `poly(A/δ, g)` |
| `envelope` con `ρ`, Part013:21 | `tilt_window`: `(log L)^56 ≥ 6A/ρ` | `log L ≳ poly(e^T)` | `log L ≳ poly(A/δ, g)` |

`sender_range`, `demand_range`, `counts`, `total_uniform` (Part009:1893) no reciben `α`, `T`, `σ` ni `η`.

## Qué no

- **PARCIAL — umbral en `n` con este cambio solo: `exp₆`, como lectura candidata.** Con las alturas de
  `L_contraste.md` (`1/δ`, `g`, `m` = `exp₄(O(j₁))`, `j₁ ≍ C⁵log⁶C`): `1/η` y `1/ρ` pasan de `exp₅` a
  `poly(exp₄) = exp₄(O(j₁))`, y `tilt_window` da `log L ≥ exp₄`, o sea `n ≥ exp₆(O(C⁵ log⁶ C))`. Tasa candidata:
  `F(n) ≥ c·log n·(log₆ n)^{1/5}/(log₇ n)^{6/5}`. Hereda todas las salvedades de `L` y `GATE_L.md`: no es
  corolario de `target`, y no está decidido que ningún `∀ᶠ` sin leer supere el cuello. No verifiqué las alturas
  `exp₄` de `δ`, `g`, `m`; las tomo de `L_contraste.md` y `GATE_L.md`. Sí releí que `g` es `exp₄` y no `exp₅`: en la
  segunda vuelta de `eventually_row_bound` (Part013:397) la tasa `l = capRate ξ σ D` no depende de `δ`
  (Part014:1501), y `choose_depth` (Part008:417) da `j ≍ (C/l)·log(D/δ)`.
- **PARCIAL — hay un segundo cuello en `exp₆` que no pasa por `choose_width`:** `prior_density` (Part013:235)
  pide `(log L)^4 ≥ 8·2^{d+1}·a/δ`, con `2^{d+1} = g` de la segunda vuelta (`prior_depth`, Part013:248). Con
  `g/δ = exp₄` da `log L ≥ exp₄`, `n ≥ exp₆`. `L_tasa_umbrales.md` lo lista («queda en `exp₆`») pero no lo cuenta
  como obstáculo.
- **PARCIAL — combinación con el encargo 01.** Si `tilt_window` pasara a exigir `L^a ≥ 6A/η`, con este cambio
  ese paso quedaría en `n ≥ exp₅`. **Pero `prior_density` sigue en `exp₆`**: su `(log L)^4` viene de la escala
  `K ≤ exp(aL/(log L)^4)` de `Trace.Prepared`, que no es la de `tilt_window`. 01 + 02 dan `exp₅` sólo si además se
  cambia esa escala o se achica `g`. Sin 02, el 01 solo dejaría `L^a ≥ exp₅`, o sea `exp₆`. Por lo mismo, el
  «piso `exp₃` con los tres recortes» de `L_tasa_umbrales.md` es `exp₄` mientras `prior_density` no se toque
  (con `1/ξ = exp₁`: `g, 1/δ = exp₂`, `log L ≥ exp₂`). No leí el encargo 01 resuelto ni decidí si existe.
- **PARCIAL — forma óptima.** El grado 40000 es holgado pero no se puede bajar a `polylog`: `tune` pide
  `countShort J r ≤ e^{δL/1000}`, y si `|J| ≥ cAL` eso fuerza `α·log(cA/α) ≤ δ/1000`, luego
  `T ≥ δ/(2α) ≥ 500·log(A/δ) − O(1)` y `e^T ≥ (A/δ)^{500−o(1)}`. No verifiqué en el código la cota inferior de
  `|J|` (sólo vi la superior, `suite_count`, Part012:1134). La altura de la torre no depende de esto.
- No formalicé ninguna cota sobre el umbral ni la tasa. No hay gate: este informe es de un solo agente.
- No busqué otras apariciones del mismo desperdicio `e^{−d} ≤ 1/d` salvo `far_constants` (Part012:933), donde
  sólo cuesta una potencia (`β ≍ η²`) y no altura.

## Primer paso que falla o falta

Para la pregunta del encargo no falla ninguno. Para la tasa, el primero que falta es el mismo de `GATE_L.md`: leer
los `∀ᶠ` restantes y confirmar que ninguno supera `exp₆`; hoy hay que mirarlos contra un cuello una exponencial más
bajo, y `prior_density` ya está en ese borde.

## Siguiente paso concreto

1. Aplicar el parche a una copia del proyecto (Part009:1145–1160 por el cuerpo de `choose_sparse_log`) y
   recompilar desde Part009; debería pasar sin tocar nada más.
2. Repasar `m_listado.txt` contra `exp₆`: los umbrales que `L` descartó por «no pasan de `exp₇`» pueden ser ahora
   el cuello. Candidatos ya vistos: `prior_density`; los de `total_uniform` con `g` (no leídos acá).
3. Para bajar de `exp₆`: atacar juntos `tilt_window` (encargo 01) y `prior_density`; cualquiera solo no alcanza.

## Controles

**Lean** (archivo aparte, `LEAN_PATH` armado a mano sobre `.lake/build` y `.lake/packages/*` de `~/howe82`, Lean
4.36.0; elabora sin errores; ambos lemas dependen sólo de `propext`, `Classical.choice`, `Quot.sound`):

```lean
import Conjectures.Erdos.P82.Part009

open Real

theorem choose_sparse_log {A δ : ℝ} (hA : 0 < A) (hδ : 0 < δ) :
    ∃ α : ℝ, 0 < α ∧ exp (2*δ/α) = (1 + 4000*A/δ)^(40000:ℕ) ∧ ∀ L : ℝ, 0 ≤ L →
      ∃ d : ℝ, 0 ≤ d ∧ 2 * A * L * exp (-d) + 10 * (⌊α * L⌋₊ : ℝ) * d ≤ δ * L / 1000 := by
  have hx : 0 < 4000*A/δ := by positivity
  have hx1 : 0 < 1 + 4000*A/δ := by linarith
  let d := log (1 + 4000*A/δ)
  have hd : 0 < d := log_pos (by linarith)
  let α := δ / (20000 * d)
  have hα : 0 < α := by unfold α; positivity
  refine ⟨α, hα, ?_, fun L hL => ⟨d, hd.le, ?_⟩⟩
  · have h : 2*δ/α = (40000:ℕ) * d := by unfold α; push_cast; field_simp; ring
    rw [h, exp_nat_mul, exp_log hx1]
  · have hdec : exp (-d) ≤ δ / (4000*A) := by
      rw [exp_neg, exp_log hx1, show δ/(4000*A) = (4000*A/δ)⁻¹ by field_simp]
      exact inv_anti₀ hx (by linarith)
    calc
      _ ≤ 2 * A * L * (δ / (4000*A)) + 10 * (α * L) * d := by
        gcongr
        exact Nat.floor_le (by positivity)
      _ = _ := by
        have he : α * d = δ / 20000 := by unfold α; field_simp
        have he' : A * (δ / (4000*A)) = δ / 4000 := by field_simp
        linear_combination 10 * L * he + 2 * L * he'

theorem weight_forced {Q W X c : ℝ} {r : ℕ} (hQ : 1 ≤ Q) (hW : 0 ≤ W) (hc : 0 ≤ c)
    (h : exp (Q * W) / Q^(r+1) + c ≤ exp (-X/2)) : X/2 ≤ (r+1 : ℕ) * log Q := by
  have hQ0 : 0 < Q := by linarith
  have hp : 0 < Q^(r+1) := by positivity
  have h1 : 1 / Q^(r+1) ≤ exp (-X/2) := by
    have : 1 / Q^(r+1) ≤ exp (Q*W) / Q^(r+1) := by
      gcongr
      exact one_le_exp (by positivity)
    linarith
  have h2 : exp (X/2) ≤ Q^(r+1) := by
    rw [div_le_iff₀ hp] at h1
    have h3 : exp (X/2) * exp (-X/2) = 1 := by rw [← exp_add]; ring_nf; simp
    nlinarith [exp_pos (X/2), exp_pos (-X/2)]
  have h4 := log_le_log (exp_pos _) h2
  rw [log_exp, log_pow] at h4
  exact h4

#print axioms choose_sparse_log
#print axioms weight_forced
```

**Numérico** (segundos, un núcleo; no prueba nada, sólo cubre errores de transcripción): 0 fallas en 64 ternas
`(A, δ, L)`. Para `A = 4`: `δ = 10⁻³` da `T` del código `6,4·10¹¹` contra `6,6·10⁵`; `δ = 10⁻¹²`, `6,4·10²⁰`
contra `1,5·10⁶`.

```python
from math import exp, log, floor
f = 0
for A in (1, 4, 40, 4e3):
    for dl in (1e-1, 1e-3, 1e-6, 1e-12):
        d = log(1 + 4000 * A / dl); al = dl / (20000 * d); T = 2 * dl / al
        for L in (1.0, 37.5, 1e4, 1e9):
            f += not (2*A*L*exp(-d) + 10*floor(al*L)*d <= dl*L/1000*(1+1e-12))
        f += abs(T - 40000*d) > 1e-6*T
        al0 = dl / (20000 * (4000*A/dl)); T0 = 2*dl/al0
        if A == 4: print(f"A={A:<5g} delta={dl:<6g} T_codigo={T0:.3g} T_nuevo={T:.4g} piso_con_alfa_del_codigo={T0/4:.3g}")
print("fallas:", f)
```

## Leído en la fuente / dado por bueno

- **Leído en el Lean:** Part009:669–735, 928–1037, 1112–1203, 1594–1909; Part010:996–1017 y 1236–1293;
  Part008:417–452, 1032–1045, 1187–1191; Part012:912–961, 1068–1165; Part013:21–40, 235–262, 397–410;
  Part014:1498–1552; Part003:619–622, 994–998.
- **Dado por bueno, sin releer:** las alturas `exp₃` de `1/ξ` y `exp₄` de `m`, `1/δ`; el exponente `C⁵log⁶C`; que
  los `∀ᶠ` listados en `L_tasa_umbrales.md` no superan lo que ahí dice.
- **Antecedentes en el repo:** la idea figura sin probar en `L_tasa_umbrales.md` («Dónde se puede recortar», 2) y
  como pendiente en `review/factory/2f665948b081-ola-1-a.md`. No encontré intento previo ni entierro.

ESTADO: PROBADO — `e^T` pasa a `(1+4000A/δ)^{40000}` cambiando sólo el testigo de `choose_sparse` (lema elaborado en Lean, enunciado idéntico, nada aguas abajo se rehace); el umbral `exp₆` que resulta es lectura candidata, con `prior_density` como segundo cuello al mismo nivel.
