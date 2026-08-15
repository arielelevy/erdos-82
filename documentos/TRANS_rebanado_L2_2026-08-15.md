# La reparación L² del rebanado: el sublático es un χ² de trazas, el promedio lo paga B.2, y el cuantificador que sale es el de (E2)

**2026-08-15.** La reparación del hallazgo PL1 (`integracion_RAM_2026-08-15.md`: la
hipótesis por-instancia del rebanado era insatisfacible a orden ≥ 3 y sus series
divergen para `c > 0,467`). Dos sorpresas de la redacción: **(a)** la C-S plana sobre el
sublático TAMBIÉN diverge (`m^{2,13c−1}`, mismo punto de quiebre — el remedio no es
mejor desigualdad sino mejor OBJETO); **(b)** el objeto correcto es exacto y limpio: el
Parseval del sublático **es el estadístico χ² de equidistribución de trazas**, su
promedio sobre `L` lo acota el conteo Frobenius de B.2, y la conclusión sale con el
cuantificador `todos salvo m^{−δ}` — el de (E2), que es lo que la recursión consume.
Etiquetas: **Probado (L2.1, exacto) / Probado condicional a la clase nivel ≤ 2 (L2.2 y
Teorema R′(i)) / Esquema fuerte (R′(ii)(iii), mismos instrumentos con ancla) /
Señalizado (elección oblivious de pivotes)**. Verificación: `rebanado_l2_test.jl`
(PL2/PL3/PL4, todo OK). Estado global: `estado_2026-08-09.md`.

## 1. Lema L2.1 (la identidad χ² del sublático) — **Probado, exacto**

Setting del rebanado (`L`, `π*`, `μ_v`, `z_v(u) = (1[u∼v]−q_v)/σ_v`). Para
`T_S := Σ_{u∉L} Π_{v∈S} z_v(u)`:

> **Lema L2.1.** Con `N_τ := #{u : traza(u,L) = τ}` y `p_τ := Π_v (q_v ó 1−q_v` según
> el bit de `τ)`:
> ```
> Σ_{S⊆L} T_S²  =  Σ_{u,u′} Π_{v∈L} (1 + z_v(u)z_v(u′))  =  Σ_τ N_τ² / p_τ .
> ```

**Prueba.** Primera igualdad: `Σ_{S⊆L}Π_{v∈S}(z_vz_v′) = Π_{v∈L}(1+z_vz_v′)` (binomio).
Segunda: si `u,u′` difieren en `v`, `1 + z_v(1)z_v(0) = 1 − μ(1−μ)/σ² = 0` **exacto**;
si coinciden, `1 + z_v(x)² = 1/P[x]` — el producto es `1[misma traza]/p_τ`. ∎

**Verificado (PL2)**: error relativo `≤ 6·10⁻¹⁴` (gnp 1024, `ℓ = 6, 8, 10`). ⟹ con
`Q(L) := (1/n²)Σ_τ N_τ²/p_τ − 1` (`n = m−ℓ`), la desviación de la celda `π*` es
`R_{π*} = N_{π*}/(n·p_{π*}) − 1` y **`Σ_τ p_τ R_τ² ≤ Q`** — χ² clásico.

## 2. Lema L2.2 (el promedio sobre `L`) — **Probado condicional a la clase**

> **Lema L2.2.** Bajo la clase de nivel ≤ 2 (`B_spec`, normalización):
> `E_L[Q(L)] ≤ C·polylog·(2,19)^ℓ/m` — para `ℓ ≤ y = c·log₂m`: `≤ m^{1,13c−1}·polylog`.

