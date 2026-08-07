# Mejorar la constante 4.257 de Dyson–McKay: el margen NO está en el Lema 2.3

> ★★★ **LA DERIVACIÓN FINAL (2026-08-07, madrugada): la constante verdadera del método
> es `√(2e) ≈ 2.332`.** Tres pasos, cada uno etiquetado:
>
> **(1) La vena de la medida es polinomial (Probado, fórmula de la rebanada).**
> Descomponiendo `a = u·1 + w` con `w ⊥ 1`: como `Σw_i = 0` anula el término lineal del
> producto de densidades, `E[ā^m(1−ā)^{K−m}e^{−βs²}] ≈ √k(π/β)^{(k−1)/2}∫e^{φ(u)}h(u)^k du`,
> y contra el bound de DM la ganancia es `Θ(1/k)` — polinomial. El factor de gran desvío
> `e^{−kI(λ)}` que parecía regalado está ya pagado por la libertad diagonal del Lema 2.3.
> Cierra la "vena de la medida" como espejismo (las tres contabilidades de ayer quedan
> explicadas: la optimista contaba doble).
>
> **(2) La escala vinculante es `s² = Θ(1)` (Probado, del propio Lema 2.3).** Con
> `β = Θ(k)`, la integral se domina por perfiles `|y_i| = O(k^{−1/2})` — empíricamente
> casi-degenerados. **El adversario dos-puntos (el del 4.2494) necesita `s² = Θ(k)` y
> paga `e^{−Θ(k²)}`: está exponencialmente suprimido en el régimen que decide.** El
> resultado "puntual-en-y" del §arriba era el peor caso de una región irrelevante.
>
> **(3) El mecanismo correcto: integrar por DETERMINANTE, no acotar puntualmente**
> *(corregido el mismo día: la primera versión — "a `w→0` la fila paga el promedio" —
> era FALSA: el perfil bimodal `±k^{−1/2}` tiene `s² = Θ(1)` y el `H` bipartito alineado
> esconde aristas en el canal cruzado también a escala local; el bound puntual-en-(y,H)
> reproduce el 4.257 de DM, apretado).* Con curvaturas locales (L1), la penalización es
> la forma cuadrática exacta
>
> `pen_H(y) = yᵀQ_H y`, `Q_H = ¼[(c_e d + c_n(k−2−d))·I + (c_e−c_n)·A_H]` sobre `y ⊥ 1`,
> `c_e = 1/(2ā²)`, `c_n = 1/(2(1−ā)²)`,
>
> y la integral gaussiana se evalúa **exacta**: `π^{(k−1)/2} det(Q_H)^{−1/2}`. Autovalores
> de `Q_H`: `¼[c_e d + c_n(k−2−d) + (c_e−c_n)μ_i]` con `μ_i` los de `A_H`:
>
> - `μ_i` típicos `= o(d)` ⟹ factor por dirección `≈ ¼k·[c_eλ + c_n(1−λ)] =
>   k/(8λ(1−λ))` — **la mezcla IDEAL, para todo `H`, sin transporte ni estratificación**;
> - extremos: `traza(A_H²) = kd` ⟹ `#{|μ_i| ≥ εd} ≤ 1/(ε²λ) = O(1)` — el adversario
>   bipartito queda reducido a **O(1) factores acotados por grafo** (subexponencial);
> - piso: `Q_H ⪰ ¼c_n(k−2)·(1−o(1))I ≻ 0` (el propio piso de DM) — integral siempre
>   convergente.
>
> La cancelación `λ(1−λ)` contra el CLT local queda **uniforme en λ** y `α → 0` optimiza:
>
> **`f(n) ≤ (√(2e) + o(1))·√n ≈ 2.34·√n`** — mejora del 45% sobre 4.257.
>
> **Programa de demostración (cada pieza de libro):**
> - **L1** (Taylor local, PROBADO en un párrafo): `log(u/v) = (u−v)/v − (u−v)²/(2v²) + R`,
>   `|R| ≤ |u−v|³/(3·min(u,v)³)` (resto de Lagrange). El cúbico suma `O(Σ_{ij}|w_{ij}|³)`.
> - **L2** (integral gaussiana con `Q_H`): exacta por determinante; reemplaza al
>   Lema 2.3 de DM. La restricción al cubo sólo achica.
> - **L3** (conteo espectral, un renglón): `#{|μ_i| ≥ εd} ≤ traza(A²)/(εd)² = 1/(ε²λ)`.
> - **L3b** (outliers): en `|y|_∞ > k^{−1/2+δ}` el cúbico no es despreciable — usar ahí
>   la cota cruda `c₂` de DM y mostrar contribución subexponencial (partición small/big
>   + conteo `C(k,n_b)`·ancho^{n_b} contra `e^{−c₂·k·|y|²}`).
> - Bordes: rangos de `d` en Lema 2.1 de DM, `λ` extremos con la base ya λ-uniforme,
>   elección `α = α(k) → 0` con las correcciones `o(1)` cuantificadas.
>
> ⚠ Etiqueta global: **Reducción con programa** — (1) y (2) son cuentas completas; el
> mecanismo de (3) está verificado en su forma determinantal (incluye la refutación de
> su propia versión ingenua); faltan las pruebas de L2/L3b con constantes explícitas.
> Nada de esto necesita cómputo.
>
> *(Los §§ que siguen documentan el camino histórico: curvatura por transporte, peor
> perfil dos-puntos, grilla — todo superseded por lo de arriba, conservado por
> trazabilidad.)*
>
> ⚠ **VEREDICTO 2026-08-07 previo (superseded por lo de arriba, conservado).** La forma cerrada del perfil dos-puntos
> (validada contra la grilla fina a 3 decimales: `c*(0.09, 0.131) = 0.633` vs `0.634`)
> cierra la pregunta del enfoque puntual-en-y:
>
> `c*₂ₚₜ(α, λ) = ¼·[1/(1−α)² + 1/(1−λ)²]`, con las aristas escondidas en el canal
> cruzado `w = 0` (factible para `λ ≤ ½`), y **óptimo global de la familia:
> A = 4.2494** (α = 0.190, binding λ → α) contra 4.2557 de DM — mejora del 0.15%,
> es decir, **nada**. En el borde `λ → α` el perfil degenera con `c* → c₂` exacto: el
> adversario recupera el peor caso de DM. Toda la erosión numérica del día
> (3.76 → 3.96 → 4.18 → 4.25) era la convergencia a esta verdad.
>
> **Conclusión en dos partes**: (1) resultado negativo nítido — la constante de DM es
> casi óptima para cualquier esquema que use el ínfimo puntual sobre los perfiles `y`;
> la holgura del Lema 2.2 no es explotable uniformemente. (2) La mejora real, si existe,
> vive en la **cadena ponderada por medida**. Ver el estado de esa vena abajo.
>
> **La vena de la medida (2026-08-07, tres contabilidades y un veredicto pendiente).**
> DM acotan `ā^m(1−ā)^{K−m}` por su máximo en `ā = λ`, descartando el costo de gran
> desvío `e^{−k·I(λ)}` de que la media de los `a_i` esté en `λ` (Cramér para uniformes;
> `I > 0` en todo `λ ≠ ½`, y la curvatura `K ~ k²` del binomio clava la silla en `ā = λ`,
> así que el factor es real). Pero condicionar deforma la densidad (tilt exponencial,
> `τ` resolviendo `coth τ − 1/τ = (λ−½)/(½−α)`) y el Lema 2.3 se paga distinto:
>
> - contabilidad **optimista** (ignora el tilt): `A ≈ 3.35` solo-medida, `2.82` con
>   curvatura — falsa por omisión;
> - contabilidad **cruda** (sup-densidad tildada `S(τ) = τe^τ/senh τ`): `A ≈ 6.9` — la
>   sup-densidad en el borde es el instrumento equivocado y destruye la ganancia;
> - **asintótica a mano** en el borde ralo: `I(λ) ≈ log(2|τ|)` y la densidad tildada en
>   su propia media `≈ (2/e)·τ/ancho` — cancelación a `~1/e` por unidad de `k`, que
>   daría `A ≈ A_DM/√e ≈ 2.6`. Sospechosamente buena; constantes sin verificar.
>
> **El veredicto requiere UNA derivación fina** (media jornada de análisis): el Laplace
> condicional exacto — silla de `F(ā)·e^{−kI(ā)}`, y la integral gaussiana bajo tilt vía
> CLT local EN LA MEDIA (no sup-densidad), con el factor neto por `k` en forma cerrada.
> Salidas posibles: ganancia de factor constante (nueva mejor cota, paper) o negativa
> limpia (cierra el frente entero con demostración). Prohibido decidirlo con más
> numeritos: las tres contabilidades ya mostraron que el instrumento grueso no resuelve.

