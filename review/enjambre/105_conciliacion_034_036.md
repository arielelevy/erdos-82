# Encargo 105 · Conciliación de umbrales, Part034 a Part036

24/12/2026. Un agente (`claude-opus-5-6`), sin subagentes, en dos sesiones (la primera se cortó por límite de uso).
**Sin gate y no ciego:** leí las tablas 32 (`claude-fable-5-2`) y 33 (`claude-opus-5-6`, mi mismo modelo) antes que el
Lean, y también partes de 45, 47 y 48. Fuente: `~/howe82/Conjectures/Erdos/P82/`, sólo lectura, nada recompilado.
Todo es lectura de una prueba: **ninguna altura es un teorema de Lean**.

## 0. Primero lo malo

- **Filas `> exp₄`: ninguna.** En `exp₄`: ninguna.
- **Filas SIN DECIDIR: ninguna.** Las tres que 32 dejó abiertas (Part035:1674, 1935, 1965) quedan en `exp₃` (§3).
- **Máximo del rango: `n ≥ exp₃(O(C³ log⁴ C))`**, en Part035:1674 y 1935, por el factorial de `fixedUnit`.
- **Salvedad de escalas.** `d₁`, `d_q` y `D₀` salen de `.exists` sobre un filtro (Part035:1734, 1753 y 1847). El término
  compilado no los acota. Las alturas valen si se toma en cada caso el umbral explícito que da la prueba del filtro.
- **Salvedad de contexto.** Las alturas suponen el recorte 03 (`τ = σ/2048`). Sin él, `get_blocks` (Part014:1862) toma
  `τ = min(α, σ/16)`, con `α` variable, y las filas con `1/τ` pueden crecer. Eso no lo calculé.

## 1. Conteo

| Archivo | `grep -c` | apariciones (`grep -o`) | 32 | 33 |
|---|---|---|---|---|
| Part034 | 15 | 17 | 15 filas | 17 filas |
| Part035 | 19 | 19 | 19 filas | 19 filas |
| Part036 | 0 | 0 | 0 | 0 |
| Total | **34** | **36** | **34** | **36** |

Las dos coinciden con el `grep`. La diferencia 34/36 es que Part034:52 y Part034:320 traen dos filtros cada una y 33 los
separa. Los números de línea también coinciden, uno por uno.

## 2. Discrepancias

| Clase | Líneas | Cuántas |
|---|---|---|
| Misma altura en las dos tablas | las demás | 19 |
| Hipótesis: 32 pone «no es umbral propio» y 33 le pone la altura de quien la suministra | 034:36, 175, 188, 201; 035:1672, 1673 | 6 |
| Rótulo: 32 pone `≤ exp₃` con la cuenta `exp₂(pol(c))` y 33 pone «3\*» con `exp₂(Θ(C¹¹ log¹² C))` | 034:105, 297; 035:1720, 1746, 1879 | 5 |
| 32 «no instanciada»; 33 «3\*» con los valores del camino | 034:232 | 1 |
| 32 SIN DECIDIR; 33 `exp₃` | 035:1674, 1935, 1965 | 3 |

En ninguna fila un lector pone `≤ exp₄` y el otro más. Decisiones:

- **Hipótesis (6).** No tienen umbral propio; anoto la altura de quien la suministra, verificada en la llamada:
  Part034:15 → 36; Part035:1844 → 034:175, 188 y 201; 035:1878 → 1672; 035:1879 → 1673.
- **Rótulo (5) y 034:232.** La cuenta es la misma (§3, A). Se anota `exp₃` como clase, porque `C¹¹ log¹² C` supera a
  `X = C⁵ log⁶ C` y no entra en `exp₂(O(X))`. El tamaño leído es `exp₂(O(C¹¹ log¹² C))`, muy por debajo de `exp₃(X)`.
- **SIN DECIDIR (3).** Leí `scheduled_eventually` y todos los lemas con filtro que invoca (§3, B): `exp₃`.

## 3. Las cuentas

Tamaños de entrada: `A ≍ C`, `1/σ ≍ C log C`, `1/ρ ≍ C² log C`. Salen de `weights` y `scales` (Part001:1216 y 1293) y de las
llamadas de `exclude` (Part001:1381), `local_splits` (Part014:1148) y `const_split` (`Flat03`:349), que leí. `M = 1102` y el
exponente 87 de `τ = (log L)^{−87}` son absolutos.

### A. Primo fijo: 034:105, 232, 297; 035:1673, 1720, 1746, 1879

