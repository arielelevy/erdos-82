# Encargo 06 · `F(n) ≥ n^c`: qué estructura fuerza `F(G) < n^c`

> **Fe de erratas (25/12/2026), del gate 35 (un agente). El cuerpo no se reescribió: leerlo con estas cinco correcciones.**
> 1. Tabla del resumen, fila «E₁, (P), R, V»: para R ni «la desigualdad sigue valiendo» ni «corolario falso»; R pierde la
>    hipótesis (§2.4: CORTADO). Los corolarios originales son vacíos; lo falso es su traslado a `H(c)`.
> 2. §1.8: la clase `{F < n^c}` tolera injertos de `n^c` vértices **al costo de un factor 2 en `F`**; y la lejanía que cae
>    es a `q` módulos de orden `≥ b` **con `qb ≤ n^c`**, no toda lejanía sin tope (contraejemplos: gate 35 §2).
> 3. §1.9, §5.1 y §5.4: la equivalencia con `Q_lin(γ, η)` vale **salvo `γ′ < γ`**.
> 4. §1.9: el testigo de densidad es el complemento del de §1.6 (grados en `[n − ⌈n/m⌉, n − 1]`), no el de `G(n, n^{−a})`.
>    §2.2: `δ < min(a, 1−a)` estricto.
> 5. Tabla, fila «¿se reduce a primos?»: «no con lo que hay» es una observación; lo probado es la cota condicional.

> **Etiqueta aceptada: ver `review/enjambre/LEEME.md`; lo no revisado por otro agente es PARCIAL.**

24/12/2026 · frente 06 del enjambre en erdos4 (Claude Fable 5.2), una sola sesión, sin subagentes.
**Sin gate.** Papel, más un control exhaustivo de segundos (§7). `~/howe82` existe; no hizo falta consultarlo.

Notación. `H(c)` es la hipótesis `F(G) < n^c` sobre un grafo `G` de `n` vértices. `hom = max(α, ω)`.
`f(n) = min F` (el `F(n)` del encargo). `s(G)` es el mayor orden de un cociente primo del árbol modular (`s = 2` si
no hay). `Q[M_1,…,M_k]` es la sustitución; `Q[H]` el producto lexicográfico; `Q^{[d]}` su potencia.
`π(s) = min{max(1, log₂ s), max(19, 2 ln s/ln ln s)}` es el exponente de la cota de ancho modular
`n ≤ (αω)^{π(s)}` (C1 para el primer término, F2 Teorema 1 para el segundo).
`c* = inf{e : f(u) ≤ u^e para todo u grande} = limsup ln f(u)/ln u`, y `c_* = liminf ln f(u)/ln u ≤ c*`.
Vale `c* ≤ 1/2`. No se sabe si `c_* = c*`; donde digo «nivel crítico» lo supongo.

## 0. Respuesta corta

| Pregunta | Respuesta | Etiqueta |
|---|---|---|
| ¿Qué sobrevive bajo `H(c)`? | El host casi regular de orden lineal (AKS 1.2; P3 del repo), que conserva el exponente (§1.9). De lo estructural, casi sólo lo que sale de `hom < n^c`: densidad en `[n^{−c}, 1−n^{−c}]`, clases de gemelos `< n^c`, inducidos de ancho modular `≤ s` de orden `< n^{2cπ(s)}`, y lejanía `> n^{2−2cπ(s)}/2 − n/2` de ese ancho | PROBADO (§1, §3, §4) |
| B₂ simétrico | `h > N²(2/Φ − 1/N)` si `F(R_B−v) < Φ`: orden `n^{2−c}`. Sale de Turán; la técnica de patrones sólo agrega un factor `≍ 1/c` | PROBADO (§2.1) |
| E₁, (P), R, V | Las desigualdades siguen valiendo, pero su cota es `≤ ln² n`: bajo `H(c)` no dan nada. Sus corolarios («lejanía `Ω(n²)`», «primo `n^{1−o(1)}`») son **falsos** para todo `c > c*`, en particular para `c > 1/2` | REFUTADO como corolarios (§2.2–2.4) |
| Cota de ancho modular | Fuerza un cociente primo de orden `≥ s₀(c) = exp(Θ((1/c) ln(1/c)))`: **constante en `n`**. Con sólo `hom < n^c` eso es óptimo salvo la constante del exponente | PROBADO (§3) |
| ¿`F(n) ≥ n^c` se reduce a primos? | No con lo que hay. Un lema polinomial en primos da para todos los grafos sólo `exp(Ω(√(ln n · ln ln n)))` | PROBADO condicional (§5.2) |
| Lema que falta | Por primos son dos: L1 (primos lejos de lo modular) y L2 (ensamblaje con hijos distintos). No encontré de dónde sacarlos para ningún `c > 0`. El lema único equivalente ya está en el repo y no usa primos: `Q_lin(γ, η)` | ABIERTO (§5) |

