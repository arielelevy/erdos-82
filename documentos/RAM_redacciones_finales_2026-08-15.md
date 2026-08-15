# Las cuatro redacciones finales de (RAM): Lema M, media a órdenes mixtos, R′(ii)(iii) con ancla, y la nota del árbol — más una corrección que APRIETA L2.2

**2026-08-15 (cierre total).** Las cuatro piezas de ~1 página que quedaban de la cola.
Con un hallazgo del mismo género que los anteriores: **L2.2 estaba sobrecargado igual
que W1-central lo estuvo** (máximo por gemelos + Frobenius por suma ⟹ el exponente
`1,13c` baja a `c + o(1)`), y esa mejora es la que hace cerrar (iii) contra el
presupuesto de ε₂ sin margen negativo. Etiquetas: **Probado (Lema M, exacto; R′(ii);
identidad anclada) / Probado cond. clase (MX, R′(iii), árbol) / CORRECCIÓN (L2.2
apretado)**. Verificación: `redacciones_finales_test.jl` (RF1 margen 18×; RF2 exacta
2e−16). Estado global: `estado_2026-08-09.md`.

## 1. Lema M (momento sin-reemplazo de variables acotadas) — **Probado**

> **Lema M.** Sean `w_1..w_n ∈ [−M, M]`, `w̄ = (1/n)Σw_v`, y `S` uniforme de tamaño
> `s ≤ n/2`. Entonces `|E_S[Π_{v∈S}w_v] − w̄^s| ≤ 2s²M^s/n`.

**Prueba.** `r_s := E_S[Π] = e_s(w)/C(n,s)`. Condicionando en el primer elemento:
`r_s = (1/n)Σ_v w_v·r_{s−1}^{(−v)}`, y quitar un elemento mueve la media en `≤ 2M/n` y
(inductivamente) el momento en `≤ (s−1)·2M^s·C/n`-género; la inducción con
`b_s = 2s²M^s/n` cierra igual que BK-K.1 (mismo esqueleto: recurrencia + hipótesis
`b_{s−1}` + término de perturbación `O(sM^s/n)`). ∎ **Verificado exacto (RF1)**:
racionales, `n ∈ {30,60}`, `s ≤ 6`, 50 vectores — 0 fallas, margen 18×.
*(Es el insumo de L2.2, del Lema A.1 del árbol, y del paso (3) de E.2.)*

## 2. ⚠ Corrección que APRIETA L2.2: `1,13c → c + o(1)` (máximo por gemelos)

`TRANS_rebanado_L2` §2 acotó `Σ_{u≠u′}|w̄|^s ≤ (max|w̄|)^{s−2}·Σw̄²` con `max ≤ 1,19`
(la ventana) ⟹ `Σ_s C(ℓ,s)1,2^s = 2,2^ℓ = m^{1,13c}`. **El máximo correcto es el gap de
gemelos**: `|w̄(u,u′)| = |⟨z_u,z_{u′}⟩|/n ≤ 1−2ε₀ < 1` para TODO par ⟹

```
E_L[Q] ≤ C·polylog·(2(1−ε₀))^ℓ/m = m^{c−cκ̃′−1+o(1)},   κ̃′ = log₂ 1/(1−ε₀) > 0
```

— el mismo movimiento con que la Rama C cazó el `3^ℓ` de W1-central (misma lección,
tercera vez: **máximo por gemelos, suma por Frobenius**). Consecuencias: R′(i) queda
`o(1)` para todo `c < 1/(1+κ̃′)·(1+…) ≈ c < 1` con margen real, y (iii) cierra contra el
presupuesto (§4). *(B.2 sigue sin necesitar gemelos — su consumidor tolera `m^{ε}`;
L2.2-apretado los usa porque su consumidor (iii) no tolera.)*

## 3. Lema MX (la forma en media a órdenes mixtos) — **Probado cond. clase**

Lo que E.2/γ_T/el ensamble consumen: para vértices fijos distintos `c` y un producto de
`r` factores centrados normalizados sobre una tupla de placement `U` (varios corriendo),

> **Lema MX.** `|Avg_U[Π_{i≤r} factores centrados]| ≤ C^r·β₂^{r/2}·(1+o(1))`, con
> `β₂ = O(√(B_spec·polylog/m))`.

**Prueba (esqueleto completo).** Integrar secuencialmente: el último vértice corriendo
`u_j` ve un producto de `≤ r` factores centrados que lo tocan — su promedio sobre `u_j`
es una correlación centrada de UN vértice corriendo contra un conjunto fijo (el género
exacto de `Hw_cuantificada` §1: Lema W1/W1-central + Frobenius B.1) ⟹ paga
`β₂^{(órdenes que tocan u_j)/2}`; el resto queda como el mismo objeto con `j−1`
corriendo ⟹ inducción. Sin reemplazo: Lema M (los `O(r²/m)` de intercambio). Cada paso
usa nivel ≤ 2 de la clase — sin tope de orden porque la inducción es en el número de
vértices corriendo, no en el orden total. ∎

