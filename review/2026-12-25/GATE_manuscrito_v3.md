# Gate de lectura del manuscrito v3 · `paper/v3/main.tex` · 25/12/2026

**Quién:** un agente, Claude Fable 5.2, solo, sin subagentes. **Es el gate de un agente**: no sube etiquetas ni
reemplaza el gate de varios agentes. No se tocó ningún `.tex`.

**Qué había visto antes de leer:** `AGENTS.md` (se carga solo) dice que H, K1, 4.3 y N tienen gates de un agente
que pasan, que la v3 la releyó sólo quien la integró, y que Charroin reclama el orden `c√n` y las ventanas
disjuntas. No abrí `INFORME_v3.md`, `GATE_v3.md`, `GATE_N.md` ni los `review/nube/GATE2_*` antes de escribir
las secciones 1 a 4 de este informe. La sección 5 (cotejo) se agregó después.

**Método:** leí el `.tex` entero (1516 líneas) y rehíce cada cuenta. Las citas usadas en pruebas se cotejaron
contra el texto de la fuente, en los PDF que ya estaban en el repo (`.temp/A/pdf/`, `.temp/charroin-78491047/`,
`codigo/equipo_2026-10-07/O1_lit/`). Cuentas numéricas de segundos con `python`.

## 1. Veredicto global

**PASA como lectura de un agente.** No encontré bloqueantes ni graves. Rehíce todas las pruebas de §2, §3, §4 y
del Apéndice A y no hallé un paso que falle. Las cuatro citas que sostienen pruebas coinciden con la fuente en
enunciado y número. Quedan 9 hallazgos menores (§3) y una lista de lo no verificado (§4).

El Teor. 1.4 es asintótico y el texto lo dice (Scope, Remark 4.10). La Prop. 4.3 sale con `K₀` y no con
`1+o(1)`, y el texto lo dice en los cuatro lugares donde corresponde: resumen (l. 56–59), introducción
(l. 137–140), nota sobre versiones (l. 214–215) y Remark 4.4 (l. 616–621).

## 2. Veredicto por enunciado

Numeración del PDF (las ecuaciones van de (1) a (19), corridas): Teor. 1.4 = `thm:main`; Prop. 4.1 = `prop:llt`; Prop. 4.3 = `prop:cor`; Prop. A.1 =
`prop:onecopy`; Lemas A.2, A.3, A.4 = `lem:xi`, `lem:tilt`, `lem:common`.

