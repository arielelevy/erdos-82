# Encargo 12 · Cotejo de citas externas contra las fuentes

**Procedencia.** Un agente (Claude Fable 5.2), solo, sin subagentes, sin consola y sin git. Sin gate. 24/12/2026.
No abrí ningún `GATE*.md`. No revisé las pruebas del repo: sólo que cada teorema citado diga lo que la nota usa.

**Leído del repo:** `review/2026-12-23/H_hipotesis_4_1.md`, `I_hipotesis_4_3.md`, `K_llt_una_copia.md`,
`N_solapamiento_lineal.md` (los cuatro enteros) y `v3_propuesta.tex` l. 55–619 y 775–824 (bibliografía incluida).
De la v3, l. 620–775 no las leí; una búsqueda de `\cite` no encuentra ninguna cita ahí.

**Fuentes leídas, enteras, en los PDF versionados del repo:**

| Fuente | Archivo | Versión |
|---|---|---|
| Barvinok–Hartigan | `documentos/objetivo_2026-11-13/A/pdf/BarvinokHartigan2013_1003.0356.pdf` | arXiv:1003.0356v3, 2/12/2011, 52 pp. |
| Isaev–McKay | `documentos/objetivo_2026-11-13/A/pdf/IsaevMcKay2018_1604.08305.pdf` | arXiv:1604.08305v4, 27/12/2017, 55 pp. |

Las dos son preprints de arXiv. La v3 cita las versiones de revista (RSA 42 (2013) 301–348 y RSA 52 (2018) 617–661).
**No cotejé que la numeración de la revista coincida con la del preprint**; todo lo que sigue vale para el preprint.

**No leídas:** McKay–Wormald 1990 (no hay PDF en el repo y no la abrí en la web: el único lector de páginas disponible
es un subagente, que las reglas excluyen); Hoeffding 1963 y Chernoff (se usan como desigualdades estándar, sin referencia).

K cita a Isaev–McKay por números de línea de `.temp/a/pdf/1604.08305.txt`. Ese archivo no está en la copia del
repo: **los «l. 1570–1608» de K no se pueden verificar**; verifiqué los enunciados contra el PDF.

---

## 1. Barvinok–Hartigan, Teorema 1.4 — usado por H y por la v3 (Apéndice, paso de `eq:homog`)

**Referencia y lugar.** A. Barvinok, J. A. Hartigan, *The number of graphs and a random graph with a given degree
sequence*, arXiv:1003.0356v3, pp. 2–5 (§1.2–1.4) y §2.3, §7.

**Enunciado en la fuente.**
- §1.2. `D = (d₁,…,d_n)` enteros positivos. `z = (ζ_jk)` es la matriz de máxima entropía del politopo `P(D)` de
  matrices simétricas con diagonal nula, entradas en `[0,1]` y sumas de fila `d_j`. `D` es **δ-tame**, con `0 < δ ≤ ½`,
  si `P(D)` es no vacío y `δ ≤ ζ_jk ≤ 1−δ` para todo `j ≠ k`.
- §1.3. `q(t) = ½Σ_{j<k}(ζ_jk − ζ_jk²)(τ_j+τ_k)²`; `f` cúbica y `h` cuártica explícitas; `μ = E f²`, `ν = E h` bajo la
  gaussiana de densidad proporcional a `e^{−q}`.
- **Teorema 1.4.** Fijado `0 < δ < ½`. Sea `D` δ-tame con `Σd_i` par. Sea `Q = (ω_jk)` con `ω_jk = ζ_jk(1−ζ_jk)` para
  `j ≠ k` y `ω_jj = d_j − Σ_k ζ_jk²`. Entonces `Q` es definida positiva y

      2·e^{H(z)} / ((2π)^{n/2} √(det Q)) · exp{−μ/2 + ν}

  aproxima `|G(D)|` con error **relativo** que tiende a 0; con precisión: para todo `0 < ε ≤ ½`, el error relativo es
  a lo sumo `ε` si `n ≥ (1/ε)^{γ(δ)}`, con `γ(δ) > 0` que depende sólo de `δ`.
- Texto que sigue al teorema (p. 4) y Teorema 7.1(2): `γ₁(δ) ≤ exp{−μ/2+ν} ≤ γ₂(δ)`, constantes positivas que dependen
  sólo de `δ`.