**Fecha: 2026-08-06.** Corrige el diagnóstico de MAPA §4quater a la luz de la lectura completa
de la prueba del Teorema 1.1 (arXiv:2604.08215, Sección 2). Etiquetas: **Probado / Verificado
numéricamente / Heurístico / Abierto**.

## 1. La cadena real de la prueba (leída del paper, no reconstruida)

Con `a_i` iid uniformes en `[α, 1−α]`, `y_i = a_i − ā`, `s² = Σy_i²`, `λ = d/(k−1)`,
`c₂ = 1/(2(1−α)²)`:

1. **Lema 2.2** (curvatura uniforme): `log(u/v) ≤ (u−v)/v − c₂(u−v)²` para `u,v ∈ [α,1−α]`.
2. Se aplica par por par a `P(G[k]=H | a)`; para `H` regular los términos lineales se anulan y
   `Σ_{i<j}(y_i+y_j)² = (k−2)s²` ⟹ `P(G[k]=H|a) ≤ ā^m(1−ā)^{K−m}·exp(−c₂(k−2)s²/4)`,
   **uniforme sobre H**.
3. Se multiplica por `|H(k,d)|` (Lema 2.1) y el CLT local da el factor
   `c₃ = 1/√(2π(α−ε)(1−α+ε))` (evaluado en el **peor** `λ`, el extremo `α−ε`).
