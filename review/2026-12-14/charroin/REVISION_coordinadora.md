# Revisión independiente de la coordinadora · borrador Charroin v0.1 · 14/12/2026

Autora: coordinadora de Teorema (sesión 2ea66f36, claude-opus-5-5). **Sin gate.** Lectura parcial, sin ejecutar nada
del repositorio externo. Esta nota no se le mostró al frente (01a276af, gpt-6.3-astra) para no condicionarlo; se pasa
a `review/2026-12-14/charroin/` cuando el frente entregue.

## Fuentes

- Borrador: commit `78491047e88514d6b1db773ca35cff3bef85abe3` (13/12/2026 22:42 UTC, único commit del repo).
  `paper/main.tex` sha256 `fa52b39661159aab8670f78c97fc97d85c964349e321e2677b90394fa34ed8e7`;
  `paper.pdf` sha256 `4fd07827363cb765872978a7ccbbf88117a530f7bf0586eb1445e7a678222063`, blob `5e662ad7…`.
  Cito por número de línea de `main.tex` (el PDF es su compilado).
- v2: `regular_induced_typebased.tex` del tarball `erdos82_arxiv_v2.tar.gz` (sha256 `88aa5a95…`).
- Isaev–McKay 2018, arXiv:1604.08305, PDF del repo, Teorema 4.4 (pp. 26–27), Obs. 4.5, Lema 4.9 (p. 33).

## 1. Texto contra texto

- **Hip. 4.1.** El enunciado «verbatim» del borrador (`eq:hyp41_verbatim`, l. 76–80) coincide con v2 `hyp:llt`
  (l. 502–511): `c, C` dependen sólo de `p₀`, a.a.s. sobre tipos, todo `S ⊆ B`, `t` el menor entero `≥ μ̄_S` con `ty`
  par. El Teorema 1.2(1) da más: asintótica de dos lados para todo `t` con `|t − μ̄_S| ≤ δ₁y`, determinista en `x`,
  con `w = O(y^{-1/2})`. En la escala de la v2 (`w = n^{-1/4}`, `y = n^{1/2−ε}`) vale `yw² → 0`: cubre.
- **Hip. 4.3.** Coincide con v2 `hyp:cor` (l. 526–533), con `A_S` de cualquier grado y `κ ∈ [2, y/√log n]`. El
  Teorema 1.2(2) da `exp(0,52κ³/y² + C₁κ²/y² + C₂κ²w²)` hasta `κ ≤ 0,25y`; con `κ ≤ y/√log n` y `yw² = O(1)` eso es
  `≤ Cκ²/y`. La implicación es correcta **si** vale 1.2(2).
- **Citas a la v2.** Def. 1.2, Conj. 1.3, Teor. 1.4 y Lema 4.8 apuntan bien. «Remark 4.10» (l. 125 y 509) no: en la
  v2 la 4.10 es «Asymptotic character»; el corte `κ ≤ y/√log n` se discute en la Observación 4.4 (`rem:corstatus`).
  Menor.

## 2. Isaev–McKay, Teorema 4.4, hipótesis por hipótesis (Prop. `im_thm44`, l. 315–360)

Transcripción del original: (a) `c₁(log n)^{1/2+ε} ≤ ρ₁ ≤ ρ₂`; (b) en `T(U_n(ρ₁))`,
`2ρ₁‖T‖₁|f_j| ≤ φ₁n^{-1/3} ≤ 2/3` y `4ρ₁²‖T‖₁‖T‖_∞‖H(f)‖_∞ ≤ φ₁n^{-1/3}`; (c) `Re f ≤ g` en `Ω` y, en
`T(U_n(ρ₂))`, (i) `2ρ₂‖T‖₁|g_j| ≤ (2φ₂)^{3/2}n^{-1/2}` o (ii); (d) `|f|,|g| ≤ n^{c₃}e^{c₂xᵀAx/n}` en todo `ℝⁿ`.
Error: `|K| ≤ C e^{½Var Im f}(e^{φ₁³+e^{−ρ₁²/2}} − 1 + (2e^{φ₂³+e^{−ρ₁²/2}} − 2 + sup|e^h − 1|)e^{E(g−Re f)+½(Var g−Var Re f)})`.

