# P1 (libre → compatible) por descomposición L²: la vía queda CERRADA, con exponente
**2026-08-10.** Único ítem pendiente de (TD) tras `TD_salida_b_2026-08-10.md` §7. Se ejecutó la idea
encargada —`w_F = w̄+(w_F−w̄)`, media por Teorema B + fluctuación por C-S— y el veredicto es
**negativo y cuantificado**:
> **La transferencia por L² no puede cerrar P1.** La familia compatible tiene densidad
> `p̄ = Θ(y·m^{−c})` dentro de la libre y todo método de **masa** paga `√p̄` donde la
> normalización trivial paga `p̄`: déficit **`m^{0.578c} ≈ m^{0.30}`** en `c ∈ (0.52,0.53)`. Y **no
> hay margen**: `‖σ‖₂² = |𝔉^{lib}|` **exacto** (`σ_R = ±1`) — la energía ya está *en* el trivial.

Etiquetas: **Probado / Cuenta / Medido (criterio prefijado) / Pendiente**. `codigo/verificar_P1.py`,
datos `resultados_funsearch/verificar_P1.{json,log}` (7 hosts × 2 plantillas, `k=5`, `w=1`).
## 1. La descomposición y sus constantes — **Probado + Medido**
Con `Ĉ_J ∝ Σ_{R∈𝔉^{lib}} w_R σ_R`, `w_R := η_{J₀∪R}` extendido por **cero** fuera de la
compatible (por B0 `η` no depende de `J₀`) y `σ_R = Π_{u∈R}χ_{J'}(u) = ±1`:
```
Σ_R w_R σ_R  =  w̄·Σ_{R∈𝔉^{lib}} σ_R  +  Σ_R (w_R−w̄)σ_R ,   w̄ = (Σ_R w_R)/|𝔉^{lib}| = c₀·p̄
```
* **Media: transfiere limpio (Probado)** — `Σ_{lib}σ_R` es el producto de Krawtchouk del
  **Teorema B**; aporta `(c₀/c₁)C_b ϱ*^g ≤ C_b ϱ*^g` al cociente `R = |Ĉ_J|/Ĉ_J^{tri}`.
* **Constantes medidas, 0 desvío**: `c₁ = E|η| = c₂ = E[η²] = 1.000` en los 7 hosts (`|η_F| = 1`
  en toda la compatible del estrato: `Π_ab = {(0,0),(1,1)}` no aparece) ⟹
  `‖w−w̄‖₂² = |𝔉^{lib}|p̄(1−p̄)` **exacto** y `Q := ‖w−w̄‖₂√|𝔉^{lib}|/Σ_R|w_R| = √((1−p̄)/p̄)`.
* **`w̄` (pregunta 1) — Cuenta CORREGIDA**: `(2y−1)2^{−(y−1)}` es **cota superior, no valor**;
  medido `p̄ = 0.006–0.047` vs `0.117` (`y = k+3 = 8`): **2.5–19× por debajo** (falta el vínculo
  global del Lema Π, `Σπ_u+p_a+p_b = q+1`, y el estrato). Como `2^{−(y−1)} = 2m^{−c}`:
  **`p̄ = Θ(y m^{−c})`, constante < 1** — la corrección va **en contra** (`p̄` ↓ ⟹ `Q` ↑).