4. **Lema 2.3** con `β = c₂(k−2)/4` integra sobre `a`:
   `E[exp(−βΣ(z_i−z̄)²)] ≤ k^{1/2}(π/((1−2α)²β))^{(k−1)/2}`.
5. `×(n/k choose)`, `n ≤ Ck²` ⟹ base `= 2eC·(1−α)/((1−2α)√((α−ε)(1−α+ε)))`; base < 1 con
   `C = 9/163` en `α = 0.191`.

## 2. El cubrimiento del Lema 2.3 NO es el paso flojo (corrección al MAPA)

Con `β = c₂(k−2)/4 = Θ(k)`, el ancho gaussiano por dirección es `1/√(2β) = Θ(k^{-1/2})`,
mucho menor que el lado del cubo `(1−2α) = Θ(1)`. La masa gaussiana vive a distancia
`O(k^{-1/2})` de la diagonal del cubo, y la sección transversal del cubo la contiene entera
salvo cuando la media `z̄` está a `O(k^{-1/2})` del borde de su rango. El cubrimiento
`T(Q) ⊆ ℝ^{k−1} × [±½(1−2α)√k]` pierde entonces sólo un factor `1 − O(k^{-1/2})` — polinomial,
**no** exponencial. Por dimensión, el factor `√(π/β)/(1−2α)` del lema es el CLT local exacto.
**Heurístico** (falta la cuenta fina de bordes), pero la conclusión es robusta: por acá no se
mejora la base. MAPA §4quater queda corregido.

## 3. Dónde está el margen de verdad: Lema 2.2 + la uniformidad sobre `H`

**La curvatura verdadera depende del punto.** `log(u/v) = (u−v)/v − (u−v)²/(2ξ²)` con `ξ`
entre `u` y `v`: la constante uniforme `c₂ = 1/(2(1−α)²)` es el peor caso (`v` cerca de
`1−α`). Aplicada con la curvatura local, la penalización por par es `1/(2ā²)` para aristas y
`1/(2(1−ā)²)` para no-aristas. Para `H` **típico** eso da curvatura efectiva

```
c_eff(λ) ≈ λ/(2λ²) + (1−λ)/(2(1−λ)²) evaluada en ā = λ  =  1/(2λ(1−λ))
```

contra su `c₂ = 1/(2(1−α)²)`: en el extremo vinculante `λ = α = 0.191`, factor **4.2×** más
curvatura. Como la base escala como `1/√c₂`, la ganancia potencial es `√4.2 ≈ 2` en el factor
correspondiente.