- p. 5: el vector de Bernoulli independientes de medias `ζ_jk` da masa `e^{−H(z)}` a cada grafo de `G(D)`.
- §2.3: para la sucesión regular, por simetría `ζ_jk = d/(n−1)`.

**Uso.** `H_hipotesis_4_1.md` l. 19–23; `v3_propuesta.tex` l. 383 y siguientes («used with relative error ½»).
Modelo homogéneo `P_q` en `y` vértices, `q = t/(y−1) ∈ [p₀/2, 1−p₀/2]`; conclusión
`P_q(A_t) ≥ (2πy)^{−(y−1)/2}·γ₁2^y/(2√(πy))` para `y ≥ y₁(p₀)`.

**Hipótesis, una por una.**

| Hipótesis de BH 1.4 | En la nota | ¿Verificada? |
|---|---|---|
| `d_i` enteros positivos | `t ≥ 1` porque `q ≥ p₀/2` e `y` grande | Sí (implícito) |
| `Σd_i` par | «Como `yt` es par» (H l. 22) | Sí |
| Matriz de máxima entropía | Constante `q`, por simetría | Sí; es lo que dice BH §2.3 |
| δ-tame con `δ < ½` fijo | `δ = p₀/2 ≤ ¼`, del rango de `q` | Sí. El rango de `q` pide `y ≥ 1+4/p₀`, que H declara |
| Tamaño mínimo `n ≥ (1/ε)^{γ(δ)}` | `ε = ½`, `y ≥ y₁(p₀) = 2^{γ(p₀/2)}` | Sí |
| Uniformidad | Constantes sólo de `δ`, o sea de `p₀`; vale para todo `t` del rango a la vez | Sí |
| Error relativo, no absoluto | Se usa como factor `≥ ½` | Sí |

**Cuentas rehechas.** Con `ζ ≡ q`: `ω_jk = q(1−q)` y `ω_jj = (y−1)q − (y−1)q² = (y−1)q(1−q)`, así que
`Q = q(1−q)[(y−2)I + J]` y `det Q = (q(1−q))^y (y−2)^{y−1}(2y−2)`: igual a H l. 21. Con `q(1−q) ≤ ¼`,
`(y−2)^{y−1}(2y−2) ≤ 2y^y` y la masa `e^{−H}` por grafo, sale exactamente la cota de H l. 23.

**Observaciones menores, que no cambian el veredicto.**
1. H llama a `q(1−q)[(y−2)I+J]` «la forma cuadrática de BH». Es la matriz `Q` del Teorema 1.4; la forma `q(t)` de
   §1.3 es otro objeto, con otros autovalores. El determinante que se usa es el de `Q`, el correcto.
2. La cota `γ₁(δ) ≤ exp{−μ/2+ν}` **no está dentro del enunciado del Teorema 1.4**: está en el párrafo que lo sigue y
   en el Teorema 7.1(2). H y la v3 la atribuyen al teorema. Conviene citar «Teorema 1.4 y la cota que le sigue».
3. «Error relativo `ε`» no dice respecto de cuál de las dos cantidades. Da un factor `≥ ½` o `≥ 2/3`; H usa `½`, el
   peor de los dos.

**Veredicto: COINCIDE.**

---

## 2. Isaev–McKay, Teorema 4.4 — usado por K §1.4, I l. 23 y la v3 l. 536–561

**Referencia y lugar.** M. Isaev, B. D. McKay, *Complex martingales and asymptotic enumeration*, arXiv:1604.08305v4, §4.2.

**Enunciado en la fuente.** `c₁, c₂, c₃, ε, ρ₁, ρ₂, φ₁, φ₂` reales no negativos, `c₁, ε > 0`. `A` real simétrica
definida positiva `n×n`, `T` real con `TᵀAT = I`. `Ω` medible con `U_n(ρ₁) ⊆ T^{−1}(Ω) ⊆ U_n(ρ₂)`, donde
`U_n(ρ) = {‖x‖_∞ ≤ ρ}`. `f: R^n → C`, `g: R^n → R`, `h: Ω → C` medibles. Se pide:
- (a) `c₁(log n)^{1/2+ε} ≤ ρ₁ ≤ ρ₂`;
- (b) en `T(U_n(ρ₁))`: `2ρ₁‖T‖₁|∂_j f| ≤ φ₁n^{−1/3} ≤ 2/3` para todo `j`, y
  `4ρ₁²‖T‖₁‖T‖_∞‖H(f, T(U_n(ρ₁)))‖_∞ ≤ φ₁n^{−1/3}`, con `H` la matriz de supremos de segundas derivadas;