El borrador usa la forma correcta de cada una: `ρ₁, ρ₂ = Θ(log y)` vía Obs. 4.5 y Lema 4.9(d); `φ₁ =
O((log y)³y^{-1/6})`, `φ₂ = O((log y)^{8/3}y^{-1/3})` (rama (c)(i)); `g = Re f`, así que el factor de (c) vale 1;
`Var Im f = E Ψ₃² = O(1)`. Las órdenes de `f_j`, `H(f)` y `g_j` en la caja `ρ_box = log y/√y` las rehíce y dan lo
mismo. La covarianza `(2A_IM)^{-1} = Ã_S^{-1}` coincide con la densidad del original. **No encontré brecha en la
aplicación del 4.4 a una copia.** No verifiqué las constantes de (d) ni la de Lema 4.9(d) con `r, γ` explícitos.

## 3. Resto de la §2 (una copia)

- Lema `banach_tilt` (l. 232–281): la identidad de inclinación sobre grafos `t`-regulares es exacta; la cota PL es
  correcta por convexidad fuerte (`eq:strong_convex_lb`, que verifiqué). Correcto en lo leído.
- Desarrollo de `ln ψ_p` y la cota `|R₅| < 0,008|z|⁵`: rehíce el análisis en `|w| = 2` (`|cosh((iw+a)/2)|² ≥
  cos²1`). Correcto.
- Cola en el toro (l. 361–438): la identidad de suma de cosenos `eq:cos_sum_exact` es exacta (la rehíce); las tres
  regiones cubren `T^y ∖ (Ω₀ ∪ Ω_π)`. **Observación de alcance:** en la región C, `(1−ε_in)^{-y/2} =
  y^{≈8,3/ṽ²_min}` contra la ganancia `e^{ṽ(log y)²/25}`; con `ṽ_min ≥ 0,109` (p₀ = 0,25) eso exige `log y` del orden
  de `10⁵`. Es asintótico correcto, pero el `y₀ ∈ {4,5,6}` del Teorema 1.2(1) es sólo la absorción final, no el rango
  donde vale la asintótica. Menor, de redacción.

## 4. Dos copias (§3), revisado sólo en estructura

- Cuatro picos (Lema `4peak`): correcto; no hay otros modos planos mientras `A, B' ≠ ∅` (el modo antisimétrico en `I`
  paga en las aristas `I–A`, `I–B'`).
- El prewhitener 2×2 es necesario y está bien motivado (`(A₁₂)_{u,y+u} = Θ(κ)`).
- Heurística independiente del término principal: condicionar a `A_S` reduce la varianza del grado en `S'` de cada
  vértice de `I` en `≈ κ²v/y`, lo que da `∏_{u∈I}(1−κ²/y²)^{-1/2} ≈ e^{κ³/(2y²)}`: **coincide con el `κ³/(2y²)` del
  borrador** y es mucho menor que el `e^{Cκ²/y}` que la v2 conjeturaba.
### 4bis. §3.2–3.3 línea por línea (segunda pasada, antes de leer el informe del frente; sólo vi su resumen)

**Probado y rehecho por mí:**
- Factorización de Schur (`eq:det_ratio_exact`, l. 600): identidad estándar; `C_I = P_I B_I Q_Iᵀ` con `B_I = A_I(P̃|_I)`
  es el bloque cruzado correcto (una arista de `E_I` entra en `θ_u+θ_v+ψ_u+ψ_v`).
- Autovalores homogéneos (l. 700–712): `(A^hom)^{-1} = (y−2)^{-1}(I − J/(2(y−1)))`; en el subespacio de suma cero de
  `I`, `(κ−2)/(y−2)`; en `𝟙_I`, `(κ−1)(2y−2−κ)/((y−1)(y−2)) ≤ x(2−x)` (exacto: 0 fallas, `8 ≤ y < 400`).
  `−½ln(1−u) ≤ 0,5163u` en `u ≤ 1/16` da el `0,52κ³/y²`. `(1−x²(2−x)²)(1+4x²+8x⁴) ≥ 1` en `[0,¼]` da `e^{2x²}` (exacto).
- Monotonía de Loewner para `λ_i(M_j)` y log-mayorización de Weyl con `t ↦ −ln(1−e^t)` convexa creciente: válido.
- Paso 1 (l. 620–632): residuo `|r_{1,u}| ≤ 2(κ−1)Lw`, `‖δη‖₂` por coercividad, cota por concavidad de `ln det`; la
  cuenta `16 + 2 = 18` cierra con la holgura `18,2`.
