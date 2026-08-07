# Envío a arXiv — checklist y metadatos

Paquete listo: **`erdos82_arxiv.tar.gz`** (42 KB) — contiene sólo
`regular_induced_typebased.tex` + `figura_transicion.pdf`. Compilado en carpeta vacía con
`pdflatex` ×2: **cero errores, cero referencias o citas indefinidas**, 9 páginas.
(`f-7.png` quedó fuera a propósito: no lo usa el `.tex`.)

---

## ⚠ Lo primero: ¿hace falta *endorsement*?

arXiv pide **endorsement** para el primer envío a una categoría nueva (`math.CO`). Si es tu
primer paper de matemática ahí, el formulario te va a dar un código de endorsement y hay que
pedírselo a alguien que ya publique en `math.CO`.

**El candidato natural es Brendan McKay**: publica en `math.CO` hace décadas, pidió
públicamente en el foro el test de extensión que vos respondiste, y este paper mejora
directamente su constante — o sea que tiene contexto y motivo para leerlo. Un mail corto con
el PDF adjunto y el código de endorsement alcanza. Si preferís evitar la asimetría de
pedirle endorsement a la persona cuyo resultado mejorás, otra opción es Noga Alon o Benny
Sudakov (citados como \[AKS08\]).

---

## Metadatos para el formulario

**Title**

```
Sharp asymptotics for regular induced subgraphs of type-based random graphs
```

**Authors**

```
Ariel Edgardo Levy
```

**Abstract** (texto plano, como lo pide el formulario)

```
For a graph G let F(G) denote the largest order of a regular induced subgraph of G, and let
f(n) = min{F(G) : |V(G)| = n}. A problem of Erdos, Fajtlowicz and Staton asks whether
f(n)/log n -> infinity. Every improvement on the upper bound for f has come from a
type-based (graphon) random model: Bollobas, then Alon-Krivelevich-Sudakov, then
Dyson-McKay, who obtained f(n) <= sqrt(163n/9) = 4.2557 sqrt(n). We determine the optimal
constant for that entire family, from both sides. We show f(n) <= (sqrt(2e)+o(1)) sqrt(n) =
2.3316... sqrt(n), and that every type-based model satisfies F(G) >= (sqrt(2e)-o(1))
sqrt(n) asymptotically almost surely. Consequently the constant sqrt(2e) is optimal within
the family, and any further improvement on the upper bound for f(n) -- in particular any
counterexample to the Erdos-Fajtlowicz-Staton conjecture -- must come from a construction
that is not type-based.
```

**Primary category**: `math.CO` (Combinatorics)
**Cross-list** (opcional, razonable): `math.PR` (Probability) — el Teorema B es un argumento
de primer y segundo momento.

**MSC class**: `05C35` (extremal problems in graph theory), `05C80` (random graphs),
`05D40` (probabilistic method)

**Comments**: `9 pages, 1 figure`

**License**: la de arXiv por defecto (`arXiv.org perpetual, non-exclusive license`) está
bien; no cierra puertas para mandarlo después a una revista.

---

## Lo que dice el paper, en una pantalla

| | enunciado |
|---|---|
| **Teorema A** | `f(n) ≤ (√(2e)+o(1))·√n = 2.3316…√n`. Mejora **45 %** sobre el `4.2557√n` de Dyson–McKay (arXiv:2604.08215, abril 2026) |
| **Teorema B** | todo modelo por tipos cumple `F(G) ≥ (√(2e)−o(1))·√n` c.a.s. |
| **Corolario C** | ⟹ `√(2e)` es **óptima para toda la familia**: cualquier mejora ulterior — en particular un contraejemplo a Erdős–Fajtlowicz–Staton — **tiene que salir de una construcción que no sea por tipos** |

El Teorema B es la mitad que envejece bien: es un resultado de **barrera**, y se cita aunque
después alguien avance por otro lado.

**Mecanismo de A**: en la escala que domina la integral (`s² = Θ(1)`) rige la curvatura
*local* `1/(2λ(1−λ))` y no la uniforme, vía la forma cuadrática exacta `yᵀQ_H y` integrada
por determinante. **B sale del mismo umbral** por una derivación independiente: el primer
momento es crítico exactamente en `y = m^{1/2}` con ventana `m^{−1/4}`, que coincide con el
`s² = Θ(1)` de A. Que las dos direcciones den la misma constante por caminos distintos es el
control interno del paper.

**Sin huecos de arquitectura**: L1 y L3 probados; L2 estándar; Prop 3.4 (la constante) con
doble control; Prop 3.5 (ralo + empalme) con constante explícita; Prop 3.6 (outliers) con
`δ = (log k)^{−1/2}`; Prop 4.2 (segundo momento) sin CLT local, vía ultra-log-concavidad.
Dependencias externas verificadas **rango por rango** (McKay–Wormald 1991 para `d = o(√k)`,
Liebenau–Wormald 2024 para el medio, McKay–Wormald 1990 para denso) — ⚠ citar sólo a
Liebenau–Wormald dejaría un hueco en `c₄ log k ≤ d ≤ √k`.

---

## Declaración de uso de IA (ya está en el paper)

En `\subsection*{Acknowledgements}`, estilo Alexeev–Mixon 2025:

> The analysis and the numerical verifications reported here were developed with substantial
> assistance from Claude (Anthropic); all derivations were checked by hand and against exact
> computations, and the chain of Section 3 reproduces the constant of \[DM26\] to five
> decimal places at its uniform-curvature control point.

---

## Después de que salga

1. **Avisar en el foro**: `erdosproblems.com/forum/thread/82`, donde ya está publicado el
   comentario del extensor + censo de 10.000 grafos. Un mensaje corto con el link del arXiv.
2. **Actualizar** `README.md` §15.1 (contribución pública) con el número de arXiv.
3. Ojo con **arXiv:2604.23882** (Ramos–Hulak–de Queiroz), que replica el marco modular sin
   citar el foro: si aparece solapamiento, las fechas del thread son la evidencia de
   prioridad.
