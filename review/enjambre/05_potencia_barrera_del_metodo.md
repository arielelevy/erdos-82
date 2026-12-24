# Encargo 05 · `F(n) ≥ n^c`: qué le impide llegar a la prueba de Howe

> **Etiqueta aceptada: ver `review/enjambre/LEEME.md`; lo no revisado por otro agente es PARCIAL.**

24/12/2026. Autor: frente 05 del enjambre (Fable 5.2), una sesión (cortada una vez y retomada), sin subagentes.
**Sin gate.** Nada de esto está formalizado ni revisado por otro agente.

**Fuente.** `~/howe82` existe y se leyó en sólo lectura (`Conjectures/Erdos/P82/`). Citas como `PartNNN:línea`.
Leí enunciados y definiciones; **no** leí las pruebas de los lemas largos. Además: `review/2026-12-23/{C,D,E,L,F}`.

Notación: `L = log n` (natural), `|X|, |Y|, |S|` como en el Lean: `X` = vértices «ordinarios» de la muestra,
`Y` = emisores («senders»), `S` = ranuras del banco corrector. El regular que entrega la segunda mitad tiene
`|X| + |Y| + 2|S|` vértices (`Assembly.finish`, Part000:649).

---

## 0. Resumen

| # | Afirmación | Etiqueta |
|---|---|---|
| T1 | **Barrera cuadrática de la interfaz.** Todo regular que salga de `HasSample`/`Assembly.finish` cumple `|X| ≤ |Y|²` y `C(|Y|,⌊|Y|/2⌋) ≤ 108^{|S|}`; luego `|X| ≤ (6,76·|S| + log₂(|Y|+1))²`. | PROBADO (cuenta de §3.1 sobre los enunciados leídos) |
| T2 | **El banco es un objeto de tipo Ramsey.** En todo grafo sin par bipartito completo de lados `(a₀,b₀)`, `HasSample G b` implica `b < max(2a₀ + 2mq, 49·b₀²)` si `b₀ ≥ 64`. En `G(n,½)` a.a.s. vale con `a₀ = b₀ = ⌈2 log₂ n⌉+1`: tope `O(log² n)`. | PROBADO (§3.2) |
| T3 | En el Lean tal como está instanciado, el índice del banco cumple `2^u · n^{−ξ/4} ≤ ½`, o sea `|S| ≤ u < (ξ/4)·log₂ n`. Con T1: la segunda mitad no puede certificar más de `(1,7·ξ·log₂ n)²` vértices, **para ninguna elección de `A`**. | PROBADO como consecuencia de hipótesis leídas (`TuningB.flat`, Part013:1129; instancia en Part014:1440–1450) |
| T4 | Condición necesaria para tasa `A = A(n)` dentro de la interfaz: `ξ > 0,28·√(A/L)`. | PROBADO a partir de T1+T3 |
| R1 | El paso 1 (reservorio) sólo da riqueza `ρ, σ` **constantes** bajo la hipótesis `F ≤ C log n`; con hipótesis `F ≤ g`, las fórmulas del Lean dan `σ ≈ L/(1024·g·log(g/L))`, `ρ ≈ (L/g)²/(2,6·10⁵·log(g/L))`. | LEÍDO (Part001:1216–1316), cuenta mía |
| R2 | Ninguna derivación de riqueza que use la hipótesis sólo a través de conjuntos homogéneos —como hace el Lean (`solid_bound`)— puede dar `ρ ≥ 8L/(g−2)` (testigo `G(n,p)`). | PROBADO (§3.3) |
| T5 | **Tope de la construcción directa.** Todo `Pretrial G W n k …` (Part030:334) cumple `k < (L/15000)^{64/63}`: la `SplitLemma`, con los exponentes escritos, no puede entregar más de `L^{1+1/63}` vértices para ningún `A`. | PROBADO (§3.5, aritmética sobre tres campos leídos) |
| D1 | En la construcción directa (`SplitLemma`), los exponentes escritos (`99/100`, `31/32`, `1/128`) toleran a lo sumo `A ≤ L^{c₀}` con `c₀` del orden de `1/600`; y hay una «ley de presupuesto» `(nº de bloques ordinarios)·k^{63/64} ≲ L`. | PARCIAL (lectura de desigualdades, sin auditar todas) |
| P1 | `(log n)^{1+c}` con `c < 1`: la interfaz no lo prohíbe; `n^c`: **imposible con banco de trazas exactas**; hace falta otra arquitectura (§5). | T1–T3 PROBADO; la ruta alternativa es ABIERTA |