`nonbinary_test` (Part033:2046) pide `n > 1`, `L ≥ log q`, `L ≥ 256/σ` y el filtro de `coset_scales` (Part033:1654):
`L ≥ 8`, `L ≥ 8 log(2q)/σ` y `L ≥ −4·log(cos(π/q)/2)·4·4^j`. Ahí `j = ⌈100·C_q·log 8/l⌉`, `C_q = 64q³`,
`l = min(1, σ/(8·R·log q))` y `R = rankRate(C_q, packetB A d_q)`.

1. `eps = 1/(10⁴(C_q+1))` (Part005:603) da `1/α_q ≍ q³`. `residue_scale` (Part033:513) pide `d^{α/2} ≥ pol(q, C)` y
   Part034:102 pide `d^{−α/2} ≤ σ`. Entonces `log d_q ≍ q³ log C`.
2. `R ≍ C_q·A·log d_q ≍ q⁶·C log C`. Con `q ≤ Q ≍ C log C`: `R = O(C⁷ log⁷ C)`.
3. `1/l = O(R·log q/σ) = O(C⁸ log⁹ C)`, y `j = O(C_q/l) = O(C¹¹ log¹² C)`.
4. Como `q ≥ 3`, `cos(π/q)/2 ≥ 1/4`: el logaritmo es a lo sumo `log 4`.

Queda `L ≥ exp(O(C¹¹ log¹² C))`, o sea `n ≥ exp₂(O(C¹¹ log¹² C))`. El máximo sobre los primos `≤ Q` (`eventually_all`) no
lo cambia. En 1879 los otros filtros piden menos: `L ≥ O(b·log(1/ρ)/σ)` con `log b = O(C³ log⁴ C)`, y `−log u(L) ≤ L`, polinomial
en `C` salvo umbrales absolutos. Para 034:232, con `m` y `D` libres, la altura depende de ellos:
`j = O(m³(1 + D log m/σ))`.

### B. `pretrial_eventually`: 035:1674, 1935, 1965

**Tamaño de `H`.** `Div = ∏(2d_i)!` (Part034:481, Part035:1775) y `H = (4b+2s)·Div·b⁵` (Part029:345). Entonces
`log H = (1+o(1))·log Div = exp(O(C³ log⁴ C))`, porque `d_q` y `b` son simples exponenciales. `H` es una doble exponencial.

**Grados en `H`**, salvo factores menores (`b`, `W`, `1/τ`, `1/ρ`, `log L`):

| Cantidad | Definición | Grado |
|---|---|---|
| `J` | `⌈4(A+1)·4096·τ⁻¹·H·(W+1)⌉` | 1 |
| `1/rate` | `1000·J·H/θ` | 2 |
| `R = tailCycles` | `2(⌈(log L)²/rate⌉+1)` | 2 |
| `Y = R·J` | | 3 |
| `K = budget` | `2H/β + √H` | 1 |
| `E = correction` | `⌈K + H·Y⌉` | 4 |
| `1/ε` | `10⁵·J/ρ` | 1 |
| `Q = tagNumber` | `H + ⌈8(H+H³)·2H²(H+1)(100/ε)²/ε⌉` | 9 |
| `F = bank` | `100(4·E·Q·Y + H·Y + 10)` | **16** |

**Todos los filtros de `scheduled_eventually`** (Part029:648), con `k = ⌈AL⌉`:

| Filtro | Pide | Umbral |
|---|---|---|
| `tail_large`, dos veces | `log L ≥ 2⌈2/θ⌉` y `log L ≥ (2/β+2)/θ`, con `θ = ρ/100`, `β = ρ/10` | `n ≥ exp₂(O(C⁴ log² C))` |
| `tail_rows` | `log L ≥ log(2000(A+1))`, `log L ≥ 2` | `L ≥ O(A)` |
| `hl` | `J ≥ 1`, `H ≥ 1` | no agrega |
| `ready_eventually`: `cycles_small` | `16·J/θ ≤ k^{1/100}`, `J·H ≤ k^{99/100}` | `L ≥ H^{100}` |
| `ready_eventually`: `cycles_large` | `(F+1)·J·H ≤ k^{99/100}` | `L ≥ H^{18,2}` |
| `ready_eventually`: `cycles_error` | `10(1+F+H+C)(JH)² ≤ k^{99/50−63/32}` | `L ≥ H^{1778}` |
| **`control_sizes`** | `3F ≤ k^{1/128}`, `Q·Y+2 ≤ k^{1/128}` | **`L ≥ H^{2048}`** y `L ≥ H^{1536}` |
| `message_bound` (Part028:2105) | `2(A+1)·Z·J·log(1+Hk) ≤ k^{1/100}`, `Z = 4096/τ` | `L ≥ H^{100}` |

**La duda de 32 queda resuelta:** `tailCycles`, `correction`, `bank`, `budget` y `triangles` son polinomiales en `H`, `1/ρ` y
`log L`. Ninguna mete una exponencial de `H`.

