# Envío a arXiv — checklist y metadatos

---

## ⚠ PENDIENTE PARA EL PRÓXIMO REPLACE (v3) — no justifica un replace por sí solo

**Ya corregido en el `.tex` (2026-08-16); sube con el próximo replace, sea cual sea.**

- **El `\thanks` del mail rompía el título en el HTML de arXiv.** En `amsart`, `\thanks`
  pertenece al bloque de **título**, no al autor: `pdflatex` lo saca como nota al pie de la
  página 1 (bien), pero **LaTeXML** —el motor de `arxiv.org/html/`— lo renderiza *inline
  dentro del `<h1>`*, sin separador. En la v2 el título se lee
  `...of type-based random graphsThanks: Email address: ariel.e.levy@gmail.com`, y el mail
  aparece **antes** del nombre del autor. Verificado en el HTML crudo de
  `arxiv.org/html/2608.08169v2`:

  ```html
  <h1 class="ltx_title_document">...of type-based random graphs<span class="ltx_pubnote
  ltx_role_thanks"><span class="ltx_note_name">Thanks:&nbsp;</span>...
  ```

  **Fix aplicado**: `\thanks{...}` → `\email{ariel.e.levy@gmail.com}` (el comando nativo de
  `amsart`, va al bloque de dirección al final). El `.tex` lleva el comentario explicando
  por qué, para que no vuelva. **Recompilado en carpeta limpia con `pdflatex` ×2: 0 errores,
  0 referencias/citas indefinidas, 13 páginas**, y el mail sale como
  `Email address: ariel.e.levy@gmail.com` al cierre del artículo.
- **Al armar el replace**: actualizar `\date{August 14, 2026}` (línea 36 del `.tex`) y
  regenerar el tarball — el `erdos82_arxiv_v2.tar.gz` que está acá es el de la v2 y **no**
  tiene el fix.

⚠ **Lo que NO es un problema** (para no volver a investigarlo): en el HTML de arXiv, las
líneas `License: arXiv.org perpetual non-exclusive license` y
`arXiv:2608.08169v2 [math.CO] 14 Aug 2026` las **inyecta arXiv** (`<div id="watermark-tr">`),
no el documento; y si un previsualizador corta el abstract en
*"...regular induced subgraph of "*, es porque ahí arranca el primer `<math>` y la
extracción a texto plano se frena en el MathML. **El abstract en `/abs/` está completo y
con `\ref{sec:intro}` resuelto.**

---

## ⚠ v2 (2026-08-14) — REEMPLAZO tras la crítica de Dyson–McKay

La v1 se anunció con los dos teoremas mal etiquetados; la crítica (12/08) los desarmó y
su v3 (arXiv:2604.08215v3, 13/08) probó la cota superior con `√(2e)`. La v2 reposiciona:
plan y checklist de aceptación en `documentos/plan_v2_typebased_2026-08-13.md`.
**Gate obligatorio antes de subir: pasada adversarial + (ofrecido) lectura de D–M.**

**Title (v2 — cambia):**

```
The lower-bound problem for regular induced subgraphs of type-based random graphs
```

**Abstract (v2, texto plano):**

```
For a graph G let F(G) denote the largest order of a regular induced subgraph of G, and
let f(n) = min{F(G) : |V(G)| = n}. A problem of Erdos, Fajtlowicz and Staton asks whether
f(n)/log n -> infinity. Dyson and McKay have recently proved f(n) <= (sqrt(2e)+o(1))
sqrt(n) via a type-based random model (arXiv:2604.08215). This paper concerns the
opposite direction within the type-based family. We conjecture that every model of the
family satisfies F(G) >= (sqrt(2e)-o(1)) sqrt(n) asymptotically almost surely, so that
sqrt(2e) is the optimal constant obtainable from the family, and we prove the
corresponding statement at exponent level -- F(G) >= n^{1/2-eps} -- conditionally on two
explicitly stated hypotheses: a local limit lower bound for inhomogeneous degree
sequences, and a correlation estimate at sublinear overlaps. The complementary overlap
range, including full overlap, requires no correlation hypothesis. We further record the
exact-curvature first-moment computation that independently identifies sqrt(2e),
including a uniform trace bound on its determinant correction, and certified exact
computations at orders up to 48 consistent with the predicted crossover
F ~ min(n^{2/3}, sqrt(n/L)). This version substantially revises v1; see the note in
Section 1.
```

**Comments (campo del formulario):**

```
13 pages, 1 figure. v2: substantially revised following a detailed critique by P. W.
Dyson and B. D. McKay. The upper bound is now cited to Dyson and McKay (arXiv:2604.08215,
v3); the lower bound is restated as a conjecture together with conditional partial
results.
```

Pendientes atados a la v2: commitear los JSON de los 106 certificados (regla del repo) y
avisar en el foro SÓLO después de que la v2 esté arriba.

---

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