| Enunciado | Veredicto | Motivo (cuenta rehecha) |
|---|---|---|
| Lema 2.1 (forma por pares) | PASA | `Σ_{E(H)} w_ij = (d/2)Σy_i = 0` y `Σ_{i<j} w_ij = 0`; los lineales se anulan por separado. |
| Lema 2.2 | PASA | Resto `≤ |x|³/(3(1−|x|)) ≤ (4/9)δx²`. |
| Prop. 2.3 | PASA | `ā, 1−ā ≥ α` da `|w/ā| ≤ δ`. |
| Remark 2.4 (C₅) | PASA | Rehecho arista por arista: exponente `4log(1−s)+2log(1+2s) = −6s²+4s³+…`; cuadrática `−6s²`. |
| Ec. (3), Lema 3.1 | PASA | Las dos identidades de `Σw²` salen; positividad con `k ≥ 3`. |
| Lema 3.2 (complemento) | PASA | `W̃(x,y)=1−W(1−x,1−y)` conserva `p₀` y `L`. |
| Lema 3.3 (piso) | PASA | Sustituir `μ_i=−d` da `(k−2)/(8(1−ā)²)`. |
| Remark 3.4 | PASA | `μ=r−1` existe en `\overline{2K_{r,r}}`; `q ∼ 8r/9` contra piso `8r`. Para `2K_{r,r}`: `F_spec → 3√(3/5)e^{2/3} = 4,5261` (numérico: 4,459; 4,519; 4,525 a `r=10,100,1000`). |
| Lema 3.5 | PASA | `φ'` con el signo indicado en los dos tramos. |
| Prop. 3.6 (traza) | PASA | `τ_i` exacto; `Στ_i = −2(k−1)/k`; `Στ_i² ≤ (1−2λ)²/(λ(1−λ)) + 3/((1−λ)²k)` (el texto pone 4: vale). `k/(k−2) ≤ 1+3/k` sii `k ≥ 6`. Cota inferior por Jensen. |
| Remark 3.8 (cómputo armado) | PASA como cómputo | El producto da `2eC/(1−2α)`. El texto dice que no es prueba. Lema 2.2 de DM cotejado. |
| Remark 3.10 (calibración) | PASA | Da `0,999851`; DM escribe `0,99986`. Lema 2.3 y Teor. 2.1 de DM cotejados. |
| Ec. (6) (deriva) | PASA | `y−2` términos `≤ Lw`; los de autoexclusión se cancelan. |
| **Prop. 4.1** | **PASA** | Ver §2.1. |
| Remark 4.2 | PASA CON ARREGLO (menor, H3) | La 4.1 está enunciada para ancho exacto `ωy^{-1/2}`; falta decir que una ventana más angosta está contenida en una de ese ancho. |
| **Prop. 4.3** | **PASA** | Ver §2.3. Sale con `K₀` (del conteo: `K₀ = 17` alcanza), no con `1+o(1)`. |
| Remark 4.4 | PASA | Describe bien la Hip. 4.3 de la v2 (cotejada con el `.tex` de la v2: `κ ≤ y/√log n`, `1+o(1)`). |
| Prop. 4.5 (primer momento) | PASA | `M/y ≥ ω√y/(2,4c²)`; hace falta `c² ≤ ω/16,35` y hay `c² ≤ ωe^{−32}`. No se usa en la prueba del Teor. 1.4 (H5). |
| Lema 4.7 | PASA | `C_* = √(π/8) = 0,627`. |
| Lema 4.8 | PASA | Sumas sobre estrellas disjuntas; vale también si `C₁/√κ > 1`. |
| Lema 4.9 | PASA | Holgado pero correcto (H8). |
| **Teor. 1.4** | **PASA** | Ver §2.4. |
| **Prop. A.1** | **PASA** | Ver §2.2. |
| **Lema A.2** | **PASA** | `Σ_u δ_u ≤ 2κ²/y`; concavidad de `log det`; `‖Q−Q'‖_∞ ≤ Cκ`; Wick `E Z_e³Z_f³ = 9V_eV_fC_ef + 6C_ef³`. Los cuatro costos dan `O(κ/y)`. |
| **Lema A.3** | **PASA** | Jacobiano `Q(η)`; EDO `η' = Q(η)^{-1}g`; continuación hasta tiempo 1 con `c₃` chico. Cotas por entradas desde (14). |
| **Lema A.4** | **PASA** | Condicionar en `H`; la densidad `e^{Λ_j}` es constante sobre regulares; `p¹p²/p + (1−p¹)(1−p²)/(1−p) = 1 + (p¹−p)(p²−p)/(p(1−p))`. |
| Ec. (18), (19) | PASA | Segundo tilt con `Λ(ζ) ≤ Λ(0) = 0`; suma par `yt_j − 2e(H)`. |
| §5 (numérica) | PASA en lo que se puede recalcular | Media de la tabla `1,2944`; `48^{2/3}=13,2`; `√120=11,0`; `16,6` y `14,7`. Los datos crudos no se revisaron. |
| §6.2 (cliques 2..6) | PASA | Cero 7-subconjuntos regulares; para `y=8`: `4500 + 95 = 4595`. |

### 2.1 Prop. 4.1 (Barvinok–Hartigan)

- `q = t/(y−1)` y (10): `|q − p_e| ≤ 2Lw + 2/(y−1)`. Bien.
- Cita cotejada con arXiv:1003.0356: `δ`-tame es `δ ≤ ζ ≤ 1−δ` (§1.2); el Teor. 1.4 da
  `2e^{H}/((2π)^{n/2}√det Q)·exp(−μ/2+ν)` con `Q` de entradas `ζ(1−ζ)` y diagonal `d_j − Σζ²`, y error relativo
  `ε` si `n ≥ (1/ε)^{γ(δ)}`. La cota `γ₁(δ) ≤ exp(−μ/2+ν) ≤ γ₂(δ)` está enunciada después del teorema y sale
  del Teor. 7.1, parte (2) (`μ, |ν| ≤ γ(δ)`). Coincide con lo que usa el texto.
- `det Q = (q(1−q))^y (y−2)^{y−1}(2y−2) ≤ 2(y/4)^y`. De ahí sale (11) tal cual.
- Control independiente: con la fórmula de McKay–Wormald para regulares, `e^{Ξ}` del caso homogéneo da
  `Ξ = −1/6 − 1/(12v)`, y eso es lo que da la fórmula de Wick de la Prop. A.1. Las dos fuentes coinciden.