**La cancelación estructural** (Heurístico, verificar simbólicamente): al usar `c_eff(λ)`,
el paso 4 produce `(π/((1−2α)²·c_eff(λ)(k−2)/4))^{(k−1)/2}` con `1/√c_eff ∝ √(2λ(1−λ))`, que
**cancela exactamente** el `1/√(2πλ(1−λ))` del CLT local del paso 3: la dependencia en `λ`
desaparece de la base y el extremo `λ = α−ε` deja de penalizar. La optimización sobre `α`
cambia por completo (la tensión queda entre el ancho `(1−2α)` del soporte y el resto).

**El obstáculo, dicho de entrada** (por qué DM no lo hizo): la penalización refinada ya no es
uniforme sobre `H`. Separando aristas de no-aristas,

```
Σ_{ij∈E(H)}(y_i+y_j)² = d·s² + yᵀA_H y,
```

y un `H` **bipartito** `d`-regular con `y` alineado a la bipartición tiene `yᵀA_H y = −d·s²`:
la penalización de aristas se anula y la curvatura efectiva vuelve a caer a la de no-aristas
(≈ el `c₂` de ellos). O sea: **el peor `H` realiza la constante uniforme**. Pero los `H`
cuasi-bipartitos son una fracción exponencialmente chica de `H(k,d)`, y para `H` típico
`λ_min(A_H) = −O(√d)` (Friedman): la penalización refinada vale para casi todos.

> **El plan de mejora (Abierto, concreto):** estratificar la suma sobre `H ∈ H(k,d)` por el
> valor de `yᵀA_H y` (equivalentemente, por el peso espectral de `y` cerca de `λ_min`):
> los estratos con penalización débil se pagan con su conteo exponencialmente menor
> (enumeración de regulares casi-bipartitos), y el estrato típico usa `c_eff(λ)`.
> El tradeoff conteo-vs-penalización es UNA cuenta de optimización, del mismo tipo que las
> que este proyecto ya hizo con el funcional reingenierizado (`dm_window_tradeoff.py`).

**Qué daría**: cualquier resultado `< 4.257` es la mejor cota superior conocida de `f(n)`,
publicable por sí sola. La estimación optimista (si la cancelación sobrevive a los estratos)
es una constante cerca de `√(e·X_refinado)` con el factor `(1−2α)` re-optimizado — a
computar, no a prometer.

## 4. Además: el `ε` de DM es gratis de eliminar

Usan `ε = 0.0001` sólo para separar el caso (a) (colas, `e^{−c₁k²}`) del caso (b). Con la
cancelación de §3 el factor `√((α−ε)(1−α+ε))` desaparece de la base y el `ε` deja de
aparecer en la constante. Cosmético, pero simplifica la optimización.

## 4bis. La cancelación, VERIFICADA en forma cerrada (2026-08-06, mismo día)

Contabilidad por `k` de la cadena completa. El factor por unidad de `k` que combina el paso 3
(CLT local, `c₃(λ) = 1/√(2πλ(1−λ))`) con el paso 4 (Lema 2.3, `√(4π/((1−2α)²c))`) es:

```
curvatura uniforme c₂ = 1/(2(1−α)²):   factor = 2(1−α) / ((1−2α)·√(λ(1−λ)))
curvatura refinada c_eff = 1/(2λ(1−λ)): factor = √(8πλ(1−λ)) / ((1−2α)·√(2πλ(1−λ))) = 2/(1−2α)
```

**El `λ(1−λ)` se cancela exacto.** Control de la contabilidad: base = `eC·factor`; con la
uniforme en `α = 0.191, λ = α−ε` da `e·(9/163)·6.661 = 0.9999`, que reproduce el `0.99986`
del paper — la contabilidad es la correcta. Con la refinada:

```
base_typ = 2eC/(1−2α)  <  1   ⟺   C < (1−2α)/(2e)
```

que se optimiza en `α → 0` (¡ya no hay tensión con el extremo!): `C_max = 1/(2e)` y

> **A_typ = √(2e) ≈ 2.332** — contra el 4.257 de DM — **si** la curvatura refinada valiera
> uniformemente sobre `H`. No vale (los `H` cuasi-bipartitos la rompen, §3), así que 2.332 es
> el **techo de la mejora**: la constante real de este método queda en `[2.332, 4.257]` y la
> fija la cuenta de estratificación. Además `ε` desaparece de la base (el caso (a) sólo
> necesita `e^{−c₁k²} = o(base^k)`, cierto para todo `α` fijo).