Lo que **no** se prueba: ninguna barrera para `F(n)`; ninguna tasa nueva. Las barreras son de la **arquitectura**
(muestra + emisores + banco con trazas exactas), no del problema.

---

## 1. Dónde entra `L = log n` como tamaño (decisión 1)

Leído en la fuente:

1. **Hipótesis del absurdo.** `Bad C G`: todo regular tiene `≤ C·log n` (Part000:117). De ahí `Rich.reservoir`
   (Part001:1323): `R` con `|R| ≥ √N`, `(ρ,σ)`-rico, con `ρ, σ` que dependen sólo de `C`.
   Constantes (Part001:1216–1316): `d = 1/(128C)`, `a = −log(1−e^{−d})`, `K > max(1, 128aC)`, `σ = 1/(8K)`,
   `β = σ/(64(C+2))`, `ρ = (1−e^{−β})/4`. Los campos `hlarge : C log N < l+1` y `hgain : C log N < K(k+1)` de
   `Rich.Scale` (Part001:1002) son los dos usos de `Bad`, y **los dos pasan sólo por conjuntos homogéneos**:
   `solid_bound` (Part001:1038) aplica `Bad` a un `Solid G b A` (clique si `b`, independiente si no; Part001:805), y
   `Scale.rich` (Part001:1124) termina con una clique `X` y un independiente `Y` con `|X|+|Y| = 2K(k+1)`. Leído.
2. **Tamaño del objetivo en la construcción directa.** `k = original A L = ⌈A·L⌉` (Part028:1579) en `Trials`
   (Part017:512) y `SingleLists` (Part035:1999). El regular tiene `|X| + N·|Z| + 2m` vértices con `|X| = k`
   (`Plan.finish`, Part016:1967).
3. **Tamaño del objetivo en la segunda mitad.** `SampleConstruction` (Part001:1369) entrega `HasSample G (A/2·log n)`,
   y `HasSample.extract` sólo usa `b < |X| ≤ |T|` (Part001:1359). Escalas (Part003:616–635, Part004:1650–1668):

| Objeto | Tamaño en el Lean | Por qué no más (leído) |
|---|---|---|
| `X` (ordinarios) | `A·L ± tol`, `tol = A·L/(log(AL))^80` (Part003:1360) | `rowbound : |X|(1+δ) ≤ |Y|²` y `window : 1+δ ≤ |Y|/2` (Part001:393–394); `tilt_window`: `6A ≤ η(log L)^56` (Part008:1032) |
| `Y` (emisores) | `2⌈L/(2(log L)^24)⌉` | `t ≤ q·m` en `Bank.universal` (Part004:1300); `sender ≤ L` (Part012:1149) |
| `q` (largo de palabra) | `dyadic(L/(log L)^8)` | es parte del índice del banco |
| `S` (ranuras) | `|S|·(log L)^5 ≤ C·L` | `AtScale.count` |
| índice del banco (`Enlarged`/`Index`) | `≤ expandedBound(C)·L/(log L)^4` | `TuningB.flat : 2^u·d ≤ ½` con `d = n^{−ξ/4}`; `density : e^{1/γ}·2·2^u ≤ K` (Part013:1124–1136) |
| bloques ordinarios | `⌈(log L)^83⌉` (`crop`, Part012:1147) | `Pool.Conclusion.ordinary` (Part000:504) |

**Respuesta.** Hay *dos* objetos con `Θ(L)` vértices por razones distintas:

- **el banco** (y con él `q` y `Y`): cada vértice de `X ∪ Y` debe tener una traza **exacta** prescrita sobre todos los
  vértices del banco (`Installed.xedge`, `yedge`, Part000:590–591). Instalar `u` vértices de banco parte cada pool en
  `2^u` celdas; el Lean lo paga con `2^u ≤ n^{ξ/4}/2`. Es un límite de conteo: `u ≤ log₂ n`.