- Cambio de medida: `P_q` es constante sobre `A_{S,t}`; marginal `q` por simetría; Jensen;
  `KL(q‖p) ≤ (q−p)²/(p(1−p))`; `K ≤ y/2 + 8/v₀`. Como `log 2 > 1/2`, cierra.
- Vale para **todo** `x`, todo `S` y todo `t` admisible a distancia `≤ 2`. El umbral depende en realidad sólo de
  `p₀` (H6).

### 2.2 Prop. A.1 (Isaev–McKay)

- (13): `Σ_{e∈O} s_e² ≥ (y−2κ)|θ|²`. Bien.
- **Lema 4.9 de IM18, cotejado:** pide `‖A−D‖_max ≤ r d_min/n` y `xᵀAx ≥ γ xᵀDx` con `1 ≥ γ > 0`. Con
  `d_min ≥ (7/16)v_*y`, `‖A−D‖_max ≤ 1/8` y `xᵀAx ≥ (3/8)v_*y|x|²`: `r = 2/(7v_*)`, `γ = 3v_* ≤ 3/4`. Da
  `‖A^{-1}‖_∞ ≤ (r+γ)/(γ d_min)`, `‖A^{-1}−D^{-1}‖_max ≤ (r+γ)r/(γ n d_min)` y las cotas de `T` y `T^{-1}`:
  es (14).
- Dos picos: la traslación por `π𝟙` cambia el signo de `Γ₀`. Bien.
- Cola (15), pasos (i)–(v): rehechos. `2Φ ≥ a² − 2a − Γ₀²`; `m ≤ y/32 + 0,0563y + o(y) ≤ y/8`;
  `(1−cos s)/s² = 0,04503 > 1/25` en `3π/2`; `(v_*/25)(11/16) > v_*/50`; Fischer y `det(I+X) ≤ e^{Tr X}`;
  suma final `≤ e^{−c₁log²y/2}`.
- **Teor. 4.4 de IM18, cotejado:** (a) `c₁(log n)^{1/2+ε} ≤ ρ₁ ≤ ρ₂`; (b) con `φ₁n^{-1/3}`; (c)(i)
  `2ρ₂‖T‖₁|g_j| ≤ (2φ₂)^{3/2}n^{-1/2}`; (d) `|f|,|g| ≤ n^{c₃}e^{c₂xᵀAx/n}`. Con eso `φ₁ = C log³y·y^{-1/6}` y
  `φ₂ = C(log y)^{8/3}y^{-1/3}` son los correctos, y `φ₁³ = C log⁹y/√y` es el error declarado. El exponente
  `E f + ½E(f−Ef)² = E Q₄ − ½E Ψ₃² + ½Var Q₄ = Ξ + O(1/y)`. La Remark 4.5 da `ρ₁ = ρ/‖T‖_∞`,
  `ρ₂ = ρ‖T^{-1}‖_∞`.
- Cumulantes de Bernoulli `κ₃ = v(1−2p)`, `κ₄ = v(1−6v)`: bien.

### 2.3 Prop. 4.3

- (17) identidad del tilt: bien. (16) `‖η_j‖_∞ ≤ CR_j`: bien.
- Suma sobre grados: centrales (`ξ²Δ² ≤ κ²/y`), intermedios (`Λ_t(η_t) ≤ Λ_{t⁰}(η⁰) + Δ̃Ση⁰ − Δ̃²` con
  `α = −2Δ̃/y`; `|Ση⁰| ≤ C`), extremos (Hoeffding `2e^{−δ₁²y²}` contra `(2πy)^{−(y−1)}`). Los tres rangos
  cubren todos los pares `(t₁,t₂)`.
- Orden de constantes: `δ = p₀/4`, `c₃, C₃` (Lema A.3), `δ₁`, `C₄`, `c₀ = min(1/32, c₃, (8C₄)^{-1/2})`. No hay
  circularidad. `L` entra sólo por `Lω ≤ √(v₀/8)`.
- **Constante:** `4·(e^{Cκ²/y} + e^{−½log²y})² + 1 ≤ 17e^{Cκ²/y}`. Es `K₀`, no `1+o(1)`: los factores `(1+K)` del
  cociente se acotan por 2 y no se comparan entre sí.

### 2.4 Teor. 1.4