La diferencia de fondo con el régimen `K log n`: allí la estructura modular **multiplica logaritmos** y por eso
quedaba excluida; acá `q^c · b^c = (qb)^c`, la sustitución es **neutra en el exponente**, y la estructura modular
deja de ser incompatible con `F` chico.

## 1. Qué obliga `H(c)` (decisión 1)

**1.1 Homogéneos y herencia · PROBADO.** `hom(G) ≤ F(G) < n^c`. Para todo `U ⊆ V` con `|U| = m ≥ n^γ`:
`F(G[U]) ≤ F(G) < m^{c/γ}`. La hipótesis es hereditaria con exponente `c/γ`; es no trivial sólo si `γ > c`.

**1.2 Densidad · PROBADO.** Por Turán, `α ≥ n/(d̄+1)`, así que `d̄ > n^{1−c} − 1`; lo mismo en el complemento.
En todo `U` con `|U| = m`: grado medio de `G[U]` mayor que `m/n^c − 1`. La densidad queda en
`[n^{−c}(1−o(1)), 1 − n^{−c}(1−o(1))]`.
- En el régimen `K log n` la densidad quedaba acotada lejos de 0 y 1 (Erdős–Szemerédi, `lem:E0` del repo). **Eso se
  pierde**: ver 1.6, donde la densidad baja a `n^{−a}`.
- Con sólo `hom < n^c` no se puede normalizar la densidad pasando a un inducido: en `G(n, p)` con `p = n^{−a}`,
  `a < c`, a.a.s. `hom ≤ (3/p) ln n < n^c` y todo conjunto de `m` vértices con densidad `≥ ε` tiene
  `m ≤ 2 ln n/(ε ln(ε/(e p))) = O_{ε,a}(1)` (primer momento: `C(n,m)·C(m²/2, εm²/2)·p^{εm²/2} < 1`). PROBADO para
  `hom`; para `F` no es testigo (se espera `F(G(n,p))` grande; no lo afirmo).
- Lo que sí hay es densidad `≥ ½` de un solo lado, pasando al complemento: ver 1.9.

**1.3 Gemelos · PROBADO.** Una clase de gemelos es un módulo homogéneo, luego tiene `< n^c` vértices y hay
`> n^{1−c}` filas distintas. **No hay más diversidad que ésa con `hom` sola**: en `Q^{[d]}` con `|Q| = k` fijo, dos
vértices del mismo módulo de nivel `j` difieren en `≤ k^j` posiciones, así que todo vértice tiene `θn` vértices a
distancia `≤ θn` para cada `θ = k^{j−d}`. La diversidad de Bukh–Sudakov (insumo de R, V y de §3.2 de `RAMA_E`) pide
`hom ≤ C ln n` y no tiene análogo polinomial.

**1.4 Inducidos sin `P₃` · PROBADO (usa `F`, no sólo `hom`).** Si `G[U]` es unión disjunta de cliques, con `N(t)` el
número de cliques de orden `≥ t`, entonces `F ≥ max_t t·N(t)` y `|U| = Σ_t N(t) ≤ F·(1 + ln|U|)`. Luego
`|U| < n^c (1 + ln n)`. Con `hom` sola saldría `n^{2c}`. Lo mismo en el complemento (multipartitos completos).

**1.5 Ancho modular · PROBADO, dado C1 y F2.** Si `G[U]` tiene todos sus cocientes primos de orden `≤ s`, entonces
`|U| ≤ (αω)^{π(s)} < n^{2cπ(s)}`. Cografos: `|U| < n^{2c}`. Detalle y optimalidad en §3.

**1.6 Lo que `H(c)` NO obliga cuando `c > c*` · PROBADO.**
*Lema de copias.* Sea `e` con `f(u) ≤ u^e` para todo `u ≥ u₀`, y `0 < a < 1`. Para `n` grande sea `m = ⌈n^a⌉` y `G`
la unión disjunta de `m` grafos extremales de órdenes `⌊n/m⌋` o `⌈n/m⌉`. Cada porción de un regular inducido es
regular, así que `F(G) ≤ Σ F(X_i) ≤ m (2n^{1−a})^e ≤ 4 n^{a+(1−a)e}`.
Si `c > e` y `a < (c−e)/(1−e)`, eventualmente `F(G) < n^c`, y `G` tiene:
- densidad `≤ 2n^{−a}`;
- una partición modular **exacta** en `≈ n^a` módulos de orden `≈ n^{1−a}` (masa repartida, `h = 0`);
- todos sus cocientes primos de orden `≤ 2n^{1−a}`.