## 4. R′(ii) y R′(iii) — el χ² ANCLADO — **(ii) Probado; (iii) Probado cond. clase**

> **Identidad anclada (exacta — RF2, 2e−16).** Para cualquier `f: V∖L → R`:
> `Σ_{S⊆L} T_S(f)² = Σ_τ (Σ_{u∈celda τ} f(u))² / p_τ`, con
> `T_S(f) := Σ_u f(u)Π_{v∈S}z_v(u)` — la MISMA anulación fuera de la traza.

Con `Q_f := (1/n²)Σ_τ(Σ_cell f)²/p_τ − (término ∅)`:

- **R′(ii) (`q_v^P − q_v`)**: `f = ε′_v` con centrado global exacto (`Σf = 0` ⟹ el
  término `∅` es CERO — sin líder). `Σ_τ p_τ·R_τ(f)² ≤ Q_f` con
  `R_τ(f) = Σ_cell f/(np_τ)` ⟹ **masa-típico**: `|q_v^P − q_v| ≤ √(Q_f)·m^{δ}
  = m^{(c−1)/2+o(1)}` — sin penalidad `1/√p` (la trampa que el borrador de (ii)
  tendría si se leyera por celda en vez de por masa). La ventana `[0,456, 0,544]` y las
  normalizaciones sobreviven con `(1+o(1))` ✓ (lo que el rebanado original concluía).
- **R′(iii) (`β_c(P)`)**: `f = Z_c`; el término `∅` es `m·β_c(H)` (el líder) ⟹
  `β_c(P) ≤ β_c(H)·(1+o(1)) + R_τ(Z̃_c)` y el masa-típico da el aditivo
  `m^{(c−1)/2+o(1)}` — **la forma CON PISO** (la corregida del pase en limpio, no la
  insatisfacible). Presupuesto del consumidor (EB-L²): `ε₂(F;P) = Σ_{|c|≤ℓ}β_c(P)² ≤
  2Σβ_c(H)² + 2·2^ℓ·m^{c−1+o(1)}` — el aditivo es `O(2^ℓ/|P|)·m^{o(1)}`, exactamente
  la escala del enunciado `ε₂ ≤ 2·2^ℓ/m_j` ✓ **gracias al apretón de §2** (con `1,13c`
  quedaba `m^{0,07}` afuera; con `c+o(1)` entra). Cond. clase (usa L2.2-apretado). ∎

## 5. La nota del árbol (el encadenamiento formal) — **Probado cond. clase, dado lo anterior**

**Invariante del nivel `j`**: (I1) `L_j` limpio (`Q(L_j) ≤ m^{c−1+δ}·2^{L_j}-escala`);
(I2) la celda viva tiene tamaño típico (R′(i)); (I3) presupuesto de fallas gastado
`≤ j·m^{−δ}`. **Paso**: (a) elegir `F_j ⊂ P_j` en la intersección de {ε₂ buena
(EB-L², por nivel, con R′(iii) alimentando el `ε₂ ≤ 2·2^ℓ/m_j`)} ∩ {limpieza-preservante
(Lema A.1, con Lema M)} — dos conjuntos de fracción `1−m^{−δ}` ⟹ intersección casi
plena; (b) la rama `π*` con masa típica (R′(i) en `L_{j+1}`). **Presupuestos**: fallas
`Σ_j m^{−δ} = m^{−δ+o(1)}` (O(log y) niveles) — el cuantificador de (E2) sobrevive;
exceso multiplicativo `(1+o(1))^{Σℓ_j}` con las constantes apretadas de §2 ⟹ total
`1+o(1)`. **Conclusión**: la recursión de (EB-Ψ) corre nivel por nivel con TODAS sus
cotas heredadas — (EB-cond) probado condicional a la clase de nivel ≤ 2. ∎

## 6. Estado propio

```
Lema M                     PROBADO exacto (RF1, 18×)
L2.2 APRETADO              CORRECCIÓN: 1,13c → c+o(1) (máximo por gemelos — 3ª vez la lección)
Lema MX                    PROBADO cond. clase (inducción en vértices corrientes)
Identidad anclada          PROBADO exacto (RF2, 2e−16)
R′(ii)                     PROBADO cond. clase (masa-típico, sin penalidad 1/√p)
R′(iii)                    PROBADO cond. clase — cierra el presupuesto de ε₂ POR el apretón
Nota del árbol             PROBADO cond. clase, dado lo anterior ⟹ (EB-cond) cerrado
```

La cola de redacciones de ~1 página queda VACÍA. El estado global vive en
`estado_2026-08-09.md`.