**Prueba.** `E_L[Q] = Σ_{s≥1} C(ℓ,s)·E_S[(T_S/n)²]` con `S` uniforme de tamaño `s`.
`E_S[(T_S)²] = Σ_{u,u′} E_S[Π_{v∈S} w_v]`, `w_v := z_v(u)z_v(u′)`, `|w_v| ≤ 1,193`
(ventana `[0,456, 0,544]`). El momento de muestreo sin reemplazo (género BK-K.1 para
variables acotadas): `|E_S[Πw]| ≤ |w̄|^s·C^s + O(s²/m)·1,2^s` con `w̄ = p₁/m`,
`p₁ = ⟨z_u, z_{u′}⟩` (entrada del Gram normalizado). Frobenius (Lema B.1, versión `z`):
`Σ_{u≠u′}(p₁/m)² ≤ ‖Z‖²/m·polylog = O(B_spec·polylog)/1`. Sumando (diagonal
`m·1,2^s`, cruzados `1,2^{s−2}·B·m·polylog`, error `s²·1,2^s·m`):
`E_S[(T_S/n)²] ≤ C·s²·1,2^s·polylog/m`, y `Σ_s C(ℓ,s)·1,2^s = (2,2)^ℓ`. ∎
**Medido (PL3)**: `Q·m/2^ℓ = 0,91 / 1,00 / 0,96` — la constante es ≈ 1: la cota es
ajustada salvo el `1,2^s` (holgura de ventana).

## 3. Teorema R′ (el rebanado, reparado) — **(i) Probado condicional a la clase**

> **Teorema R′(i).** Para todos salvo `m^{−δ}` de los `L` (uniforme, `|L| = ℓ ≤ y`) y,
> dentro de cada uno, todas salvo `m^{−δ}` (en masa `p_τ`) de las trazas `π*`:
> ```
> | |P| / (n·Πμ)  −  1 |  ≤  m^{(1,13c−1)/2 + δ + o(1)}  =  o(1)     para c < 0,88 .
> ```
> — el tamaño de TODAS las poblaciones que la recursión visita, salvo una fracción
> `m^{−δ}`, es el predicho: **exactamente el cuantificador de (E2)**.

**Prueba.** Markov sobre `L` con L2.2 (`Q ≤ m^{1,13c−1+δ}` salvo `m^{−δ}` de los `L`),
luego Markov en masa sobre las celdas con `Σ_τ p_τ R_τ² ≤ Q` (L2.1). ∎

**(ii) y (iii) — Esquema fuerte, mismos instrumentos.** La base dentro de `P`
(`q_v^P − q_v`) y las correlaciones dentro de `P` (`β_c(P)`) son los mismos cocientes
con el estadístico anclado (`T_{S∪{v}}`, `T_{S∪c}` — el ancla agrega factores acotados
al conteo de L2.2 y una normalización por `|P|` que (i) ya controla). La re-derivación
es el calco de (i) con el ancla; queda como redacción con los mismos dos lemas.

## 4. Qué se pierde y qué hay que chequear — **Señalizado**

- **Se pierde el "determinista para todo `(L,π*)`, sin unión"** (§2(iv) del original) —
  era el punto de venta y con el piso real es insalvable en esa forma. La forma típica
  es la que la arquitectura consume ((E2)/(EB): "todos salvo `m^{−δ}`").
- **⟹ requisito nuevo, explícito**: las elecciones de `L` (los pivotes de la recursión)
  deben ser **oblivious/típicas** — si un paso eligiera pivotes adaptativamente contra
  las celdas malas, la fracción `m^{−δ}` no protege. Chequear la estructura de elección
  de (EB-Ψ)/(TRANS) es el ítem que sigue del pase en limpio.
- La cadena de instrumentos quedó notablemente uniforme: **todo el lado probabilístico
  de (RAM) descansa ahora en Frobenius/`B_spec`** (B.1/B.2 para (H̄), L2.2 para el
  rebanado, BK-K para los kernels) — un solo parámetro de host, como el estado venía
  anunciando desde `Hw_cuantificada` §4.

## 5. Estado propio

```
L2.1 (χ² del sublático)         PROBADO exacto (PL2: 1e−14)
L2.2 (promedio sobre L)         PROBADO cond. clase nivel ≤ 2 (Frobenius B.1 + BK-K.1
                                acotadas; PL3: constante ≈ 1)
R′(i) (tamaños de población)    PROBADO cond. clase — cuantificador (E2), c < 0,88
R′(ii)(iii) (base y correlac.)  ESQUEMA FUERTE (calco de (i) con ancla)
Elección oblivious de pivotes   SEÑALIZADO — próximo ítem del pase en limpio
```

`TRANS_rebanado` original queda como referencia del setting y de (iv)-histórico; su
contenido operativo vive acá. El estado global vive en `estado_2026-08-09.md`.