Con `e = 1/2 + ε` (AKS, Teor. 1.4: `f(n,1) ≤ O(n^{1/2} log^{3/4} n)`; cita textual en
`documentos/factory_2026-11-13/P/INFORME.md` §1, **no releída hoy**) esto cubre todo `c > 1/2` con `a < 2c − 1`.

**1.7 Regla de lectura · PROBADO (lógica).** Para `c < c_*` la hipótesis es vacía para `n` grande. Para `c ≤ 1/2` cualquier
refutación por ejemplo de una consecuencia de `H(c)` exige un grafo con `F < n^{1/2}`, es decir, mejorar la cota
superior conocida. Por eso la optimalidad sólo se puede contrastar (i) con `c > 1/2`, por 1.6, o (ii) contra la
hipótesis más débil `hom < n^c`.

**1.8 Ediciones e injertos · PROBADO.** `F(G ⊔ B) ≤ F(G) + F(B)`, igual con unión completa. Entonces la clase
`{F < n^c}` tolera injertos de **`n^c` vértices arbitrarios** (antes `O(log n)`), y aislar `a = ⌊n^c⌋` vértices
deja `F((G−A) ⊔ I_a) ≤ F(G) + a < 2n^c` a costo `≤ n^{1+c}` ediciones. Es el análogo de E₀ (`RAMA_E`, ronda 1): toda
lejanía a particiones modulares con módulos sin tope de tamaño es falsa por encima de `n^{1+c}` ediciones.
La dirección contraria no vale: `F(G)` no está acotado por `F(G−S) + |S|` (un regular pierde la regularidad al
quitarle vértices; es el problema Q₀).

**1.9 Host casi regular de orden lineal · PROBADO, dado AKS Teor. 1.2 (ya en el repo: P3 y P4 de
`documentos/factory_2026-11-13/P/INFORME.md` §3, «paso de host»).** Sea `G′` el de densidad `≥ ½` entre `G` y su
complemento; `F(G′) = F(G)`. Para `ε > 0` chico fijo y `n` grande hay `Y` con `|Y| ≥ c(ε)n`,
`c(ε) = 0,5(ε/6)^{(144/ε²) ln 2}`, y `G′[Y]` `(1+ε)`-casi regular (`Δ ≤ (1+ε)δ`, luego `spr < ε|Y|`). Bajo `H(c)`:
`F(G′[Y]) < n^c ≤ (|Y|/c(ε))^c`. Es la única localización de `H(c)` de las revisadas que **conserva el exponente**
`c` y es **equivalente**: el repo ya tiene probado (P3, sin gate propio) que

    Q_lin(γ, η): todo H grande con spr(H) ≤ η|H| cumple F(H) ≥ |H|^γ

con `η > 0` fijo equivale a `f(n) ≥ c·n^γ`, y que es falso para `γ > ½`. No da densidad lejos de 1: el complemento de
`G(n, n^{−a})` es casi regular con densidad `1 − n^{−a}`.

## 2. B₂, E₁, (P), R y V bajo `H(c)` (decisión 2)

### 2.1 B₂ simétrico · PROBADO, pero ya no es B₂

Marco de `RAMA_B2_refutacion.md` §3: clase de `N ≥ (n−1)/2` índices de diagonal constante, fuera de `v`; `H` el grafo
de entradas no nulas de `Δ` fuera de la diagonal, con `≤ ρN²` entradas ordenadas; `M` el mayor `|I|` con sumas de
fila constantes; `F(R_B − v) ≥ 2M`.
- **Enunciado bajo `F(R_B−v) < Φ`.** Un independiente `I` de `H` tiene `Δ[I,I] = d·Id`, luego es admisible.
  Por Turán, `M ≥ N/(ρN + 1)`. Entonces `ρ > 2/Φ − 1/N` y `h ≥ ρN² > 2N²/Φ − N`. Con `Φ = n^c`:
  `h > (1−o(1)) n^{2−c}/2`.
- **Qué da la fórmula (1) de B₂.** `M ≥ ln N/(16384 ρ ln(e/ρ))` da `ρ ln(e/ρ) > ln N/(8192 Φ)`, o sea
  `ρ ≳ 1/(8192·c·n^c)`. Mejora a Turán sólo si `c < 1/16384` (con la constante del gate, `c < 1/10240`).
- **Paso que deja de aportar.** En §3.1 de B₂, `t = ⌊ln N/(8 ln(e/ρ))⌋`: con `ρ = n^{−c}` queda `t ≈ 1/(8c)`,
  constante. Los bloques son de orden `O(1/c)` y el ensamblaje es, salvo ese factor, un independiente de `H`.