- (c) en `Ω`, `ℜf ≤ g`; y en `T(U_n(ρ₂))`, o bien (i) `2ρ₂‖T‖₁|∂_j g| ≤ (2φ₂)^{3/2}n^{−1/2}`, o bien (ii) la versión con
  gradiente y hessiana a escala `φ₂n^{−1/3}`;
- (d) `|f(x)|, |g(x)| ≤ n^{c₃}e^{c₂xᵀAx/n}` en todo `R^n`.

Con `X` de densidad `π^{−n/2}|A|^{1/2}e^{−xᵀAx}`, y si `Vf(X)`, `Vg(X)` son finitas y `h` es acotada en `Ω`:

    ∫_Ω e^{−xᵀAx + f + h} dx = (1+K)·π^{n/2}|A|^{−1/2}·e^{E f(X) + ½V f(X)},

    |K| ≤ C·e^{½Var ℑf(X)}·( e^{φ₁³+e^{−ρ₁²/2}} − 1 + (2e^{φ₂³+e^{−ρ₁²/2}} − 2 + sup_Ω|e^h − 1|)·e^{E(g−ℜf) + ½(Var g − Var ℜf)} ),

con `C` que depende sólo de `c₁, c₂, c₃, ε`. `V` es la pseudovarianza `E(Z−EZ)²`, sin módulo. El error es **relativo**.

**Uso.** `K_llt_una_copia.md` l. 107–141 (tabla l. 116–126); `v3_propuesta.tex` l. 536–561; `I_hipotesis_4_3.md` l. 23.
`n = y`, `A = ½Q`, `Ω = {|θ_u| ≤ ρ}` con `ρ = log y/√y`, `f = −iΨ₃ + Q₄`, `g = ℜf = Q₄`, `sup_Ω|h| ≤ C log⁵y/√y`.

**Hipótesis, una por una.**

| Hipótesis | En K / v3 | ¿Verificada en la nota? |
|---|---|---|
| `A` definida positiva, `TᵀAT = I` | `T` del Lema 4.9(d) (sección 4 abajo) | Sí |
| Sándwich de `Ω` | Por Obs. 4.5 (sección 3) | Sí |
| (a) | `ρ₁ ≥ c log y`, `ε = ½`; `ρ₁ ≤ ρ₂` porque `‖T‖_∞‖T^{−1}‖_∞ ≥ 1` | Sí. La cota superior `ρ₁ ≤ C log y`, que (b) necesita, K no la escribe; sale de `ρ₁ ≤ ρ₂` |
| (b) gradiente, en `T(U(ρ₁))` | Región correcta (`⊆ Ω`); `C log³y/√y` | Sí |
| (b) hessiana | `‖H‖_∞ ≤ C√y log y`; `C log³y/√y` | Sí |
| (b) `φ₁n^{−1/3} ≤ 2/3` | `φ₁ = C log³y·y^{−1/6}`, `y ≥ y₁` | Sí. Rehecho: `φ₁y^{−1/3} = C log³y/√y` |
| (c) `ℜf ≤ g` en `Ω` | `g = ℜf` | Sí |
| (c)(i), en `T(U(ρ₂))` | Región correcta: K acota en `U(Cρ) ⊇ T(U(ρ₂))`, más grande que `Ω` | Sí. Rehecho: `(2φ₂)^{3/2}y^{−1/2} = C' log⁴y/y` |
| (d), en todo `R^n` | `|f| ≤ Cy²(|x|³+|x|⁴)`, `xᵀAx/y ≥ (3/8)v_*|x|²`, `c₃ = 3` | Sí |
| `Vf`, `Vg` finitas; `h` acotada | Polinomios; `h` acotada en `Ω` | Sí |
| Derivabilidad de `f`, `g` | Polinomios | Sí (implícito) |

**Conclusión usada contra la fuente.**
- Normalización: `A = ½Q` da covarianza `(2A)^{−1} = Q^{−1}` (IM Teor. 4.2) y prefactor `π^{y/2}det(½Q)^{−1/2}`: igual a K l. 130, 141.
- Exponente `E f + ½V f` con la pseudovarianza: la v3 l. 557 lo escribe `E f + ½E(f−Ef)²`, que es la definición de la fuente.
- Error: con `g = ℜf` el último factor es `e⁰`; con `Var ℑf = Var Ψ₃ = O(1)` el primero es `O(1)`; queda
  `C(φ₁³ + φ₂³ + e^{−ρ₁²/2} + sup|e^h−1|)`, que es K l. 139. Es relativo, como lo usa K.