⚠ Técnica pendiente para la versión rigurosa: `c_eff` depende de `ā` (aleatorio), no de `λ`;
hay que hacer la integral del Lema 2.3 con `β(ā)` por franjas de `z̄` — el mismo Helmert, con
`w_k` fijado primero. No cambia el exponente; añade un polinomio.

## 4ter. La estratificación cierra bajo el modelo de configuración (heurístico, 2026-08-06)

Para `y` fijo (las desviaciones de `a`), la energía `X = yᵀA_H y` sobre `H ∈ H(k,d)`
uniforme tiene media `≈ −λs²` (configuración: `E[y_iy_j] = −s²/(k(k−1))` sobre pares) y cola
sub-gaussiana con varianza `σ² ≈ 2d·s⁴/k²`. El costo de los `H` adversariales entra por el
MGF de la inclinación: con `θ = (c_e − c_n)/4 = O(1)`,

```
E_H[e^{−θ(X − E X)}] ≤ e^{θ²σ²/2} = e^{O(d·σ_z⁴)}     (s² = Θ(k·σ_z²))
```

que es **subexponencial frente al término principal `Θ(k·s²) = Θ(k²σ_z²)`**: los
cuasi-bipartitos pesan `e^{−Θ(k²)}` dentro de `H(k,d)` y no mueven la base. ⟹ la
estratificación no es el obstáculo.

**El trabajo fino que queda (y baja el techo):** la curvatura refinada `1/(2ā²)` para
aristas vale con `ξ ≤ ā`, o sea solo para desviaciones `y_i + y_j < 0`; para desviaciones
positivas el remainder de Taylor da `1/(2u²)` con `u > ā`, más débil. Un `H` adversarial
puede concentrar sus aristas en los pares de desviación positiva — una segunda dimensión de
estratificación (ahora sobre la correlación entre `E(H)` y el signo de `y_i+y_j`), del mismo
tipo sub-gaussiano. Consecuencia esperada: la constante final queda **estrictamente entre
2.332 y 4.257**, a determinar por la optimización del funcional de curvatura efectiva
(mezcla por signo). Rigorización pendiente: sub-gaussianidad de `X` sobre `H(k,d)` uniforme
por switchings (maquinaria McKay estándar), y la integral del Lema 2.3 con `β(ā)` por
franjas.

## 4quater. La cuenta fina, computada: **A = 3.76** (numérico, 2026-08-06)

`dm_curvatura_fina.py`. La curvatura por par con el signo correcto
(`c_e(w) = 1/(2·max(ā, ā+w)²)`, `c_n(w) = 1/(2·max(1−ā, 1−ā−w)²)`, ambas `≥ c₂` porque
`ξ ∈ [α, 1−α]` siempre — **el resultado nunca puede ser peor que DM**), el adversario elige
las aristas por un **LP de transporte** sobre acoplamientos λ-regulares fraccionarios
(la d-regularidad limita cuánto puede concentrar aristas en los pares de curvatura débil), y
el perfil `y` recorre familias de medidas centradas (uniforme, dos puntos extremos, colas).
Resultado con `c*(λ)` = curvatura media ponderada por `w²` bajo el peor caso:

```
α       binding λ    c* (binding)    A
0.100     0.900         0.93        4.08
0.150     0.850         1.12        3.81
0.191     0.809         1.25        3.76   <- óptimo de la grilla
0.250     0.750         1.42        3.86
```

> **f(n) ≤ 3.76·√n**, contra 4.257 de DM — mejora del 11.7 % — **modulo rigorización**:
> (i) las familias de perfiles no son exhaustivas (falta certificar el peor `μ` centrado,
> extensión biconvexa del mismo LP); (ii) sub-gaussianidad de la energía sobre `H(k,d)` por
> switchings para la parte de estratificación (§4ter); (iii) la integral del Lema 2.3 aplica
> sin cambios porque la cota `penalty ≥ c*(k−2)s²/4` es puntual en `y`.

## 4quinquies. ★ Simplificación estructural: NO hace falta estratificación ni switchings

Al releer la lógica: el LP de transporte de §4quater minimiza sobre **todos** los
acoplamientos λ-regulares fraccionarios, y todo `H ∈ H(k,d)` entero es un punto de ese
politopo. Luego la cota

```
penalty(y, H) ≥ c*_min(λ) · (k−2)·s²/4        para TODO H d-regular y TODO y
```