- Optimalidad del exponente `2 − c`: ABIERTO.

### 2.2 E₁ · la desigualdad vale; el corolario es REFUTADO para `c > c*`

- (E) `F(G[W]) ≥ ⌈t/2⌉·F(Q[J]) ≥ c₁ ln b · ln r` sigue PROBADA (con su gate de un agente), sin cambios.
- Bajo `H(c)` no fuerza nada: `c₁ ln b ln r ≤ c₁ ln² n < n^c`.
- **Primer paso que no escala.** `RAMA_E` §2.1: «una clase tiene `≥ (b/8) exp(−o(t)) ≥ √b ≥ 4^t` candidatos».
  Las dos desigualdades piden `t = O(log b)`. Con bloques de orden polinomial `t = b^β` haría falta
  (i) `ρ·r·t·ln(1/ρ) = O(ln b)`, que es el régimen de Turán (conjunto sin conflictos de orden `≍ 1/ρ`), y
  (ii) homogéneos de orden `b^β` dentro de **cualquier** clase de patrón del módulo, que no hay en un módulo
  arbitrario.
- **Corolario «masa lineal de módulos en `[n^δ, n^{1−δ}]` ⇒ distancia `Ω(n²)`»: REFUTADO bajo `H(c)` para `c > c*`.**
  El grafo de 1.6 está a distancia 0 de una partición así, con `δ ≤ min(a, 1−a)`.
- Lo que queda, exacto y sin ediciones (PROBADO; es «sustitución exacta» de `RAMA_E`, ronda 1): si `G` tiene una
  partición modular en `q` módulos y `τ = min_j hom(M_j)`, entonces `F(G) ≥ τ·F(Q[J])` con `|J| ≥ q/2`. Bajo `H(c)`:
  `τ·f(⌈q/2⌉) < n^c`.

### 2.3 (P) · ídem

- (P) `F(G) ≥ c₀ ln(n/p)·min{ln(n/p), ln(n²/h)}` sigue PROBADA. Bajo `H(c)` no acota `p` en absoluto.
- **«`F` chico fuerza un primo de orden `n^{1−o(1)}`»: REFUTADO bajo `H(c)` para `c > c*`** (1.6: primos `≤ 2n^{1−a}`).
- Reemplazo polinomial, PROBADO en §4: lejanía `n^{2−2cπ(s)}` del ancho `≤ s`. Y §3: primo de orden `≥ s₀(c)`.

### 2.4 R y V

- R usa la diversidad, que pide `hom ≤ C ln m`. Bajo `hom < n^c` el insumo no existe (1.3). CORTADO.
- V es E₁ más un empaquetado: su cota es `≤ ln² m`. Bajo `H(c)` no fuerza nada. CORTADO.

## 3. La cota de ancho modular con `α, ω < n^c` (decisión 3)

**3.1 PROBADO, dado C1 (`n ≤ (αω)^{log₂ s}`, gate cruzado F1) y F2 Teorema 1 (`P(s) = max(19, 2 ln s/ln ln s)`, gate
cruzado F1 §3.4).** `n ≤ (αω)^{π(s)} < n^{2cπ(s)}` obliga `π(s(G)) > 1/(2c)`:
- por C1, `s(G) > 2^{1/(2c)}`;
- por F2, si `c < 1/38`, `2 ln s/ln ln s > 1/(2c)`, es decir `ln s ≥ (1+o(1))·(1/(4c))·ln(1/c)` cuando `c → 0`.

Es un orden **constante en `n`**. La reducción PRIMO-RED de F2 (`|Q| ≥ n^{1/5}`, `F(Q) ≤ 5K log₂|Q|`) no tiene
análogo: `F(Q) ≤ F(G) < n^c` no dice nada frente a `|Q| = O_c(1)`.

**3.2 Óptimo con `hom` sola · PROBADO.**
*Lema.* Si `P` es un inducido primo de `Q[M_1,…,M_k]`, entonces `P` está dentro de un `M_i` o tiene a lo sumo un
vértice por `M_i`. (Cada `V(P) ∩ M_i` es un módulo de `P`.) Por inducción, todo inducido primo de `Q^{[d]}` es
inducido de `Q`: orden `≤ k`.
*Ejemplo.* `α(Q[H]) = α(Q)α(H)` y lo mismo para `ω`. Con `Q` de `k` vértices y `hom(Q) ≤ 2 log₂ k` (Erdős 1947,
dado por bueno), `hom(Q^{[d]}) = hom(Q)^d = n^{ln hom(Q)/ln k}`. Para `k` con `ln(2 log₂ k) < c ln k`, o sea
`ln k ≈ (1/c) ln(1/c)`, queda `hom < n^c` con todos los inducidos primos de orden `≤ k = exp(Θ((1/c) ln(1/c)))`.
Coincide con 3.1 salvo la constante del exponente (4 contra 1).