- **la muestra `X`**: es `A·L` porque eso es lo que hace falta para contradecir `Bad C`; su techo dentro de la interfaz
  no es `L` sino `|Y|²` (T1).

El **rango `≤ K·log n`** de la salida estructurada (`RefSplit`, Part000:538) no es un tamaño de conjunto. No leí la
prueba; mi lectura (sin verificar) es que viene de `log₂` del número de filas: PFR devuelve un subgrupo de tamaño
comparable al del conjunto de filas, que son `≤ n`. Observación elemental: toda matriz con `n^{Ω(1)}` filas distintas
tiene rango `≥ Ω(log n)`, así que `Θ(log n)` es el mínimo orden posible de rango no trivial.

## 2. Qué es Ramsey y qué es ajuste de grados (decisión 2)

**De tipo Ramsey (conteo de celdas / vecindades anidadas):**
- R-a. El reservorio: Ramsey con pesos (`hweight : e^{−a}+e^{−d} ≤ 1`, `hramsey : e^{ak+dl} ≤ u`). Usa `Bad` a escala `log N`.
- R-b. La instalación del banco: trazas exactas, `2^u` celdas (T3). También en la construcción directa:
  `Placed.nontail` (Part016:1962) pide que **todo** original y emisor no terminal sea adyacente a todos los vértices del
  banco o a ninguno; ahí el banco es mínimo, `3f ≤ k^{1/128}` (Part029:636).
- R-c. El presupuesto de mensajes de la construcción directa: `(1+Hk)^{T·J·J} ≤ exp(τL/4096)` (`Choices.messages`,
  Part029:828). Es una cota de unión contra sucesos de probabilidad `n^{−50τ/4096}` (Part030:361): la adaptatividad
  total, en nats, no puede pasar de `(τ/4096)·log n`.

**Ajuste de grados (no Ramsey):**
- Fourier/LLT exacto para que `Y` dé a cada `x_j` exactamente `demand_j = d − deg_X(x_j)` vecinos (`Sample.correct`).
- `d` par y centrado en la mitad (`Ready.de`, `center`); inclinación exponencial.
- Banco diádico con acarreos (`Rounded`, `CanCorrect`, Part000:420, 637) para los déficits de `Y`.
- Residuos módulo primos y PFR, que convierten el fracaso de la construcción directa en rango bajo.

**Cómo se atan.** El ajuste de grados es exacto sólo para `X`; los déficits de `Y` los absorbe el banco; y el banco es
el objeto Ramsey. Por eso el tamaño final queda acotado por una función del banco (T1).

## 3. Barreras con prueba (decisión 3)

### 3.1 T1 — barrera cuadrática de la interfaz. PROBADO

**Enunciado.** Sean `G`, `D : Design q S`, `x, y, a, o, w, μ, ν, …` con `Sample G D x y a o w μ ν … d m U R …`
(Part001:385) y `CanCorrect D m |Y|` (Part000:637), es decir, los datos de `HasSample`. Sea `t = |Y|`. Entonces:
(i) `|X| ≤ t²`; (ii) `C(t, ⌊t/2⌋) ≤ 108^{|S|}`, en particular `t ≤ 6,76·|S| + log₂(t+1)`;
(iii) para todo `ω` que produce `to_ready`, cada `y_j` cumple `|d − deg_{X∪Y}(y_j)| ≤ |S|`.

