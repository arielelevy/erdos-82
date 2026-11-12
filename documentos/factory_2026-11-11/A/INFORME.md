# Frente A — Gate del lema de `H_r` y teorema de equivalencia (M1)

**Procedencia:** frente A de la factory 2026-11-11; autor Claude (claude-fable-5-2); fecha 2026-11-11.
**Gate de un agente, no multiagente.** Instrumento propio en Julia (`codigo/factory_2026-11-11/A/`);
no se importó ni se usó como predicado `codigo/verif_halving_P4.py` ni ningún script de los autores.
Las pruebas originales (`~/.lienzo/consultas/c-20261010-a841ea/v1-5824c27b.md`, `v2-01a12757.md`) se
leyeron **después** de reescribir la prueba, para compararlas.

**Etiquetas de este informe.**
- Lema de `H_r` (enunciado original) y cuantificadores: **Probado** (prueba completa abajo) + **verificado
  exhaustivamente** en el alcance de §6. Sigue faltando el gate multiagente para subir la etiqueta en `MAPA.md`.
- Lema afinado (`|S| ≤ 2N+2n−2`, `F(H_r(G)) = 2rF(G)` para `r ≥ 2`): **Probado por este frente, sin gate**
  (una sola sesión), verificado exhaustivamente en el mismo alcance.
- Teorema de equivalencia (§5): **Probado, sin gate multiagente**. Es un resultado de *reducción/filtro*:
  no dice nada sobre si #82 vale. **#82 sigue abierto.**
- Extensión a `θ ∈ [½,1)` (§5.4): **cuenta de este frente, sin gate y sin verificación numérica.**

## 0. Veredicto

**0 bloqueantes. 0 graves. 6 menores** (lista en §7). El lema de `H_r`, la cota `F(H) ≤ 4rF(G)` y la
cadena de cuantificadores son correctos tal como están en `consulta_halving_P4_2026-10-10.md`, en todos
los casos degenerados pedidos (partes vacías, `S` dentro de una parte, `n = 1, 2`, `r = 1, 2`, `s_G = 0`,
paridad del spread, `G` vacío/completo). No hay contraejemplo.

Además el gate **mejora las tres constantes**, con prueba:

| | consulta 10/10 | este gate |
|---|---|---|
| `max |S|` admisible | `≤ 2N + 4n − 4` | `≤ 2N + 2n − 2` (y se alcanza: Medido en todo `(n,r)` corrido) |
| retención | `≤ ½ + 1/r − 1/(rn)` | `≤ ½ + 1/(2r) − 1/(2rn)` |
| `F(H_r(G))` | `≤ 4r·F(G)` | `= 2r·F(G)` si `r ≥ 2`; `≤ max(2F(G), 4F(G)−2)` si `r = 1` |
| `L·ε_L` bajo ¬#82 (constante `C`) | `≤ 16C` (correcta, para `L ≥ 4C`) | `< 3C` para todo `L ≥ 4C`, y `limsup ≤ 2λ*` |

donde `λ* = liminf f(n)/ln n`.

## 1. Objeto y grados

`G` grafo de orden `n ≥ 1`, grados extremos `δ_G ≤ Δ_G`, `s_G = Δ_G − δ_G ≤ n−1`. Para `r ≥ 1`, `N = rn`:

    H = H_r(G) = P4[A, B, C, D],   A = D = rG  (puntas),   B = C = K_r[G]  (centros),

con `A–B`, `B–C`, `C–D` completos y nada más entre partes. `|H| = 4N`. Cada parte tiene `r` copias de `G`;
en una punta las copias son disjuntas, en un centro están unidas por join completo.

Para `S ⊆ V(H)` escribo `a, b, c, d` para `|S∩A|, |S∩B|, |S∩C|, |S∩D|`. Si `v` está en la copia `i` de su
parte y `T` es la traza de `S` en esa copia (`v ∈ T ⊆ V(G)`):

    v ∈ A:  deg_{H[S]}(v) = deg_{G[T]}(v) + b
    v ∈ B:  deg_{H[S]}(v) = deg_{G[T]}(v) − |T| + b + a + c            (★)
    v ∈ C:  deg_{H[S]}(v) = deg_{G[T]}(v) − |T| + c + b + d
    v ∈ D:  deg_{H[S]}(v) = deg_{G[T]}(v) + c

(en un centro, `v` ve a todo `S∩B` salvo a los no-vecinos de su propia copia: `b − |T| + deg_{G[T]}(v)`).