**3.3 Con `F` en vez de `hom` · ABIERTO.** Vale `F(Q[H]) ≥ F(Q)·F(H)` (PROBADO; ya en el repo, `G3/INFORME.md` y
PIZARRA del 07/10), luego `F(Q^{[d]}) ≥ F(Q)^d = n^{ln F(Q)/ln k}`. No hay cota superior útil
(`F(Q[H]) ≤ |Q|·F(H)` es la única). Si `F(Q^{[d]}) = F(Q)^{d(1+o(1))}` para extremales, el exponente `c*` se
alcanzaría con cocientes primos de orden acotado y «contraejemplo ⇒ primo grande» sería falso en el nivel del
exponente. El control de §7 muestra que la igualdad falla ya en órdenes 3–4 (7 contra 6), sin valor asintótico.

## 4. Lejanía polinomial del ancho modular acotado (reemplazo de (P))

**Lema 4.1 · PROBADO.** `s(G[U]) ≤ s(G′)` para todo inducido. *Prueba.* Un cociente primo de `G′[U]` es, por
representantes, un inducido primo `P` de `G′` con `≥ 4` vértices. Sea `M` el menor módulo fuerte de `G′` que contiene
a `V(P)`. Sus hijos `M_i` cortan a `P` en módulos de `P`: cada corte tiene `≤ 1` vértice, o es todo `P`, lo que
contradice la minimalidad. Entonces `P` es inducido del cociente de `M`, que no puede ser completo ni vacío. Es un
nodo primo con `≥ |P|` hijos. ∎

**Proposición 4.2 · PROBADO, dado 3.1.** Si `G` y `G′` difieren en `h` pares y `s(G′) ≤ s`, entonces

    hom(G) ≥ ( n²/(2h + n) )^{1/(2π(s))}.

*Prueba.* El grafo de conflictos tiene un independiente `U` con `|U| ≥ n²/(2h+n)` (Turán). Ahí `G[U] = G′[U]`,
con `s(G[U]) ≤ s` por 4.1, y se aplica la cota de ancho. ∎

**Corolario bajo `H(c)`.** `h > (n^{2−2cπ(s)} − n)/2` para todo `G′` con `s(G′) ≤ s`. Cografos: `h > (n^{2−2c} − n)/2`.
No trivial sólo si `2cπ(s) < 1`.
- No llega a `Ω(n²)`, y no puede llegar con `hom` sola: `G(n, n^{−a})`, `a < c`, está a `n^{2−a}` del grafo vacío.
- Queda una brecha entre `n^{2−2c}` (probado) y `n^{2−c}` (ejemplo con `hom`). ABIERTO. La raíz cuadrada entra al
  usar sólo una región donde `G = G′` exactamente.

## 5. El lema que falta (decisión 4)

### 5.1 Enunciado cerrado sobre primos lejanos

**L1(c) · ABIERTO.** Existe `c > 0` tal que para todo `δ, η ∈ (0,1)` hay `n₀` con: todo grafo **primo** `Q` de
`n ≥ n₀` vértices que difiere en más de `n^{2−η}` pares de todo grafo `G′` sobre `V(Q)` con `s(G′) ≤ n^{1−δ}`
cumple `F(Q) ≥ n^c`.

- `f(n) ≥ n^c ⇒ L1(c)`: inmediato.
- `L1(c) ⇒ f(n) ≥ n^{c′}`: **no probado, y los dos puentes del régimen logarítmico fallan** (§5.2, §5.3).
- **¿Sale de algo conocido para `c` chico? No encontré de dónde.** Las cotas inferiores deterministas disponibles
  son: Ramsey (`½ log₂ n`); la prueba formal ajena (`ω(log n)`, sin tasa; lectura candidata con logaritmos
  iterados); y AKS Teor. 1.3, `f(n, 1+ε) ≥ n^{ε²/(250 ln(1/ε))}`, que es polinomial pero para **casi** regulares
  (`Δ ≤ (1+ε)δ`). Pasar de `(1+ε)`-casi regular a regular es el endgame (Q) del repo, abierto. Ninguna usa primalidad
  ni lejanía. No hice búsqueda bibliográfica nueva.

### 5.2 Primer puente que falla: la reducción a primos

**L1′(c₁):** todo grafo primo `Q` cumple `F(Q) ≥ |Q|^{c₁}` (más fuerte que L1: sin lejanía).