- Uniformidad: `C` depende sólo de `c₁, c₂, c₃, ε`. Si las cotas de K valen con constantes de `p₀`, la conclusión es
  uniforme en `p₀`. Que valgan uniformemente en `κ` es parte de la prueba de K, no de la cita.
- **Rango de probabilidades:** el Teorema 4.4 es analítico y no pone ninguna condición sobre probabilidades. La
  condición `p_e ∈ [p₀/2, 1−p₀/2]` entra sólo por `v_*` en el Lema 4.9. La restricción δ-tame y `s_max ≤ c₁n^{1/6}`
  son del Teorema 5.2 de IM, que K **no** usa (K l. 113–114 lo dice, y es exacto).

**Observaciones menores.**
1. La fuente llama «constantes» a `ρ₁, ρ₂, φ₁, φ₂`, y K las toma dependientes de `y`. No es un desvío: el enunciado es
   para cada `n`, y los propios autores lo aplican así en la prueba de su Teor. 5.2 (`ρ₁ = a₂^{−1}log n`,
   `φ₁ = O(s_max n^{−1/6}log n)`). Lo que debe ser constante es `c₁, c₂, c₃, ε`, y en K lo son.
2. I l. 23 dice «Teorema 4.4, con dos picos». **El teorema es de un pico.** El factor 2 (K l. 141) y la cola fuera de
   las cajas son argumento propio de K (§1.2–1.3), no de la cita. Para la cola, IM remite a Barvinok–Hartigan
   (IM Lema 5.3 dice que se prueba «por el mismo método» que BH Teor. 8.1); K l. 61 lo describe bien y no depende de eso.

**Veredicto: COINCIDE.**

---

## 3. Isaev–McKay, Observación 4.5 — usada por K l. 118 y la v3 l. 539

**Enunciado en la fuente.** La hipótesis `U_n(ρ₁) ⊆ T^{−1}(Ω) ⊆ U_n(ρ₂)` está implicada por
`U_n(ρ₁‖T‖_∞) ⊆ Ω ⊆ U_n(ρ₂‖T^{−1}‖_∞^{−1})`. No tiene más hipótesis.

**Uso.** `Ω = U(ρ)`, `ρ₁ = ρ/‖T‖_∞`, `ρ₂ = ρ‖T^{−1}‖_∞`. Entonces `ρ₁‖T‖_∞ = ρ` y `ρ₂/‖T^{−1}‖_∞ = ρ`: las dos
inclusiones valen con igualdad. Las cotas `ρ₁ ≥ c log y` y `ρ₂ ≤ C log y` salen de `‖T‖_∞ ≤ Cy^{−1/2}` y
`‖T^{−1}‖_∞ ≤ Cy^{1/2}` (sección 4).

**Veredicto: COINCIDE.**

---

## 4. Isaev–McKay, Lema 4.9 — usado por K §1.1 (l. 40–49), I l. 26–27 y la v3 l. 449

El encargo no lo nombra; lo agrego porque de él salen `T` y las cotas de `Q^{−1}`.

**Enunciado en la fuente.** `D` diagonal real con `d_min > 0`, `d_max`. `A` real simétrica semidefinida positiva con
`‖A−D‖_max ≤ r·d_min/n` y `xᵀAx ≥ γ·x_∥ᵀDx_∥`, para ciertos `1 ≥ γ > 0`, `r > 0`; `n_⊥ = dim ker A`. Entonces:
(b) `‖A_D^{−1}‖_∞ ≤ (r+γ)/(γd_min)` y `‖A_D^{−1} − D^{−1}‖_max ≤ (r+γ)r(1+rn_⊥)/(γ n d_min)`;
(d) existe `T` con `TᵀA_DT = I`, `‖T‖₁, ‖T‖_∞ ≤ (r+γ^{1/2})/(γ^{1/2}d_min^{1/2})` y
`‖T^{−1}‖₁, ‖T^{−1}‖_∞ ≤ ((r+1)(r+γ^{1/2})/γ^{1/2} + rn_⊥)d_max^{1/2}`. Con `ker A = {0}`: `A_D = A`, `x_∥ = x`.
El lema no pide ningún patrón de entradas: vale para el grafo no completo `K_y − E_I`.
**El lema no tiene parte (c)**: las partes son (a), (b), (d).

