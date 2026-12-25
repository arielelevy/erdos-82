# 120 · Inducidos con grados congruentes módulo `q`: enunciados y fuentes

24/12/2026. **En una frase:** para grados pares e impares hay inducidos de orden lineal en todo grafo (en el caso
impar, sin aislados); para `q ≥ 3` y grafos arbitrarios no encontré ninguna cota lineal; y Alon–Friedland–Kalai habla
de subgrafos de aristas, **no inducidos**, con su conjetura para `q` general refutada en un preprint de este mes.

**Cómo se leyó.** Este frente no tiene lector web propio: las páginas las abrió un lector auxiliar (`web-fetch`), que
devolvió enunciados y fragmentos. Es una excepción a «sin subagentes», limitada a leer páginas. No cotejé los
enunciados contra el PDF: varios PDF bajaron, pero acá no hay con qué extraerles el texto.

Niveles: **[T]** texto del propio artículo (HTML); **[A]** su abstract; **[S]** otro artículo que lo enuncia;
**[R]** reseña o resumen de buscador.

Notación: `f(G,r,q)` es el orden máximo de un **inducido** de `G` con todos los grados `≡ r (mod q)`, y vale 0 si no
hay ninguno. `n = |V(G)|`.

## 1. Tabla

| Resultado | Hipótesis | Garantía | ¿Inducido? | Nivel |
|---|---|---|---|---|
| Gallai, pares | todo `G` | partición en dos partes pares; `f(G,0,2) ≥ n/2` | sí | [S] |
| Gallai, par/impar | todo `G` | partición en una parte par y otra impar | sí | [S] |
| Caro 1994 | sin aislados | `f(G,1,2) ≥ (1−o(1))√(n/6)` | sí | [R]; `Ω(√n)` en [S] |
| Scott 1992 | conexo, `n ≥ 2` | `f(G,1,2) ≥ cn/log n`, `c` absoluta sin valor | sí | [A] |
| Scott 1992 | sin aislados | `f(G,1,2) ≥ n/(2χ(G))` | sí | [S] |
| Ferber–Krivelevich, Teor. 3 | `δ(G) ≥ 1` | `f(G,1,2) ≥ n/10000` | sí | [T] |
| Scott 2001 | **bipartito** sin aislados, `k ≥ 2` | `f(G,1,k) ≥ n/(2^k+k+1)` | sí | [S] |
| Hunter 2023 | **bipartito** sin aislados | `f(G,1,k) ≥ c(k)n`, `c(k) = Ω(1/k)` | sí | [A] |
| Hunter 2023 | ídem, `k → ∞` | `c(k) ≥ (1/3−o(1))/k` | sí | [S] |
| Ferber–Hardiman–Krivelevich, 1.1 | `G(n,1/2)`, `q, r` fijos | orden lineal, con error `O(log¹⁰ n)` | sí | [T] |
| Alon–Friedland–Kalai 1984 | `q` potencia de primo, `> (q−1)n` aristas | subgrafo no vacío `q`-divisible | **no** | [S] |

## 2. Módulo 2