**Proposición · PROBADO condicional a L1′ (y a F2 Teorema 1).** Para `n` grande,
`f(n) ≥ exp( min(c₁, 1/8)·√(ln n · ln ln n) )`.
*Prueba.* Sea `S = s(G)` y `ln S₀ = √(ln n · ln ln n)`. Si `S ≥ S₀`, un cociente primo de orden `S` es inducido:
`F(G) ≥ S^{c₁}`. Si `S < S₀`, `π(S) ≤ 2 ln S₀/ln ln S₀ ≤ 4√(ln n/ln ln n)` y
`F(G) ≥ hom(G) ≥ n^{1/(2π(S))} ≥ exp(√(ln n · ln ln n)/8)`. ∎

Es superpolilogarítmico y subpolinomial. **El caso que traba es explícito:** sustituciones iteradas de profundidad
`≈ √(ln n/ln ln n)` con primos de orden `≈ exp(√(ln n · ln ln n))` e hijos **no isomorfos**.
- Con hijos isomorfos no hay traba: `F(Q_1[Q_2[…Q_D]]) ≥ Π F(Q_ℓ) ≥ n^{c₁}` (PROBADO, por `F(Q[H]) ≥ F(Q)F(H)`).
- Con hijos distintos, el único perfil `(t, g)` común garantizado es el homogéneo, de orden `½ log₂ m`. Tampoco hay
  una subestructura común más grande que heredar: en `G(m, ½)` el mayor cografo inducido es `O(log m)` a.a.s. (hay
  `2^{O(t log t)}` cografos etiquetados de orden `t`, y `m^t · 2^{O(t log t)} · 2^{−C(t,2)} < 1` si `t > 3 log₂ m`). Por eso (E) multiplica logaritmos y no potencias.
- La vía «extender `G` a un primo con pocos vértices nuevos» devuelve un inducido de spread `≤ k` en `G`, y pasar de
  ahí a regular es otra vez el endgame (Q). Con `k ≍ log n` el palomar por traza cuesta un factor `2^k ≈ n`.

### 5.3 Segundo puente que falla: la lejanía

En el régimen logarítmico, E₁ y (P) decían que un contraejemplo está lejos de lo modular. Bajo `H(c)` con `c > c*`
eso es falso (1.6). En el nivel crítico `F ≤ n^{c*+o(1)}` no está refutado, y equivale a:

**L2 (lo modular repartido no es extremal) · ABIERTO.** Para todo `δ > 0` existen `ε > 0` y `n₀` tales que todo `G`
de `n ≥ n₀` vértices con una partición modular de módulos de orden en `[n^δ, n^{1−δ}]` cumple `F(G) ≥ n^{c*+ε}`.

- Copias disjuntas: `F = n^{a+(1−a)c*}`, cumple L2 si `c* < 1`.
- Hijos isomorfos con cociente extremal: `F(Q[M]) ≥ F(Q)F(M) ≈ n^{c*}`, **sin** el `ε`. L2 pide ahí que el producto
  lexicográfico de extremales gane un factor polinomial sobre `F(Q)F(M)`, con ensamblajes de perfil no uniforme:
  fibras `U_i` de perfil `(t_i, d_i)` con `d_i + Σ_{j ∈ N_S(i)} t_j = D`. Es el objeto de SUST-w (C2, 07/10), ahora
  con cuantificación polinomial.
- Si L2 es falso con igualdad `F(Q[M]) ≈ F(Q)F(M)`, entonces `f` es submultiplicativa en el exponente y `c*` se
  alcanza con ancho modular acotado: la primalidad deja de ser relevante.

### 5.4 Lectura

Por la vía de primos, para una contradicción con `H(c)` hacen falta L1 **y** un ensamblaje polinomial (L2 o
equivalente). En el régimen logarítmico el ensamblaje era gratis (potencial `αω`, F2).

**El lema único más limpio que sí cierra ya está en el repo y no habla de primos:** `Q_lin(γ, η)` de 1.9, equivalente
a `f(n) ≥ c·n^γ` (P3). No es un escalón más bajo: es una equivalencia. No encontré forma de cruzarlo con primalidad:
un host casi regular de orden lineal no tiene por qué ser primo, ni contener un primo de orden polinomial (§3.2,
para `hom`). La otra formulación de una pieza es la de
spread: `paper/retencion/main.tex`, Teorema `thm:reduction` (paso `(ρ,θ)` uniforme con `p > 1` más endgame
`F ≥ c·m^γ` en spread `≤ 1` dan `f(n) ≥ n^{(1−1/p)γ}`). Es intrínsecamente polinomial y no pasa por primos; sus dos
hipótesis siguen abiertas.

### 5.5 La prueba formal ajena leída a escala polinomial · PARCIAL (lectura de informes, no del Lean)

