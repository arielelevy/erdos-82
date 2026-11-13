# Frente C2 — Barrera en θ: curva exacta de `H_r`, cierre de los bordes y estado de `P_L`

**Frente C2 · claude (claude-fable-5-2) · 2026-11-11 · SIN GATE.**
Procedencia: sesión única del frente C2 de la ola 2 de la factory del 11/11 (`../FACTORY.md` §4bis).
Leído antes de escribir: `FACTORY.md`, `A/INFORME.md`, `C/INFORME.md`, `E/INFORME.md`,
`equipo_2026-10-07/C3_superlog_reduccion.md`. `grep` en `documentos/` e `historia/` de «spread relativo»,
«regularización de testigos», «pareja variable», «todas las parejas»: los tres resultados nuevos de abajo
(T2-regularización, T3, N1) no estaban escritos.
Código: `codigo/factory_2026-11-11/C2/` (Julia 1.12.6 sin paquetes, ≤ 4 hilos, instrumento propio: no
importa nada de `A/`, `C/`, `E/`). **Nada de esto sube etiqueta en `MAPA.md`. #82, Q y la forma
de pareja variable siguen Abiertos.**

## 0. Resultado en doce líneas

| # | Enunciado | Etiqueta |
|---|---|---|
| T1 | Curva de `H_r(G)`, todo `D`: `h_D ≤ max(2D+2n, N+D+n, 2N)`; para `G` vacío/completo `h_D = max(2N, 2D+2n)` **exacto** | **Probado** (sin gate) + verificado literal y por enumeración |
| REG | Regularización: ¬#82 y **un solo** `P_{L₁}` (cualquier pareja, `L₁ > λ*`) ⟹ testigos `F ≤ C ln n` con `spr/n → 0` | **Probado** (sin gate; nuevo) |
| T2 | Barrera **para todo `θ ∈ [½, 1)`, sin `θ_max`**: `ρ_L ≤ θ_L + (1−θ_L)/(2r_L)`, `a_L ≤ log₂(1+1/(2r_L))`, `L·a_L < 1,94·λ*`, `limsup ≤ λ*/ln 2` | **Probado** (sin gate; unifica A §5.4 y E/C7 y los mejora) |
| T3 | Pareja fija **literal** de C3 con `θ_L < ½`: `L·a_L ≤ λ*` (sin `H_r`, sin Q) | **Probado** (sin gate; nuevo) |
| COR | `P_L` literal de C3 §3 con `sup L·a_L = ∞` **⟺ #82, para todas las parejas** | **Probado** (sin gate) |
| N1 | Ninguna sustitución `Q[G]` crea una obstrucción a todas las parejas: sólo transporta la de `G`, y exige `Ψ(G) ≥ 2^{1−o(1)}Ψ(H)` | **Probado** (sin gate; nuevo) |
| EX | ¬#82 ∧ Q ⟹ existen hosts que obstruyen todas las parejas a nivel `a < λ*/L + o(1)` (no constructivo, contrarrecíproco de U) | **Reducción** (condicional a U de C, sin gate) |
| TC | Qué queda: pareja fija con `spr⁺` y `θ < ½`, `ρ ≤ ½` (problema finito sobre cocientes, TC-Q); pareja variable (equivale a «Q ⟹ #82») | **Abierto**, enunciados en §6 |

Respuesta corta a los cuatro puntos del encargo:
1. La barrera vale en todo `[½, 1)` con constante `λ*/ln 2`; **no se degrada como `1/(1−θ)`**. El borde
   `θ → 1` se cierra porque la propia familia `P_L` permite regularizar los testigos (REG). En `H_r(G)`
   con `G` irregular sí hay pasos de `θ` cerca de 1 con `a` grande (ejemplo exacto, §3.3); con `G` de
   spread relativo `→ 0` no.
2. Curva exacta verificada: 8.944 pares `(G, D)` literales y 3.971 `(n, r, D)` enumerados, 0 violaciones;
   controles negativos fallan como deben.
3. No hay construcción explícita y **no puede salir de sustituciones** (N1). Bajo ¬#82 ∧ Q la familia
   existe (EX). Bajo ¬#82 ∧ ¬Q no sé construirla; el enunciado que falta está en §6.
4. Estado de `P_L` en una página: §7.

## 1. Definiciones

Logaritmos naturales salvo `log₂`. `F`, `f`, `spr`, `λ* = liminf f(n)/ln n ∈ (0, ∞]` como en A §4;
¬#82 ⟺ `λ* < ∞`. `spr⁺ = max(spr, 1)`. `h_D(H) = max{|S| : spr(H[S]) ≤ D}`.

**`P_L(ρ, θ)` (literal de C3 §3).** `ρ, θ ∈ (0,1)` con `a(ρ,θ) := 1 − ln(1/ρ)/ln(1/θ) > 0` (o sea
`θ < ρ`). Existe `m₀ = m₀(L, ρ, θ)` tal que todo `H` con `|H| ≥ m₀`, `F(H) ≤ L ln|H|`, `spr(H) > 1`
tiene `H'` inducido con `|H'| ≥ ρ|H|` y `spr(H') ≤ θ·spr(H)`. O sea `h_{⌊θ·spr(H)⌋}(H) ≥ ρ|H|`.

**`P⁺_L(ρ, θ)`.** Igual con `spr(H') ≤ max(1, θ·spr(H))`. Coincide con la literal si `θ ≥ ½`.

**Exponente de pareja variable de un host** (`s = spr(H) ≥ 2`, `m = |H|`):

    A(H) := max_{1 ≤ D < s} [ 1 − ln(m/h_D(H)) / ln(s/D) ].

Es el mejor `a` de (★) del Teorema U de C con `β = 0`, `κ = 0` (un inducido regular cuenta como `D = 1`).
`A(H) ≤ 0` ⟺ ningún inducido propio baja el spread por vértice `Ψ = spr⁺/|·|`. Con `s = 2`:
`A(H) = log₂(2h₁(H)/m)`: **toda pareja es halving**.

`H = H_r(G) = P4[rG, K_r[G], K_r[G], rG]`, `|G| = n`, `N = rn`, `|H| = 4N`, `s = spr(H) = 2N − n + s_G`
(A §1; reverificado literal, 0 diferencias en 1.272 instancias). `κ_G := s_G/n ∈ [0, 1)`.

## 2. T1 — la curva retención-vs-contracción de `H_r(G)`

**Teorema T1 (Probado, sin gate).** Para todo `G`, `r ≥ 1` y todo entero `D ≥ 0`:

    h_D(H_r(G)) ≤ max(2D + 2n,  N + D + n,  2N).                                   (1)

Con `ν(G) := dg(G) + dg(Ḡ) + 1 ≤ n` (degeneraciones) vale también con `ν` en lugar de `n`.
Si `G` es vacío o completo, para `0 ≤ D ≤ s − 1 = (2r−1)n − 1`:

    h_D(H_r(G)) = max(2N, 2D + 2n)       (exacto),                                  (2)

y `h_D = 4N` para `D ≥ s`.

*Prueba.* (1) es la desigualdad (DB) de A §2 con `D'` arbitrario (A la prueba para todo `D' ≥ 0`; la
rehice: en el patrón de cuatro partes, comparar un vértice de grado interno mínimo de una traza de `A`
con uno de co-grado mínimo de una traza de `B` da `a + c ≤ D + dg(G) + dg(Ḡ) + 1`; ídem `b + d`; los
patrones de tres partes dan `N + D + ν`; los de dos, `2N`). Para (2), con `s_G = 0` el máximo de (1) es
`max(2N, 2D+2n)` porque `N + D + n` nunca supera a los otros dos. Cota inferior con `G = I_n`:
`k = min(r, ⌊(D+n)/n⌋)`, tomar `k` copias enteras en `B` y en `C` y `x = D + n − kn ∈ [0, N]` vértices en
`A` y en `D`. Grados: `kn` en las puntas, `2kn − n + x` en los centros; spread `kn − n + x = D`, tamaño
`2(kn + x) = 2D + 2n`. Y `B∪C` es regular de orden `2N`. Para `K_n`: el complemento de `H_r(K_n)` es
`H_r(I_n)` y el spread de un inducido es invariante por complemento. ∎

**En coordenadas `(ρ, θ)`** (`D = ⌊θs⌋`). Para todo `G` y `θ ∈ (0,1)`:

    ρ_H(θ) ≤ max( ½ ,  θ + [(1−θ) + θκ_G]/(2r) ,  ¼ + θ/2 + [(1−θ) + θκ_G]/(4r) ),      (3)

y para `θ ≥ ½` el máximo es el segundo término, que es `< θ + 1/(2r)` (la cota de A §5.4).
Para `G` vacío/completo (y, en el límite, para toda sucesión con `κ_G → 0`):

    ρ_r(θ) = max( ½ ,  θ + (1−θ)/(2r) ),     quiebre en θ*_r = (r−1)/(2r−1) < ½.          (4)

**Curva de exponentes de `H_r` (caso `κ → 0`):**

    a_r(θ) = 1 − ln 2 / ln(1/θ)                       si θ ≤ θ*_r      (los dos centros o las dos puntas),
    a_r(θ) = ln(1 + (1/θ − 1)/(2r)) / ln(1/θ)         si θ ≥ θ*_r      (copias enteras, a = d, b = c).

`a_r` es decreciente en `θ`: vale `→ 1` cuando `θ → 0`, `≈ 1/(2(r−1) ln 2)` en `θ*_r`,
`log₂(1 + 1/(2r))` en `θ = ½` y **`→ 1/(2r)` cuando `θ → 1`**. En todo `[½, 1)`:

    a_r(θ) ≤ log₂(1 + 1/(2r)) < 1/(2r ln 2)                                          (5)

(la recta `1 + (u−1)/(2r)` queda bajo la cóncava `u^c`, `c = log₂(1+1/(2r))`, en `u = 1/θ ∈ [1, 2]`,
porque coinciden en los extremos).

**Cotas inferiores para `G` general** (por completitud): `h_D ≥ 2N` si `D ≥ s_G`; copias enteras:
`h_D ≥ 2n·min(2r, ⌊(D + n − s_G)/n⌋)`; y por trazas iguales `T` en todas las copias de los centros,
`h_D(H) ≥ 2r·h_D(G)` (el paso «dentro de `G`», que gobierna `θ < s_G/s`).

## 3. T2 — la barrera en todo `[½, 1)`

### 3.1 Lema de regularización

**Lema REG (Probado, sin gate; nuevo).** Supongamos `λ* < ∞` y que vale `P⁺_{L₁}(ρ₁, θ₁)` para **algún**
`L₁ > λ*` y **alguna** pareja (`θ₁ < ρ₁`, cualquier `θ₁ ∈ (0,1)`). Entonces para todo `C > λ*` existen
grafos `G'_j` de órdenes `n'_j → ∞` con

    F(G'_j) ≤ C ln n'_j      y      spr(G'_j)/n'_j → 0   (de hecho ≤ (n'_j)^{−c}, c > 0).

*Prueba.* Fijar `K` con `λ* < K < min(C, L₁)` y `x ∈ (max(K/C, K/L₁), 1)`; `τ := (1−x)/ln(1/ρ₁)`.
Hay `G_j`, `n_j → ∞`, `F(G_j) ≤ K ln n_j`. Cadena `H₀ = G_j`, `H_{i+1}` = el inducido que da `P⁺_{L₁}`,
durante `t = ⌊τ ln n_j⌋` pasos o hasta que `spr(H_i) ≤ 1`. Todo host de la cadena tiene
`|H_i| ≥ ρ₁^t n_j ≥ n_j^x`, luego `F(H_i) ≤ F(G_j) ≤ K ln n_j ≤ (K/x) ln|H_i| ≤ L₁ ln|H_i|`: está en la
clase `L₁`, y para `j` grande supera `m₀`; el paso es aplicable mientras `spr > 1`. Sea `G'_j` el
último host. `F(G'_j) ≤ (K/x) ln n'_j ≤ C ln n'_j`. Si la cadena paró por spread, `spr(G'_j) ≤ 1` y
`spr/n' ≤ n_j^{−x}`. Si no, mientras `θ₁·spr > 1` cada paso multiplica el spread por `≤ θ₁` y el orden
por `≥ ρ₁`: `spr(G'_j)/n'_j ≤ (θ₁/ρ₁)^t → 0`; y si algún paso cayó en la rama `spr ≤ 1` de `P⁺`, se paró. ∎

Lectura: bajo ¬#82, **o no vale ningún `P_L` por encima de `λ*`, o hay testigos casi regulares a escala
relativa**. No dice que haya testigos de spread acotado (eso sería ¬Q); dice `spr = o(n)`.

### 3.2 Teorema

**Teorema T2 (Probado, sin gate).** Supongamos `λ* < ∞`. Sea `L > 4λ*`, `r_L := ⌈L/(2λ*)⌉ − 1 ≥ 2`, y
supongamos que vale `P_L(ρ, θ)` con `θ ∈ [½, 1)`. Entonces

    ρ ≤ θ + (1−θ)/(2r_L),        a(ρ,θ) ≤ a_{r_L}(θ) ≤ log₂(1 + 1/(2r_L)),

    L·a(ρ,θ) ≤ L·log₂(1 + 1/(2r_L)) ≤ 6·log₂(5/4)·λ* < 1,94·λ*,       limsup_{L→∞} sup L·a ≤ λ*/ln 2.

Sin usar REG (o sea sin hipótesis sobre `G`), la misma cuenta da la forma incondicional en `G`:
`ρ < θ + 1/(2r)`, `a < ln(1 + 1/(2rθ))/ln(1/θ)`, que es la de A §5.4 y la de E/C7 con mejor constante
(`1/(2r)` en lugar de `2/r`, sin el factor `(1−τ)^{-1}` ni el `o(1)`), y que se vacía cuando `1−θ ≲ 1/r`.

*Prueba.* `r = r_L` cumple `2rλ* < L`. Elegir `C` con `λ* < C < L/(2r)`. El propio `P_L(ρ,θ)` sirve de
`P_{L₁}` en REG (`L > λ*`, `a > 0`): hay `G'_j` con `F(G'_j) ≤ C ln n'_j` y `κ_j = spr(G'_j)/n'_j → 0`.
Con `r` ya fijo, `H_j = H_r(G'_j)`: `F(H_j) = 2rF(G'_j) ≤ 2rC ln n'_j ≤ L ln|H_j|` (Lema F(c) de A),
`spr(H_j) ≥ rn'_j > 1`, `|H_j| → ∞`. `P_L` da `S` con `|S| ≥ ρ·4N` y `spr(H_j[S]) ≤ θ·spr(H_j)`. Por (3),
`ρ ≤ θ + [(1−θ) + θκ_j]/(2r)` para todo `j` grande; `j → ∞`. El resto es (5) y aritmética: en
`L ∈ (2rλ*, 2(r+1)λ*]`, `L·log₂(1+1/(2r)) ≤ 2(r+1)λ* log₂(1+1/(2r))`, máximo en `r = 2`. ∎

Orden de cuantificadores: `λ*` (¬#82); `L`, la pareja y `m₀`; `r` y `C` en función de `L`; al final
`j → ∞`. No se usa monotonía en `L` ni que `P_L` valga para más de un `L`.

**Corolario T2′ (también mejora `θ = ½`).** `P_L(ε)` de A con `ε > 0` y `L > 4λ*` ⟹ `ε ≤ 1/(2r_L)`
(A tenía `ε < 1/r_L`): `limsup L·ε_L ≤ λ*` en vez de `2λ*`. La mejora viene de usar testigos
regularizados (`D ≈ N − n/2` en lugar de `N − 1`).

### 3.3 Qué pasa exactamente en `θ → 1`

- **La barrera no se degrada.** Con testigos regularizados la curva es (4) y `a_r(θ) → 1/(2r)`:
  `L·a_L` queda acotado por `λ*/ln 2 + o(1)` uniformemente en `θ_L ∈ [½, 1)`. La degradación `1/(1−θ)`
  de A §5.4 / C7 es un artefacto de no controlar `s_G`: en (3) el único término que crece cuando
  `θ → 1` es `θκ_G/(2r)`.
- **Sí hay pasos reales con `θ`, `ρ` cerca de 1 y `a` grande en `H_r(G)` si `G` tiene palanca.**
  `G = K_{n−1} ⊔ K_1`: quitar el vértice aislado de las `2r` copias de las puntas deja `4N − 2r` vértices
  y spread `2N − r − n` (antes `2N − 2`): `ρ = 1 − 1/(2n)`, `θ ≈ 1 − 1/(2n) − 1/(2r)`,
  **`a ≈ n/(n + r)`**. Literal (`c2_palanca.jl`): `(n,r) = (3,2)`: `h_7 = 20` de 24, `a = 0,4888` contra
  `log₂(5/4) = 0,3219`; `(6,1)`: `a = 0,8745` contra `0,585`. Versión F-chica: `G = (G₀ ∨ G₀) ⊔ K_1` da
  `a ≈ δ(G)/(δ(G)+r) → 1` con `F ≤ 2F(G₀) + 1`. O sea: **`H_r(G)` con `G` mal elegido no obstruye
  `θ → 1`**; lo que obstruye es `H_r` sobre testigos regularizados, y REG los provee.
- **Lo que T2 no cubre:** nada en `[½, 1)`. La forma incondicional en `G` (sin REG) sólo importa si se
  quiere una cota para un host concreto.

## 4. T3 — el borde `θ < ½`

### 4.1 La forma literal muere sola

**Teorema T3 (Probado, sin gate; nuevo).** Supongamos `λ* < ∞`. Si vale `P_L(ρ, θ)` (literal) con
`θ < ½`, entonces `L·a(ρ,θ) ≤ λ*`.

*Prueba.* Si no, hay `K` con `λ* < K < L·a`. Testigos `G`, `n → ∞`, `F(G) ≤ K ln n`. Cadena de C3 §3:
todo host tiene `|H_i| ≥ ρ n^{a}` y `F(H_i) ≤ K ln n < L ln|H_i|` para `n` grande: nunca sale de la
clase y siempre supera `m₀`; la cadena sigue hasta `spr ≤ 1`.
(i) Si pasa por un host con `1 < spr(H_i) < 1/θ`: el paso siguiente tiene `spr < 1`, es **regular**, de
orden `≥ ρ² n^{a} > K ln n`. Contradicción con `F(G) ≤ K ln n`.
(ii) Si no, termina en `T*` con `spr(T*) ≤ 1`, `M = |T*| ≥ ρ n^a`. Si `T*` es regular, contradicción
igual. Si tiene grados `d` y `d+1`: agregar un vértice `x` adyacente a `d+1` vértices de `T*`, entre
ellos uno de grado `d+1`, dejando afuera uno de grado `d` (posible: `d + 1 ≤ M − 1`). `T⁺ = T* + x`
tiene grados en `{d, d+1, d+2}` con los dos extremos presentes: **spread exactamente 2**.
`F(T⁺) ≤ F(T*) + 1 ≤ K ln n + 1 < L ln(M+1)` para `n` grande. `P_L` aplicado a `T⁺` da `H'` con
`spr(H') ≤ 2θ < 1`: regular, de orden `≥ ρ(M+1) > K ln n + 1`. Contradicción. ∎

No usa `H_r` ni Q. El mecanismo es de definición: con `θ < ½` la forma literal exige, en un host de
spread 2, un **regular lineal**. La cadena fabrica ese host.

**Corolario COR (Probado, sin gate).** Son equivalentes: (a) #82; (b) existe `Λ ⊆ (0,∞)` no acotado y
parejas `(ρ_L, θ_L)`, `L ∈ Λ`, con `P_L(ρ_L, θ_L)` literal y `sup_Λ L·a_L = ∞`. **Sin restricción sobre
`θ_L` y sin endgame.**
*Prueba.* (a)⟹(b) por vacuidad (A §4). (b)⟹(a): si `λ* < ∞`, T2 da `L·a_L < 1,94λ*` cuando `θ_L ≥ ½`,
`L > 4λ*`; T3 da `L·a_L ≤ λ*` cuando `θ_L < ½`; y `L·a_L < L ≤ 4λ*` si `L ≤ 4λ*`. ∎

### 4.2 La forma con `spr⁺` y `θ < ½`: qué queda

La forma con sentido para `θ < ½` es `P⁺` (aterrizar en `spr ≤ 1` está permitido; la reducción de C3
con Q no cambia: un paso final extra cuesta `ρ`). Para `P⁺_L(ρ, θ)`, `θ < ½`, bajo ¬#82:

- **(Probado, T1 + REG)** `ρ ≤ max(½, θ + (1−θ)/(2r))` para todo `r ≥ 2` con `2rλ* < L`. En particular
  `ρ ≤ ½` si `θ ≤ θ*_{r_L}`, y `a ≤ max(1 − ln 2/ln(1/θ), O(1/r_L))`. Luego `sup L·a_L = ∞` obliga a
  **`θ_L < θ*_{r_L}`, `ρ_L ≤ ½` y `L·(½ − θ_L) → ∞`** a lo largo de la subsucesión. La región no obstruida es
  exactamente la del paso «dos centros / dos puntas»: `ρ = ½`, `θ < ½ − ω(1/L)`.
- **(Probado, mismo argumento que T3)** `P⁺_L(ρ,θ)` con `L·a > λ*` ⟹ ¬Q en clase: hay terminales
  `T*` grandes con `F(T*) ≤ (λ*/a + o(1)) ln|T*|`; y todo host F-chico de spread `s ∈ (1, 1/θ)` tiene un
  inducido de spread ≤ 1 con fracción `≥ ρ`.
- **(Abierto)** obstrucción a `(ρ, θ) = (½, θ₀)`, `θ₀ < ½` fijo. `H_r` no sirve (4). Lo que haría falta
  es TC-Q (§6.3).

## 5. Punto 3 — ¿una familia que obstruya todas las parejas a la vez?

Pregunta: bajo ¬#82, hosts en clase `L` con `A(H) = O(1/L)`.

### 5.1 Existen si vale Q (no constructivo)

**Proposición EX (Reducción; condicional al Teorema U de C, sin gate).** Si `λ* < ∞` y vale (Q-cl),
para todo `L > 0`, todo `a > λ*/L` y todo `N` hay un host `H` con `|H| ≥ N`, `F(H) ≤ L ln|H|`,
`spr(H) > 1` y `A(H) < a` (incluso con tolerancia `κ` en el paso final).
*Prueba.* Si no, vale `P^pot_L` de C con ese `a`, `β = 0`; con `K ∈ (λ*, La)` la prueba de U da
contradicción. ∎

O sea: **¬#82 ∧ Q ⟹ la familia existe, al nivel `λ*/L`**. No es una construcción: son los hosts
donde se atasca la cadena.

### 5.2 Las sustituciones no la pueden construir

**Proposición N1 (Probado, sin gate; nuevo).** Sea `H = Q[G]` con el mismo `G` (orden `n`) en los
`q ≥ 2` nodos de `Q`. Entonces `spr(H) = n·spr(Q) + s_G`, y:
1. Si `Q` es regular: `h_D(H) ≥ q·h_D(G)` para todo `D`, luego `A(H) ≥ A(G)`; y `F(H) ≥ F(Q)F(G)`.
2. Si `Q` no es regular: dos módulos cualesquiera inducen `2G` o `G ∨ G`, de spread `s_G`. Entonces
   `A(H) ≥ 1 − ln(q/2)/ln(spr(H)/spr⁺(G))`. Para `A(H) ≤ a` hace falta

       Ψ(G) ≥ 2·(q/2)^{−a/(1−a)}·Ψ(H),        Ψ = spr⁺/orden.

*Prueba.* (1) Con la misma traza `T` en todos los módulos, el grado es `deg_Q(x)|T| + deg_{G[T]}(v)`,
constante en `x`. (2) `ρ = 2/q`, `θ = spr⁺(G)/spr(H)`, y `Ψ(G)/Ψ(H) = q·s_G/spr(H)`. ∎

Consecuencias:
- Sobre testigos regularizados o terminales (`Ψ(G) → 0`) toda sustitución con cociente irregular fijo
  tiene `A → 1`. Es lo que pasa en `H_r`, `Q_t`, `Q4[R_r]` (C §7.4), ahora como lema general.
- Para obstruir, cada nivel de sustitución necesita que el módulo sea **el doble de irregular por
  vértice** que el host. Como `Ψ ≤ 1`, una torre homogénea tiene profundidad `≤ log₂(1/Ψ(H))` y **en el
  fondo queda un `G₀` que ya debe obstruir todas las parejas** con `Ψ(G₀) ≥ 2^{prof}Ψ(H)`.
  La sustitución transporta la obstrucción; no la crea. (Coincide con C: cada nivel de `H_r` iterado
  deja un paso de exponente ≥ 0,415.)

### 5.3 Los tres candidatos del encargo

- **`R[G]`, `R` regular.** Por N1(1) `A(R[G]) ≥ A(G)` y la clase empeora (`F ≥ F(R)F(G)`): no gana nada.
  El descenso a `G` no contrae spread, pero tampoco hay nada que obstruya que no estuviera en `G`.
- **Productos no modulares.** Se pierde el control de `F`. Cuenta para `G □ K_2`: un regular es un par
  `(S₁, S₂)` con `I = S₁∩S₂`; los vértices de `I` tienen grado `c−1` en `G[S₁]` y en `G[S₂]`, y los de
  `S_i∖I` grado `c`. O sea `G[S₁]`, `G[S₂]` son inducidos de **spread ≤ 1** que comparten su clase baja.
  `F(G □ K_2)` no se acota por `F(G)` con el argumento K19: se acota por la estructura de spread ≤ 1 de
  `G`, que es Q. Lo mismo impide correr los grados de un terminal en `+1` (agregar un matching perfecto)
  con `F` controlado, que es lo que haría falta para armar hosts de spread 2 por niveles.
- **Hosts de spread `O(1)`.** Con `s = 2`, `A(H) = log₂(2h₁/m)`: obstruir todas las parejas es resistir
  el halving `2 → 1` a nivel `O(1/L)`. Bajo ¬#82 ∧ ¬Q hay terminales F-chicos `T*` y hosts de spread
  exactamente 2 (`T* + x`), pero ése se parte trivialmente (`T*` mismo). `T₁ ⊔ T₂` con ventanas `[d,d+1]`
  y `[d+1,d+2]` resistiría salvo estructura adicional (p. ej. que `T₂` tenga un conjunto `Y`
  casi-perfectamente dominante, cada vértice restante con 1 o 2 vecinos en `Y`); eso no se puede
  excluir para `T` arbitrario, y tampoco sé fabricar `T₂` desde `T₁` (cuenta sin cómputo). **Abierto**; es el caso mínimo (§6.2).

**Censo (Medido, `c2_censo_A.jl`).** Todos los grafos etiquetados con `s ≥ 2`, `n ≤ 7` (2.013.494 a
`n = 7`): **ninguno tiene `A(H) ≤ 0`**. Mínimo de `A` por `(n, s)`: `n = 6`: 0,415 (`s=2`), 0,631, 0,737;
`n = 7`: 0,515 (`s=2`), 0,620, 0,596, 0,698. ⚠ Trampa del `m` chico: a estos órdenes `F/m ≥ 3/7`; no dice
nada asintótico. Sirve sólo como control de que el instrumento no fabrica obstrucciones.

### 5.4 Combinación con A1 (COLAPSO) de E

**(Condicional a A1, Abierto.)** Si vale A1 con constante `C`, tomar `ε₀` con `2Cε₀ < ½`. Todo host
con `s ≫ √(m ln m)` o tiene halving con ganancia `ε₀` (`a ≥ log₂(1+ε₀)`) o tiene un paso
`(½ − Cε₀, Cε₀)`: `A(H) ≥ a₀(C) > 0`, constante absoluta. Entonces, para `L > λ*/a₀`, **los hosts de EX
tienen `spr(H) = O(√(m ln m))`**: la obstrucción a todas las parejas, si existe, vive en spread chico.
Es la lectura conjunta de FACTORY §4bis, ahora como implicación.

## 6. Enunciados que quedan (Abiertos)

**6.1 Pareja variable.** `P^var`: para cada `L` hay `a_L > 0`, `sup L·a_L = ∞`, tal que todo `H` grande
en clase `L` con `spr > 1` tiene `A(H) ≥ a_L`. Hechos (Probados sin gate o Reducción):
`#82 ⟹ P^var` (vacío); `P^var ∧ Q ⟹ #82` (U); `¬#82 ∧ P^var ⟹ ¬Q` con
`λ₁* ≤ inf_L λ*/a_L` (`λ₁*` = el `liminf F/ln m` sobre spread ≤ 1). Luego

    P^var  ⟺  ( #82  ∨  [¬Q ∧ descenso con exponente desde todo host F-chico a un terminal F-chico] ).

**Probar `P^var` incondicionalmente es probar «Q ⟹ #82».** Y `P^var` equivale a #82 por gadget si y
sólo si de terminales F-chicos se puede construir un host F-chico Ψ-minimal.

**6.2 Teorema de curva, forma mínima (TC-2).** *Para cada `L` existe `ε_L > 0` con `sup L·ε_L = ∞` tal
que todo host grande con `F ≤ L ln m` y **spread exactamente 2** tiene un inducido de spread ≤ 1 con
`≥ (1+ε_L)m/2` vértices.* Es el caso `s = 2` de `P^var` (y de toda forma `P⁺`). Una refutación sería
un «gadget de spread 2»: de `T` con `spr ≤ 1` construir `H` con `spr = 2`, `F(H) ≤ c_F·F(T)` y
`h₁(H) ≤ (½ + c/c_F)|H|`. Por N1 no puede ser una sustitución con cociente `Q` regular. Con `Q` irregular N1 no dice nada:
los blow-ups por gemelos `T[K₂]`, `T[2K₁]` de un terminal de spread 1 siguen siendo candidatos a
gadget (corregido el 13/11 por el gate GB, G-N1b).

**6.3 Teorema de curva para pareja fija (TC-Q).** Para un grafo `Q` de `q` vértices sea
`φ(Q) := sup_G F(Q[G])/F(G) ≤ q` y `ρ*_Q(θ)` la curva fraccional con soporte (E §1) normalizada.
El grado de un vértice del módulo `x` es `(A_Q t)_x` más un grado interno en `[0, n−1]` (`t` = tamaños
de traza), así que la ventana fraccional de `p = t/n` es `≤ spr(S)/n + 1 ≤ θ·spr(Q) + 2`:
`ρ_{Q[G]}(θ) ≤ ρ*_Q(θ + 2/spr(Q))`, con `ρ*_Q` medida sin término diagonal. Entonces, bajo ¬#82, todo
`P⁺_L(ρ, θ)` cumple

    ρ ≤ inf{ ρ*_Q(θ + 2/spr(Q)) : φ(Q)·λ* < L }.

Siempre `ρ*_Q(θ) ≥ θ`. **Pregunta finita, sin `G`:** ¿existen, para cada `θ₀ ∈ (0, ½)`, grafos `Q_ε`
con `ρ*_{Q_ε}(θ₀) ≤ θ₀(1+ε)` y `φ(Q_ε) = O_{θ₀}(1/ε)`? `H_r` lo hace para `θ₀ ≥ ½` (`φ = 2r`,
`ε = (1−θ₀)/(2rθ₀)`). Si sí, la pareja fija con `spr⁺` también equivale a #82. Obstáculo nombrado:
`ρ*_Q(0⁺) ≥ F_frac(Q)/q`, y los cocientes tipo cografo/umbral tienen un homogéneo de media masa; hace
falta `Q` con regulares fraccionales de masa `≲ θ₀`. Si vale A1, todo `Q` rígido en `θ = ½` tiene
`ρ*(Cε) ≥ ½ − Cε`: ningún host es rígido en todos los `θ` a la vez, pero la pareja fija sólo pide
rigidez en un `θ₀`.

## 7. Estado de `P_L` tras la ola 1 y este frente (una página)

**Formas que ya equivalen a #82 (valen sólo por vacuidad; no son escalones):**

| Forma | Fuente | Etiqueta |
|---|---|---|
| `P_L[θ = ½]`, `sup L·ε_L = ∞` | A, Teorema B | Probado, gate de un agente |
| `P_L` pareja fija, `θ_L ∈ [½, θ₀]` | A §5.4, E/C7 | Probado acá completo (T2 sin REG), sin gate |
| `P_L` pareja fija, `θ_L ∈ [½, 1)` sin cota | T2 (REG) | Probado, sin gate |
| `P_L` literal de C3, pareja fija, `θ_L < ½` | T3 | Probado, sin gate |
| ⟹ **`P_L` literal de C3 §3, cualquier pareja** | COR | Probado, sin gate |
| F-DENS ∀K; spread inicial sublineal ∀K; enunciados puntuales sensibles a gadgets | repo (05/09, C3 §4, filtro del injerto) | como en `MAPA.md` |

Constantes bajo ¬#82: `θ_L ≥ ½`: `L·a_L < 1,94λ*`, `limsup ≤ λ*/ln 2`; `θ = ½`: `limsup L·ε_L ≤ λ*`;
`θ_L < ½` literal: `L·a_L ≤ λ*`.

**Formas abiertas (no se sabe que equivalgan a #82; con Q lo implican):**

| Forma | Qué se sabe | 
|---|---|
| `P⁺_L` pareja fija, `θ_L < ½` | necesario bajo ¬#82: `ρ_L ≤ ½ + O(1/L)`, `L(½−θ_L) → ∞`; fuerza ¬Q. Obstrucción: TC-Q |
| `P^var` (pareja por host, `spr⁺`) = U con `β = 0` | equivale a «#82 ∨ (¬Q ∧ descenso)»; obstrucción existe si Q (EX); no por sustitución (N1); caso mínimo TC-2 |
| `EST_σ` / `P^pot_L` con `β > 0` | más débil que `P^var`; Teorema A/U de C |
| todo lo anterior restringido a inducidos de primos (U3) | abierto; `H_r` tiene módulos |
| A1 (COLAPSO) | incondicional, sin `F`; daría `A(H) ≥ a₀` en `s ≫ √(m ln m)` |

**La forma más débil que todavía alcanza con Q (Teorema U de C):** *para todo `K` existe `L` y
parámetros `a_L ∈ (0,1)` con `L·a_L > K`, `β_L ≥ 0`, `κ_L ≥ 0`, `N_L` arbitrarios, tales que todo `H`
con `|H| ≥ N_L`, `F(H) ≤ L ln|H|`, `spr(H) > 1` — **y basta para `H` en una clase hereditaria que
contenga a los testigos, p. ej. inducidos de cocientes primos** — tiene un inducido propio `H'` con*

    ln(|H|/|H'|) ≤ (1−a_L)·ln(spr(H)/spr⁺(H')) + β_L·ln(F(H)/F(H')) + κ_L·1[spr(H') ≤ 1].

Tres monedas: contracción de spread a exponente `a_L`, caída de `F` (precio total acotado por Ramsey),
y una tolerancia única al aterrizar. Lo que **no** se puede relajar: `sup L·a_L = ∞` (si
`L·a_L ≤ λ*` la reducción no arranca), y que el paso que no contrae spread pague con `F`
(spread libre: Teorema B de C, `λ₀a > 1`).

**Dónde está el problema, en una frase:** todo lo que es «un paso uniforme con pareja fija» ya es #82;
lo vivo es la pareja por host, y ahí la única zona sin respuesta es **spread chico** (TC-2, pegado a Q).

## 8. Cómputo

Todo en `codigo/factory_2026-11-11/C2/`; logs en `resultados/`. Corridas de segundos a ~3 min, en
local, segundo plano para las de 24 vértices. Ningún proceso queda vivo.

| Script | Qué hace | Resultado |
|---|---|---|
| `c2_common.jl` | construcción literal de `H_r(G)` (y variantes de control), curva exacta por Gray sobre todos los subconjuntos, clases de isomorfismo, `A(H)` | — |
| `c2_curva_hr.jl` → `curva_hr_chicos.log`, `curva_hr_pesados.log` | `h_D` exacto para **todo** `D`, todos los `G` | 1.272 instancias `(G,r)`, **8.944 pares `(G,D)`, 0 violaciones** de (1), de la versión `ν` y de `spr(H)` |
| `c2_curva_vacio.jl` → `curva_vacio.log` | enumerador por perfiles de `H_r(I_n)`, `N ≤ 40`; validado contra el literal en 11 casos (y `K_n` = `I_n`) | (2) exacta en **3.971/3.971** `(n,r,D)`; `max a` en `θ ≥ ½` `≤ log₂(1+1/(2r))` en 101/101 |
| `c2_palanca.jl` → `palanca.log` | palanca con `G = K_{n−1}⊔K_1`; aritmética de constantes | §3.3; 400.000 pares `(r,u)` y 4.800.000 `(λ,L)`, 0 violaciones; `max L·a/λ = 1,9316` |
| `c2_censo_A.jl` → `censo_A.log` | `A(H)` de todos los grafos `n ≤ 7` | §5.3 |

Alcance literal: `(n,r) = (1,1..6), (2,1..3), (3,1..2), (4,1), (5,1)` etiquetados y `(6,1)` sobre las
156 clases; `|H| ≤ 24`.

**Controles negativos (deben fallar, y fallan):**
- `h_D ≤ UB − 1`: falla en 1.102 pares a `(5,1)`, 166 a `(6,1)`, 60 a `(3,2)`, y en todos los pares con
  `n ≤ 2` (ahí (1) es exacta).
- Fórmula (2) aplicada a `G` no regular: falla en **todos** (6/6, 56/56, 1010/1010, 148/148). En `G`
  regular no vacío ni completo es exacta sólo a veces (2 de 8 a `n = 4`): (2) es propia de trazas
  parciales libres.
- (2) ± 1: 0 coincidencias en 3.971.
- Objeto alterado (`C_4`: arista `A–D`; o sin el join `B–C`): viola (1) en todos los `D` donde el spread
  alterado es positivo (`(1,r)`, `(2,2)`, `(2,3)`, `(3,2)`); con `r = 1` y `G` vacío el objeto alterado es
  regular y el control no tiene poder: se declara.
- Constante límite: `L·a ≥ 1,05·λ*/ln 2` ocurre en 538.800 pares (la constante `λ*/ln 2` es sólo el
  `limsup`; para `L` finito vale `1,94λ*`).

## 9. Lo que NO quedó verificado

- T2, T3, REG, N1 y EX son pruebas de una sesión, **sin gate**. T2 depende del Lema F(c) y de (DB) de A
  (gate de un agente) y EX del Teorema U de C (sin gate).
- T3 y COR son sobre la **forma literal** de C3. No dicen nada de `P⁺` ni de la pareja variable, que es
  lo que usa la reducción con Q. Es un resultado de filtro, no un avance sobre #82.
- La cota (1) para `G` general sólo está verificada literal hasta `|H| = 24` (`n ≤ 6`, `r ≤ 6` con
  `n = 1`); (2) hasta `N = 40` por un enumerador que depende de las fórmulas de grado.
- No hay cómputo de TC-Q ni de TC-2: no corrí ninguna curva fraccional de cocientes ni un adversario de
  spread 2. El censo de `A(H)` llega a `n = 7` y no informa sobre el régimen asintótico.
- La transferencia `ρ_{Q[G]}(θ) ≤ ρ*_Q(θ + 2/spr(Q))` de §6.3 está escrita en dos líneas y no tiene
  cómputo; `φ(Q)` no está calculada para ningún `Q` fuera de `P4` con blobs.
- §5.4 es condicional a A1, que está abierto (frente B2).
- No busqué en la literatura el lema de regularización ni la curva de `P4[·]`.

## 10. Qué haría el turno siguiente

1. Gate con instrumento propio de REG/T2/T3 (son cortos; T3 es el más barato de romper si está mal).
2. TC-2: adversario de spread exactamente 2 con `F` certificado por decisión (es el blanco de D2
   restringido a `s = 2`), y la versión `T₁ ⊔ T₂` con casi-regulares de ventanas consecutivas.
3. TC-Q: curva fraccional exacta de cocientes chicos (`q ≤ 10`) en `θ₀ = ⅓, ¼`, buscando
   `ρ*(θ₀)/θ₀` mínimo contra `φ(Q)`.