**Spread de `H`** (`S = V(H)`): los grados son `deg_G(v) + N` en las puntas y `deg_G(v) + 3N − n` en los
centros. Como `3N − n ≥ N`, el mínimo está en una punta y el máximo en un centro:

    spr(H) = (Δ_G + 3N − n) − (δ_G + N) = 2N − n + s_G.

Vale para todo `n, r ≥ 1` (con `r = 1`: `spr = n + s_G`). Como `s_G ≤ n − 1`, `spr(H) ≤ 2N − 1` y

    D := ⌊spr(H)/2⌋ ≤ N − 1.

`spr(H) ≥ N`, así que `spr(H) > 1` salvo `N = 1` (o sea `H = P4`, que no entra en la hipótesis de `P_L`).
Como los spreads son enteros, `spr(H[S]) ≤ spr(H)/2 ⟺ spr(H[S]) ≤ D`: la paridad de `spr(H)` no cambia nada.
**Verificado literal:** `spr(H) = 2N − n + s_G` en las instancias de §6 (0 diferencias).

## 2. El lema de retención (prueba completa)

Notación: `dg(G) = max_{∅≠T⊆V(G)} δ(G[T])` (degeneración). Uso:

**Hecho NG** (Nordhaus–Gaddum para la degeneración; clásico, prueba incluida). `dg(G) + dg(Ḡ) ≤ n − 1`.
*Prueba.* Sean `T, T'` con `δ(G[T]) = k = dg(G)` y `δ(Ḡ[T']) = k' = dg(Ḡ)`. Si hay `x ∈ T∩T'`, `x` tiene
`≥ k` vecinos en `G` y `≥ k'` no-vecinos distintos de `x`, conjuntos disjuntos dentro de `V∖{x}`:
`k + k' ≤ n − 1`. Si `T∩T' = ∅`: `(k+1) + (k'+1) ≤ |T| + |T'| ≤ n`. ∎

**Desigualdad básica (DB).** Sea `S` con `spr(H[S]) ≤ D'` (cualquier `D' ≥ 0`).

- (i) Si `a > 0` y `b > 0`: `a + c ≤ D' + n`.
- (ii) Si `b > 0`, `c = 0` y `d > 0`: `a + b ≤ D' + n`.
- (i′), (ii′): las simétricas por el automorfismo `A↔D, B↔C`: si `c, d > 0` entonces `b + d ≤ D' + n`;
  si `c > 0`, `b = 0`, `a > 0` entonces `c + d ≤ D' + n`.

*Prueba de (i).* Tomar una copia de `A` con traza `T ≠ ∅` y `v ∈ T` de grado mínimo en `G[T]`:
`deg_{G[T]}(v) = δ(G[T]) ≤ dg(G)`, luego `deg_S(v) ≤ dg(G) + b`. Tomar una copia de `B` con traza `T' ≠ ∅`
y `w ∈ T'` de grado máximo en `G[T']`: `|T'| − 1 − deg_{G[T']}(w) = δ(Ḡ[T']) ≤ dg(Ḡ)`, y por (★)
`deg_S(w) ≥ b + a + c − 1 − dg(Ḡ)`. Entonces

    D' ≥ deg_S(w) − deg_S(v) ≥ a + c − 1 − dg(G) − dg(Ḡ) ≥ a + c − n      (NG).

No se usa `c > 0` ni `d`. *Prueba de (ii).* Con `c = 0` los vértices de `S∩D` sólo tienen grado interno:
hay `v ∈ S∩D` con `deg_S(v) ≤ dg(G)`. Y `w ∈ S∩B` como antes cumple `deg_S(w) ≥ a + b − 1 − dg(Ḡ)` (ahora
con `c = 0`). Resta e igual cuenta. ∎

**Lema R (afinado).** Para todo `G` de orden `n ≥ 1`, todo `r ≥ 1` y toda `S ⊆ V(H_r(G))` con
`spr(H[S]) ≤ D = ⌊spr(H)/2⌋`:

    |S| ≤ max( 2D + 2n,  N + D + n,  2N ) ≤ 2N + 2n − 2,

y por lo tanto `|S|/|H| ≤ ½ + 1/(2r) − 1/(2rn) < ½ + 1/(2r)`, uniforme en `G`. En particular vale la cota
de la consulta, `|S| ≤ 2N + 4n − 4`. Más fino, por patrón de partes activas:

| partes de `S` no vacías | cota | argumento |
|---|---|---|
| las cuatro | `2D + 2n` | (i) + (i′) |
| `{A,B,C}` | `N + D + n` | (i): `a + c ≤ D + n`; `b ≤ N` |
| `{B,C,D}` | `N + D + n` | (i′): `b + d ≤ D + n`; `c ≤ N` |
| `{A,B,D}` (`c = 0`) | `N + D + n` | (ii): `a + b ≤ D + n`; `d ≤ N` |
| `{A,C,D}` (`b = 0`) | `N + D + n` | (ii′): `c + d ≤ D + n`; `a ≤ N` |
| dos partes o una | `2N` | trivial (`|parte| = N`) |