Fuente: `review/2026-12-23/C_primera_mitad.md`, `D_segunda_mitad.md` y `L_tasa_umbrales.md`. No abrí `~/howe82`.
Lo que sigue dice qué pieza tiene análogo bajo `H(c)`; no es una afirmación sobre el código.

| Pieza (informe) | A escala `n^c` | Etiqueta |
|---|---|---|
| Reservorio rico: en todo `S` grande, cada `x` tiene `≥ ρ\|S\|` vecinos y `≥ ρ\|S\|` no vecinos, `ρ` constante (C §1) | Con `hom < n^c` sola es **falso**: `G(n, n^{−a})`, `a < c`, tiene fracción de vecinos `≈ n^{−a}` en todo `S` de orden `≫ n^a ln n`. Haría falta `ρ = n^{−Θ(c)}`, o probarlo desde `F` | REFUTADO para `hom`; ABIERTO para `F` |
| Dicotomía regular / rango bajo sobre `F₂` vía Marton–PFR (D §§3–4) | PFR es polinomial en la constante de duplicación: la pieza aditiva no es el obstáculo de escala. Pero «rango `≤ K log n`» pasa a «rango `≤ n^{c′}`», y los tipos de residuo son módulo primos `q ≤ Q(A)`, con `A` el factor sobre `log n`: con `A = n^c/log n` la cantidad de primos crece con `n` | ABIERTO; no intentado |
| Muestra de `A log n` vértices con grados exactos por Fourier (C §4) | La muestra tendría `n^c` vértices. Controlar su vector de grados exacto pide cuasialeatoriedad `k`-local con `k = n^c`: la barrera `k`-local del repo (`OBJETIVO.md` del 13/11), en una escala mucho mayor | ABIERTO |
| Banco corrector de ancho `≍ L/(log L)^8` (D §2) | El ancho está atado a `L = log n`. No sé si escala | ABIERTO; no leído |

Lectura: la prueba ajena no da un atajo evidente a `n^c`. Su primera pieza ya usa una normalización (riqueza con `ρ`
constante) que `hom < n^c` no fuerza; es el mismo fenómeno de §1.2.

## 6. Informe en la forma pedida

**Qué queda probado** (todo sin gate; dependencias entre paréntesis).
1. §1.1–1.5, 1.8: consecuencias de `H(c)` con exponentes (1.5 depende de C1/F2).
2. §1.6: para `c > c*`, `H(c)` es compatible con densidad `n^{−a}`, masa modular repartida exacta y primos
   `≤ 2n^{1−a}`, `a < (c−e)/(1−e)`. Incondicional para `c > 1/2` (depende de AKS 1.4, cita del repo).
3. §2.1: B₂ bajo `F(R_B−v) < Φ` da `h > 2N²/Φ − N`, por Turán.
4. §3: primo forzado de orden `exp(Θ((1/c) ln(1/c)))`, óptimo con `hom` sola salvo la constante del exponente.
5. §4: `hom(G) ≥ (n²/(2h+n))^{1/(2π(s))}` a `h` ediciones del ancho `≤ s`.
6. §5.2: L1′ ⇒ `f(n) ≥ exp(Ω(√(ln n ln ln n)))`.
7. §1.9: bajo `H(c)` hay un host `(1+ε)`-casi regular de orden `c(ε)n` con `F < (|Y|/c(ε))^c` (depende de AKS 1.2,
   cita del repo). Ya estaba en el repo como P3/P4; acá sólo se lo ubica.

**Qué no.**
- Ninguna cota `F ≥ n^c` para ninguna clase nueva. L1 y L2 abiertos.
- Optimalidad con `F` (no `hom`) de §3 y de los exponentes `2−c` (B₂) y `2−2c` (cografos).
- Que el testigo de AKS/Dyson–McKay sea primo y lejano (haría falso L1 para `c > 1/2`): no lo verifiqué.

**Primer paso que falla o falta.** En E₁ y B₂, la cuenta de palomar «clase de patrón `≥ √b ≥ 4^t`»: exige
`t = O(log b)`. En la reducción a primos, el paso `n ≤ (αω)^{P(s)} ⇒ |Q| ≥ n^{1/5}`: con `αω < n^{2c}` da
`|Q| = O_c(1)`. En el ensamblaje, la falta de un perfil común no homogéneo entre módulos distintos.

**Siguiente paso concreto.** Decidir L2 en su caso mínimo: `Q[M]` con `Q` y `M` muestras independientes de
`G(k, ½)`. ¿`F(Q[M]) ≥ k^{4/3+ε}`, es decir, por encima de `F(Q)F(M)`? El primer momento del sistema
`d_i + Σ_{j ∈ N_S(i)} t_j = D` sugiere `k^{14/9}` (cuenta heurística mía, sin segundo momento: no es un resultado).
Es un problema de enumeración del tipo Krivelevich–Sudakov–Wormald con pesos, y decide si la estructura modular
ayuda o es neutra en el exponente.