- (8): `μ̃ ≤ 3y²/(wn) ≤ 3,6c²√y/ω`. La cota de `n` va en el sentido correcto (`n ≥ y²/(1,2c²)`).
- Los cuatro rangos de `κ`: `≤ 1`; `[2, Aμ̃]` con `μ̃²/y ≤ 16c⁴/ω² ≤ 1`; `(Aμ̃, c₀y]` con razón `< e^{-1}`;
  `(c₀y, y]` donde los `(κ/2)log y` se cancelan y queda `−κ(C₂+1)/c₀ + C₂y ≤ −y`. Rehechos uno por uno.
- `K' = K₀e^{C₀A²} + K₀ + 2` depende sólo de `p₀`. Cauchy–Schwarz da `1/K'`.
- Ventanas: `J = ⌊1/w⌋`, Chernoff, independencia dado `x`. Sale `1 − e^{−c'n^{1/4}}`.
- `c < e^{−16}` (introducción): cierto, y holgado.

### 2.5 Atribución a Charroin

Cotejada con el PDF del borrador (`.temp/charroin-78491047/paper.pdf`). El resumen y los Teor. 1.2 y 1.3 de
ese borrador anuncian: las dos hipótesis de la v2; correlación hasta `κ ≤ 0,25y` con factor `1+o_y(1)`;
`F(G) ≥ c*(p₀,L)√n` con falla `≤ exp(−Ω(n^{1/4}))` y `c*` explícita; `J = Θ(n^{1/4})` tiras disjuntas de ancho
`γy^{-1/2}`; pesos de probabilidad inversa; Isaev–McKay, Teor. 4.4, Remark 4.5 y Lema 4.9; una cota de dos
pasos para solapamiento grande. **Todo lo que la v3 le atribuye está en el borrador**, y la v3 no reclama como
propio ni el orden `√n` ni las ventanas disjuntas (Priority, l. 150–159; l. 611–614; l. 648–665; §6.1;
agradecimientos). No verifiqué la fecha «13 December 2026» ni el hash del commit.

## 3. Hallazgos

Ninguno bloqueante ni grave.

**H1 · menor · l. 62–64, 195–196, 884–895.** El resumen dice «predicted crossover `F ≍ min(n^{2/3}, √(n/L))`».
La predicción está formulada y medida para la familia lineal con parámetro `h` (§5), donde `L = h`. Con `L`
general no es invariante de la ley: `W(x,y) = (φ(x)+φ(y))/2` con `φ` en zigzag de `K` dientes sobre
`[α,1−α]` tiene la misma ley que el modelo de Dyson–McKay y `L` tan grande como se quiera. La aclaración de
l. 893–895 («least Lipschitz constant») no alcanza. **Arreglo:** en el resumen y en el ítem 4, escribir la
predicción con `h` y decir «for the linear family of Section 5».

**H2 · menor · l. 915–916.** «every witness verified by hand» para 108 instancias. No lo pude comprobar y la
redacción afirma más de lo que parece haberse hecho. **Arreglo:** decir cómo se verificó (script independiente
del solver, o lo que corresponda).

**H3 · menor · l. 585–587.** Ver Remark 4.2 en la tabla. **Arreglo:** una oración: «a narrower window is
contained in a window of width `ωy^{-1/2}`».

**H4 · menor · l. 50–52, 128–131.** «`√(2e)` is the optimal constant obtainable from the family». En DM v3 cada
modelo con `T` fijo da `√(2e/tanh T) > √(2e)`; `√(2e)` es el ínfimo sobre la familia y no lo alcanza ningún
modelo de la Def. 1.2. **Arreglo:** «the infimum of the constants obtainable».

**H5 · menor · l. 190–194, 682–698.** La Prop. 4.5 no se usa en la prueba del Teor. 1.4 (el segundo momento
ponderado tiene `E X̃ = N` exacto). La lista de contenidos la presenta como parte de la prueba. **Arreglo:**
decir que es ilustrativa, o sacarla de la cadena.

**H6 · observación · l. 570, 601–602, 1467–1469.** El umbral `y₀` de las Prop. 4.1 y 4.3 depende sólo de
`p₀`: `L` entra por `Lω ≤ √(v₀/8)`. El enunciado `y₀(p₀,L)` es correcto y más débil de lo que se prueba. La
hipótesis `L > 0` del Teor. 1.4 tampoco se usa. No hace falta cambiar nada.

**H7 · menor · l. 113–114.** «Alon–Krivelevich–Sudakov use `W(x,y)=p(x)p(y)` with `p(x)=1/4+x/2`»: sin cotejar,
no hay copia del artículo en el repo. No se usa en ninguna prueba.

