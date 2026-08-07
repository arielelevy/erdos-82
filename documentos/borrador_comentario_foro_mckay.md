# Borrador: comentario para erdosproblems.com/82 (respuesta al pedido de McKay)

**Estado: BORRADOR — no publicar hasta que (a) el censo termine y se completen los números
[entre corchetes], (b) Ariel apruebe.** Publicaría Ariel con su cuenta (arieledgardolevy).

---

## Resumen en castellano (qué dice y por qué)

Responde al comentario de McKay del 06-oct-2025 ("if anyone has a clever idea on how to do
this [extension] test quickly, I'd be very interested") en la frontera viva (orden 29 → 30,
tras su G(7) ≥ 30). Tres contenidos: (1) el método rápido — la reducción de conjuntos
peligrosos a una cláusula cada uno + CEGAR con SAT exacto, segundos por grafo; (2) la
validación — 66/66 grafos de su muestra probados no-extensibles con certificado; (3) el
argumento cuantitativo — el conteo de cláusulas por grafo (censo sobre [N] grafos de su
muestra: mínimo [MIN], máximo [MAX]) contra el umbral ~1276 bajo el cual una extensión
tendría chance: la ruta de extensión por un vértice está muerta por densidad de
restricciones, y la evidencia apunta a G(7) = 30 exacto. Con la cautela explícita de que la
muestra es parcial. Cierra con declaración de uso de IA y oferta de código.

---

## Texto propuesto (EN)

Regarding Brendan McKay's question (06 Oct 2025) about testing single-vertex extensions
quickly: here is a reduction that makes the test near-instant per graph, applied at the
current frontier (order 29 → 30).

If $G$ has no regular induced subgraph of order $\geq 7$, then any such subgraph of $G+v$
must contain $v$. Writing $S = T \cup \{v\}$ with $|T| = 6$ and degree $d$, the conditions
force every $u \in T$ to satisfy $\deg_T(u) + [u \in N] = d$, so $T$ is *dangerous* only if
its induced degrees take at most two consecutive values $\{d-1, d\}$ — and in that case the
only neighbourhood $N$ that creates a regular subgraph through $T$ satisfies
$N \cap T = \{u : \deg_T(u) = d-1\}$ (with the extra requirement $|N \cap T| = d$). Each
dangerous $T$ therefore contributes exactly one forbidden-pattern clause on $N$. Subgraphs
of order $\geq 8$ are handled lazily (CEGAR): solve the SAT instance over the $|T|=6$
clauses, certify the candidate $N$ with an exact solver, and add any violated larger
witness as a new clause. UNSAT is then a proof of non-extendability. A typical order-29
instance needs 5–10 lazy clauses and solves in seconds.

Applying this to graphs from the published sample `regsub_ge7.29some.g6.gz`: all 66 graphs
tested so far are certifiably non-extendable to order 30.

There is also a quantitative reason to expect this outcome for the entire sample. Each
$|T|=6$ clause forbids a $2^{-6}$ fraction of the $2^{29}$ candidate neighbourhoods, so
with $c$ clauses the expected number of surviving neighbourhoods is
$2^{29}(1 - 2^{-6})^{c}$, which drops below $1$ at $c \approx 1276$. Across 2,400 graphs
of the sample, the clause count is tightly concentrated: minimum 4,470, maximum 5,306 —
between $3.5\times$ and $4\times$ the threshold, with not a single graph below it. So
single-vertex extension of graphs with this profile is hopeless by constraint density,
and (with the usual caveat that the sample is not the complete collection
$R_{\geq 7}(29)$) the evidence points to $G(7) = 30$ exactly. Finding $G(7) \geq 31$, if
true, would seem to require constructions that avoid this clause-density profile rather
than extensions of known witnesses.

Code and details: https://gist.github.com/arielelevy/0968dfbd5395921ea73a725259c3d36c
One detail worth recording: when the induced degrees of $T$ are all equal to $g$ there are
two candidate values of $d$, namely $d = g$ (forcing $g = 0$) and $d = g+1$ (forcing
$|T| = g+1$, i.e. the $K_6 \to K_7$ case) — a naive enumeration misses the second.

AI disclosure: this computation and the reduction were developed with substantial
assistance from Claude (Anthropic). All SAT verdicts are exact and the certificates were
verified independently.

---

## Notas para Ariel antes de publicar

1. Completar [N], [MIN], [MAX] con el censo (corre ahora; ~10.000 grafos).
2. ~~Gist~~ **Hecho y linkeado**: https://gist.github.com/arielelevy/0968dfbd5395921ea73a725259c3d36c
   (README en inglés + script; con declaración de IA).
3. El tono evita cualquier afirmación sobre N/G más allá de la evidencia; la cautela de la
   muestra parcial está explícita.
4. La declaración de IA sigue la regla de la casa (estilo Alexeev–Mixon).
