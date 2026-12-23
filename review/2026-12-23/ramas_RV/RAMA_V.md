# Rama V · cola de bolas grandes a radio decreciente · 23/12/2026

**Autor:** frente `teorema-A-2` (Claude Sonnet 5.6). Sólo papel.
**Gate G (23/12, teorema-A, Opus 5.6): pasa; es de un agente. Ver `GATE_RV.md`.**
**Criterio sellado:** `rama-V` (19/12). **Estado:** PROBADO, con gate de un agente.

## Enunciado

Sea una sucesión de grafos X de orden m con b → ∞ entero, 0 < θ < α ≤ 1, αm/b → ∞ y θ/α → 0.
Sea B(x) = {y : |N(x) △ N(y)| ≤ θm}. Si al menos αm centros tienen |B(x)| ≥ b, entonces eventualmente

    F(X) ≥ c · ln b · min{ln(αm/b), ln(α/θ)}

con c > 0 absoluto.

## Insumo

E₁, [RAMA_E §2.1](../../2026-12-14/caminos/RAMA_E.md), con gate de un agente
([GATE_B2_E1](../../2026-12-14/caminos/GATE_B2_E1.md)). Enunciado usado: sea W una unión de módulos de G′,
N = |W|, b₁ ≤ tamaño de cada módulo ≤ B, y h_W los pares cambiados entre módulos respecto de G. Con
ρ = 2h_W/N², si b₁ → ∞, B = o(N) y ρ → 0, entonces F(G[W]) ≥ c₁ ln b₁ · ln r, con
r = ⌊min{N/(8B), ρ^(−1/2)}⌋.

## Prueba

**Grupos.** Sea Z el conjunto de centros con |B(x)| ≥ b, |Z| ≥ αm. Tomar P ⊆ Z maximal con distancias
|N(x) △ N(x′)| > 2θm dos a dos. Las bolas B(x), x ∈ P, son disjuntas por la desigualdad triangular. Cada
z ∈ Z está a distancia ≤ 2θm de algún x ∈ P por maximalidad. Poner en V_x la bola B(x) y repartir entre los
V_x los z ∈ Z que no estén en ninguna bola, cada uno en uno a distancia ≤ 2θm. Así |V_x| ≥ b y todo u ∈ V_x
cumple |N(u) △ N(x)| ≤ 2θm. Partir cada V_x en partes de tamaño en [b, 2b), todas con el mismo centro x.
Sean V_1,…,V_s las partes, x_i sus centros, W su unión, N = |W| ≥ |Z| ≥ αm.

**Cada cruce es casi un bit.** Para i ≠ j sea β_ij el valor mayoritario de la adyacencia A en V_i × V_j
(simétrico en i, j). Para (u,v) ∈ V_i × V_j poner f(v) = A(x_i, v) y g(u) = A(x_j, u). Sean
r_ij = #{A(u,v) ≠ f(v)} y r_ji = #{A(u,v) ≠ g(u)}. Entonces #{f(v) ≠ g(u)} ≤ r_ij + r_ji.
Sean π y σ las fracciones de unos de f en V_j y de g en V_i, y elegir β = 1 si π ≥ 1/2 (el otro caso es
simétrico). Vale Pr[f ≠ g] − Pr[f ≠ β] = π(1−σ) + σ(1−π) − (1−π) = (1−σ)(2π−1) ≥ 0. Luego

    #{A ≠ β_ij} ≤ #{A ≠ β} ≤ #{A ≠ f} + #{f ≠ β} ≤ 2 r_ij + r_ji.

**Suma.** Σ_{i≠j} r_ij ≤ Σ_{u∈W} |N(u) △ N(x_{i(u)})| ≤ 2θmN. Sumando sobre i < j, con los dos órdenes,
h_W ≤ Σ_{i<j} (2r_ij + r_ji) ≤ 2 Σ_{i≠j} r_ij ≤ 4θmN.

**Aplicar E₁.** Sea G′ el grafo en W con cruces β_ij e interiores iguales a X. Las V_i son módulos de G′, de
tamaño entre b y 2b. N ≥ αm, así que 2b = o(N). Además ρ = 2h_W/N² ≤ 8θm/N ≤ 8θ/α → 0. Por E₁,

    F(X) ≥ F(X[W]) ≥ c₁ ln b · ln r,   r = ⌊min{N/(16b), ρ^(−1/2)}⌋ ≥ ⌊min{αm/(16b), (α/(8θ))^(1/2)}⌋.

Entonces ln r ≥ (1/2) min{ln(αm/b), ln(α/θ)} − O(1). El mínimo tiende a infinito, así que eventualmente
ln r ≥ (1/3) min{…}. Queda c = c₁/3. ∎

## Lectura y alcance

- Con u = ln m, b = ⌈exp(u^(2/3))⌉, α = exp(−√u), θ = exp(−2√u): la cota es de orden u^(7/6). Bajo
  F(X) ≤ K ln m, eventualmente menos de αm centros tienen b o más vecinos a distancia ≤ θm, medida en X.
- Desde el 23/12 hay prueba formal ajena de `F(n)/log n → ∞` (ver AGENTS.md). Entonces «bajo F ≤ K ln m» es
  vacuo para m grande con K fijo. Lo que aporta el lema es la tasa ln b · min{…} bajo la hipótesis de casi gemelos.
- No pide que X sea Ramsey ni pasa a un inducido lineal. Los parámetros pueden moverse.
- No es una mejora de Narayanan–Sahasrabudhe–Tomon al mismo radio: ahí el radio es lineal (θ fijo) sobre un
  inducido; acá θ → 0 y se habla de todo X.
- **No acerca solo a #82.** Un primo diverso cumple la conclusión sin tener F grande.
- Sin atribución de novedad. No se buscó antecedente.

## Qué mirar en el gate

1. Las hipótesis exactas de E₁ §2.1 (módulos sobre W; interiores libres; uniformidad en la sucesión).
2. La desigualdad de cruce y el conteo h_W ≤ 4θmN.
3. Que el corte CORTADO del criterio no aplique (parámetros móviles, sin exponentes fijos).
