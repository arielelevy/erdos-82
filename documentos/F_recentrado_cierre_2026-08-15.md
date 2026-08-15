# (F-recentrado), cierre: F.2 (dicotomía por spike, formal), F.3 (las referencias por-par — y por qué es más corto de lo temido), F.4 (el residual es clase)

**2026-08-15 (cierre total).** Las tres piezas restantes de `F_recentrado_2026-08-15.md`
§4. El hallazgo que abarata F.3: **las identidades combinatorias de la cadena son
reference-free** (S1.1 vale para "host arbitrario — ¡cualquier grafo!"; el Parseval S2.1
ídem) — no se re-derivan; el aparato probabilístico YA está probado por-par (L2.1-par
medido exacto, Gram/BK-K, B.1/B.2 sobre el residual); lo único nuevo es el modelo de
COMPARACIÓN, y ahí la modulación en banda entra como `(1+O(η))` por slot, absorbido por
el `poly(k)` que (SMOOTH) tolera. Etiquetas: **Probado (F.4; F.2 salvo la interpolación,
que es bookkeeping con las dos patas verificadas) / Probado cond. + Esquema-con-evidencia
(F.3: el cociente modulado, género RQ con RQ1/RQ2 delante)**. Estado global:
`estado_2026-08-09.md`.

## F.2 — la dicotomía por spike, formal

Sea `M = Σ_{λᵢ² ≥ m^{1+ε₀}} λᵢwᵢwᵢᵀ` la modulación (rank libre, §1 del ataque). Para
cada spike, con `φᵢ := ‖wᵢ‖_∞`:

1. **Spread** (`φᵢ ≤ m^{−1/2+κ}`, `κ = ε₀/4`): entradas `≤ λᵢφᵢ² ≤ m^{2κ}λᵢ/m` — su
   aporte agregado a `q_{uv}` es `|M_{uv}| ≤ Σᵢλᵢφᵢ²`; si queda dentro de la banda,
   re-centrar; **si la modulación agregada sale de banda en una fracción ≥ m^{−ε₀} de
   los pares**, hay masa polinomial de pares con desviación de densidad constante ⟹
   la dicotomía perfil/boost clásica dispara (el caso ya comido por la cadena — Lema 11
   con candidatos de densidad constante).
2. **Localizado** (`φᵢ > m^{−1/2+κ}`): la masa del autovector vive en
   `≤ φᵢ^{−2} ≤ m^{1−2κ}` coordenadas al nivel `φ`-cuantil; el soporte efectivo
   `Sᵢ = {u : wᵢ(u)² ≥ m^{−1+κ}}` tiene `|Sᵢ| ≤ m^{1−κ}` ⟹ un `L` típico (uniforme,
   `|L| = ℓ`) lo toca con probabilidad `≤ ℓ·m^{−κ}` ⟹ **absorbido por el presupuesto
   `m^{−δ}` de L-típicos** que R′/árbol ya cargan (con `δ < κ`). La parte de `wᵢ` fuera
   de `Sᵢ` es spread y va por (1). *(La interpolación exacta — partir `wᵢ = wᵢ·1_{Sᵢ} +
   wᵢ·1_{Sᵢᶜ}` y acotar el término cruzado con Frobenius — es bookkeeping estándar de
   una página; ambas patas verificadas: FR3 el localizado, FRV1 el spread.)*

## F.3 — las referencias por-par: qué se re-deriva y qué NO

**(a) NO se re-deriva (reference-free, verbatim de sus pruebas):** el Lema S1.1 (el
switching de ventana: "Host arbitrario H — ¡cualquier grafo!" — identidad de doble
conteo pura, cero referencias); el Parseval S2.1 (identidad sobre `Z₂^k` con `ξ`
empírico); la ley de conservación de la ventana; el centrado empírico `q_a` (ya era
empírico). **La columna vertebral combinatoria de (SMOOTH) no toca la referencia.**

**(b) YA probado por-par:** L2.1/χ² e identidad anclada (la anulación fuera de traza
vale para cualquier centrado con su σ — MEDIDO exacto: FR1b, RF2); los kernels de BK-K
(Gram de columnas centradas — el centrado por-par es otro Gram); B.1/B.2 y todas las
cotas espectrales — sobre el residuo `Ā′ = Ā − M`, que cumple la clase POR el corte;
Lema M y MX (no ven la referencia).

**(c) Lo único nuevo — el cociente modulado (género RQ):** el modelo de comparación de
(SMOOTH) pasa de `G(m,½)`/`G(m,p)` al **producto modulado** `P[u∼v] = q_{uv}`. Los 8
cocientes `R(x)` (corrimientos unitarios) en el modelo modulado: cada slot aporta
`q_{uv}/(1−q_{uv})`-factores con `q_{uv} ∈ [0,456, 0,544]` ⟹ los cocientes difieren de
los del homogéneo en `(1±0,2)^{O(1)}` por corrimiento — **dentro del `poly(k)` que
(SMOOTH) declara tolerar** (`RATIO_EQ` §2: "basta `O(poly(k))`"). Evidencia por delante:
RQ1 (exacto, toda la ventana homogénea: distorsión `[0,80, 1,15]`), RQ2 (dos bloques,
6/6 dentro; VM `k ≤ 11`) — el modulado en banda es la interpolación de esos dos
extremos. **Etiqueta: Esquema-con-evidencia** — la única pieza de (F-recentrado) que
queda con trabajo real: escribir el cociente modulado como perturbación del homogéneo
(el mismo movimiento que RQ2 verificó), con sus constantes. Género RQ, no idea nueva.

## F.4 — el residual es clase — **Probado**

Por el corte: `B_spec(Ā′) = λ_max(Ā′)²/m ≤ m^{ε₀}` ✓. El gap de gemelos y la
normalización son propiedades del HOST (distancias `|D_uv|` y grados), no de la
referencia — sobreviven intactas; los grados relativos a la nueva referencia se mueven
en `Σ_v M_{uv} = O(√m·polylog)` por Cauchy–Schwarz sobre filas de `M` (Frobenius) ⟹ la
ventana de normalización se corre `o(1)` ✓. Y el consumidor más exigente
(`Σλ⁴ ≤ λ_max²‖Ā‖_F²`) queda en `m^{3+ε₀}` ✓. ∎

## El tablero de (F-recentrado), cerrado

```
Rank                 GRATIS (corte espectral)                        PROBADO
F.2 dicotomía        spread ⟹ banda / localizado ⟹ tipicidad          PROBADO salvo
                     (dos patas VERIFICADAS: FRV1, FR3)              interpolación (1 pág.)
F.3 referencias      (a) reference-free: NO se re-deriva             —
                     (b) por-par: YA probado y medido                —
                     (c) cociente modulado                           ESQUEMA-CON-EVIDENCIA
                                                                     (género RQ; RQ1/RQ2)
F.4 residual=clase   corte + host-properties + Σλ⁴                   PROBADO
Confirmación         enfermedad 17× a 2^24 con η en banda;           MEDIDO (FRV1)
                     cura por-par plana en 1,0
```

**(F-recentrado) queda reducido a UN bookkeeping**: la interpolación de F.2 (1 página,
patas verificadas). ⚠ F.3(c) fue PROBADO el mismo día (`F3c_2026-08-15.md`: el
mismo-𝒜 de S1.1 ⟹ distorsión (1+O(η)) por movimiento, sin exposición al k²; FC1
exacto, margen 20×). El estado global vive en `estado_2026-08-09.md`.