## 2. La C-S cruda: el exponente (pregunta 2) — **Cuenta + Medido: NO cierra**
```
fluctuación/trivial ≤ Q = √(c₂/(c₁²p̄)) = p̄^{−½} = Θ(m^{c/2}/√y)
vara: R ≤ ϑ^g, ϑ = 0.94739, g = k−w ≈ y  ⟹  ϑ^y = m^{c·log₂ϑ} = m^{−0.07796c}
déficit = m^{c(½+0.07796)} = m^{0.578c} = m^{0.3005} (c=0.52) … m^{0.3063} (c=0.53)
```
Medido: `Q` = **5.1–11.1** (`G(26..32,½)`), 8.5–9.3 (`spread(30)`), 7.5–13.5 (`minimiz(32)F=10`),
4.1–5.9 (control `twin(28)`) vs `p̄^{−½}` predicho 5.2–12.8 ⟹ **P1-b CUMPLE la identidad** (piso 0:
es algebraica). **P1-d FALLA como estaba predicho**: la tasa por vértice de la cota L² da
**1.42–1.84** — **peor que el trivial (1.0)**, no ya que la vara. Exponente empírico de `Q` en `m`:
**θ = 0.442** (log-log, `G(m,½)`, 4 pts) vs `c/2 = 0.26` asintótico (a `k` fijo no es el régimen
asintótico; signo y orden sí). **El `√w̄` mata la cuenta.**
## 3. ¿Alcanza bajar `‖σ‖₂²` del trivial? (pregunta 3) — **NO, por dos vías**
**(a) Puntual en `J`: margen exactamente cero. Probado.** `σ_R = ±1` ⟹ `‖σ‖₂² = |𝔉^{lib}|`
idénticamente: En-K no aplica, la cota trivial **es** el valor. Cerrar pediría bajarla `m^{0.60}`.
**(b) Agregada sobre `J₀` (donde En-K sí vive): falta `Θ(m^w)`. Probado + Medido.** En la forma
que la cadena consume (`𝒞_w = Σ_{J₀,τ}|Ĉ_J|²`, `TD_reparacion` §4), con `σ_F = χ_{J'}(x_F)`,
`x_F := ⊕_{u∈F}N(u)`, y `J₀ ⊆ F∩F'` ⟹ `x_{F∖J₀}⊕x_{F'∖J₀} = x_{FΔF'}` (sin dependencia de `J₀`):
```
𝒞_w = Σ_τ Σ_{F,F'} η_F η_{F'} Λ_w(F,F') ,  Λ_w = ±K_w(t;ν) ,  ν = |F∩F'| ≤ k ,
t = |supp(x_{FΔF'}) ∩ (F∩F')| .
```
> **Obstrucción.** `1[J₀⊆F]` **restringe** el Krawtchouk a `F∩F'`: la suma sobre `J₀` corre sobre
> `≤ C(k,w)` índices, **no** `C(m,w)`. La En-K de `molienda` §1 (XOR de filas sobre `m` puntos,
> `m^{−w/2}` típico) **no es** la que aparece: la que aparece vive en `O(y)` puntos y cancela a lo
> sumo `|1−2t/ν|^w ≈ y^{−w/2}` = **polylog**.
```
hace falta: Γ* = ϑ^{2g}C(k,w)/C(n,w) = Θ(m^{−0.156c}(y/m)^w)
hay:        Γ  = ⟨|K_w(t;ν)|/C(ν,w)⟩ = Θ(y^{−w/2})
déficit  =  Γ/Γ* = Θ(m^{w+0.156c}/y^{3w/2})  →  m^{1.08}  para w = 1
```
**Medido (P1-f; promedio pesado sobre ≤ 4005 pares/instancia, piso 0.016 relativo — dos órdenes bajo
el efecto):** `Γ/Γ* = 4.85, 4.67 (m=26) · 5.54, 5.49 (28) · 6.16, 5.54 (30) · 6.53, 6.43 (32)` —
**siempre > 1 y creciendo con `m`** (log-log ≈ 1.5, compatible con `Θ(m^w)`). El absoluto `Γ ≈ 0.68`
dice por qué: dos cores de tamaño `k` en `n` se cortan en `ν = 1–2`, y un Krawtchouk sobre 1–2
puntos no cancela nada.

**Lo positivo (criterio prefijado).** El objeto verdadero —no la cota— se midió **exacto** agregado:
`(𝒞_w/𝒞_w^{tri})^{1/2g}` = **0.567–0.759** en los 7 duros contra vara **0.94739**, **piso
0.067–0.183** (rango dinámico), control `twin(28)` **0.869–0.873**. **(TD-η″) agregada CUMPLE 7/7**:
falla el **método**, no el enunciado.
## 4. Diagnóstico y ruta que queda — **Pendiente**
La pérdida es **estructural, no de constantes**: L²/C-S ve la subfamilia compatible sólo por su
**masa** `p̄`, y una desigualdad de masa no distingue `p̄|𝔉^{lib}|` términos alineados de
`√p̄|𝔉^{lib}|` con signo. Se registra **muerta** (tercera de la serie: dicotomía de una escala,
amplificación recursiva del pivote, transferencia L²). Lo que sobrevive: **P1 es exactamente el
condicionamiento CUADRÁTICO que B1 no disuelve** — B1 lo disuelve *dentro* de la compatible
(`e(F)`, firma `= f(q,p_a,p_b)`), pero la **entrada** (`deg_F(u)+1[u∼a]+1[u∼b] ∈ {q,q+1}` ∀`u`)
sigue siendo cuadrática en `F`. La vía que preserva la estructura que Krawtchouk/W1 pide es **no
acotar** el indicador sino **expandirlo** para que el producto sobre `u ∈ F` sobreviva dentro de
`σ_F = Π_u χ_{J'}(u)`: la capa `q`/Ψ-q (TD-DFT), que B1 abarató a `O(1)` polylog.
## 5. Estado
```
Descomposición media+fluctuación; c₁ = c₂ = 1.000     PROBADO+MEDIDO §1; 0 desvío
w̄ = c₀p̄, p̄ = Θ(y m^{−c}); (2y−1)2^{−(y−1)} es COTA   CUENTA CORREG. §1; 0.006–0.047 vs 0.117
C-S cruda: déficit m^{0.578c} = m^{0.30} ⟹ NO cierra  CUENTA+MEDIDO  §2; cota L² 1.42–1.84
‖σ‖₂² = |𝔉^lib| exacto (σ = ±1) ⟹ margen cero         PROBADO        §3(a)
En-K agregada = Krawtchouk sobre F∩F', no sobre m:    PROBADO+MEDIDO §3(b); Γ/Γ* 4.7–6.5, ↑m
  falta Θ(m^w)
(TD-η″) agregada exacta (lo que la cadena consume)    MEDIDO 7/7 ✓   §3; 0.57–0.76 vs 0.947
P1 = condicionam. cuadrático de ENTRADA a la familia  PENDIENTE      §4; vía L² muerta;
  compatible (B1 NO lo disuelve)                                       queda la capa q/Ψ-q
```