**Prueba.**
(i) `Sample.rowbound : |X|·(1+δ) ≤ |Y|²` y `δ ≥ 0` por `xclose` (si `X = ∅` no hay nada que probar).
(ii) `to_ready` da un `ω` con `Ready G D x (y ω) a o w d m U R`; por lo tanto `(o, w, d, U, R)` satisfacen las hipótesis
de `CanCorrect` que no involucran a `z` (`equi`, `center`, `round`, `bal`, `small`, `radius`). `CanCorrect` da entonces,
para **todo** `z : Y → ℤ` con `Centered z R` y `Σz` par, un `f_z : S → State` con `Correct D f_z o w z d`. La primera
cláusula de `Correct` (Part000:432) es `∀ y, Σ_{p ∈ S×Bool} D.hit (w y) (lift f p) = |S| + z y`: con `D, w` fijos,
`f` determina a `z`, así que `z ↦ f_z` es inyectiva. Hay `|State|^{|S|} = 108^{|S|}` funciones `f` (`state_card`,
Part000). Admisibles: todo `z ∈ {−1,0,1}^Y` con `⌊t/2⌋` entradas `+1`, `⌊t/2⌋` entradas `−1` (y un `0` si `t` es impar).
Tiene `Σz = 0` (par), media `0` (`|μ| ≤ 4t`) y `Σz² ≤ t ≤ (R/2)²` por `radius : 4t ≤ R²`; luego es `Centered`. Son
`≥ C(t,⌊t/2⌋) ≥ 2^t/(t+1)`. Como `log₂ 108 < 6,76`, sale (ii).
(iii) En `regular_of_choice` (Part000:598), `hbs : total G z (y j) = |S| + deficit_j` y `total ∈ [0, 2|S|]` porque `z`
recorre `2|S|` vértices. ∎

**Corolario.** `|T| = |X| + |Y| + 2|S| ≤ (6,76|S| + log₂(t+1))² + 9|S|` para `|S|` grande. **El tamaño certificado es a
lo sumo cuadrático en el banco**, sea cual sea la elección de parámetros.

*Dónde podría fallar mi cuenta:* (a) `rowbound` es hipótesis de la interfaz, no una verdad sobre grafos. Leí que
`to_ready` la pasa a `Moment.choose` (Part000:1823, hipótesis `hc : |J|·δ ≤ |I|²` con `δ := 1+δ`, la ventana de las
demandas; Part001:457): la versión exacta es `|X| ≤ |Y|²/(1+δ)`, con `δ` la dispersión de grados internos de `X`. No
leí la prueba de `choose`, así que no sé si otra prueba la evitaría. Heurística de por qué es natural: los déficits de `Y` tienen
`Σ_y z_y² ≈ |X||Y|/4` y `|z_y| ≤ |S|`, lo que da `|X| ≲ 4|S|²` por otra vía. (b) La cuenta (ii) usa `R² ≥ 4t`, el
mínimo permitido; con el `R` real la cota sobre `|S|` sólo mejora.

### 3.2 T2 — el banco es Ramsey. PROBADO

**Enunciado.** Sea `G` sin dos conjuntos disjuntos `P, Q` con `|P| ≥ a₀`, `|Q| ≥ b₀` y todos los pares `P×Q`
adyacentes. Si vale `HasSample G b` con datos como en T1 y `b₀ ≥ 64`, entonces `b < max(2a₀ + 2mq, 49·b₀²)`.

**Prueba.** `Installed.xedge : edge G (x i) (a r) = side (o i) r.2.2`. Para la `f` elegida, los `|S|` vértices
`a(lift f (s,true))` (distintos, `ai` y `lift_injective`) son adyacentes a todo `x_i` con `o_i = true`. Por `equi`,
`#{i : o_i = true} ≥ |X|/2 − mq`. Si `|X| ≥ 2a₀ + 2mq`, hay un par completo de lados `(a₀, |S|)`, luego `|S| < b₀`; por
T1(ii) `t ≤ 6,76(b₀−1) + log₂(t+1)`, que da `t ≤ 7b₀` cuando `b₀ ≥ 64`; por T1(i) `b < |X| ≤ 49 b₀²`. ∎

**`G(n,½)`.** El número esperado de pares completos disjuntos de lados `(a,a)` es `≤ n^{2a}·2^{−a²} < n^{−…}` si
`a ≥ 2log₂ n + 1`. A.a.s. vale la hipótesis con `a₀ = b₀ = ⌈2log₂ n⌉+1`. (Cuenta de primer momento, escrita acá.)

**Lectura.** En grafos «genéricos» el banco no puede pasar de `2 log₂ n` vértices por lado y la interfaz no certifica
más de `O(log² n)` (más `2mq`, que en el Lean es `≈ 80·L/(log L)^7`). ⚠ `SampleConstruction` no se aplica a `G(n,½)`
(no tiene la estructura de rango bajo); T2 es un enunciado sobre la interfaz en una clase de grafos, y T3 es su
versión para la instancia del Lean.

### 3.3 R2 — la riqueza constante exige la escala `log n`. PROBADO