**Lo que agrega `pretrial_eventually`** (Part030:622): `ReplayBudget`, `L ≥ (4096/τ)·log D`; `probability_budget`,
`log D + 2 log k + log 32 ≤ k^{1/3}`; `control_power`, `k^{1/128} ≥ max(128, 2/ρ, 1/σ)`; y `1/τ ≤ k^{1/128}`. Con
`D = 2·densityCap^H`, `log D` tiene grado 3 en `H`: a lo sumo `L ≥ H⁹`.

**Lo que agregan las filas:** `selection_window` (Part035:293) pide `H + HJ·log(k+1) + HQ ≤ L`, `400H/ε ≤ L` y `8H² ≤ L`:
`L ≥ H^{10}`. `type_priority_cost` pide `L ≥ O(H·log(1/ρ)/σ)`.

**Cierre.** `log L ≥ 2048·log H·(1+o(1)) = exp(O(C³ log⁴ C))`, o sea **`n ≥ exp₃(O(C³ log⁴ C))`**.

- Con `τ = (log L)^{−87}`, `H`, `W` y `1/τ` llevan además potencias absolutas de `x = log L`. La condición pasa a ser
  `x ≥ O(log Div) + p·log x + p`, con `p` absoluto (`p` es enorme, porque `2/α₂ ≈ 7,1·10⁶`). La altura no cambia.
- El término Lean reparte los exponentes a mitades en `Tiny.mul` y `Tiny.add` (Part028:1536 y 1545). La cantidad de
  pasos es fija, así que el 2048 pasa a otro número absoluto. Los `Tiny.pow` y `Tiny.rpow` del camino tienen exponentes
  absolutos (2, 3, 5, ½, 87, 1102, `2/α₂`).
- Para llegar a `exp₄` por acá haría falta `H ≥ exp₃`. Con `d_q` simple exponencial, `∏(2d_q)!` no llega.

### C. Las demás filas, releídas

- 034:15: `log L ≥ (1/σ)^{1/87}`, con `σ` ya dividido por 4: `≤ exp₂`. 034:37: `L ≥ 256/τ`.
- 035:262: `L ≥ 32x`, con `e^y/y² ≥ 2048(A+11)` para `y ≥ x`: `x = O(log A)`. Es en realidad `n ≥ A^{O(1)}`.
- Escalas auxiliares: 034:706 pide `d ≥ C^{O(1)}`; 034:102 y 294, `log d ≍ q³ log C`; 034:52 y 320 (externos),
  `D ≥ C^{O(1)}`; 035:1788 y 1795, `b ≥ max d_q` y `b ≥ pol(Q, 1/ρ)` (`need` es cuadrática, Part029:366).

## 4. Tabla única

«Ambos»: las dos tablas ya daban la misma altura, y mi lectura no la contradice. «105»: la decidí yo con la cuenta del §3.
«H»: hipótesis, con la altura de quien la suministra. `exp₃ᵃ`: `exp₂(O(C¹¹ log¹² C))`, clase `exp₃` por el tamaño del argumento.

