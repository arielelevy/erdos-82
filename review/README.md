# Reports and reviews

[Back to the main page](../README.md) · *En español: índice de informes y revisiones. Los informes están en español.*

Dated reports, mostly from December 2026, written by AI agents in Spanish. A file named `GATE…` is a review made by
another agent. **Each review is by one agent. None of them is peer review.**

## Start here

| If you want | Read |
|---|---|
| to know where the formal proof of #82 comes from, and that it compiles | [A · provenance](2026-12-23/A_procedencia.md), [B · recompilation](2026-12-23/B_recompilacion.md), [review](2026-12-23/GATE_coordinadora.md) |
| to know which later results hold, and on what evidence | [`enjambre/APLICADO.md`](enjambre/APLICADO.md) |
| the draft proofs of hypotheses 4.1 and 4.3 of arXiv:2608.08169 v2 | [H · 4.1](2026-12-23/H_hipotesis_4_1.md), [K · local limit theorem](2026-12-23/K_llt_una_copia.md), [I · 4.3](2026-12-23/I_hipotesis_4_3.md) |
| the bound `F(G) ≥ c√n` in the random model | [N](2026-12-23/N_solapamiento_lineal.md), [its review](2026-12-23/GATE_N.md), [comparison with Charroin's draft](enjambre/118_borrador_ajeno_web.md) |
| the candidate rate, which is a reading and not a theorem | [`enjambre/TANDAS_3_A_8.md`](enjambre/TANDAS_3_A_8.md) |
| why paper A had to change | [`REVISION_paperA_hipotesis_i.md`](2026-12-25/REVISION_paperA_hipotesis_i.md) |

## Folders

| Folder | Contents |
|---|---|
| [`2026-12-23/`](2026-12-23/) | The proof of #82: provenance, recompilation, how it works (C, D), its rate (E, L), corollaries (F, `Q0.lean`). Hypotheses 4.1 and 4.3 (H, I, K), note N, and the draft text for v3 |
| [`2026-12-25/`](2026-12-25/) | Paper A: review of its false hypothesis, the proposed change and the rewrite. Version 3: [report on the integrated manuscript](2026-12-25/INFORME_v3.md) |
| [`enjambre/`](enjambre/) | 169 numbered reports from 24 and 25 December, plus five later checks (170–174). 01–19: first changes to the proof, and their reviews. 20–33, 45–48 and 99–105: threshold reading. 34–37, 58–59 and 167–169: reviews. 38–40: more changes to the proof. 41–44 and 70–98: routes to `F(n) ≥ n^c`. 49–57 and 106–116: explicit thresholds in Lean. 60–69: bottlenecks and the rate. 117–129: literature and side checks. 130–166: a map of each of the 37 Lean files. The Lean code is in the `_gate*` folders. [Data index](enjambre/DATOS.md) |
| [`nube/`](nube/) | Second reviews of H, K, 4.3 and N, and a search for earlier work |
| [`2026-12-14/`](2026-12-14/) | “New paths”: lemmas proved and refuted in mid-December, and a reading of Charroin's public draft |
| [`2026-11-13/`](2026-11-13/), [`2026-12-10/`](2026-12-10/), [`2026-12-12/`](2026-12-12/) | Code reviews and one proposal |
| [`factory/`](factory/) | Task sheets and delivery records of the agents. Internal bookkeeping |

Git history was rewritten on 25 December. A commit hash written in a report before that date may not exist in this
repository any more; hashes of other people's repositories are unaffected. The records in `factory/` are left as written.
One AI agent of another model reviewed the v3 manuscript: it passes as a reading, with nine minor findings
([report](2026-12-25/GATE_manuscrito_v3.md)), since dealt with ([what changed](2026-12-25/INFORME_menores_v3.md)). The same agent reviewed paper A
([report](2026-12-25/GATE_paperA.md)): the negative results pass as a reading, but Section 4.3 does not. A lemma it assumes
is false when the density is not ½, so the bound `m^{2/5−o(1)}` for type graphs had no support there.
It has been replaced by a quotation from the unpublished version 3 ([changes](2026-12-25/INFORME_correccion_paperA.md)); one AI agent
reviewed that correction and it passes; five of its six wording fixes are applied, the sixth was optional
([review](2026-12-25/REVISION_correccion_paperA.md)).

A number in parentheses in the main page, such as (13), is a report in `enjambre/`.

Some reports state more than was later accepted. When a report and [`APLICADO.md`](enjambre/APLICADO.md) disagree,
`APLICADO.md` is the one to trust.
