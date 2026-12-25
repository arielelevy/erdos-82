# Encargo 36 · Gate del informe 07 (`F(R − v)`, órbitas, Toeplitz y composición)

24/12/2026. Gate de **un agente** (Fable 5.2), de otro modelo que el autor de 07 (claude-opus). Sin consola, con web.
Objeto revisado: `review/enjambre/07_potencia_regular_menos_vertice.md` entero, y B4–B7 de
`documentos/objetivo_2026-11-13/B/INFORME.md`.

**Cómo se leyeron las citas.** Cada fuente la bajó un subagente de lectura web y me devolvió citas textuales cortas;
yo no abrí los PDF. Todas salieron de las versiones HTML (arXiv, Wikipedia, Encyclopedia of Mathematics). Hall y
Burnside están leídos en fuentes **secundarias**, no en los originales de 1928 y 1911. No se hizo ningún cómputo: los
controles de §6 de 07 **no se reprodujeron**.

## Veredicto por punto

| # | Objeto | Veredicto | Salvedad |
|---|---|---|---|
| 1 | Principio **O** y Lema 2.1 | **pasa** | ninguna |
| 2 | Cor. 2.2, Prop. 2.3, Prop. 2.4 | **pasa** | 2.2 pide `a ≥ 2`; en 2.3 hay que fijar qué es `π`; (S) se cierra con una cita leída (CFSG) |
| 3 | §3.1, techo `|M|` | **pasa** | el enunciado de Burnside que alcanza es el de «Sylow normal» |
| 4 | §3.2 Toeplitz y §3.3 composición | **pasa** | el «Uso» de 3.3 (Astra) no se revisó: sigue PARCIAL |
| 5 | §3.4 con KSW | **pasa** el enunciado sobre casi todo `C` | la frase final sobre **clases de isomorfismo no pasa** como está justificada; `p^{1/3}` (Singer) sin decidir |

---

## 1. Principio O y Lema 2.1 — pasa

**O, enunciado exacto.** Sea `R` un grafo finito, `K ≤ Aut(R)` y `O` una órbita de `K`. Entonces `R[O]` es regular:
`K` preserva `O`, actúa por automorfismos de `R[O]` y es transitivo sobre `O`. Si además `Aut(R)` es transitivo en
vértices y `O ≠ V`, para todo `v` se toma `w ∉ O` y `g` con `g(w) = v`; `g(O)` es órbita de `gKg⁻¹`, no contiene a
`v`, y `F(R − v) ≥ |O|`. Coincide con B7 (leído, l. 111 de B). **PROBADO.**

**Lema 2.1.** `Γ` transitivo de grado `m`, `p^a ‖ m`, `P ∈ Syl_p(Γ)`.
- (a) `|P| = |Γ|_p = p^a·|Γ_x|_p` y `|P_x|` divide a `|Γ_x|` y es potencia de `p`, luego `|P_x| ≤ |Γ_x|_p` y
  `|P : P_x| ≥ p^a`. Cierra.
- (b) Con `P = P_0 > … > P_s = 1` de índices `p` (existe: todo `p`-grupo tiene subgrupos maximales de índice `p`),
  `o_j/o_{j+1} = p / |(P_j)_x : P_{j+1} ∩ (P_j)_x|`, y ese índice es `1` o `p` (es potencia de `p` y `≤ |P_j : P_{j+1}|`).
  La sucesión va de `p^b` a `1` con razones en `{1, p}`: toma todos los valores `p^i`, `0 ≤ i ≤ b`. Cierra.

**PROBADO**, sin citas fuera de Sylow y la cadena de un `p`-grupo.

## 2. Corolario 2.2, Proposiciones 2.3 y 2.4 — pasa

**2.2.** Usa sólo: un grupo transitivo de automorfismos, 2.1 y **O**. `m = p^a`, `a ≥ 2`: órbita de tamaño
`p^{a−1} < m` y `p^{a−1} ≥ √m ⟺ a ≥ 2`. `m` no potencia de primo: órbita de tamaño `p^a < m` con `p^a ‖ m` la mayor.
**PROBADO.** Salvedad de etiqueta: «orden potencia de primo» en la cabecera de `AGENTS.md` debe leerse **`p^a` con
`a ≥ 2`**; en orden primo 2.2 no dice nada.