es **uniforme sobre `H`** — exactamente como la de DM con `c₂`, pero con la constante
mejor. La cadena de DM pasa entonces textual con `c₂ → c*_min(λ)`: no hay suma sobre `H`
que estratificar, no hay concentración que probar, y el Lema 2.3 aplica sin cambios con
`β = c*_min(λ)(k−2)/4` porque la cota es puntual en `y`. **El §4ter queda obsoleto** (era
necesario sólo para perseguir el techo 2.33 del `H` típico, que este camino no reclama).

Queda UNA sola pieza matemática para el teorema:

> **Lema (peor perfil).** `c*_min(α, λ) = inf` sobre medidas centradas `μ` en
> `[α−λ, 1−α−λ]` del `c*(μ)` de transporte. Cómputo: `dm_peor_mu.py` (Dinkelbach con QP
> global no convexo de Gurobi alternado con el LP del adversario, multi-arranque).
> Rigorización: discretización + continuidad Lipschitz de `c*` en `μ` (formalidad
> computer-assisted, no idea nueva), más los `O(1/k)` de pasar del politopo fraccionario a
> los `H` enteros por bin.

## 5. Próximos pasos

1. ~~Verificación de la cancelación~~ **Hecha** (§4bis): techo de mejora `A_typ = 2.332`.
1bis. ~~Plausibilidad de la estratificación~~ **Hecha en heurístico** (§4ter): cierra.
1ter. ~~Cuenta fina numérica~~ **Hecha y revisada**: el 3.76 del primer pase tenía perfiles
   contaminados en los extremos; el peor-μ correcto da una **planicie en A ≈ 3.96** sobre
   `α ∈ {0.08, 0.15, 0.191}` (3.964 / 3.958 / 4.006). Riesgo asimétrico: si existe un
   perfil peor no encontrado, A sube hacia 4.257 (nunca lo supera). Grilla fina + chequeo
   de convergencia en cola en la VM.
2bis. **Objetivo analítico para "mejora estricta" garantizada**: probar `c* ≥ c₂(1+δ)` con
   `δ > 0` explícito. **ANATOMÍA DEL PEOR PERFIL EXTRAÍDA (2026-08-07, α=0.09, λ=0.172)**:
   dos puntos casi simétricos en `y = ±(λ−α)` (masas 0.52/0.48, `c* = 0.88` contra
   `c₂ = 0.60`), con tres rasgos estructurales que fijan la demostración:
   (i) el punto negativo se sienta EXACTO en `y = α−λ`, donde la curvatura de no-arista
   toca su piso `c₂ = 1/(2(1−α)²)`;
   (ii) el adversario **esconde todas sus aristas obligatorias en el canal de desviación
   cero** — los pares cruzados `(+t, −t)` tienen `w = 0` y no pesan en la penalización —
   así el transporte se satisface gratis;
   (iii) los pares con peso son todos no-aristas: los `(−,−)` al piso `c₂` y los `(+,+)` a
   `1/(2(1−λ)²) > c₂`. De ahí el `δ`: la simetría del centrado obliga a repartir masa en
   los dos lados, y el lado `+` paga estrictamente más que el piso:
   `δ(α, λ) ≳ (masa₊²/(masa₊²+masa₋²))·[((1−α)/(1−λ))² − 1]`, positivo para todo `λ > α`.
   El caso `λ → α` degenera al límite analítico ideal `1/(2λ(1−λ))` (§ límite degenerado),
   así que el mínimo global está en el interior y la cota cierra en ambos extremos.
   **Queda**: probar que dos-puntos es el peor caso (extremalidad del LP fraccionario — el
   objetivo es cociente de cuadráticas y el óptimo del transporte se alcanza en vértices) y
   escribir la optimización 2D en forma cerrada. Es escritura dirigida, no exploración.
2. La cuenta de estratificación: cota superior del número de `H ∈ H(k,d)` con
   `min_y (yᵀA_H y)/s² ≤ −t` (regulares con autovalor chico), contra la penalización
   `exp(−[c_n(k−2) + (c_e−c_n)(d−t)]s²/4)`-tipo. Referencias: conteo de regulares bipartitos
   (McKay), concentración espectral de regulares aleatorios (Friedman, Bordenave).
3. Si la cuenta cierra, escribir el resultado como nota corta independiente (mejora de la
   cota superior de Erdős #82), con declaración de uso de IA como siempre.