*Prueba.* La tabla agota los 15 patrones no vacíos. Con `D ≤ N − 1`: `2D + 2n ≤ 2N + 2n − 2`;
`N + D + n ≤ 2N + n − 1 ≤ 2N + 2n − 2` (usa `n ≥ 1`); `2N ≤ 2N + 2n − 2` (usa `n ≥ 1`). ∎

**Casos degenerados, uno por uno.**
- *Partes vacías / `S` dentro de una parte:* cubiertos por la tabla. El punto delicado es `{A,B,D}` y
  `{A,C,D}`: ahí las dos desigualdades del caso «cuatro activas» **no alcanzan** (darían `3N + …`); hace
  falta la comparación con la punta *aislada*, (ii)/(ii′). La síntesis del 10/10 sólo declara rehecho el
  caso de cuatro partes; las derivaciones originales sí tratan los dos tipos de tres partes (leídas: son
  correctas). Queda como menor M1.
- *`n = 1`* (`G = K_1`, `H = P4[I_r, K_r, K_r, I_r]`): `spr = 2r − 1`, `D = r − 1`, cota `2N = 2r`;
  retención exactamente `½` para todo `r` (Medido `r ≤ 20`; se alcanza con `B∪C = K_{2r}`). La cota afinada
  y la original coinciden y son ajustadas.
- *`r = 1`* (`H = P4[G,G,G,G]`): la cota `2N + 2n − 2 = 4n − 2` sigue siendo cierta pero la retención
  permitida es casi 1; el lema es vacío de contenido, no falso. *`r = 2`:* retención `≤ ¾ − 1/(4n)`.
- *`s_G = 0`* (`G` regular, incluidos `G` vacío y completo): `D = ⌊(2N − n)/2⌋`; nada especial. Para `G`
  vacío `dg(G) = 0`, `dg(Ḡ) = n − 1`; para `G` completo al revés: NG se satura en ambos, y son justamente
  los casos donde (i) es ajustada.
- *Paridad:* la prueba usa sólo `D ≤ N − 1`; `2D + 2n` es par y la cota final `2N + 2n − 2` también.
  El máximo `2N + 2n − 2` se alcanza con `s_G = n − 2` o `n − 1` (`D = N − 1`), p. ej. `G = K_{n−1} ⊔ K_1`
  a `r = 1` (Medido).

**Sobre la cota original.** `2N + 4n − 4` es correcta pero no ajustada para `n ≥ 2`: pierde por acotar
por separado el grado interno de la punta (`≤ n − 1`) y el déficit del centro (`≤ n`), cuando NG dice que
la suma es `≤ n`. **Medido:** en *todos* los pares `(n, r)` corridos (§6) el máximo sobre `G` del máximo
`|S|` admisible es **exactamente `2N + 2n − 2`**; el control «`|S| ≤ 2N + 2n − 3`» falla en todos.

## 3. `F(H_r(G))`

**Lema F.** (a) `F(H_r(G)) ≤ 4r·F(G)` para todo `r ≥ 1` (enunciado original). (b) `F(H_r(G)) ≥ 2r·F(G)`.
(c) Si `r ≥ 2`: `F(H_r(G)) = 2r·F(G)`. (d) Si `r = 1`: `F(H_1(G)) ≤ max(2F(G), 4F(G) − 2)`.

*Prueba.* Sea `U` con `H[U]` regular de grado `ρ`. Dentro de una parte, el grado en `H[U]` es
`deg_{G[T]}(v)` más una cantidad que depende sólo de la copia (puntas: sólo de la parte). Entonces cada
traza `T` de `U` en una copia de `G` induce un regular de `G`: `|T| ≤ F(G)`. Hay `4r` copias: (a).
(b): `U = ` un regular máximo de `G` en cada copia de `A∪D`; no hay aristas `A–D`, todos los grados coinciden.