**Uso y verificación.** K: `A = ½Q`, `D = diag(A)`, `n_⊥ = 0`.

| Hipótesis | En K | ¿Verificada? |
|---|---|---|
| `d_min > 0` | `d_min ≥ ½v_*(y−κ) ≥ (7/16)v_*y` | Sí; usa `κ ≤ c₀y`, hipótesis de K |
| `‖A−D‖_max ≤ r d_min/n` | `‖A−D‖_max ≤ 1/8`, `r = 2/(7v_*)` | Sí. Rehecho: `r·(7/16)v_*y/y = 1/8` |
| `xᵀAx ≥ γxᵀDx` | `xᵀAx ≥ (3/8)v_*y|x|²`, `d_max ≤ y/8`, `γ = 3v_*` | Sí. Rehecho: `3v_*·y/8 = (3/8)v_*y` |
| `γ ≤ 1` | «`γ = 3v_* ≤ 1`» | Sí: `v_* ≤ ¼` |
| `A` semidefinida, núcleo trivial | De la cota inferior de la forma | Sí |

De (b): `‖Q^{−1}‖_∞ ≤ C/y`, diagonal `≤ C/y`, fuera de la diagonal `≤ C/y²` (porque `D^{−1}` es diagonal y
`n·d_min` es de orden `y²`). De (d): `‖T‖₁, ‖T‖_∞ ≤ Cy^{−1/2}` y `‖T^{−1}‖_∞ ≤ Cy^{1/2}`. Son (3) y (4) de K.
K cita «partes (b) y (d)», I cita «(b)»: las dos referencias son exactas. Las constantes dependen de `r` y `γ`, o sea
de `v_*`, o sea de `p₀`: uniforme en `κ ≤ c₀y`. La cota `xᵀAx ≥ (3/8)v_*y|x|²` es de la prueba de K, no de la cita.
IM usa el lema con el mismo patrón en su Lema 5.4 (`‖A−D‖_max ≤ 1/8`).

**Veredicto: COINCIDE.**

---

## 5. McKay–Wormald 1990

**Dónde se usa.** Sólo en `v3_propuesta.tex` l. 157, en una observación y junto a BH: «a lower bound follows from the
enumeration of regular graphs [MW90, BH13]». H, I, K y N no la citan. **Ningún paso de prueba depende de su
enunciado**: el paso se hace con BH 1.4 (sección 1).

**Fuente.** B. D. McKay, N. C. Wormald, European J. Combin. 11 (1990) 565–580, según la bibliografía de la v3.
**No la pude leer**: no está en el repo y no la abrí en la web. No cito su enunciado. Lo único leído en fuente es
indirecto: BH §2.3 afirma, sin prueba («one can show»), que su fórmula equivale a la de McKay–Wormald para grafos
regulares y casi regulares.

**Veredicto: SIN COTEJAR (fuente no leída).** Cita de contexto, no de paso.

---

## 6. Liebenau–Wormald

**No se cita** en H, I, K, N ni en la v3 (búsqueda en los cinco archivos). No hay nada que cotejar. Los PDF están en
`documentos/objetivo_2026-11-13/A/pdf/` y no los abrí.

---

## 7. Otras citas y herramientas de las que depende algún paso

| Herramienta | Dónde | Estado del cotejo |
|---|---|---|
| Hoeffding | I l. 77; K l. 244–245; N l. 44, 67 | **Fuente no abierta.** Con el enunciado estándar (variables independientes en `[0,1]`), la cuenta de I da: `≤ y²/2` sumandos, desvío `δ₁y²/2`, cota `2exp(−2(δ₁y²/2)²/(y²/2)) = 2e^{−δ₁²y²}`, igual a la nota. Las notas no dan referencia |
| Chernoff | N l. 91; v3 l. 347–349 | **Fuente no abierta.** Binomial de media `wn`; sin referencia en las notas |
| Wick / Isserlis | K l. 164; v3 l. 555 | Leído: IM Teor. 4.2 y BH §5.2. Coincide con el uso (gaussiana centrada, covarianza `(2A)^{−1}`) |
| Hadamard, Fischer | K l. 68, 94 | Desigualdades de determinantes para matrices definidas positivas; sin referencia y sin fuente abierta |
| Jensen, Cauchy–Schwarz, concavidad de `log det`, inversión de Fourier | varias | Estándar; sin referencia |
| Lemas 4.8 y 4.9 de la v2 | N; v3 l. 234, 305, 321 | Internos al manuscrito, no son literatura externa: fuera del encargo |
| Borrador de Charroin (`Cha26`) | v3, atribución de prioridad | No es paso de ninguna prueba. No cotejado |