- Cumulantes (l. 766–783): rehíce `v_AI = 1 + (1−x²)^{-1}` y `v_II = 4/(1+x)` (bloque 2×2 `[[1,x],[x,1]]·vy`). La forma
  cerrada de `ΔE[Q₄]` coincide con la suma por bloques, y la descomposición final es coherente con la `ΔE[Ψ₃²]`
  que da el borrador (aritmética exacta, 16 puntos `(p,x)`). **La fórmula de `ΔE[Ψ₃²]` misma sale del script SymPy:
  no la rederivé.** No importa para 4.3 ni para 1.3: ahí sólo se usa que el exceso sea `O(1)` uniforme, lo que da la
  escala de Wick sola.
- Suma en `(t₁,t₂)` (l. 812–915): la estructura es correcta. El cociente es un promedio de `ratio(t₁,t₂)` con pesos
  producto `P₁(t₁)P₂(t₂)`; con `Σ_eff = σ̃²[[1,ρ'],[ρ',1]]`, `σ̃² = σ²/(1−ρ'²)`, la normalización del modo cero da
  `(1−ρ'²)^{-1/2}(1−ρ²)^{-1/2} ≈ 1/(1−ρ²)`, que es lo que el borrador usa (l. 862–865). El «cancela idénticamente» de
  la Prop. `2d_poisson` vale para `R_dir`, no para la suma real; el residuo es `≤ e^{0,07x²}` y está contado.
  AM-GM `26,14κ²Lw/y ≤ 0,70L²κ²w² + 244κ²/y²`: correcto. Colas: bulk `|Δ| ≤ √(30 log y)` con `σ² ≤ ½`
  da `y^{-30}`; Hoeffding en extremos, correcto.

**Uniformidad en `κ ∈ [2, y/4]` y dependencia en `v₀`:** cada término queda acotado por `κ³/y²`, `x²`, `κ²w²` o
`κ²Lw/y`, con constantes explícitas en `v₀`: `C₁ = 3 + 330/v₀ + 1,2·C_Θ(p₀)`, `C₂ = 3L²/v₀`. Los errores relativos
`1+o(1)` sobre términos de tamaño `Θ(y)` (`κ²w²` y `κ³/y²` a `κ` lineal) se absorben en la holgura de la constante
(`2 → 2,05`, `2,95 → 3`), no como `o(1)` aditivo: es legítimo. `C_Θ(p₀)` es finito para todo `p₀ > 0`; la fórmula
cerrada `C_Θ(v₀,2)` sólo vale para `p₀ ≥ 0,06`.

**Afirmado sin mostrar (pendiente, no heurística):**
1. La verificación de las hipótesis (a)–(d) de IM 4.4 para **dos copias** (l. 538) se declara «idéntica» sin rehacer
   las cotas de gradiente y hessiano con los términos de `E_I`. Las órdenes deberían ser las mismas, pero no está
   escrito.
2. La cola en `T^{2y}` (regiones A/B/C para dos copias, l. 540–547) es un esbozo con constantes; la región A usa sólo
   `E₁`, lo que está bien, pero la B depende de `λ_min(A_{12,IM}(S_rem)) ≥ 0,24ṽy`, que no rehíce.
3. El régimen moderado usa el LLT de dos copias en todo `Ω_deg` (`|Δ| ≤ δ₁y`) con error uniforme; se afirma.
4. Las constantes `O_{p₀}(·)` del Lema `convex_coupling` (l. 572–590) no son explícitas; se absorben en las holguras.

**Sin brecha encontrada** en lo que rehíce. El riesgo que queda está en los puntos 1–3, que son verificaciones
técnicas del mismo tipo que las de una copia, no ideas nuevas.

## 5. De 1.2 a `Ω(√n)` (§4)

- Lema `halfspace_cos` (l. 960–984): lo rehíce; correcto.
- Prop. `range3_2step` (l. 986–1040): condicionar a `G[S]`, luego a `E(I,B')`, y usar `|ψ| ≤ e^{−v(1−cos)}` más la
  simetría `θ ↦ θ + π𝟙`: correcto. Es elemental y no usa 1.2.
