# Papers and drafts

[Back to the main page](../README.md) · *En español: índice de los papers; sólo el paper por tipos es público, el resto son
borradores.*

**Only one paper here is public: arXiv:2608.08169, version 2.** Everything else is a draft. No draft has been peer
reviewed, and no draft claims a proof of Problem #82, which was settled by Howe, Huffman, Kohlmeyer and Kruer.

## Public

| Folder | What it is | Status | Read |
|---|---|---|---|
| [`publicados/`](publicados/) | *The lower-bound problem for regular induced subgraphs of type-based random graphs* | **On arXiv, v2.** Its main theorem is conditional on two hypotheses. Version 1 claimed an upper bound that it did not prove; that bound is a theorem of Dyson and McKay | [arXiv:2608.08169](https://arxiv.org/abs/2608.08169) |
| [`publicados/gist_108/`](publicados/gist_108/README.md) | 108 certified exact values of `F`, with an independent verifier | **Companion data and code** of that paper | [README](publicados/gist_108/README.md) |

The local [`.tex`](publicados/regular_induced_typebased.tex) has one small fix made after v2 (the email line).

## Drafts in progress, not submitted

| Folder | What it is | Status on 25 December 2026 | Read |
|---|---|---|---|
| [`v3/`](v3/LEEME.md) | Full manuscript of version 3: both hypotheses of v2 become propositions, and the bound becomes `F(G) ≥ c√n` in the model | **Draft, compiled on 25 December.** Single-agent AI reviews of the new proofs; the integrated manuscript was re-read only by the agent that assembled it; not read by hand by any person. It credits François Charroin with priority for the order `√n` | [PDF](v3/main.pdf), [state and sources](v3/LEEME.md) (Spanish) |
| [`retencion/`](retencion/) | “Paper A”: there is no uniform contraction step for the degree spread | **Draft, rewritten and compiled on 25 December** around the negative result. One AI agent reviewed it: the negative results pass as a reading; Section 4.3 did not, because a lemma it assumed is false ([report](../review/2026-12-25/GATE_paperA.md)). Section 4.3 is now corrected: that lemma and the bound that used it are gone, and it quotes instead a theorem of the unpublished `v3/` draft ([changes](../review/2026-12-25/INFORME_correccion_paperA.md), Spanish). One AI agent reviewed the correction: it passes, and five of its six wording fixes are applied ([review](../review/2026-12-25/REVISION_correccion_paperA.md)) | [PDF](retencion/main.pdf), [review](../review/2026-12-25/REVISION_paperA_hipotesis_i.md) (Spanish) |
| [`unificado/`](unificado/) | A longer manuscript: paper A plus the work on Ramsey graphs | **Draft, being revised.** Compiled on 25 December. It repeated the Section 4.3 of paper A that did not pass review ([report](../review/2026-12-25/GATE_paperA.md)); it now carries the same correction ([changes](../review/2026-12-25/INFORME_correccion_paperA.md), Spanish), reviewed by one AI agent, with five of its six wording fixes applied ([review](../review/2026-12-25/REVISION_correccion_paperA.md)). The rest has no independent review | [PDF](unificado/main.pdf) |

## Stopped

| Folder | What it is | Status | Read |
|---|---|---|---|
| [`ram/`](ram/) | Counting regular subgraphs with trace identities; better constants for the logarithmic bound | **Frozen in September.** Its two theorems are conditional on an unproved lemma, and the method cannot reach #82 | [outline](ram/RAM_esqueleto_2026-08-16.md) (Spanish) |
| [`r1b/`](r1b/) | “Paper B”: regular induced subgraphs of Ramsey graphs | **Suspended in August** by its own internal review, which found 17 blocking problems. Partly replaced by `unificado/` | [outline](r1b/R1B_esqueleto_2026-08-20.md) (Spanish) |

The two files `PLAN_unificado_*.md` are the August plans for the unified manuscript. They are superseded.