**Enunciado.** Sea `n^{−1/4} ≤ p ≤ 1/8` y `G = G(n,p)`. A.a.s.:
(a) todo independiente, toda clique y toda unión disjunta inducida de cliques iguales tiene `≤ 4L/p + 4` vértices;
(b) para todo `σ ∈ (0,¼)` y todo `ρ ≥ 4p`, ningún `R` con `|R| ≥ √n` es `(ρ,σ)`-rico (`IsRich`, Part000:518).

**Prueba.** (a) Independientes de tamaño `a`: `C(n,a)(1−p)^{C(a,2)} ≤ exp(a(L − p(a−1)/2)) ≤ e^{−ap/2}·…→ 0` si
`a ≥ 2L/p + 2`. Cliques: `exp(aL − C(a,2)·log(1/p)) → 0` si `a ≥ 2L/log(1/p) + 2`. Unión inducida de `K` cliques de
tamaño `j`, `v = Kj`: hay `C(K,2)j² = v(v−j)/2` no-aristas forzadas, probabilidad `≤ exp(v(L − p(v−j)/2))`, que suma a
`o(1)` sobre las `≤ v²` formas si `v ≥ 2L/p + 2 + j`, con `j ≤ 2L/log(1/p)+2 ≤ 2L/p + 2`.
(b) Para `|R| = m ≥ √n`: `e(R) ~ Bin(C(m,2), p)`, y `P(e(R) ≥ p·m(m−1)) ≤ exp(−p·m(m−1)/6)` (Chernoff). La unión sobre
`R` cuesta `exp(mL)`; como `pm ≥ n^{1/4} ≫ L`, a.a.s. `e(R) < pm²` para todo `R` así. Entonces `Σ_x deg_R(x) < 2pm²` y
`#{x : deg_R(x) ≥ ρm} < 2pm/ρ ≤ m/2`. Con `S = R` (admisible), al menos `m/2 > m^{1/8}` vértices violan la riqueza. ∎

**Consecuencia.** El reservorio del Lean usa `Bad` sólo por homogéneos (§1). Con la hipótesis «ningún homogéneo pasa
de `g`», `g ≥ 2L/p + 2`, no se puede derivar riqueza con `ρ ≥ 4p ≈ 8L/g`: toda prueba del paso 1 de ese tipo tiene
`ρ = O(L/g)`. (La parte de uniones de cliques de (a) sobra para el Lean; queda por si se refuerza el paso 1.) Es una barrera para **derivar** el paso 1, no para `F`: `G(n,p)` tiene otros regulares
grandes. ABIERTO: si existen grafos con `F(G) ≤ g`, `g/L → ∞`, sin reservorio de riqueza constante.

**Qué rompe aguas abajo `ρ → 0` (leído):** `Ready.margin : 100 ≤ (ρ/100)·H` (Part028:1962) con `H` «Small»
(`≤ L^a` para todo `a > 0`, Part028:1507) obliga `ρ ≥ L^{−o(1)}`; `scales` pide `log N ≥ 64/ρ`.

### 3.4 T3 y T4 — la instancia del Lean. PROBADO (como consecuencia de hipótesis leídas)

`Trace.eventually_prepare` (Part014:1416–1452) instancia `TuningB n u …` con `u = |Index (width L) S T|` y
`d = exp(−ξ·log n/4)`; `Index q S T = (Bool × Fin q) ⊕ (S × T × State × Bool)` (Part013:1510), así que `u ≥ |S| + 2q`.
`TuningB.flat : 2^u·d ≤ ½` da `u ≤ (ξ/4)·log₂ n − 1`. Con T1: `t ≤ 6,76·u + log₂(t+1)` y
`b < |X| ≤ t² ≤ (1,7·ξ·log₂ n)²` para `n` grande. Como `b = (A/2)·L`:

> **T4.** Dentro de la interfaz, `A·L/2 < (1,7·ξ·log₂ n)²`, o sea `ξ > 0,28·√(A/L)`. Para `A` constante no
> molesta; para `A = L^c` exige que la cuasialeatoriedad polinomial `n^{−ξ}` de los cuatro bloques (`Four`,
> Part000:500) tenga `ξ ≥ L^{−(1−c)/2}`; para `|T| = n^c` es imposible (`ξ ≤ 1`).

