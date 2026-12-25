**English** · [Español](README.es.md)

# Erdős Problem #82: regular induced subgraphs

Working notes by Ariel Levy, July to December 2026, written with AI agents.

- **The problem.** Every graph on `n` vertices contains a regular induced subgraph. How large can we always make it?
  Erdős, Fajtlowicz and Staton asked, around 1980, whether its size must grow faster than `log n`.
- **It was solved by others.** In December 2026 Will Howe, Grant Huffman, Jensen Kohlmeyer and Liam Kruer gave a formal
  proof in Lean that it does. We did not find that proof.
- **What this repository adds.** An independent recompilation of their proof, [four trims](#the-four-trims) of it with
  which the theorem still follows in Lean, draft proofs for a random model, and a record of what we tried and what failed.
  That a trim compiles does not show that the threshold improved. We read that some lower it; nobody has proved that.
- **What is still open.** An explicit rate for `F(n)/log n`, and a power bound `F(n) ≥ n^c`.

Almost every check here was made by **a single AI agent**. Nothing here has been peer reviewed. Most notes are in
Spanish; this page, [`paper/`](paper/README.md), [`review/`](review/README.md) and [`documentos/`](documentos/README.md)
have English indexes.

## The problem in one picture

<img src="docs/img/problema.en.svg" width="640" alt="Left: a graph on 8 vertices with the degree of each. Right: the same graph with its largest regular induced subgraph marked, a cycle of 5 vertices.">

`F(G)` is the order of the largest regular **induced** subgraph of `G`: choose some vertices, keep every edge between
them, and all degrees must agree. `F(n)` is the minimum of `F(G)` over all graphs on `n` vertices.

| Bound | Statement | Due to |
|---|---|---|
| lower, qualitative | `F(n)/log n → ∞` | Howe, Huffman, Kohlmeyer and Kruer, 2026. Formal Lean proof, no paper yet |
| lower, with a constant | `F(n) ≥ (½ + ε)·log₂ n` | diagonal Ramsey: Campos, Griffiths, Morris and Sahasrabudhe |
| upper | `F(n) ≤ (√(2e) + o(1))·√n` | Dyson and McKay, [arXiv:2604.08215](https://arxiv.org/abs/2604.08215) |

## What is here

| Result | Status | Read |
|---|---|---|
| **The proof of #82** | By others. A public port compiles in Lean 4.36.0 with only `propext`, `Classical.choice` and `Quot.sound`. We recompiled it from a fresh clone and compared the statement with `formal-conjectures`. We could not obtain the original submission | [provenance](review/2026-12-23/A_procedencia.md), [recompilation](review/2026-12-23/B_recompilacion.md) |
| **Four trims of that proof** | The theorem still follows in Lean; trim 01 has reached it only in a file with 02 and 03. Each was reviewed by one AI agent | [table](#the-four-trims), [what holds](review/enjambre/APLICADO.md) |
| **An explicit rate** | **A reading, not a theorem.** See [below](#inside-the-proof) | [threshold reading](review/enjambre/TANDAS_3_A_8.md) |
| **The two hypotheses of arXiv:2608.08169 v2** | Draft proofs, single-agent AI reviews. Hypothesis 4.3 is proved with a constant factor where v2 asked for `1+o(1)` | [4.1](review/2026-12-23/H_hipotesis_4_1.md), [4.3](review/2026-12-23/I_hipotesis_4_3.md), [local limit theorem](review/2026-12-23/K_llt_una_copia.md) |
| **`F(G) ≥ c√n` in the type-based random model** | Draft proof, `c` not computed. **François Charroin has priority for the order `√n`**: his earlier draft claims it with an explicit constant | [note](review/2026-12-23/N_solapamiento_lineal.md), [his draft](https://github.com/FrancoisCharroin/levy-regular-induced-subgraphs) |
| **No uniform contraction step for the degree spread** | Draft. A negative answer to a question of our own; an explicit graph on 8 vertices already settles the halving case. Reviewed by one AI agent | [review](review/2026-12-25/REVISION_paperA_hipotesis_i.md) |
| **`F(G)` for 108 graphs of the type-based model** | Exact, certified with CP-SAT. They are not values of `F(n)` | [data and code](paper/publicados/gist_108/README.md) |

**Is the constant factor in 4.3 enough for `c√n`?** Yes, as far as the draft goes. It is used in the second moment inside
one window of types, for overlaps `2 ≤ κ ≤ c₀y` of two sets of `y` vertices. It gives a probability bounded below, and
disjoint windows bring it close to 1 ([note, §4](review/2026-12-23/N_solapamiento_lineal.md), proof of Theorem 1.4 in
[`paper/v3/main.tex`](paper/v3/main.tex)). Two single-agent reviews passed it
([first](review/2026-12-23/GATE_N.md), [second](review/nube/GATE2_N.md)); the second assumes hypothesis 4.1 and the
one-copy local limit theorem.

**What the 108 values check.** [`verificar_108.py`](paper/publicados/gist_108/verificar_108.py) rebuilds each stored graph,
asks for a regular set of order `F` whose size and degrees are checked outside the solver, and requires `INFEASIBLE` at
`F+1` for every degree. The upper bound trusts CP-SAT.

The papers, and which of them are public, are listed in [`paper/README.md`](paper/README.md).

## How close we got to proving Problem 82, and why we did not get there

<img src="docs/img/cercania.en.svg" width="640" alt="Three goals: F(n)/log n → ∞, proved by others; an explicit rate, a candidate and not a theorem; F(n) ≥ n^c, open. Under each, where each road of this repository stopped. The same content is in the text below.">

There are three goals, each stronger than the one before. **We proved none of them.**

- **`F(n)/log n → ∞`** is Problem 82. Howe, Huffman, Kohlmeyer and Kruer proved it, in Lean, with no
  article or peer review yet. We recompiled a public port, and it compiles.
- **An explicit rate** is still open. We have a candidate with `log₄`, the logarithm iterated four times. It is
  a reading, not a theorem.
- **`F(n) ≥ n^c`** is not part of Problem 82. It is open.

Where each road to Problem 82 stopped:

- **Ramsey as a floor.** It could not suffice even if everything worked: the largest homogeneous set can stop at
  `2·log₂ n`.
- **Ramsey as a hypothesis.** A local limit theorem for one *fixed* graph was missing. The growing-dimension ones we
  checked assume random edges ([index](documentos/R1_INDICE_2026-08-17.md)).
- **Reductions.** Several statements turned out to be equivalent to Problem 82 itself. They were not an easier step.
- **Next to their proof.** We did not have the inverse theorem (PFR). We were also counting regular sets, where they
  build one.

For the rate, the Lean code does not say from which `n` the theorem holds. As we read it, two of our trims (02 and 03)
bring that threshold down from seven to four iterated exponentials, and three lemmas keep it there:

- `pattern_uniform`: with the bank tolerance fixed, changing the senders or the exponent 27 does not remove it
  ([39](review/enjambre/39_recorte_pattern_uniform.md), reviewed by one agent).
- `prior_density`: [trim 40](review/enjambre/40_recorte_prior_density.md) compiles up to the final theorem and was
  reviewed by one agent. That it lowers the threshold is a reading. If the reading holds, the candidate would move to
  `log₃`.
- `tilt_window`: [trim 02](review/enjambre/02_tasa_choose_width.md) shrinks what it receives.
  [Trim 01](review/enjambre/01_tasa_tilt_window.md) changes the lemma itself, but as we read it, it lowers nothing on top
  of 02 and 03.

Towards `F(n) ≥ n^c` we tried 17 routes: 0 proved, 2 refuted, 3 cut and 12 partial. None moved forward. That summary
([174](review/enjambre/174_cierre_lineas_3_y_4.md)) is by a single agent and has not been reviewed.

**What it would take.** For the rate, writing the threshold in Lean as an explicit function. For `n^c`, as a first
step, a route whose first lemma is not equivalent to the goal.

## The roads taken

<img src="docs/img/caminos.en.svg" width="640" alt="Five lines of work on a time axis from August to December 2026, with a mark for how each result ended. The same content is in the text below.">

**1. Random model and the `√n` ceiling.** Version 1 of the type-based paper claimed the upper bound
`(√(2e)+o(1))√n` as its own theorem. Dyson and McKay showed that it was not proved, and proved it themselves.
[Version 2](https://arxiv.org/abs/2608.08169) goes in the other direction, `F(G) ≥ n^{1/2−ε}` for the model, conditional
on two hypotheses. December brought draft proofs of both, and the order `c√n`, for which Charroin has priority. We found
no construction with `F = o(√n)`, only a barrier with stated limits ([13](review/enjambre/13_techo_bajo_raiz_de_n.md)).

**2. Ramsey as a floor.** Two better constants for `log₂ n`, conditional on a lemma we could not prove. The road is
frozen for a basic reason: the largest homogeneous set can stop at `2·log₂ n`, so it cannot give `F(n)/log n → ∞`.
Manuscript notes: [`paper/ram/`](paper/ram/).

**3. Ramsey as a hypothesis.** One may assume that every homogeneous set has size at most `C log n`. We proved lemmas on
near-twins and on rich neighbourhoods in such graphs, and stopped at a local limit theorem for one *fixed* graph.
Index: [`R1_INDICE`](documentos/R1_INDICE_2026-08-17.md).

**4. Deterministic reductions.** Several statements turned out to be equivalent to #82 itself, such as halving with a
fixed pair ([November](documentos/factory_2026-11-11/CIERRE.md)). Some quantitative lemmas survived
([December](documentos/caminos_nuevos_2026-12-14.md)), and others were refuted. Seventeen routes to `F(n) ≥ n^c`
were tried, sixteen of them with an author and a refuter. None moved forward: two refuted, three cut for repeating a
discarded idea, and twelve partial ([report 174](review/enjambre/174_cierre_lineas_3_y_4.md), a summary by one AI
agent).

<img src="docs/img/rutas.en.svg" width="640" alt="The 17 routes tried towards F(n) ≥ n^c, grouped by how they ended: 2 refuted, 3 cut and 12 partial, with the reason and the report numbers of each. The same content is in the table of report 174.">

**5. The proof by Howe and others.** We recompiled it, mapped its 37 files, and looked for a rate.

## Inside the proof

<img src="docs/img/prueba_howe.en.svg" width="640" alt="The proof in four blocks: an inverse theorem, a direct branch, the main construction and the final theorem, with the work done here next to each block.">

The proof builds a regular induced subgraph of order about `A·log n` in rounds, with a reserve of spare vertices and an
exact correction of the degrees. When a sum of many rows concentrates, an inverse theorem (Marton's conjecture, PFR)
returns subgroup structure.

The theorem is qualitative: it says that a threshold exists, not where. We read all 249 “for all large `n`” filters
twice, with different models. As the proof stands, the largest threshold we read is seven iterated exponentials high.
With two of our trims (02 and 03) no reader found one above four. That suggests the candidate rate

> `F(n) ≥ c · log n · (log₄ n)^{1/5} / (log₅ n)^{6/5}`, where `log_k` is the logarithm iterated `k` times.

**This is a reading, not a theorem.** To make it one, what is missing is a proof of an explicit threshold `N(A)`, from
which `F(n) ≥ A·log n`, with its dependence on `A`: explicit witnesses where the Lean code only says that they exist, all
thresholds composed, and the hidden constants computed (`c` follows from them). Going from that threshold to the rate is
already done on paper, not in Lean ([68](review/enjambre/68_inversion_en_papel.md), reviewed by one agent in
[172](review/enjambre/172_gate_65_68_69.md)).

### The four trims

| Trim | What changes | How far it compiles | Reviewed by (one agent each) | Threshold (**a reading**) |
|---|---|---|---|---|
| [01](review/enjambre/01_tasa_tilt_window.md) | the exponent 80 of the tolerance depends on `C` | alone, a local lemma; final theorem with 02 and 03 | [19](review/enjambre/19_gate_tilt_window.md) (Opus 5.6), [167](review/enjambre/167_gate_de_38.md) (Fable 5.2) | lowers nothing on top of 02 and 03 |
| [02](review/enjambre/02_tasa_choose_width.md) | another witness in `choose_sparse`: a weight goes from exponential to polynomial | final theorem | [15](review/enjambre/15_gate_lean_choose_sparse.md) (Opus 5.6) | with 03, from seven to four exponentials |
| [03](review/enjambre/03_tasa_get_smalls.md) | the four blocks are extracted at once | final theorem | [14](review/enjambre/14_gate_lean_extraccion_simultanea.md) (Fable 5.2) | alone, from seven to five |
| [40](review/enjambre/40_recorte_prior_density.md) | a shorter moment order in `prior_density` | final theorem | [169](review/enjambre/169_gate_de_40.md) (Fable 5.2) | with 02 and 03, from four to three |

Compiled together: 01 + 02 + 03 in [`Tres.lean`](review/enjambre/_gate38/Tres.lean), and 02 + 03 + 40 in
[`Todo40.lean`](review/enjambre/_gate40/Todo40.lean). No file we know of compiles 01 and 40 together. The last column comes
from reports [16](review/enjambre/16_umbral_con_los_dos_recortes.md), 03, 40 and
[170](review/enjambre/170_gate_veredicto_linea_1.md); the reviews of the Lean code do not cover it.

Four of the ingredients had appeared here separately: the Ramsey assumption, rich neighbourhoods, rows as vectors over
`F₂`, and degrees modulo `q`. We did not have the inverse theorem, and we were counting regular sets where they build one.

## What failed

This list may save someone months. Certificates up to October are in the
[archive of dead ends](historia/PARA_EL_QUE_SIGA_archivo_2026-10-08.md); the December ones are in
[`APLICADO.md`](review/enjambre/APLICADO.md).

- Any route through homogeneous sets alone: they can stop at `2·log₂ n`.
- Restating the problem with degrees equal modulo `q`.
- Controlling the edge density of graphs with `F ≤ K log n` for every `K`: equivalent to #82.
- Covering by equal bisections, and deciding the halving step with a global additive count.
- The exact dichotomy for zero-sum blocks, already at `s = 2`.
- The two-phase reduction by degree spread: its uniform step does not exist.
- Three first lemmas of December (A₀, B₀, C₀).
- An `O(log² n)` barrier for the method of Howe and others: it holds only for one component.

## How to read the labels

The notes label each claim. In Spanish: *Probado* (proved), *Reducción* (reduction), *Condicional* (conditional),
*Medido* (measured), *Parcial* (partial), *Refutado* (refuted), *Abierto* (open).

- **Gate de un agente**, a single-agent AI review: another AI session, usually a different model, redid the argument or
  recompiled the code. That is the most that almost everything here has.
- **Lectura**, a reading: someone read the code or the text and drew a conclusion. No machine checked it.

## Where things are

| Folder | Contents |
|---|---|
| [`paper/`](paper/README.md) | papers and drafts, with the status of each |
| [`review/`](review/README.md) | dated reports and reviews; December 2026 is here |
| [`documentos/`](documentos/README.md) | technical notes, August to December |
| [`codigo/`](codigo/README.md) | exact solver, experiments, verifiers |
| [`divulgacion/`](divulgacion/) | explanations in prose, in Spanish |
| [`historia/`](historia/) | earlier versions of the main documents |
| [`AGENTS.md`](AGENTS.md), [`MAPA.md`](MAPA.md) | internal working context and decision map, in Spanish |

An [earlier, longer README](historia/readme_archivo_2026-12-25b.md) (Spanish) has the full detail of each stage.

## Limits

- The proof of #82 belongs to its authors. What we recompiled is a public port, and we could not compare it with the
  original.
- A review by one AI agent does not replace a specialist.
- The new proofs for the random model have not been read by hand by any person.
- We made no systematic search for earlier work on the smaller results.

## References

- **Howe, Huffman, Kohlmeyer, Kruer.** Formal proof of `F(n)/log n → ∞`, 2026.
  [Public port used here](https://github.com/CGandGameEngineLearner/goldbach-proofs).
- **Dyson, McKay.** *Ramsey numbers for regular induced subgraphs.* [arXiv:2604.08215](https://arxiv.org/abs/2604.08215).
- **Levy.** *The lower-bound problem for regular induced subgraphs of type-based random graphs*, v2.
  [arXiv:2608.08169](https://arxiv.org/abs/2608.08169).
- **Charroin.** Draft on hypotheses 4.1 and 4.3, 2026.
  [Repository](https://github.com/FrancoisCharroin/levy-regular-induced-subgraphs).
- **Alon, Krivelevich, Sudakov.** *Large nearly regular induced subgraphs.* [arXiv:0710.2106](https://arxiv.org/abs/0710.2106).
- **Krivelevich, Sudakov, Wormald.** *Regular induced subgraphs of a random graph.* [arXiv:0808.2023](https://arxiv.org/abs/0808.2023).
- **McKay.** *Subgraphs of dense random graphs with specified degrees.* [arXiv:1002.3018](https://arxiv.org/abs/1002.3018).
- **Kwan, Sah, Sauermann, Sawhney.** *Anticoncentration in Ramsey graphs and a proof of the Erdős–McKay conjecture.* Forum Math. Pi 11 (2023).
- **Campos, Griffiths, Morris, Sahasrabudhe.** *An exponential improvement for diagonal Ramsey.*
- **Barvinok, Hartigan.** *The number of graphs and a random graph with a given degree sequence.* RSA 42 (2013).
- **Isaev, McKay.** *Complex martingales and asymptotic enumeration.* RSA 52 (2018).
- **McKay, Wormald.** *Asymptotic enumeration by degree sequence of graphs of high degree.* European J. Combin. 11 (1990).
- **Gowers, Green, Manners, Tao.** Marton's conjecture (PFR), the inverse theorem that the formal proof ports.
- Problem page: <https://www.erdosproblems.com/82>

## License

Text, figures and data: CC BY 4.0. Code: MIT. Lean files: Apache 2.0. Details and how to cite: [`LICENSES.md`](LICENSES.md).

Analysis, computation and writing were done with substantial help from AI (Claude, by Anthropic, and other models), as
each report states.