- Armado (l. 1044–1147): `c*` es un umbral de **primer momento por rebanada**, con deriva del peor caso
  (Popoviciu, `L²γ²/(8v)` por vértice) y `min` sobre la varianza local. La entrada `κ = y` del segundo momento es
  `1/E X_j`; el rango 3 cierra por `U(d)` y la hipergeométrica, y la cancelación de `±½ y ln y` está bien hecha.
  El rango 1 necesita `C₂κ²w²` exacto en `κ_typ` (`κ_typ²w² = c⁴`): **todo `Ω(√n)` cuelga de 1.2(2) a solapamiento
  lineal**, no sólo del caso sublineal de la v2.
- Paley–Zygmund con constante y `J = Θ(n^{1/4})` rebanadas independientes: correcto dado lo anterior. El tamaño
  real de la constante: en `(p₀,L) = (0,25; 0,5)`, `C₂ = 4`, `c⁴ ≈ 6,2`, `R_max ≈ e^{26}`, `q₁ ≈ 5·10^{-12}`; la cota
  `exp(−q₁n^{1/4})` empieza a decir algo cuando `n^{1/4} ≫ 10^{11}`. Es asintótico, sin contenido numérico.
- Coherencia con la cota superior: para el núcleo de Dyson–McKay con tipos en `[α,1−α]` (`p₀ = α`, `L = (1−2α)/2`),
  la cota superior es `√e·L^{-1/2}` y la envolvente inferior del borrador `(2e/π)^{1/4}L^{-1/2} ≈ 1,149·L^{-1/2}`.
  No hay contradicción; la razón es ≈ 0,70, como dice la tabla.

## 6. Qué depende de qué

| Resultado | Depende de |
|---|---|
| Hip. 4.1 de la v2 | §2 (inclinación + IM 4.4 + cola). Revisado: sin brecha encontrada. |
| Hip. 4.3 de la v2 (`κ ≤ y/√log n`) | §3 completo (dos copias + contabilidad de §3.2–3.3). Sin verificar las constantes. |
| Teor. 1.4 de la v2 incondicional (`n^{1/2−ε}`) | 4.1 + 4.3 + Lema 4.8 de la v2 (no necesita la §4 del borrador). |
| `√n/ω` en una rebanada, `c*√n` con rebanadas | 4.1 + **1.2(2) hasta `κ = 0,25y`** + rango 3 + armado. |
| Teor. 1.4 del borrador (cumulantes, techo de caja) | Aparte; no lo usa nada de lo anterior. |

## 7. Lo que falta para un dictamen

1. Revisar la contabilidad de la §3.2–3.3 (constantes de `C₁`, Schur, theta 2D) línea por línea.
2. Literatura: si la Hip. 4.1 ya se sigue de Barvinok–Hartigan 2013 (fórmula gaussiana con matriz «tame» y márgenes
   prescritos) tras la inclinación. No lo verifiqué; la v2 decía que no existía.
3. El Lean y las auditorías: no los miré.

## 8. Alcance

Todo es sobre `G(n,W)` con `W` lipschitziano y acotado lejos de 0 y 1. No toca `f(n)` ni #82: la cota inferior es
para un modelo aleatorio, y la v2 misma dice (§6.2, «Consequences for the Erdős–Fajtlowicz–Staton problem») que el segundo momento usa la independencia de las aristas. Si el
borrador es correcto, cierra el programa de la v2 a nivel de exponente y lo lleva al orden `√n`; la constante
`√(2e)` de la Conjetura 1.3 sigue abierta (su techo de caja `0,9155·√(e/α)` lo dice).

## 9. Contraste con el informe del frente Astra (`INFORME.md`, leído después de cerrar §4bis)

Escrito por la coordinadora (Claude Opus 5.5), 14/12. Sin gate multiagente. Mis notas §§1–8 y §4bis se escribieron
antes de leer el informe; no le pasé hallazgos al frente.

**Coincidencias (dos lecturas independientes):** hipótesis 4.1/4.3 iguales a la v2 y cita «Remark 4.10» mal puesta;
IM 4.4 bien aplicada a una copia; absorción de la región C sólo para `log y ≫ v^{-3}` e `y₀ ∈ {4,5,6}` sin fundamento;
Schur, autovalores homogéneos y `0,52κ³/y²`; factor `(1−ρ²)^{-1}` del modo cero tratado en el texto; colas moderada
y extrema bien planteadas; Fourier–Bessel y rango 3 correctos; resultado sólo para `G(n,W)`; #82 abierto.