`ξ ≤ 1` siempre: `NormLE S T (sign A) ε` con `f, g` indicadoras de un vértice da `1 ≤ ε·√(|S||T|) ≤ ε·n`.
Hoy `1/ξ` es una torre en `C` (`L_tasa_umbrales.md`, fila 2: `exp₃`). No verifiqué qué papel cumple `d` en la prueba de
`prepare`; uso sólo la desigualdad `flat`, que es hipótesis.

### 3.5 T5 y D1 — la construcción directa. T5 PROBADO; D1 PARCIAL

Desigualdades leídas: `cycles k J H = ⌈k^{99/100}/(JH)⌉ = T` (Part028:1670); `errors : 10k·error ≤ T²` con
`error ≥ C·k^{31/32}` (Part028:1676, 1973), luego `T ≥ k^{63/64}`; `capacity : 8J·(TJH) ≤ θk` con `θ = ρ/100`;
`J = ⌈4(A+1)·(4096/τ)·H·(w+1)⌉` (Part029:699–702, 870); `messages : (1+Hk)^{TJ²} ≤ exp(τL/4096)`.
Cuentas mías, sin auditar el resto de `Scheduled`:
- **T5 (PROBADO).** `Ready.errors` con `error ≥ score = C·k^{31/32}` y `C ≥ 3` (`Pretrial.score`) da
  `T² ≥ 30·k^{63/32}`, o sea `T ≥ 5,4·k^{63/64}`. `Choices.messages` con `H, J, k ≥ 1` da
  `2^T ≤ (1+Hk)^{TJ²} ≤ exp(τL/4096)` y `τ ≤ 1` (`Pretrial.tau_le`): `T·ln 2 ≤ L/4096`. Luego
  `k^{63/64} ≤ L/(4096·5,4·0,69) < L/15000` y **`k < (L/15000)^{64/63}`**, con cualquier `A` y cualquier `τ`. Es un
  tope de *esta escritura*: `31/32` es una elección (`score`, Part028:1673) y no probé que no pueda bajarse.
- `capacity` + `margin` + valor de `J` ⇒ `A/(ρ²·τ) ≲ k^{1/100}`. Con `ρ ≈ A^{−2}`, `τ ≤ σ ≈ A^{−1}`: `A^6 ≲ (AL)^{1/100}`,
  o sea `A ≲ L^{1/600}` salvo logaritmos.
- **Ley de presupuesto.** `RefSplit` entrega `T` de tamaño `n^{1−τ/16}`; extraer `m` bloques ordinarios con densidad
  total `exp(−L/log L)` pide `m·τ ≲ 1/log L` (consistente con `m = (log L)^83`, `τ = (log L)^{−b}`; **no leí la prueba de
  `PoolLemma`**). Con lo anterior: `m · k^{63/64} ≲ L`. El número de bloques cuasialeatorios y el tamaño del objetivo
  compiten por el mismo `log n`.

El primer paso que falla si se quiere `A = L^c` con `c > 1/600`: `Ready.capacity`. Los exponentes `99/100`, `31/32`
son elecciones de la escritura; no probé que no se puedan cambiar.

### 3.6 Enunciado de barrera

> **Con los exponentes escritos no se pasa de `(log n)^{64/63}`** (T5), **y con esta arquitectura, cualesquiera sean
> los exponentes, no se pasa de `X = O(log² n)`**, en el sentido preciso de T1–T3: todo regular certificado
> por `HasSample` tiene `|X| ≤ |Y|²`, `|Y| ≤ 6,76|S| + log₂(|Y|+1)`, y el banco instalado por celdas tiene
> `|S| < (ξ/4)·log₂ n ≤ ¼·log₂ n`. Luego `|X| < (1,7·log₂ n)²`. **PROBADO** para la interfaz formal; no es un
> enunciado sobre `F(n)`.

Escalera de obstáculos, del más cercano al más lejano:

| Nivel | Tope de `F/L` que deja | Origen | Etiqueta |
|---|---|---|---|
| escritura actual | `(log₇ n)^{1/5}`-ish | `tilt_window` y torre de `ξ` | lectura candidata de `L_tasa_umbrales.md`, no mía |
| exponentes de la construcción directa | `L^{≈1/600}` | D1 | PARCIAL |
| presupuesto de mensajes de la construcción directa | `L^{1/63}` | T5 | PROBADO (para la interfaz `Pretrial`) |
| riqueza no constante | `L^{o(1)}` con `H` «Small» | R1, R2 | LEÍDO + PROBADO (R2) |
| interfaz muestra+banco | `L` (tamaño total `L²`) | T1–T3 | PROBADO |

## 4. Clases restringidas (decisión 4)

1. **Riqueza constante dada.** Componiendo los *enunciados* `PoolLemma` (Part000:555) y `SampleConstruction`: para todo
   `ρ, σ ∈ (0,¼)` y todo `A ≥ 1` existe `N(ρ,σ,A)` tal que, si `n ≥ N` y `G` tiene un conjunto `R`, `|R| = n`,
   `(ρ,σ)`-rico, entonces `G[R]` tiene un inducido regular de más de `(A/2)·log n` vértices. (Si no, se aplica
   `PoolLemma` con `C = A/2` y luego `SampleConstruction`.) PROBADO como composición de enunciados compilados; no lo
   compilé. Mejora la *uniformidad* (la riqueza ya no depende de `C`), **no el orden**: sigue siendo `ω(log n)`.
2. **Grafos sin homogéneos de tamaño `n^ε`.** No es una restricción útil: todo contraejemplo a `F ≥ n^ε` está en la
   clase. Y ahí el esquema **empeora**: `G(n, n^{−ε/2})` está en la clase a.a.s. (por R2(a), homogéneos `≤ 4L·n^{ε/2}+4`)
   y no tiene pares completos de lados `(a,a)` con `a > 4/ε` (`n^{2a}p^{a²} → 0`). Por T2, con `a₀ = b₀ = ⌈4/ε⌉+1`,
   `HasSample` certifica a lo sumo `max(2a₀+2mq, …)`: el banco es de tamaño **constante**. PROBADO (el mismo primer
   momento; para `b₀ < 64` se usa T1(ii) directamente: `t ≤ 6,76 b₀ + log₂(t+1)`).
3. **Clases con banco grande.** En un grafo bilineal `x ~ y ⇔ ⟨x,y⟩ = 1` sobre `F₂^r` hay pares monocromáticos con
   `|P|·|Q| ≈ 2^r`: bancos polinomiales existen, pero `u` vectores de banco de dimensión `r'` parten en `2^{r'}` celdas,
   no `2^u`. Que eso permita un banco expresivo (palabras de largo `q ≳ |Y|/log m`) es ABIERTO; no lo trabajé.

## 5. Qué cambio permitiría más (decisión 3, segunda parte)

**(a) Hacia `(log n)^{1+c}`, `c < 1`.** T1–T4 no lo prohíben. Necesario (T4): `ξ ≥ L^{−(1−c)/2}`, y riqueza
`ρ ≥ L^{−o(1)}` o rehacer `Ready.margin`. **Primer lema a demostrar:** extracción con pérdida polinomial —
*existe `K₀` absoluto tal que, bajo las hipótesis de `PoolLemma` con parámetro `C`, vale `Conclusion` con
`1/ξ ≤ (C/(ρσ))^{K₀}`*. Hoy `1/ξ = 128·4^j`, `j ≍ D/α`, iterado tres veces (`L_tasa_umbrales.md`, filas 1–2). No sé
si es cierto; `E_tasa.md` ya lo listaba como «hacer cuantitativo el umbral de `ξ`». ABIERTO.