(c),(d): si `U` toca a lo sumo dos partes, `|U| ≤ 2rF(G)`. Si `a, b > 0`: sea `T` una traza en `A`,
`ι`-regular (`ι ≤ |T| − 1 ≤ F(G) − 1`), y `T'` una traza en `B`, `κ`-regular. Igualando grados con (★):
`ι + b = κ − |T'| + b + a + c`, luego `a + c = ι + |T'| − κ ≤ (F(G) − 1) + F(G) = 2F(G) − 1`.
Si además `c = 0 < d`: una traza de `D` es `ι'`-regular con grado total `ι'`, y `ι' = κ − |T'| + a + b`
da `a + b ≤ 2F(G) − 1`. Con las simétricas:
cuatro partes `⟹ |U| ≤ 4F(G) − 2`; tres partes `⟹ |U| ≤ rF(G) + 2F(G) − 1` (la parte restante aporta
`≤ rF(G)`). Entonces `F(H) ≤ max(2rF(G), (r+2)F(G) − 1, 4F(G) − 2)`, que es `2rF(G)` si `r ≥ 2`. ∎

**Verificado:** `F(H) = 2rF(G)` en todas las instancias con `r ≥ 2` de §6; a `r = 1` el cociente
`F(H)/F(G)` llega a `2,5` (`n = 6, 7`) y `2,6` (`n = 8`), dentro de (d). El control «`F(H) ≤ 2rF(G) − 1`» falla siempre.

## 4. Cuantificadores bajo ¬#82

Logaritmos naturales (como en C3). `f(n) = min{F(G) : |G| = n}`; #82 es `f(n)/ln n → ∞`.
`λ* := liminf_{n→∞} f(n)/ln n ∈ (0, ∞]` (positivo por Ramsey); **¬#82 ⟺ `λ* < ∞`.**

**Definición (`P_L(ε)`, es C3 §3 con `θ_L = ½`, `ρ_L = (1+ε)/2`).** Para `L > 0` y `ε ∈ [0,1)`, `P_L(ε)`
dice: existe `m₀` tal que todo grafo `H` con `|H| ≥ m₀`, `F(H) ≤ L ln|H|` y `spr(H) > 1` tiene `S ⊆ V(H)`
con `|S| ≥ (1+ε)|H|/2` y `spr(H[S]) ≤ spr(H)/2`.

Orden de los cuantificadores: `L` y `ε` fijos, **después** `m₀ = m₀(L, ε)`, después el host. Monotonías
inmediatas: `P_L(ε) ⟹ P_{L'}(ε')` si `L' ≤ L` y `ε' ≤ ε` (la clase `{F ≤ L ln m}` crece con `L`).

**Proposición Q.** Supongamos `λ* < ∞`. Sea `L > 4λ*` y sea `r ≥ 2` un entero con `2rλ* < L`.
Si vale `P_L(ε)`, entonces `ε < 1/r`. En consecuencia, con `r_L := ⌈L/(2λ*)⌉ − 1`:

    P_L(ε)  ⟹  L·ε < L/r_L ≤ 2λ*·L/(L − 2λ*) ≤ 4λ*,       y   L/r_L → 2λ*  (L → ∞).

En términos de una constante `C > λ*` (la de «`F(G_j) ≤ C ln n_j`»): para todo `L ≥ 4C`, `P_L(ε) ⟹ L·ε < 3C`.

*Prueba.* Elegir `C` con `λ* < C ≤ L/(2r)`. Por definición de liminf hay infinitos `n_j → ∞` y grafos `G_j`
de orden `n_j` con `F(G_j) ≤ C ln n_j`. Con **`r` ya fijo**, sea `H_j = H_r(G_j)`, `|H_j| = 4rn_j → ∞`. Por el
Lema F(c): `F(H_j) = 2rF(G_j) ≤ 2rC ln n_j ≤ L ln|H_j|`. Y `spr(H_j) ≥ rn_j > 1`. Sea `m₀` el umbral de
`P_L(ε)`; para `j` grande `|H_j| ≥ m₀`, así que hay `S` con `|S| ≥ (1+ε)·2rn_j` y `spr(H_j[S]) ≤ spr(H_j)/2`,
o sea `≤ D`. Por el Lema R, `|S| ≤ 2rn_j + 2n_j − 2`. Luego `2rn_j ε ≤ 2n_j − 2`, es decir
`ε ≤ (1 − 1/n_j)/r < 1/r`. Para la forma con `C`: `r = ⌊L/(2C)⌋ ≥ 2` cumple `L/(2C) < r + 1 ≤ 3r/2`,
luego `L/r < 3C`. ∎