**H8 · observación · l. 777–778, 1184.** Dos cotas holgadas y correctas: `(y−i)/(M−i) ≤ y/(M−2y)` (alcanza
`y/M`) y el exponente `−y/2` donde alcanza `−(y−m)/2`.

**H9 · menor · l. 487–494.** En (iii) de la Remark 3.8 la densidad de tipos es `(1−2α)^{-k}`, no
`(1−2α)^{-(k−1)}`. No cambia la raíz `k`-ésima. Es una remark declarada «computation, not a proof».

## 4. Qué no se verificó

- Las **pruebas internas** de las fuentes: sólo cotejé enunciados y números (BH13 Teor. 1.4 y 7.1; IM18 Teor.
  4.4, Remark 4.5 y Lema 4.9; DM v3 Teor. 1.1 y 2.1, Lemas 2.2 y 2.3; Charroin, resumen y Teor. 1.2–1.3).
- Sin cotejar, ninguna usada en una prueba: AKS08 (kernel y cota), KSW11, CGMS (datos de Annals), GNNW24, IM25,
  KSSS23, HHKK (el texto ya dice que es un port), Erdős93, FMRS95, LW24, MW90, MW91.
- Los **datos** de §5: las 108 instancias, el rango `[1,08; 1,65]`, las razones `0,75–1,10`, la figura y el
  gist. Sólo recalculé lo que sale de la tabla impresa.
- El experimento de `G(20,1/2)` de §6.2 (`e^{±0,7}`). Sí rehíce el de las cliques.
- Las medias geométricas `0,962…0,992` de la Remark 3.7.
- El PDF: extraje el texto de `paper/v3/main.pdf` (22 páginas) y no hay `frac`/`ceil` sueltos ni `??`. No miré
  las páginas como imagen.
- Las constantes numéricas nunca se calculan (`c₀`, `C₀`, `K₀`, `c`): el texto lo dice. No intenté calcularlas.
- No se compiló nada ni se corrió cómputo pesado.

## 5. Cotejo con los informes previos (hecho después de escribir §1 a §4)

Abrí `INFORME_v3.md`, `review/2026-12-23/GATE_v3.md` y `review/nube/GATE2_N.md`.

- **Coinciden** con este gate en todo lo matemático: Prop. 4.1, Prop. A.1, Lemas A.2–A.4, Prop. 4.3, los cuatro
  rangos de `κ`, el orden de constantes y la independencia de `L`. El `½log y` sobrante del cuarto rango lo
  vieron también `GATE_v3` y `GATE2_N`.
- **Arreglos pedidos antes, ya aplicados en el `.tex`:** los cuatro de `GATE_v3` (comparación con Charroin sin
  número; lista «checked by hand»; «Appendix A»; la letra `b` en Remark 4.4) y la O1 de `GATE2_N` (la salvedad
  de `K₀` en el resumen).
- **Lo que este gate agrega:** H1 (`L` no es invariante de la ley), H3, H4 (ínfimo), H5 (la Prop. 4.5 no se
  usa) y H9. Ninguno aparece en los tres informes.
- **Lo que este gate cotejó y `GATE_v3` no:** los enunciados de BH13 e IM18 contra el PDF, y el `(2φ₂)^{3/2}n^{-1/2}`
  de la condición (c)(i), que es de donde sale `φ₂`.
- **Lo que `INFORME_v3` verificó y yo no:** el Teor. 1.1 de Krivelevich–Sudakov–Wormald, leído, y la tabla,
  la media y el rango de §5 contra los datos guardados. Lo tomo como dicho por la autora, no como verificado acá.
- **Una diferencia de detalle:** `INFORME_v3` §2 dice que el umbral `y₀` depende también de `L`. `GATE2_N` (O2)
  y este gate ven que alcanza con `p₀`. El enunciado del `.tex` es correcto en los dos casos (H6).
- **H2** coincide con lo que `INFORME_v3` §6 deja sin verificar («every witness verified by hand»).
- **Pendiente que `INFORME_v3` §5.7 anota y sigue en pie:** la §11 de `paper/unificado/main.tex` describe la v2.

ESTADO: el manuscrito v3 PASA el gate de lectura de un agente, con 9 hallazgos menores y sin bloqueantes ni
graves. Sigue faltando el gate de varios agentes y la lectura de una persona.