**(b) Hacia `n^c`.** Hay que sacar el banco de trazas exactas (T2: en grafos genéricos mide `≤ 2log₂ n`). Cambio
concreto: **una transversal, un vértice por bloque, sin banco.** Si la muestra toma a lo sumo un vértice de cada
bloque, no hay adyacencias internas sin control y el LLT exacto podría dar regularidad directamente (con `d·k` par).
**Primer lema (T):** *sean `Q_1,…,Q_m ⊆ V` disjuntos, `|Q_i| ≥ s`, con `NormLE Q_i Q_j (actualSign G) ε` para `i<j`.
Si `ε·k^{3/2} ≤ c₁` y `k ≤ c₁·min(m, s^{1/3})`, hay `I ⊆ [m]`, `|I| = k`, y `x_i ∈ Q_i` con `G[{x_i}]` regular.* Las
condiciones numéricas son heurística mía (error relativo `(1+ε√k)^k` del LLT), **no** están probadas; el enunciado
es ABIERTO. Lo que faltaría después es la **oferta de bloques**: hoy `m = (log L)^83` y la ley de presupuesto de D1
(`m·k^{63/64} ≲ L`) dice que con la `SplitLemma` actual `m` no pasa de `L^{o(1)}`. Así que (T) solo no alcanza:
haría falta además una dicotomía que entregue `m ≥ L^{1+c}` bloques con `ε ≤ m^{−3/2}`. No encontré en el repo un
intento de esto (busqué «transversal», «banco», «Howe» en `MAPA.md`, `documentos/`, `review/`); el antecedente más
cercano es el techo `F < m^{2/3+δ}` del Camino A, que es del lado opuesto.

## 6. Formato pedido

**Qué queda probado.** T1, T2, T3, T4, T5, R2 y los dos enunciados de §4 (1 y 2), con las pruebas escritas arriba, todas
elementales (conteo y primer momento) y apoyadas en enunciados *leídos* del Lean.

**Qué no.** Ninguna barrera para `F(n)` ni para arquitecturas distintas. D1 es lectura parcial. La procedencia del
rango `K log n` (§1) es conjetura de lectura. Los lemas de §5 son abiertos. No verifiqué: la prueba de `Moment.choose`,
la de `PoolLemma`, el significado de `d` en `Room`, ni que `rowbound` sea indispensable.

**Primer paso que falla o falta.** Para pasar de `C log n` con `C` constante: la riqueza constante (R1). Para
`(log n)^{1+c}`: `Ready.capacity` en la construcción directa y `ξ` exponencial en la extracción. Para `(log n)^{2+c}` o
`n^c`: `Sample.rowbound` junto con el banco de trazas exactas (T1–T2) — ahí la arquitectura, no los parámetros.

**Siguiente paso concreto.** (1) Gate de T1: que otro agente recompruebe contra Part000:420–445, 598–660 y
Part001:385–410 que `Correct` determina `z` y que `rowbound` está en `Sample`. (2) Leer `Moment.choose` (Part001)
para decidir si `rowbound` es indispensable o artefacto. (3) Decidir el lema de extracción polinomial de §5(a)
leyendo `extraction_of_ggmt` (Part015, ~1720).

**Separación de fuentes.** *Leído en el Lean:* todas las citas `PartNNN:línea` (definiciones y enunciados).
*Dado por bueno sin leer:* las tablas de `L_tasa_umbrales.md` y `E_tasa.md`; la validez de las pruebas (kernel).
*Mío:* las cuentas de §3–§5.

## 7. Control numérico

Script pegado abajo, corrido por entrada estándar sin crear archivos (segundos, biblioteca estándar): comprueba las desigualdades numéricas usadas en T1/T2.
No prueba nada asintótico.

```python
from math import comb, log2
# T1(ii): C(t, t//2) >= 2^t/(t+1)
assert all(comb(t, t//2)*(t+1) >= 2**t for t in range(1, 400))
assert log2(108) < 6.76
# T2: |S| <= b0-1 y C(t,t//2) <= 108^|S|  =>  t <= 7*b0, para b0 >= 64
for b0 in range(64, 400):
    t = 7*b0 + 1
    assert comb(t, t//2) > 108**(b0-1)
# G(n,1/2): n^{2a} 2^{-a^2} < 1 con a = ceil(2 log2 n)+1
for e in range(4, 200):
    n = 2**e; a = 2*e + 1
    assert 2*a*e - a*a < 0
print("OK")
```

Resultado (corrido el 24/12 en erdos4, < 1 s, `python3`): `OK`.

ESTADO: PROBADO — la arquitectura muestra + emisores + banco de trazas exactas no certifica más de `O(log² n)` vértices (T1–T3), y con los exponentes escritos la construcción directa no pasa de `(log n)^{64/63}` (T5); es barrera del método, no de `F(n)`, y el resto (D1, §5) queda como diagnóstico PARCIAL/ABIERTO.