| Archivo | Línea | Lema | Variable | Altura en `n` | Camino | Quién |
|---|---|---|---|---|---|---|
| 034 | 15 | `tau_extension` | `L` | `≤ exp₂` | sí | ambos |
| 034 | 36 | `sample_growth`, hip. | `L` | H: `≤ exp₂` | sí | 105 |
| 034 | 37 | `sample_growth` | `n` | `≤ exp₂` | sí | ambos |
| 034 | 52 | `eventual_binary_test` | `D`; `n` | externo: no es umbral en `n`; interno: `≤ exp₂` | sí | ambos |
| 034 | 102 | `eventual_fixed_test` | `d` | no es umbral en `n` | sí | ambos |
| 034 | 105 | `eventual_fixed_test`, interno | `n` | `exp₃ᵃ` | sí | 105 (A) |
| 034 | 175 | `rankRate_tiny`, hip. | `L` | H: `≤ exp₂` | sí | 105 |
| 034 | 188 | `cut_tiny`, hip. | `L` | H: `≤ exp₂` | sí | 105 |
| 034 | 201 | `lengthScale_tiny`, hip. | `L` | H: `≤ exp₂` | sí | 105 |
| 034 | 232 | `nonbinary_obstruction` | `n` | sin instanciar; `exp₃ᵃ` con los valores del camino | **no** (sin usos) | 105 (A) |
| 034 | 294 | `eventual_fixed_bound` | `d` | no es umbral en `n` | sí | ambos |
| 034 | 297 | `eventual_fixed_bound`, interno | `n` | `exp₃ᵃ` | sí | 105 (A) |
| 034 | 320 | `eventual_binary_bound` | `D`; `n` | externo: no es umbral en `n`; interno: `≤ exp₂` | sí | ambos |
| 034 | 706 | `scale_ok_eventually` | `d` | no es umbral en `n` | sí | ambos |
| 034 | 774 | `type_priority_cost` | `n` | `exp₃` | sí | ambos |
| 035 | 233 | `selection_record` | `L` | `exp₃` | sí | ambos |
| 035 | 262 | `selection_poly` | `L` | `≤ exp₂` | sí | ambos |
| 035 | 293 | `selection_window` | `L` | `exp₃` | sí | ambos |
| 035 | 1672 | `direct_for_types`, `hm` | `L` | H: `≤ exp₂` | sí | 105 |
| 035 | 1673 | `direct_for_types`, `hel` | `n` | H: `exp₃ᵃ` | sí | 105 (A) |
| 035 | 1674 | `direct_for_types` | `n` | **`exp₃`** (máximo) | sí | 105 (B) |
| 035 | 1694 | `hD` local | `L` | sin umbral (`of_forall`) | sí | ambos |
| 035 | 1720 | `FixedTest` | `n` | `exp₃ᵃ` | sí | 105 (A) |
| 035 | 1746 | `FixedOK.test` | `n` | `exp₃ᵃ` | sí | 105 (A) |
| 035 | 1788 | `large_binary` | `b` | no es umbral en `n` | sí | ambos |
| 035 | 1795 | `hdom` local | `b` | no es umbral en `n` | sí | ambos |
| 035 | 1830 | `BinaryOK.test` | `n` | `≤ exp₂` | sí | ambos |
| 035 | 1838 | `choose_binary`, `hp` | `b` | H: no es umbral en `n` | sí | ambos |
| 035 | 1840 | `choose_binary` | `L` | `≤ exp₂` | sí | ambos |
| 035 | 1844 | `hft` local | `L` | `≤ exp₂` | sí | ambos |
| 035 | 1878 | `choose_types` | `L` | `≤ exp₂` | sí | ambos |
| 035 | 1879 | `choose_types` | `n` | `exp₃ᵃ` | sí | 105 (A) |
| 035 | 1935 | `direct_strong` | `n` | **`exp₃`** (máximo) | sí | 105 (B) |
| 035 | 1965 | `direct` | `n` | `exp₃` | **no** (sin usos) | 105 (B) |

34 filas: 19 «ambos» y 15 «105». Camino: `target` ← `from_direct` ← `direct_trials` ← `trials_of_single` ← `direct_strong`
(Part036:253 y 262; Part035:2021).

## 5. Informe

**Qué queda probado** (en el sentido del criterio del encargo, o sea por lectura): las 34 filas tienen altura, y ninguna
supera `exp₄` con el recorte 03 y las escalas del §0. El máximo es `exp₃(O(C³ log⁴ C))`.

**Qué no.**
- Los órdenes son cuentas a mano. En Lean no hay ninguna cota explícita del umbral.
- No calculé la altura sin el recorte 03.
- No dice nada de los otros archivos ni prueba la tasa. De Part028 a Part033 y Part005 leí sólo lo citado.
- Los umbrales absolutos (los de `Tiny` con 1102, 87 y `2/α₂`) no cuentan para la altura, pero son enormes para `n₀`.

**Primer paso que falta.** Reemplazar los tres `.exists` de Part035:1734, 1753 y 1847 por escalas explícitas. Sin eso el
término compilado no tiene umbral acotado.

**Siguiente paso concreto.** `M_umbrales.md` (informe 45) ya anota `exp₃` en Part029:654, Part030:404 y 627, y
Part035:1674, 1935 y 1965, tomado del lector b. Agregar ahí esta segunda lectura, que llega al mismo `H^{2048}` que 31 b y
33 b. Las alturas de 45 para Part035 coinciden con las del §4 en las 19 filas; su §2.1 no tenía la cuenta de los filtros.

**Control numérico** (sólo la aritmética de los grados; no prueba órdenes):

```python
import math
l=math.log
J=1; R=J+1; Y=R+J; E=1+Y; e=J; tf=3+2*e; Q=3+tf+e; F=E+Q+Y
print(J,R,Y,E,Q,F, 128*F, 128*(Q+Y), (F+2*(J+1))/(99/50-63/32), 3*(1+max(1+e,2)), 1+Q)
eps=1/(100*100*(64*8+1)); print(2*l(2)/-math.log1p(-eps))
# 1 2 3 4 9 16  2048 1536 1777.8 9 10 ; 7111689.4
```

ESTADO: PROBADO — por lectura, no como teorema de Lean: las 34 filas tienen altura (19 acordadas por los dos lectores y 15 decididas acá con la cuenta), ninguna supera `exp₄` y el máximo es `exp₃`, con el recorte 03 y las escalas explícitas de cada filtro.