- **Gallai.** Leído como Teorema 1 de Ferber–Krivelevich ([ar5iv 2009.05495](https://ar5iv.labs.arxiv.org/html/2009.05495)),
  que remite a Lovász, *Combinatorial Problems and Exercises*, Problema 5.17. También es el Teor. 1.2 de
  [2509.01428](https://arxiv.org/html/2509.01428v1). No vi una publicación de Gallai: las fuentes citan a Lovász.
- **Ferber–Krivelevich.** «Every graph G on n vertices with δ(G)≥1 satisfies: f_o(G)≥cn for c=1/10000». La hipótesis
  hace falta: un vértice aislado no puede estar en un inducido impar. El mismo texto atribuye `f_o ≥ Δ(G)/2` a Caro
  (Teor. 2.1) y `f_o ≥ α(G)/2` a Scott 1992 (Teor. 1).
- **Caro 1994** (*Discrete Math.* 132, 23–28). La constante `√(n/6)` viene de la reseña en
  [MaRDI](https://portal.mardi4nfdi.de/wiki/Publication:1336646). La editorial devolvió 403.
- **Scott 1992** (*CPC* 1, 335–349). El [abstract](https://www.cambridge.org/core/journals/combinatorics-probability-and-computing/article/abs/large-induced-subgraphs-with-all-degrees-odd/A9F3F37975E0A3C81790B337C2EBD3F5)
  dice «every connected graph of order n ≥ 2 has an induced subgraph with all degrees odd of order at least cn/log n».
  La cota con `χ` se leyó en [Ning, 2604.19727](https://arxiv.org/html/2604.19727). Ahí también figura la conjetura de
  Scott `f_o ≥ n/χ(G)`: Wang–Wu la refutan en bipartitos y Ning la prueba en claw-free.
- El repo ya registra mejoras posteriores de la constante impar (hasta `n/5`, Zeng, arXiv:2607.23266) en
  `documentos/equipo_2026-10-07/O1_literatura_rutas.md` §1.4. No las releí.

## 3. Módulo `q ≥ 3`: qué conjeturó Scott y qué está abierto

«La conjetura de Scott módulo `q`» son dos enunciados distintos. En lo leído, ninguno trata de grafos arbitrarios:

1. **Grafo aleatorio.** Para todo `r, q` hay una constante que acota, w.h.p., el número de partes de una partición de
   `G(n,1/2)` en inducidos con grados `≡ r (mod q)`. **Resuelta:** Ferber–Hardiman–Krivelevich, Teor. 1.3, dan
   `≤ q+1` partes ([2107.06977](https://arxiv.org/html/2107.06977v1), [T]).
2. **Bipartitos, residuo 1.** `c(k) = Ω(1/k)`. **Resuelta:** «We confirm this conjecture»
   ([Hunter, *EJC* 30(1), P1.16](https://www.combinatorics.org/ojs/index.php/eljc/article/view/v30i1p16), [A]).
   El orden `1/k` es óptimo: `f(K_{k,k},1,k) = 2 = |V|/k`.

**Lo más nuevo en bipartitos** ([Oh, 2612.21746](https://arxiv.org/html/2612.21746), v1 del 14/12/2026, [T], preprint).
Para `G` bipartito sin aislados:

- `f(G,1,k) ≥ (1−o(1))n/k` cuando `k → ∞` y `log(Δ/δ) = o(k)` (Cor. 3).
- La cota exacta `n/k` falla en `k = 2, 3, 4`: órdenes 11, 16 y 26, con `f = 4, 5, 6` (Teor. 5, por cómputo del autor).

**Grafos arbitrarios, `q ≥ 3`: ABIERTO según las fuentes.** Ferber–Hardiman–Krivelevich: «It is a challenging problem
to find a linear lower bound for other values of r,q (perhaps imposing some necessary conditions on G)». No encontré
una cota lineal posterior. Es una búsqueda corta, no una prueba de que no exista.

**Caro–Krasikov–Roditty.** El buscador les atribuye la pregunta de partir todo grafo en `c(k)` inducidos de grados
divisibles por `k` ([R]). El artículo de 1994 que encontré (*Zero-sum partition theorems for graphs*) trata, según ese
mismo resumen, del **número de aristas** de cada parte y no de los grados. No se pudo abrir (503 y 403).
Antes de citar la pregunta hay que ubicar dónde está escrita. El repo ya la usa en
`documentos/escalera_modular_LITERATURA_2026-08-22.md`, tomada de un survey.

## 4. Alon–Friedland–Kalai: subgrafos `q`-divisibles

*Regular subgraphs of almost regular graphs*, JCTB 37 (1984), 79–91. El original es un escaneo sin texto. Lo que sigue
es [S], de dos fuentes que coinciden: [Ning, 2612.06621](https://arxiv.org/html/2612.06621) y
[Clark, 1506.06743, §3.3](https://ar5iv.labs.arxiv.org/html/1506.06743).

- **Definición.** Un subgrafo es `q`-divisible si `q` divide todos sus grados. Se eligen **aristas**: no es inducido.
- **Teorema** (AFK Teor. 3.1, Prop. 3.2(ii) y Obs. 3.6, según Ning). Sea `q` potencia de primo y `n ≥ 3`. El máximo de
  aristas de un multigrafo sin lazos, de orden `n`, sin subgrafo `q`-divisible no trivial es `(q−1)n` si `q` es impar
  y `(q−1)n − q/2` si `q` es par.
- **Subgrafos regulares** (AFK Teor. 4.1 y 4.3, según Ning). Sean `q` potencia de primo, `q ≥ r`, `q ≡ r (mod 2)`. Un
  grafo simple con `Δ ≥ 2q−2` y grado medio `> ((2q−2)/(2q−1))(Δ+1)` contiene un subgrafo `r`-regular. No inducido.
- **Conjetura 3.7** (más de `(k−1)n` aristas bastan para todo `k`). Ning anuncia que es **falsa para `k = 6`**, también
  en grafos simples: orden `471t+1`, `2356t` aristas, `t ≥ 6`. Comprobé sólo la cuenta: `2356t − 5(471t+1) = t − 5 > 0`.
  La prueba no la revisé; es un preprint del 3/12/2026 que su autor llama borrador.

**Consecuencia:** no da ninguna cota para `f(G,0,q)`. Al pasar de un conjunto de aristas a su soporte de vértices, el
inducido recupera las aristas descartadas y se pierde la divisibilidad.

## 5. Qué dice esto de #82

Sea `M_q(G) = max_r f(G,r,q)`, con `r` libre.

**PROBADO (tres líneas).** Sea `q ≥ 1`. Si `c > 0` cumple `M_q(G) ≥ c·|V(G)|` para todo `G`, entonces `c ≤ F(q)/q`.

*Prueba.* Sea `H` de orden `q` con `F(H) = F(q)` y `G` la unión disjunta de `m` copias de `H`. En un inducido de `G`
con grados `≡ r (mod q)`, cada grado es a lo sumo `q−1`, así que todos son iguales. En cada copia hay entonces un
inducido regular, o vacío, de orden `≤ F(q)`. Luego `M_q(G) ≤ m·F(q) = |V(G)|·F(q)/q`. ∎

- Con la cota `F(q) = O(√q)` que el repo cita de Dyson–McKay, la constante cumple `c(q) = O(q^{−1/2})`.
- En el otro sentido, `n = q` da `F(q) ≥ c(q)·q`. Una cota lineal con `q` fijo no dice nada de #82: importa cómo
  depende `c(q)` de `q`. Para una potencia haría falta `c(q) ≥ q^{−1+ε}`.
- Las cotas bipartitas de orden `1/k` están justo en el borde que no alcanza, y además fijan el residuo 1.

El marco `M_q` y la reducción por cocientes ya estaban en `documentos/escalera_modular_2026-08-22.md`.

## Qué queda probado

- La cota `c(q) ≤ F(q)/q` de §5.
- Leídos en el texto de sus autores: Ferber–Krivelevich (Teor. 3) y Ferber–Hardiman–Krivelevich (Teor. 1.1 y 1.3).

## Qué no

- Caro 1994, Scott 1992, Scott 2001 y Alon–Friedland–Kalai **no se leyeron en su texto**; tampoco Lovász 5.17.
- No está comprobado que la literatura carezca de una cota para `q ≥ 3` en grafos arbitrarios.
- No se revisó la prueba de ningún preprint de 2026.

## Primer paso que falla o falta

Extraer el texto de los PDF. Los de Scott (`odds.pdf`, `odds2.pdf`, `treesmodk.pdf`) se bajaron, pero falta `pdftoppm`
para verlos y este frente no usa consola. El de Alon–Friedland–Kalai necesita OCR.

## Siguiente paso concreto

En una máquina con `pdftotext`, cotejar cuatro enunciados: Scott 1992 (`cn/log n` y la cota con `χ`), Scott 2001
(`1/(2^k+k+1)` y lo que pregunte sobre `mod k`), y Alon–Friedland–Kalai, Teor. 3.1 y Conj. 3.7. Fuentes:
[odds.pdf](https://people.maths.ox.ac.uk/scott/Papers/odds.pdf),
[odds2.pdf](https://people.maths.ox.ac.uk/scott/Papers/odds2.pdf) y
[AFK](https://web.math.princeton.edu/~nalon/PDFS/Publications/Regular%20subgraphs%20of%20almost%20regular%20graphs.pdf).

ESTADO: PARCIAL — Ferber–Krivelevich está leído en su texto; Gallai, Caro, Scott y Alon–Friedland–Kalai, sólo por abstract, reseña o cita de terceros.