**Lo que aporta el frente y verifiqué ahora:**
1. **4.1 a las escalas de la v2 se deduce en pocas líneas** (INFORME §3). Rehíce la cuenta contra BH Teor. 1.4
   (pp. 2–4 del PDF del repo): con `D = t·𝟙`, `z ≡ q = t/(y−1)`; bajo `Ber(q)` cada grafo `t`-regular pesa `e^{−H(z)}`;
   Hadamard con `Q_uu = (y−1)q(1−q) ≤ y/4` da `P_q(A_t) ≥ a(δ)(2/(πy))^{y/2}`; la marginal de arista bajo el uniforme
   regular es `q`; Jensen da `ln P_P/P_q ≥ −Σ_e KL(q‖p_e) ≥ −Σ_e (q−p_e)²/(p_e(1−p_e)) = −O(L²y²w² + 1) = −o(y)`.
   El `2^y` sobrante absorbe todo frente a `(2πy)^{-(y−1)/2}`. **Probado (coordinadora, en papel)**. Como `z` es
   constante, alcanza también McKay–Wormald 1990 para regulares densos. Consecuencia: la Obs. 4.2 de la v2 («central
   open ingredient, no such theorem in the literature») queda superada a sus propias escalas. Lo que sigue
   condicional en el Teor. 1.4 de la v2 es sólo 4.3.
2. **Prop. 3.5 (l. 795–806): la uniformidad en `v` sin techo es falsa.** Con `q = e^{−4π²v/h²}` los modos
   `|m₁|=|m₂|=1` dan `C_Θ(v,h;b)/C_Θ(v,h;0) → e^{8π²vb/h²}`, sin cota uniforme. Yo la había leído sin verlo. No rompe
   nada: se usa con `ṽ` en un compacto. Arreglo de enunciado.
3. **l. 812 (derivada de la varianza):** el error multiplicativo `(1+O(·))` anula indebidamente la deriva cuando
   `p̄_B = ½`; tiene que ser aditivo. Menor.
4. **l. 516 (bloque simétrico, «autovalores > 1»):** con las entradas que da el frente,
   `det(M₊−I) ∝ 2(d−1)(κ−1) − dκ = −2 < 0` en `κ = 2`. Verifiqué la aritmética, no las entradas del bloque. El piso
   `vy/4` del frente evita depender de 0,70/0,74.
5. Menores aceptados sin rehacer: `η'₂` en (31) evaluado en `Δ₂ = 0`; corrección `O(ε_var)` al `32/15` de p. 18;
   `O(√log y)` en el borde moderado; notación `log U(d) ≤ −(y/2)log d + O(y)`.

**Corrección a mis propias notas (§5):** el solapamiento típico es `κ ≈ m = c²√y/γ`, sublineal y dentro del rango
de la v2. Lo que el borrador necesita más allá de la v2 es (5) en `y/√log n < κ ≤ y/4`, rango que la v2 cubría con su
Lema 4.8 perdiendo la constante (`n^{1/2−ε}`). En `κ ≈ m` lo que pesa es la forma precisa `C₂κ²w²`, no la linealidad.

**Lo que queda sin verificar:** la vía alternativa del frente para (5) (INFORME §5, pasos 1–5) es un **esquema**;
revisé el balance de órdenes del paso 5 (correcto si `w = O(y^{-1/2})`), no los pasos 2 y 4 (`‖δη‖₁ = O(κ²b/y)` y la
comparación de cumulantes por resolvente). Las cifras `c* = 2,23149 / 1,57790` siguen sin auditar. Lean no compilado.

**Alcance (para la respuesta a François):** todo vale para `G(n,W)` con `W` lipschitziano y `p₀ > 0` fijos, con alta
probabilidad en cada modelo. No da cota inferior de `f(n) = min_G F(G)` ni toca #82 (v2 §6.2). La dirección actual del
repo (AGENTS, MAPA, OBJETIVO 13/11, caminos 12/12) es el lado determinista: Q₀ y sus candidatas.

**Dictamen de la coordinadora:** ningún bloqueante en lo leído. 4.1: Probado por vía corta. 4.3 sublineal (lo que pide
la v2): Probado módulo los arreglos menores y las verificaciones técnicas listadas, sin gate. Ω(√n) del borrador:
Condicional a 4.3 en `κ ≤ y/4` con las constantes explícitas; asintótico, sin contenido numérico (`q₁` minúsculo).