**2.3.** Hipótesis usadas de verdad: (i) un subgrupo `T ≤ Aut(R)` resoluble y transitivo; (ii) `m` compuesto;
(iii) **sólo la existencia** de un `π`-subgrupo de Hall de `T` (no la conjugación ni la inmersión).
Precisión que falta en 07: `π` debe ser «todos los primos que dividen a `m` salvo `q`» (o todos los primos salvo `q`);
con cualquiera de las dos, `m_π = m/q^c`. El resto cierra: `|H_x|` divide a `|T_x|` y es `π`-número, luego
`|H : H_x| ≥ |T|_π/|T_x|_π = m_π = m/q^c`; el tamaño de la órbita divide a `|H|`, no es múltiplo de `q`, y por eso
`≠ m`. Con `k ≥ 2` primos, la menor potencia exacta cumple `q^c ≤ m^{1/k} ≤ √m`.

Cita leída (Hall):
- Encyclopedia of Mathematics, «Hall subgroup» (https://encyclopediaofmath.org/wiki/Hall_subgroup):
  «A finite solvable group has a Hall π-subgroup for any set π of prime numbers.» Y la definición: «a Hall subgroup
  whose order is divisible only by the prime numbers in π while the index is coprime to any number in π».
- Wikipedia, «Hall subgroup», sección «Hall's theorem» (https://en.wikipedia.org/wiki/Hall_subgroup): si `G` es
  finito resoluble y `π` cualquier conjunto de primos, «G has a Hall π-subgroup, and any two Hall π-subgroups are
  conjugate». Referencia que da: P. Hall, «A note on soluble groups», J. London Math. Soc. 3 (1928), 98–105
  (**original sin leer**).

Es exactamente lo que 2.3 necesita. **PROBADO dado Hall (enunciado leído en dos fuentes secundarias).**
Cubre `Cay(G, C)` con `G` resoluble de orden compuesto: `G` actúa regularmente por traslaciones.

**2.4.** `F(R − v) ≥ μ(G)` cierra (una coclase `gH` induce `Cay(H, C ∩ H)`; alguna evita `v`). La inducción cierra:
cociente de orden primo `p` ⟹ `|N| ≥ √m` o Cauchy da orden `p > √m`, propio porque `N ≠ 1`; cociente de orden
compuesto ⟹ `|K| = |N|·|K/N| ≥ √(m|N|)`. Cuentas de (S) revisadas: `A_n` equivale a `(n−1)! ≥ 2n`, cierto si
`n ≥ 5`; `PSL(2,q)` equivale a `q(q−1) ≥ d(q+1)`, cierto si `q ≥ 4`.

**(S) se puede cerrar por cita** (no estaba en 07):
- Burness–Guralnick, «Strongly base-two groups», arXiv:2207.00608, **Theorem 2.1** (leído en
  https://arxiv.org/html/2207.00608): «Let G be a finite group of composite order. Then G has a proper subgroup H
  such that |H|^2 ⩾ |G|.» Remark 2.2: «The proof of this result relies on the classification of finite simple
  groups.» Lo atribuyen a su referencia [25, Theorem A], **que no se leyó**.
- Larsen–Tiep, arXiv:1312.4998, Lema 5.2 (subgrupo maximal de orden `≥ √n` en todo simple no abeliano):
  **no se pudo leer textual**; no se usa.

Con eso: **`F(Cay(G,C) − v) ≥ √|G|` para todo grupo `G` de orden compuesto — PROBADO dado el Teorema 2.1 de
Burness–Guralnick (CFSG)**, y entonces la inducción de 2.4 sobra. Sin esa cita, 2.4 queda como en 07: PROBADO para
`G` cuyos factores simples no abelianos relevantes son `A_n` o `PSL(2,q)`.

## 3. §3.1, techo `|M|` del método de órbitas — pasa

Cita leída (Burnside):
- Dobson–Witte, «Transitive permutation groups of prime-squared degree», arXiv:math/0012192, **Theorem 1.1
  (Burnside)** (leído en https://arxiv.org/html/math/0012192v2): «Let G be a transitive group of prime degree. Then
  either G is doubly transitive or G contains a normal Sylow p-subgroup.»
- Müller, arXiv:math/0310200, resumen: «A transitive permutation group of prime degree is doubly transitive or
  solvable.» En la prueba: si `G` no es doblemente transitivo, «G is a subgroup of the group of permutations
  i↦ai+b».

**Alcanza, y la forma «Sylow normal» es la que conviene.** Paso que 07 no escribe: `p² ∤ p!`, así que un Sylow
`p`-subgrupo de `Aut(R)` tiene orden `p`; las traslaciones `Z_p` son uno; si es normal, `Aut(R) ≤ N_{S_p}(Z_p)`, y
si `g t g⁻¹ = t^u` con `t: x ↦ x+1` entonces `g(x+1) = g(x) + u`, o sea `g(x) = ux + g(0)`. Luego
`Aut(R) ≤ AGL(1,p)` **con las coordenadas de `Z_p` dadas**, sin pasar por «permutacionalmente isomorfo». Un afín
`x ↦ ux + b` preserva `R` sii `uC = C`: `Aut(R) = Z_p ⋊ M`. El caso 2-transitivo da completo o vacío.
El resto cierra: `K` sin traslaciones no triviales se inyecta en `M` (cíclico), `K = ⟨x ↦ ux+b⟩` con `u ≠ 1` fija
un punto y sus órbitas miden `≤ |K| ≤ |M|`.

**PROBADO dado Burnside (leído en fuente secundaria).** Alcance exacto: acota **órbitas de subgrupos de `Aut(R)`**.
No acota conjuntos regulares que no son órbitas, y 07 lo dice. «Para `C` genérico `M = {±1}`» no está probado en 07;
es un conteo corto (los `C` fijos por un `u ∉ {±1}` son a lo sumo `p·2^{(p−1)/4}`), que doy por bueno sin escribir.

## 4. §3.2 y §3.3 — pasa

**3.2.** Con `n = p − 1` y `v+i ↦ i`: para `1 ≤ i < j ≤ n`, `j − i ∈ [1, n−1]`, así que la adyacencia depende sólo
de `|i − j|` con `D = C ∩ [1, p−2]`. `C = −C` equivale a `δ ∈ D ⟺ n+1−δ ∈ D` para `2 ≤ δ ≤ n−1`; `δ = 1` va con
`p − 1 = n`, que no es diferencia posible, y queda libre. Recíproca: de `D` casi palindrómico sale
`C = D ∪ {n : 1 ∈ D}`, simétrico. **PROBADO.** La primalidad no se usa en la identidad; sólo en el nombre.
«T ⇒ Circ» es inmediato. Chequeo a mano de una fila: `p = 5`, `C₅ − v = P₄`, `F = 2`. Las tablas son control finito
del autor, no revisadas.

**3.3.** Revisado paso a paso:
- por (i), todo `Σ x_i a_i ∈ [0, S_{L+1}] ⊂ [0, p/2)`: las diferencias viven en `(−p/2, p/2)` y no hay vuelta;
- nivel más alto distinto `i`, `δ = x_i − x'_i`, `1 ≤ |δ| ≤ R`: diferencia `δa_i + e` con `|e| ≤ S_i < a_i` por (ii),
  no nula ⟹ `|A| = Π|X_i|`;
- con `δ > 0` (simetría de `C`), `δa_i + e ∈ [δa_i − S_i, δa_i + S_i] ⊂ (0, p/2)`, y por (iii) la adyacencia es la
  de `x_i, x'_i` en `Γ_i`;
- grado: `Σ_i r_i Π_{j<i}|X_j|`, igual para todo punto;
- `A ⊂ [0, p/2)`, luego `|A| < p` y un traslado evita `v`.

**PROBADO.** Cosmético: `R` nombra a la vez el grafo y el rango de dígitos. **No revisé** que el Ataque 2 de Astra
construya pasos con (i)–(iii) ni la «reducción de C₁»: 07 lo etiqueta PARCIAL y así queda.

## 5. §3.4 con Krivelevich–Sudakov–Wormald — pasa el enunciado principal

Cita leída: arXiv:0808.2023, **Theorem 1.1** (https://arxiv.org/html/0808.2023v1):
«Let G be a random graph G(n,1/2). Then with high probability every induced regular subgraph of G has at most
2n^{2/3} vertices. On the other hand, for k=o(n^{2/3}), with high probability G contains a set of k vertices that
span a (k-1)/2-regular graph.» «With high probability» = probabilidad `→ 1` con `n → ∞`. La prueba supone `k`
impar («For convenience we assume throughout the proof that k is odd») y es por segundo momento (Chebyshev,
`Var[X] = o(E²[X])`): **falla `o(1)`, sin tasa**. Leído: §1, §2 y el comienzo de §3; **no** §4 ni §5.

**Da lo que 07 necesita.** Pasos 1 y 2 revisados y cierran: el voraz prohíbe menos de `k³ + k² + k ≤ 3k³` valores,
luego `|A| ≥ (p/3)^{1/3}`; las aristas de `R[A]` dependen de monedas `±δ` distintas, así que `R[A] ~ G(|A|, ½)`
exacto; los traslados de `A` inducen el **mismo** grafo, y uno evita `v`. Con `N = |A| → ∞` y `k = ⌊N^{2/3}/log N⌋`
(ajustado a la paridad que pida el teorema; un grafo `(k−1)/2`-regular de `k` vértices fuerza `k ≡ 1 mod 4`):

> Con probabilidad `1 − o(1)` sobre `C` simétrico uniforme, `F(Cay(Z_p, C) − v) ≥ p^{2/9}/(3^{2/9} log p)` para
> todo `v`, si `p` es grande. **PROBADO dado KSW Teor. 1.1** (cota inferior; su prueba, §3–4, no se leyó entera).

**Lo que no pasa en §3.4:**
- **Clases de isomorfismo.** 07 escribe «cada clase tiene a lo sumo `(p−1)/2` versiones etiquetadas, [luego] lo
  mismo vale para casi todas las clases». Falla dos veces: (a) la cota `(p−1)/2` es el teorema de isomorfismo de
  circulantes primos (multiplicadores; Turner/Elspas–Turner), **no citado ni leído**; (b) «a lo sumo» va en la
  dirección equivocada: con una fracción mala `ε` de los `C`, sólo da fracción mala de clases `≤ ε(p−1)/2`, y KSW
  da `ε = o(1)` sin tasa, no `o(1/p)`. Arreglo (sin gate): casi todo `C` tiene `M = {±1}` y, dado el teorema de
  isomorfismo, clase de tamaño **exactamente** `(p−1)/2`; las clases restantes son despreciables en número. Hasta
  citar ese teorema, la frase queda **PARCIAL** y conviene retirarla.
- **`p^{1/3−o(1)}` con un Sidon de tamaño `≈ √p`:** no se decidió. Bastaría un Sidon de enteros en `[0, p/2)` de
  tamaño `Θ(√p)` (es Sidon módulo `p` porque las diferencias viven en `(−p/2, p/2)`); la construcción no se leyó.

---

## Qué queda probado
**O**, 2.1, 2.2 (con `a ≥ 2`), 3.2 y 3.3, sin citas. 2.3 dado Hall, 3.1 dado Burnside y el enunciado principal de
3.4 dado KSW, con los tres enunciados leídos. Además, 2.4 para **todo** grupo de orden compuesto, dado el Teorema 2.1
de Burness–Guralnick (leído; depende de CFSG).

## Qué no
La frase de 3.4 sobre clases de isomorfismo. `p^{1/3−o(1)}` vía Sidon. El «Uso» de 3.3 (reducción de C₁). Los
controles de §6. Nada de esto toca el peor caso en orden primo, que 07 ya declara ABIERTO.

## Primer paso que falla o falta
El paso de «casi todo `C`» a «casi toda clase de isomorfismo» en §3.4: usa un teorema no citado y la desigualdad
al revés.

## Siguiente paso concreto
1. En 07: fijar `π` en 2.3, agregar `a ≥ 2` donde se resume 2.2, escribir el paso «Sylow normal ⟹ `AGL(1,p)`» en
   3.1, citar Burness–Guralnick Teor. 2.1 para (S), y retirar o reparar la frase de clases de 3.4.
2. Leer la referencia [25, Theorem A] de Burness–Guralnick y el teorema de isomorfismo de circulantes primos.
3. Segundo gate: este es de un agente, con Hall y Burnside en fuentes secundarias y lectura por subagente.

Fuentes: [KSW, arXiv:0808.2023](https://arxiv.org/html/0808.2023v1) ·
[Hall subgroup, EoM](https://encyclopediaofmath.org/wiki/Hall_subgroup) ·
[Hall subgroup, Wikipedia](https://en.wikipedia.org/wiki/Hall_subgroup) ·
[Dobson–Witte, arXiv:math/0012192](https://arxiv.org/html/math/0012192v2) ·
[Müller, arXiv:math/0310200](https://arxiv.org/abs/math/0310200) ·
[Burness–Guralnick, arXiv:2207.00608](https://arxiv.org/html/2207.00608) ·
[Larsen–Tiep, arXiv:1312.4998](https://arxiv.org/abs/1312.4998) (no leído textual).

ESTADO: PROBADO — los cinco puntos pasan con Hall, Burnside y KSW leídos (gate de un agente, Hall y Burnside en fuentes secundarias); no pasan una frase accesoria de §3.4 (clases de isomorfismo) ni el `p^{1/3}` por Sidon, y 2.2 exige `a ≥ 2`.