**Revisión del orden de límites y la uniformidad (lo pedido).**
1. `C` (o `λ*`) lo fija ¬#82 antes que todo. 2. Se fija `L`, y con él `ε` y `m₀`. 3. Se elige `r` en función
de `L` y `C` — es un entero **fijo** cuando 4. se manda `j → ∞`. La uniformidad en `G` del Lema R es lo
que permite el paso 4: la cota `ε < 1/r` no depende de `G_j`. El umbral `m₀(L, ε)` puede ser arbitrario:
`|H_j| → ∞` lo supera. No se usa ninguna monotonía de `ε_L` en `L`, ni que `P_L` valga para todo `L`.
5. La constante original: con `F(H) ≤ 4rF(G)` y retención `< ½ + 1/r`, `r = ⌊L/(4C)⌋ ≥ 1` pide `L ≥ 4C`
y da `ε < 2/r ≤ 16C/L` (porque `⌊x⌋ ≥ x/2` si `x ≥ 1`). **`16C/L` es correcta, para todo `L ≥ 4C`** (la
consulta pide `L ≥ 8C`, que sobra); en el límite la misma cuenta da `8C`. Con los lemas afinados: `3C` y `2C`.
Chequeo aritmético exacto: `cuantificadores.jl`, 1.094.733 pares racionales `(C, L)`, 0 fallas; los controles
`12C` y `5C/2` fallan (12.554 y 9.233 casos).

**Recíproco vacío.** Si vale #82, para cada `L` hay `m₀(L)` tal que ningún grafo de orden `m ≥ m₀(L)` tiene
`F ≤ L ln m` (es literalmente `f(m) > L ln m` para `m` grande). Entonces `P_L(ε)` vale para **todo**
`ε ∈ [0,1)` con ese umbral, por vacuidad; p. ej. `ε_L = ½` da `L·ε_L → ∞`. Dos precisiones:
(a) la vacuidad depende de que el umbral `m₀` pueda depender de `L` — con un umbral común a todos los `L`
el enunciado sería otro (halving universal en todo grafo grande), y no es el de C3; (b) `ε` debe ser `< 1`
(`ρ_L ∈ (0,1)` en C3), por eso el recíproco no da «retención total».

## 5. TEOREMA DE EQUIVALENCIA (redacción para paper)

Sea `F(G)` el máximo orden de un subgrafo inducido regular de `G`, `f(n) = min_{|G|=n} F(G)`,
`spr(G) = Δ(G) − δ(G)`, y `λ* = liminf_n f(n)/ln n ∈ (0,∞]`. Para `L > 0`, `ε ∈ [0,1)`, `P_L(ε)` es la
propiedad de §4 («halving de spread con retención `(1+ε)/2` en la clase `F ≤ L ln m`, para órdenes grandes»).
Sea `E(L) = {ε ∈ [0,1) : P_L(ε)}`.

### 5.1 Lema (hosts de sustitución en `P_4`)

Para todo grafo `G` de orden `n ≥ 1` y todo entero `r ≥ 2`, el grafo `H = P_4[rG, K_r[G], K_r[G], rG]`
de orden `4rn` cumple:
1. `spr(H) = (2r − 1)n + spr(G)`;
2. toda `S ⊆ V(H)` con `spr(H[S]) ≤ spr(H)/2` tiene `|S| ≤ 2rn + 2n − 2`;
3. `F(H) = 2r·F(G)`.

(Prueba: §1, Lema R, Lema F.)

### 5.2 Teorema A (dicotomía cuantitativa)

1. Si `L < λ*`, entonces `E(L) = [0,1)` (la clase es vacía para órdenes grandes).
2. Si `λ* < ∞` y `L > 4λ*`, entonces todo `ε ∈ E(L)` cumple `ε < 1/r_L`, `r_L = ⌈L/(2λ*)⌉ − 1 ≥ 2`.
   En particular `sup_{ε∈E(L)} L·ε ≤ L/r_L`, y `limsup_{L→∞} L·sup E(L) ≤ 2λ*`.

*Prueba.* (1): si `L < λ*`, `f(m) > L ln m` para todo `m ≥ m₀`; `P_L(ε)` vale vacuamente. (2): Proposición Q. ∎

### 5.3 Teorema B (equivalencia)

