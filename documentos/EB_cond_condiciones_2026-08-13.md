# (EB-cond) condición por condición: la clausura se localiza en UNA, y tiene nombre

**2026-08-13, madrugada.** IT-3 del plan. Continúa `EB_cond_2026-08-13.md` (la reducción a
*clausura del perfil bajo rebanado*): acá se ejecuta la idea I-2 — el perfil es una lista
**finita** de condiciones; se prueba la clausura de cada una o se la reduce, y la dificultad
queda localizada. Etiquetas: **Probado / Reducción / Nombrado**. Estado global:
`estado_2026-08-09.md`.

## 0. Notación

`H` host bajo el perfil, `L ⊂ V` con `|L| = L`, `π* ∈ {0,1}^L`,
`P = {u ∉ L : traza(u,L) = π*}`. La recursión de `EB_Psi` §2 visita las `P` de las trazas
**realizadas** (siempre `π*` = traza de un vértice vivo, así `P ∋` ese vértice).

## 1. (F1) — el tamaño de `P`: **Probado para `gnp`, Reducción bajo el perfil**

**(a) `G(m,½)` — Probado (Chernoff).** Para `L` fijo, los indicadores
`1[traza(u,L) = π*]`, `u ∉ L`, son iid Bernoulli(`2^{−L}`) (las monedas `u–L` son frescas
por vértice). Chernoff: `P[||P| − (m−L)2^{−L}| > t·(m−L)2^{−L}] ≤ 2e^{−t²(m−L)2^{−L}/3}`.
Con `m_j = m·2^{−L_j}` y `L_j ≤ y = c·log₂m`, vale `m_j ≥ m^{1−c} → ∞` ⟹ concentración
`1 ± o(1)` con probabilidad `1 − m^{−ω(1)}`, **uniforme sobre todos los `(L, π*)`** por
unión (hay `≤ m^L 2^L = m^{O(y)} = 2^{O(log²m)}` contra colas `e^{−m^{1−c}/polylog}`). ∎

**(b) Host bajo el perfil — Reducción.** `|P| = Σ_u Π_{v∈L}[monedas]` es una **suma de
correlaciones de orden `L`** del host: exactamente el objeto que `(H_w)` acota. ⟹ (F1)
bajo el perfil **no es una condición nueva**: es `(H_w)` a orden `L`, leída en la
normalización de conteo. Va a la misma bolsa que §2.

## 2. La clausura, condición por condición — **Reducción**

El perfil (post-AKS, `molienda`/`Hw_cuantificada`) es la lista:

| # | condición sobre `H` | restringida a `P`, ¿qué es? | orden |
|---|---|---|---|
| C0 | normalización: `q_v = d_v/m ∈ [½, 0,544]`, grados en `[ηm,(1−η)m]` | `d_v^P = \|N(v)∩P\|` es una suma de correlaciones `v`–`L` ⟹ **codegrees de orden `L+1`** | `L+1` |
| C1 | gap de gemelos `ε₀` (sin A1) | distancias de Hamming **restringidas a `P`**: `\|N(u)ΔN(u')∩P\|` ⟹ correlaciones de orden `L+2` | `L+2` |
| C2 | C1-E-c: codegrees `≈ q²m` con desvío `B̂_σ` | `\|N(u)∩N(u')∩P\|` ⟹ orden `L+2` | `L+2` |
| C3 | `(H_w)`: energía por nivel `β_w ≤ β₂^{w/2}` | `β_w` **calculada dentro de `P`** ⟹ correlaciones de orden `L+w` | `L+w` |

> **Todas las filas son el mismo objeto**: una correlación de orden acotado del host
> original, con el orden **corrido en `L`**. ⟹
>
> **(EB-cond) ⟸ (H_w-cond)**: *la familia `(H_w)` vale con sus constantes en toda
> subpoblación de trazas `P` con `|P| = m·2^{−L}(1±o(1))`, para los órdenes
> `w ≤ L_max + w_max` que la recursión usa.*
>
> Ésta es **la condición única con nombre** que el plan pedía localizar. Y tiene una
> propiedad de **auto-similaridad** que es la forma correcta de probarla: `(H_w)` sobre `P`
> es el mismo enunciado que `(H_w)` sobre `H`, un nivel más abajo — así que la clausura es
> un **punto fijo** de la recursión, no una cadena infinita de condiciones nuevas.

**En el host puro, todas las filas son gratis** (disjunción de aristas, `EB_cond` §3):
las correlaciones de orden `L+w` dentro de `P` son las de `G(|P|,½)` exactas.

## 3. La vía AKS (idea 4 del brainstorm) — **Reducción alternativa, anotada**

Si se prueba que *rebanar un host post-AKS y renormalizar da un host post-AKS* (con
pérdida controlada en `η, ε₀, B̂_σ`), entonces (EB-cond) es la clausura de la
**normalización**, y §2 entero se hereda del teorema AKS aplicado a `H[P ∪ ...]`.
⚠ Obstáculo conocido: AKS entrega un **subgrafo inducido** que puede recortar `P`
adicionalmente; hay que verificar que el recorte compone con la recursión (el `m_j` puede
caer más que `2^{−L}`). Queda como segunda vía, no la principal.

## 4. Lo que queda de IT-3

- ✔ (F1) probado para `gnp`, reducido a `(H_w)` bajo el perfil.
- ✔ Clausura localizada: **(H_w-cond)**, con la auto-similaridad como estrategia de prueba.
- ⏳ La medición (K1)–(K3) de `EB_cond` §6 — corre aparte (`verificar_EB_cond.py`).
- ⏳ La prueba de (H_w-cond): es EL trabajo matemático restante de (EB-Ψ). Nota: es del
  mismo género que la transferencia de P1 ⟹ candidato natural a la (TRANS) de IT-4.