## 7. Control chico

Exhaustivo sobre clases de isomorfismo de órdenes 3 y 4; Python puro, un núcleo, unos 30 s. Verifica
`F(Q)F(H) ≤ F(Q[H]) ≤ |Q|F(H)` y cuenta los casos estrictos. No prueba nada asintótico.

```python
import itertools
def F(adj):
    N = len(adj); best = 1
    for mask in range(1, 1 << N):
        s = mask.bit_count()
        if s <= best: continue
        m = mask; d = -1; ok = True
        while m:
            v = (m & -m).bit_length() - 1; m &= m - 1
            dv = (adj[v] & mask).bit_count()
            if d < 0: d = dv
            elif dv != d: ok = False; break
        if ok: best = s
    return best
def graphs(n):
    pairs = list(itertools.combinations(range(n), 2)); seen = set(); out = []
    perms = list(itertools.permutations(range(n)))
    for bits in range(1 << len(pairs)):
        E = [pairs[i] for i in range(len(pairs)) if bits >> i & 1]
        key = min(tuple(sorted(tuple(sorted((p[a], p[b]))) for a, b in E)) for p in perms)
        if key in seen: continue
        seen.add(key); adj = [0]*n
        for a, b in E: adj[a] |= 1 << b; adj[b] |= 1 << a
        out.append(adj)
    return out
def lex(Q, H):
    k, m = len(Q), len(H); adj = [0]*(k*m)
    for i in range(k):
        for a in range(m):
            x = H[a] << (i*m)
            for j in range(k):
                if Q[i] >> j & 1: x |= ((1 << m) - 1) << (j*m)
            adj[i*m + a] = x
    return adj
g3, g4 = graphs(3), graphs(4)
for A, B, name in [(g3, g4, "3x4"), (g4, g3, "4x3"), (g4, g4, "4x4")]:
    tot = strict = 0; best = (1, None)
    FA = [F(a) for a in A]; FB = [F(b) for b in B]
    for i, q in enumerate(A):
        for j, h in enumerate(B):
            f = F(lex(q, h)); tot += 1
            assert FA[i]*FB[j] <= f <= len(q)*FB[j]
            if f > FA[i]*FB[j]:
                strict += 1
                if f/(FA[i]*FB[j]) > best[0]: best = (f/(FA[i]*FB[j]), (q, h, FA[i], FB[j], f))
    print(name, "pares", tot, "estrictos", strict, "max razon", best)
```

Salida:

```
3x4 pares 44  estrictos 6  max razon 7/6  (Q = K2 ⊔ K1, H = K3 ⊔ K1: F(Q)=2, F(H)=3, F(Q[H])=7)
4x3 pares 44  estrictos 0
4x4 pares 121 estrictos 12 max razon 7/6  (Q = 2K2, H = K2 ⊔ 2K1: 2, 3, 7)
```

Las dos cotas se cumplen en los 209 pares; la inferior es estricta en 18.

## 8. Fuentes: leído y dado por bueno

- **Leído hoy en el repo:** informes C, D y L de `review/2026-12-23/` (para §5.5); `caminos_nuevos_2026-12-14.md`; `RAMA_B2_refutacion.md`; `RAMA_E.md` entera;
  `RAMA_R.md`, `RAMA_V.md` y la tabla de `GATE_RV.md`; `C1_PRIMO_RED.md`; `F2_primo_red_completo.md` §§0–4;
  cabeceras de `MAPA.md`; `factory_2026-11-13/P/INFORME.md` §§0–1 y §3 (P3–P5); `paper/retencion/main.tex`, `thm:reduction`.
- **Dado por bueno:** la cota de C1 y el Teorema 1 de F2 (gates cruzados de F1, según `MAPA.md`); las citas
  textuales de AKS del informe P; Erdős 1947; Turán. `GATE_B2_E1.md` y `GATE_P.md` no los releí: uso sólo los
  enunciados de las ramas.
- **Heurístico, no usado en ninguna prueba:** el orden `k^{2/3}` de `F(G(k, ½))` (KSW) y la cuenta de §6.

ESTADO: PARCIAL — las reducciones del régimen logarítmico quedan reescritas con sus exponentes bajo `F(G) < n^c` (sólo sobrevive lo que sale de `hom`, y los corolarios de E₁ y (P) son falsos para `c > c*`); el lema que cerraría son dos, L1 en primos lejanos y un ensamblaje polinomial L2, ambos abiertos.