---

## Qué queda probado

Leído en la fuente (preprints de arXiv), con cada hipótesis contrastada contra la nota:
- **Barvinok–Hartigan, Teor. 1.4** dice lo que H l. 19–23 y la v3 usan: sucesión regular con `q ∈ [p₀/2, 1−p₀/2]`
  es δ-tame con `δ = p₀/2`; error relativo `½` para `y ≥ y₁(p₀)`; matriz `Q` y determinante como en H. **Coincide.**
- **Isaev–McKay, Teor. 4.4** dice lo que K §1.4 y la v3 l. 536–561 usan, hipótesis por hipótesis, con las regiones
  correctas en (b) y (c) y error relativo con constante que depende sólo de `c₁, c₂, c₃, ε`. **Coincide.**
- **Isaev–McKay, Obs. 4.5** da el sándwich con `ρ₁ = ρ/‖T‖_∞`, `ρ₂ = ρ‖T^{−1}‖_∞`. **Coincide.**
- **Isaev–McKay, Lema 4.9(b),(d)** da las cotas de `Q^{−1}` y de `T` con los parámetros de K. **Coincide.**
- Liebenau–Wormald no se cita en ninguno de los cinco textos.

Ninguna cita cotejada resultó «no coincide» ni «coincide con una hipótesis sin verificar».

## Qué no

- **McKay–Wormald 1990: no leída.** Es cita de contexto en una observación de la v3.
- **Hoeffding y Chernoff: fuentes no abiertas**; las notas no dan referencia. Rehíce sólo la aritmética de I l. 77.
- Hadamard y Fischer: sin referencia ni fuente abierta.
- No cotejé la numeración de las versiones de revista de BH e IM contra los preprints.
- No verifiqué los números de línea de K (el `.txt` no está en el repo).
- No revisé las pruebas de H, I, K, N: que las cotas que K mete en las hipótesis (por ejemplo
  `xᵀAx ≥ (3/8)v_*y|x|²`, `‖H‖_∞`, `sup|h|`) sean ciertas y uniformes en `κ` queda fuera de este informe.

## Primer paso que falla o falta

Ninguna cita falla. Lo primero que falta es la lectura de McKay–Wormald 1990, que no sostiene ningún paso.
Hay cuatro imprecisiones de redacción, ninguna de contenido:
1. H l. 21: «forma cuadrática de BH» por la matriz `Q` del Teorema 1.4.
2. H l. 22–23 y v3 l. 383: la cota `γ₁(δ) ≤ exp{−μ/2+ν}` está en el texto que sigue al Teor. 1.4 y en el Teor. 7.1(2),
   no en el enunciado del 1.4.
3. I l. 23: «Teorema 4.4, con dos picos»; el teorema es de un pico y el factor 2 es de K.
4. K l. 118–122: (b) usa también `ρ₁ ≤ C log y`, que no está escrito (sale de `ρ₁ ≤ ρ₂`).

## Siguiente paso concreto

1. Abrir McKay–Wormald 1990 (European J. Combin. 11, 565–580) y cotejar su enunciado, o quitar `MW90` de la v3 l. 157
   y dejar sólo `BH13`, que es lo que la prueba usa.
2. En la v3: citar BH como «Theorem 1.4 and the bound following it (see also Theorem 7.1)»; dar referencia para
   Hoeffding y Chernoff; confirmar contra la versión de RSA que «Theorem 1.4», «Theorem 4.4», «Remark 4.5» y
   «Lemma 4.9» conservan esos números.
3. En K: reemplazar los números de línea del `.txt` ausente por número de teorema y página del PDF versionado.

ESTADO: PARCIAL — Barvinok–Hartigan 1.4 e Isaev–McKay 4.4, 4.5 y 4.9 se leyeron en la fuente y coinciden con el uso, pero McKay–Wormald 1990 (cita de contexto, sin paso que dependa de ella) y las referencias de Hoeffding y Chernoff no se pudieron leer.