Son equivalentes:
- **(a)** `f(n)/ln n → ∞` (Erdős #82, Erdős–Fajtlowicz–Staton);
- **(b)** existen un conjunto no acotado `Λ ⊆ (0,∞)` y números `ε_L ∈ [0,1)`, `L ∈ Λ`, tales que `P_L(ε_L)`
  vale para todo `L ∈ Λ` y `sup_{L∈Λ} L·ε_L = ∞`;
- **(c)** `P_L(ε)` vale para todo `L > 0` y todo `ε ∈ [0,1)`;
- **(d)** para todo `L > 0`, sólo finitos grafos `H` cumplen `F(H) ≤ L ln|H|`.

*Prueba.* (a)⟺(d): es la definición de límite (para cada `L`, `f(m) > L ln m` desde algún `m₀(L)`, y hay
finitos grafos de cada orden). (d)⟹(c): vacuidad, con `m₀` mayor que el orden de los finitos grafos de la
clase. (c)⟹(b): `Λ = (0,∞)`, `ε_L = ½`. (b)⟹(a): si (a) falla, `λ* < ∞`, y por el Teorema A(2) todo
`L ∈ Λ` con `L > 4λ*` tiene `L·ε_L < L/r_L ≤ 2λ*·L/(L − 2λ*) ≤ 4λ*` (porque `r_L ≥ L/(2λ*) − 1`); y para
`L ∈ Λ` con `L ≤ 4λ*`, `L·ε_L < L ≤ 4λ*`. Entonces `sup_Λ L·ε_L ≤ 4λ* < ∞`, contra (b). ∎

**Lectura.** (b) es exactamente la hipótesis de C3 §3 con `θ_L = ½` (porque `a_L = log₂(1+ε_L)` y
`ε ≤ log₂(1+ε) ≤ ε/ln 2` en `[0,1]`, «`sup L·a_L = ∞`» ⟺ «`sup L·ε_L = ∞`» ⟺ «`limsup_{L→∞} L·ε_L = ∞`»,
esto último porque `L·ε_L < L`). El teorema dice que esa hipótesis **no es un escalón**: equivale a #82 y,
si vale, vale por vacuidad. El endgame (Q) no interviene. Bajo ¬#82 la ventaja del halving exacto sobre el
crítico está acotada por `ε < 2λ*(1+o(1))/L` en la clase `L`.

### 5.4 Alcance: qué NO dice (y una extensión sin gate)

- **Sólo `θ = ½`.** En el propio `H_r(G)`, `S = B∪C` (o `A∪D`) tiene `|S| = |H|/2` y `spr(H[S]) = s_G ≤
  spr(H)·(n−1)/(2N−1)`: es un paso `(ρ, θ)` con `ρ = ½` y `θ < min(½, 1/(2r−1))`, o sea
  `a = 1 − ln 2/ln(1/θ) > 0` (y `≥ 1 − ln 2/ln 3 ≈ 0,369` si `r ≥ 2`).
  `H_r` **no** obstruye `P_L` con `θ_L < ½`. (La frase de `FACTORY.md` §2 «quedarse con las puntas da
  `(ρ,θ) = (¼, s_G/2N)`» se puede mejorar a `ρ = ½` con las dos puntas o los dos centros.)
- **Extensión a `θ ∈ [½, 1)` (cuenta de este frente, sin gate, sin cómputo).** (DB) con `D' = ⌊θ·spr(H)⌋ <
  2θN` da `|S| ≤ max(2D'+2n, N+D'+n, 2N)`, o sea retención `≤ θ + 1/(2r)` para `θ ≥ ½`. Entonces, bajo
  ¬#82 y en la clase `L ≥ 2rC`: `ρ_L ≤ θ_L + 1/(2r)` y `a_L = ln(ρ_L/θ_L)/ln(1/θ_L) ≤ 1/(r·ln(1/θ_L))`,
  `L·a_L < 3C/ln(1/θ_L)`. Luego una familia `P_L` con `θ_L ∈ [½, θ_max]`, `θ_max < 1` fijo, y `sup L·a_L = ∞`
  también implica #82. Quedan fuera de esta obstrucción: `θ_L < ½` y `θ_L → 1`.
- **Hosts restringidos** (inducidos de cocientes primos): abierto, como en la consulta. `H_r(G)` tiene
  módulos no triviales por construcción.
- No refuta `P_L` ni dice nada sobre la verdad de #82.

## 6. Instrumento y resultados

`codigo/factory_2026-11-11/A/hr_gate.jl` (Julia 1.12.6, sin paquetes, ≤ 4 hilos en total). Dos instrumentos:

- **I1 (literal).** Construye la matriz de adyacencia de `H_r(G)` desde la definición (con chequeo de
  simetría), calcula `spr(H)` de la matriz, y recorre **todos** los `S ⊆ V(H)` por máscara de bits. Devuelve
  el máximo `|S|` con `spr(H[S]) ≤ D` **por cada uno de los 15 patrones de partes activas**, y `F(H)` (máximo
  `|S|` regular). No usa ninguna fórmula de grados. `F(G)`, `s_G` también por fuerza bruta.
- **I2 (perfiles).** DP exacto: por parte, el conjunto de ternas alcanzables (tamaño, mín, máx de la cantidad
  interna) con `r` copias; después recorre todas las cuádruplas `(a,b,c,d)` y calcula el spread mínimo
  alcanzable con las fórmulas (★). Mismas salidas que I1.
- **Validación I2 contra I1:** igualdad exacta de los 15 máximos por patrón y de `F(H)` en **1.272
  instancias `(G, r)`** (tabla de abajo): **0 diferencias**. (La primera corrida dio 1.036 diferencias: era
  una carrera de datos en I1 — variable capturada por el cierre de `@threads` —; corregida aislando el tramo
  en una función. Se deja dicho porque es el tipo de falla que un instrumento único no habría mostrado.)
- Clases de isomorfismo generadas por extensión + forma canónica (mínimo sobre `S_n`); control de conteo
  `1, 2, 4, 11, 34, 156, 1044, 12346`.

**I1, exhaustivo literal** (todos los grafos etiquetados salvo donde dice «clases»):

| `n` | `r` | `|H|` | grafos | máx `|S|` adm. (mín..máx sobre `G`) | `2N+4n−4` | `2N+2n−2` | violaciones |
|---|---|---|---|---|---|---|---|
| 1 | 1..6 | 4..24 | 1 | `2N` | `2N` | `2N` | 0 |
| 2 | 1, 2, 3 | 8, 16, 24 | 2 | 6, 10, 14 | 8, 12, 16 | 6, 10, 14 | 0 |
| 3 | 1, 2 | 12, 24 | 8 | 8..10, 14..16 | 14, 20 | 10, 16 | 0 |
| 4 | 1 | 16 | 64 | 10..14 | 20 | 14 | 0 |
| 5 | 1 | 20 | 1024 | 11..18 | 26 | 18 | 0 |
| 6 | 1 | 24 | 156 clases | 16..22 | 32 | 22 | 0 |

Total: 1.272 instancias, 3.881.014.032 subconjuntos `S` recorridos. Coincide con la revisora del 10/10 en
`(r,n) = (2,2), (2,3), (3,2)`: 10, 16, 14. «Violaciones» = cota del lema, cotas por patrón (originales y
afinadas), `spr(H)` vs fórmula, `2rF(G) ≤ F(H) ≤ 4rF(G)`, y `F` afinada.

Tanda pesada de I1 (`|H| = 28, 32`; corrida con el script previo a las cotas afinadas, que para estos
mismos casos chequea I2): `(n,r) = (1,7), (1,8), (2,4)` etiquetados y `(4,2)` sobre las 11 clases —
15 instancias, 60.397.977.600 subconjuntos, máximos `14, 16, 18, 18..22`, 0 violaciones, 0 diferencias I1/I2.
**Total literal: 1.287 instancias `(G,r)`, 64.278.991.632 subconjuntos `S`.**

**I2, exhaustivo sobre clases de isomorfismo** (todas las clases de cada `n`):

| `n` | clases | `r` | instancias | máx sobre `G` del máx `|S|` adm. | violaciones (orig. + afinadas + `F`) |
|---|---|---|---|---|---|
| 1 | 1 | 1..20 | 20 | `2N` | 0 |
| 2 | 2 | 1..16 | 32 | `2N + 2` | 0 |
| 3 | 4 | 1..12 | 48 | `2N + 4` | 0 |
| 4 | 11 | 1..10 | 110 | `2N + 6` | 0 |
| 5 | 34 | 1..8 | 272 | `2N + 8` | 0 |
| 6 | 156 | 1..6 | 936 | `2N + 10` | 0 |
| 7 | 1044 | 1..4 | 4176 | `2N + 12` | 0 |
| 8 | 12346 | 1..3 | 37038 | `2N + 14` | 0 |

En todas las filas el máximo es exactamente `2N + 2n − 2`, y `F(H) = 2rF(G)` en toda instancia con `r ≥ 2`.
Total I2: 42.632 instancias `(clase, r)`, hasta `|H| = 160`.

**Controles negativos (deben fallar, y fallan):**
- `|S| ≤ 2N` (retención `≤ ½`): falla en todos los grafos de todo `(n, r)` con `n ≥ 2`; no falla con `n = 1`
  (ahí es la cota exacta).
- `|S| ≤ 2N + 2n − 3` (afinada menos uno): falla en algún `G` en **todos** los `(n, r)` corridos.
- `F(H) ≤ 2rF(G) − 1`: falla en todas las instancias.
- Umbral alterado `D := spr(H)` (sin dividir): I1 devuelve `4N` y marca violación en `(n,r) = (1,4), (2,2),
  (2,3), (3,2)`, todas las instancias.
- Objeto alterado (I1): sin el join `B–C`, o con la arista `A–D` agregada (`C_4` en vez de `P_4`): el
  instrumento marca violación de `2N + 4n − 4` en `(1,4)`: 12 > 8; `(2,2)`: 14 > 12 (1 de 2 grafos);
  `(2,3)`: 20 > 16. En `(3,2)` no (20 = 20): control sin poder ahí, se declara.
- Sensibilidad (no es control): con umbral `D + 1` la cota original sigue valiendo en `(2,2), (2,3), (3,2)`
  y falla en `(1,4)` (10 > 8).
- Aritmética de constantes: `cuantificadores.jl` (§4).

Logs: `codigo/factory_2026-11-11/A/resultados/{cross,heavy,dp,dpx,dp8,cuantificadores}.log`.
Corridas desacopladas con `Start-Process` desde snapshot en el scratchpad; PIDs 21724, 23720 (primera tanda,
script previo a las cotas afinadas), 28332 (`dp`), 24880 (`dpx`), 26376 (`dp8`). Todas terminadas.

## 7. Hallazgos

**Bloqueantes: 0. Graves: 0.**

**Menores:**
- **M1 (prueba, no enunciado).** La síntesis del repo sólo declara rehecho «el caso con las cuatro partes
  activas». Los patrones `{A,B,D}` y `{A,C,D}` (falta un centro) **no** salen de las desigualdades de ese
  caso: necesitan comparar un centro con la punta que queda aislada. Las derivaciones originales lo hacen
  bien (en una línea cada una); en un paper van escritos los 15 patrones (tabla de §2).
- **M2 (constantes no ajustadas).** `2N + 4n − 4` y `4rF(G)` son ciertas pero flojas por un factor 2 cada
  una; lo ajustado es `2N + 2n − 2` y `2rF(G)` (`r ≥ 2`). No cambia ninguna conclusión; mejora `16C → 3C`
  (y `2λ*` en el límite).
- **M3 (rango de `L`).** «`ε_L ≤ 16C/L`» necesita `L ≥ 4C` (para `r ≥ 1`); el repo no lo dice y una de las
  derivaciones pide `L ≥ 8C`. Para `L` chico no hay cota (ni hace falta).
- **M4 (enunciado de `P_L`).** Para que el recíproco sea vacío hay que dejar escrito que el umbral `m₀`
  depende de `L` (y de `ε`), y que `ε < 1`. Además «`P_L` universal» debe leerse «para `L` en un conjunto no
  acotado»: el teorema no necesita `P_L` para todo `L`.
- **M5 (formulación de la conclusión).** «`limsup L·ε_L = ∞`» y «`sup L·a_L = ∞`» (C3) son lo mismo sólo
  porque `ε_L < 1`; conviene decirlo. Y la conclusión fuerte disponible es la dicotomía del Teorema A, no
  sólo la implicación.
- **M6 (alcance).** La frase de la consulta «ninguna propiedad de F chico da halving entero con `θ = ½`…»
  es correcta, pero `H_r(G)` admite el paso `(ρ,θ) = (½, <1/(2r−1))`: la obstrucción es específica del
  halving exacto (y, por §5.4, de `θ_L ∈ [½, θ_max]`). Ya estaba señalado por B en la consulta; lo
  cuantifico. La línea de `FACTORY.md` §2 con `ρ = ¼` se puede corregir a `ρ = ½`.

Afirmaciones laterales de la consulta rehechas a mano, sin cómputo: el complemento de `H_r(G)` es `H_r(Ḡ)`
(el complemento de `P_4 = A–B–C–D` es `B–D–A–C`, y `\overline{rG} = K_r[Ḡ]`): correcto. El lema para `kH`
y `H ⊔ H̄`: correcto (cada componente hereda `D ≤ N − 1`, y la prueba sólo usa eso).

## 8. Lo que NO quedó verificado

- Ningún cómputo cubre `n ≥ 9`, ni `n = 8` con `r ≥ 4`, ni los rangos de `r` fuera de las tablas; ahí valen
  sólo las pruebas escritas. El literal (I1) llega a `|H| ≤ 32`; por encima sólo hay I2, que depende de las
  fórmulas (★) (validadas contra I1 en 1.272 instancias, no más).
- «El máximo `2N + 2n − 2` se alcanza para todo `(n, r)`» es **Medido** en el rango corrido, no probado.
- La extensión a `θ ≠ ½` (§5.4) no tiene cómputo ni gate.
- El teorema es de un agente: falta el gate multiagente antes de subir etiqueta en `MAPA.md`/`AGENTS.md`.
- No verifiqué nada sobre la versión restringida a inducidos de primos, ni sobre EST.
- Cita: «Nordhaus–Gaddum para la degeneración» está probado en el texto (4 líneas); no busqué la referencia
  bibliográfica exacta.
