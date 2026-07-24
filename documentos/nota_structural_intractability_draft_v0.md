# On the structural intractability of Erdős Problem #82 via standard combinatorial tools

**Draft v0**, 2026-05-02. Working note. Not for circulation without review.

---

## Abstract

Erdős, Fajtlowicz, and Staton conjectured around 1980 that $F(n)/\log n \to \infty$, where $F(n)$ is the largest integer such that every $n$-vertex graph contains a regular induced subgraph on at least $F(n)$ vertices. Despite seventy years of activity, the gap between the trivial Ramsey lower bound $F(n) \geq \tfrac{1}{2}\log_2 n$ and the upper bound $F(n) \leq O(n^{1/2} \log^{3/4} n)$ of Alon, Krivelevich, and Sudakov has not been improved. We catalog thirteen distinct combinatorial tools — six standard and seven recent or speculative — and identify, for each, an explicit *structural reason* why it fails to bound $F(n)$ from below. The pattern that emerges is that every available tool requires of the input graph a property (density, jumbledness, stability, etc.) that the extremal graphs of $F(n)$ provably lack, or produces an output (regularity partition, near-regular subgraph, scalar anti-concentration) that does not translate to $F(G)$ existence. We argue that any resolution of #82 must operate without the standard decomposition/factorization/relaxation primitives.

## §1. Introduction

### 1.1. The problem

A graph is *regular* if all of its vertices have the same degree. For a graph $G$ on $n$ vertices, set
$$F(G) := \max\{|S| : S \subseteq V(G),\ G[S] \text{ is regular}\},\qquad F(n) := \min_{|V(G)|=n} F(G).$$
Trivially $F(G) \geq \alpha(G) \geq \tfrac{1}{2}\log_2 n$ via Ramsey's theorem. Erdős, Fajtlowicz, and Staton (see [CG, p.85] and [Bl, #82]) conjectured:

> $F(n)/\log n \to \infty$ as $n \to \infty$.

The best upper bound to date,
$$F(n) \leq O\bigl(n^{1/2} (\log n)^{3/4}\bigr),$$
is due to Alon, Krivelevich, and Sudakov [AKS], improving on Bollobás's earlier construction. Recent computational work of Dyson and McKay [DM] (2026) gives exact values for $n \leq 30$ and refines the constant in the upper bound. The conjecture remains open after seventy years.

### 1.2. Reduction to the high-clique regime

We record three folklore statements that, together, reduce the conjecture to graphs with growing clique number. These are not new results; they are simple combinations of Shearer's bound [Sh83], the Ajtai-Komlós-Szemerédi off-diagonal Ramsey bound [AKS80], and the elementary Erdős-Szekeres bound. We state them for context.

**Theorem 1.** *Every triangle-free graph $G$ on $n$ vertices satisfies $F(G) \geq c\sqrt{n \log n}$ for some absolute $c > 0$.*

**Theorem 2.** *For each fixed $r \geq 3$, every $K_r$-free graph $G$ on $n$ vertices satisfies $F(G) \geq c_r \cdot n^{1/(r-1)} (\log n)^{(r-2)/(r-1)}$.*

**Theorem 3.** *Let $\omega(n) \to \infty$ with $\omega(n) = o(\log n / \log \log n)$. For every sequence $\{G_n\}$ with $|V(G_n)| = n$ and $G_n$ being $K_{\omega(n)+1}$-free, $F(G_n)/\log n \to \infty$.*

**Corollary (reduction).** *The conjecture in full reduces to the regime $\omega(G) \geq \Omega(\log n / \log \log n)$.*

This is the regime where the extremal constructions live: the Bollobás heterogeneous random graph used to establish the AKS upper bound, the binomial random graph $G(n, 1/2)$ studied by Krivelevich-Sudakov-Wormald [KSW], and Ramsey graphs in the sense of Erdős-Szemerédi.

### 1.3. The aim of this note

We catalog thirteen tools — six classical and seven recent or speculative — that one might attempt to apply to the high-clique regime, and identify for each a structural reason why it fails. The unifying observation is:

> *Every available tool either (i) requires of $G$ a structural property that the extremal graphs lack, or (ii) produces an output that does not translate to a lower bound on $F(G)$.*

This catalog is not a proof of intractability; we make no claim that #82 is undecidable or that no tool can solve it. The contribution is descriptive: a structural map of why current technology stops short. Where useful for future work, we identify what kind of new tool would be needed.

## §2. The pattern of failure

We classify the obstacles to bounding $F(n)$ from below into three orthogonal axes:

**(A) Structural assumption.** The tool requires the input graph to satisfy a property — bounded density, $H$-free, $(p, \beta)$-jumbled, $k$-stable, etc. — that the #82-extremal graphs (random or random-like, with growing clique number) do not satisfy.

**(B) Output mismatch.** The tool, even when applicable, produces an output — a regularity partition, a near-regular subgraph, a scalar anti-concentration bound, a topological invariant — that does not directly imply existence of a *regular* induced subgraph of given size.

**(C) Direction mismatch.** The tool measures dispersion or non-rigidity (anti-concentration of one statistic, breadth of $H$-counts) where #82 asks for concentration or rigidity (multivariate equality of degrees in a specific subset).

The thirteen tools below each fall into one or more of these categories. We organize them by family.

## §3. Tools requiring density, $H$-freeness, or pseudorandomness

This family contains six tools, all of which fail by axis (A): they require structural input that the extremal graphs lack.

### 3.1. Dependent Random Choice (Fox-Sudakov [FS])

DRC selects, in a sufficiently dense graph, a vertex set $U$ with controlled common-neighborhood structure. The fundamental requirement is average degree $d \gtrsim n^{1-1/r}$, equivalently $m \gtrsim n^{2-1/r}$ edges. The survey [FS] states explicitly that "current versions of dependent random choice cannot be used for very sparse graphs". The Bollobás extremal of #82 has intermediate density (not $\Theta(n^{1-1/r})$) where DRC does not bite.

### 3.2. Asymmetric containers (Morris-Samotij-Saxton [MSS])

The container method enumerates functions $h: V \to \{0,1\}$ subject to *local* constraints describable by sets $\mathcal{A}_0, \mathcal{A}_1$. The property "$F(G) \geq k$" is global and existential: there exists $S \subseteq V$ of size $\geq k$ such that $G[S]$ is regular. This does not factor into bounded-cardinality local restrictions.

### 3.3. Sparse pseudorandom graphs (Conlon-Fox-Zhao [CFZ])

Extends DRC to $(p, \beta)$-jumbled graphs (sparse but pseudorandom in a specific spectral sense). The Bollobás-AKS extremal is *not* jumbled: it has structural inhomogeneity by construction. The CFZ machinery does not see this graph.

### 3.4. Janzer-Sudakov (resolution of Erdős-Sauer) [JS]

Resolves an old conjecture of Erdős and Sauer: every $n$-vertex graph with average degree $\Omega(\log\log n)$ contains a $k$-regular *subgraph*. Initial appearance of relevance vanishes on inspection: the output regular subgraph is *non-induced*. The machinery deletes edges. For #82 the induced structure is fixed by $G$ and cannot be modified. The induced/non-induced distinction is a genuine structural barrier confirmed by this result existing for the non-induced case and being out of reach for the induced one.

### 3.5. Additive combinatorics (Gowers-Tao-Green) [Tao]

Structure-vs-randomness dichotomies in additive combinatorics — Gowers norms, Freiman-type theorems, Balog-Szemerédi-Gowers — require that the object under study admit either density or arithmetic structure to be exploited. The graph-theoretic analog is Szemerédi's regularity, which functions on dense graphs only. Sparse regularity (Kohayakawa-Rödl) requires pseudorandomness of the host. None of these conditions hold uniformly across #82-extremals.

### 3.6. Spectral methods

Expander mixing, Cheeger-type inequalities, and Hoffman-style bounds require a controlled spectral gap or expansion. AKS [AKS] use spectral arguments internally; further development is not blocked by ignorance, but by absence of input. The graphs where spectral methods bite are precisely the graphs where #82 is easy (high regularity, expansion). For arbitrary $C$-Ramsey graphs, the spectral input is missing.

**Pattern in §3:** every tool in this family requires the input graph to satisfy a *structural* property — bounded density, $H$-freeness, jumbledness, expansion — that the #82-extremals do not satisfy. The failure is on axis (A).

## §4. Tools requiring algebraic or model-theoretic structure

### 4.1. Malliaris-Shelah regularity for stable graphs [MS]

Malliaris and Shelah prove a strengthened regularity lemma for graphs with the *non-$k$-order property* (no induced sub-half-graph of size $k$): all pairs are uniform, no irregular pairs, and the partition size is $m \leq (3+\epsilon)(8/\epsilon)^{k_{**}}$ rather than tower in $1/\epsilon$.

The hypothesis fails for #82-extremals. As Malliaris and Shelah note explicitly, in a non-$k$-order graph "the density between sufficiently large $\epsilon$-regular pairs will be near 0 or 1 to avoid the possible extraction of half-graphs". The extremal graphs of #82 — Ramsey graphs in the sense of Erdős-Szemerédi, Bollobás-AKS, $G(n, 1/2)$ — have intermediate density (Erdős-Szemerédi) and contain induced half-graphs of size $\Theta(\log n)$ with high probability. They are not stable.

A second obstacle, even granting stability: the conclusion is a regularity partition, not a regular induced subgraph. The translation from one to the other is not direct. The failure is on both axes (A) and (B).

### 4.2. Lorentzian polynomials and matroidal structure [BH]

Brändén and Huh's theory of Lorentzian polynomials [BH] yields ultra-log-concavity of generating sequences arising from matroid-theoretic structures: bases of a matroid (Mason's conjecture), characteristic polynomials (Heron-Rota-Welsh), independence polynomials. The framework requires the support of the relevant polynomial to be *M-convex*, equivalently to come from a matroid or a matroid-like structure.

For #82, the natural object is
$$R_G(z) := \sum_{k=0}^n R_G(k) z^k, \qquad R_G(k) := |\{S \subseteq V(G) : |S|=k,\ G[S] \text{ regular}\}|.$$
The set $\mathcal{R}(G) := \{S : G[S] \text{ regular}\}$ is *not* a simplicial complex: subsets of a regular induced subgraph are not generally regular. (Take $G$ to be two disjoint edges; $V(G)$ is $1$-regular, but removing one vertex yields degree sequence $(1,1,0)$.) Consequently $\mathcal{R}(G)$ is not a matroid, and the Lorentzian/M-convex machinery does not apply. Failure on axis (B): no algebraic structure to leverage.

## §5. Tools probing the right regime but missing the structure

### 5.1. KSSS 2023 anti-concentration in Ramsey graphs [KSSS]

Kwan, Sah, Sauermann, and Sawhney [KSSS] resolved the Erdős-McKay conjecture, proving a sharp anti-concentration for the random variable $e(G[U])$, the edge count of a random vertex subset $U$, in any $C$-Ramsey graph $G$:
$$\sup_{x \in \mathbb{Z}} \Pr[e(G[U]) = x] \leq K_{C,\lambda}\, n^{-3/2}.$$
The proof uses an additive structure dichotomy on the degree sequence (regularized least common denominator), a sharpened Carbery-Wright bound for quadratic Gaussian forms, the Gaussian invariance principle, and Fourier analysis on multiple scales.

The machinery operates *within* the difficult regime of #82 (exactly the $C$-Ramsey graphs), and is the only tool we discuss that does so. However, the direction is wrong:

| | KSSS controls | #82 asks for |
|---|---|---|
| Object | scalar $e(G[U])$ | vector $(\deg_{G[U]}(v))_{v \in U}$ |
| Bound type | sup ($\sup_x \Pr[\,\cdot\, = x] \leq \cdots$) | inf (existence of all-equal) |
| Direction | dispersion (anti-concentration) | concentration on diagonal |

Anti-concentration of one polynomial does not translate to concentration of a vector on a low-dimensional subspace. Failure on axis (C).

The bucket lemma in [KSSS, Lemma 4.12] — that an additively structured Ramsey graph admits a partition into $O(1)$ buckets with near-constant degree-in-$G$ — is structural information about $C$-Ramsey graphs that may yet be useful in combination with other tools, but does not in itself yield a lower bound on $F(G)$.

### 5.2. Near-regular bounds (AKS 2008 [AKS-NR]) and the integer gap

Alon, Krivelevich, and Sudakov [AKS-NR] introduced
$$f(n, c) := \min_G \max\{|U| : \Delta(G[U]) \leq c \cdot \delta(G[U])\}$$
and proved three regimes:
$$
\begin{array}{ll}
n^{1 - O(1/c)} \leq f(n, c) \leq O(cn / \log n) & (c > 2.1\text{ fixed});\\
f(n, c) \geq n^{\Omega(\epsilon^2 / \log(1/\epsilon))} & (c = 1 + \epsilon\text{ small});\\
\Omega(\log n) \leq f(n, 1) \leq O(n^{1/2} \log^{3/4} n) & (c = 1\text{ exact}).
\end{array}
$$
Near-regular subgraphs of polynomial size are abundant. The exact-regular regime is essentially the trivial Ramsey bound.

A natural attempt to bridge the gap: a $c$-near-regular induced subgraph with $\delta \geq 1$ has all degrees in an interval of length $(c-1)\delta$. If $(c-1)\delta < 1$, the integers in this interval are forced to coincide, i.e., the subgraph is exactly regular. Setting $c = 1 + 1/\delta$ and substituting into the polynomial bound:
$$m \geq n^{(1/m)^2 / \log m} \implies m^2 (\log m)^2 \geq \log n \implies m \gtrsim \sqrt{\log n} / \log m.$$
This is *worse* than the trivial Ramsey bound $\Omega(\log n)$. The integer-gap argument does not bridge near-regular to exact-regular: as $\epsilon$ shrinks to force coincidence, the polynomial bound collapses to sub-trivial.

This calculation explains why AKS [AKS-NR] write "we are unable to prove or disprove this conjecture and can only obtain several bounds": the integer refinement was implicit in their framework, and is destroyed by the tightness of $f(n, 1+\epsilon)$. Failure on axis (B): output (near-regular) does not refine to exact via the obvious quantitative argument.

## §6. New candidates considered in this work

We considered three new directions whose intent was to evade the failure modes of §3-§5. Each fails for a structurally distinct reason. Working notes are available.

### 6.1. Pro-concentration / reverse Littlewood-Offord

The dual question to KSSS: when does the vector $\mathbf{D}(W) := (\deg_{G[W]}(v))_{v \in W}$ concentrate on the diagonal subspace $\{d \cdot \mathbf{1} : d \in \mathbb{Z}\}$ of $\mathbb{Z}^k$? By integrality, $\text{Var}(\mathbf{D}(W)) < 1$ implies $\mathbf{D}(W)$ is constant. The hope: produce $W$ with sub-unit variance via a controlled second-moment argument analogous to Krivelevich-Sudakov-Wormald [KSW].

This program reduces to the AKS near-regular framework: identifying $W$ with sub-unit variance of degree-in-$W$ is a stronger version of near-regular extraction, and runs into the same integer-gap obstruction calculated in §5.2. Failure on axis (B).

### 6.2. Lorentzian polynomials applied to $R_G$

Discussed in §4.2 above: $\mathcal{R}(G)$ is not a simplicial complex, hence not a matroid. The Lorentzian machinery does not apply directly. We searched the literature: no paper has applied Lorentzian polynomials or related log-concavity machinery to regular induced subgraph enumeration. Failure on axis (B).

### 6.3. Entropy method

Shearer's lemma, Han's inequality, and the Madiman-Tetali submodular framework [MT] provide entropy-based counting bounds. Canonical applications (Brégman's permanent bound, Kruskal-Katona via entropy, the Saxton-Thomason container method) require either row-independence, a covering-number structure, or local constraints. The constraint "$G[S]$ is regular" couples vertex degrees through shared edges: two constraints on $u, v \in S$ share the indicator of edge $uv$. There is no independent covering of the edge variables by the vertex constraints, and the global property is not submodular as a function of edge indicators.

The entropy method, like the Lorentzian framework, requires a decomposition that the regularity property does not admit. Failure on axis (B) at the level of substructure.

### 6.4. Recent verified leads (2026 literature update)

A targeted literature sweep (2023-2026) surfaced two references on the *correct*
(pro-concentration) side of the problem, neither in §3-§5. Both are verified real; neither
resolves the lower bound, but both refine candidate B1 (§6.1).

**(a) Reverse Littlewood-Offord [HJNS].** Xiaoyu He, Tomas Juskevicius, Bhargav Narayanan,
and Sam Spiro (arXiv:2408.11034, 2024) resolve Erdős's reverse Littlewood-Offord conjecture, proving a
*pro-concentration* lower bound: for unit vectors $v_1,\dots,v_n \in \mathbb{R}^2$,
$\Pr[\|\sum \epsilon_i v_i\|_2 \le \sqrt2] \ge c/n$, tight in threshold and rate. This is
the first genuine pro-concentration machinery and is exactly the *direction* B1 requires
(concentration, not KSSS-style dispersion). **Obstacle:** the result lives in $\mathbb{R}^2$;
#82 needs concentration of the $n$-dimensional degree vector onto the $1$-dimensional
diagonal $\{d\mathbf1\}$. The dimension gap (fixed low-dim vs. growing high-dim, onto a
codimension-$(k-1)$ subspace) is unbridged, and the integrality/size constraints of §5.2
remain. Failure axis (B)/(C), but on the right side of the ledger.

**(b) Repeated-degrees relaxation [CY].** Caro and Yuster (arXiv:1811.07221, 2018),
*Induced subgraphs with many repeated degrees*, study $g(k)$ (least order forcing an induced
subgraph with $k$ repeated degrees) and $h(k)$ ($k$ vertices of maximum degree), and obtain
**polynomial** lower bounds — far above the logarithmic wall of the exact-regular problem.
This is a genuine stepping-stone: the relaxation from "all degrees equal" to "$k$ degrees
repeated" is exactly where the log barrier lifts. **Obstacle:** the same integer gap of
§5.2 separates "many repeated degrees" from "a large exactly-regular set"; strengthening CY
toward full regularity is precisely the open step.

**(c) Dyadic modular-lifting / pair-trace absorption [RHdQ] — the one genuinely new tool.**
Ramos, Hulak, and de Queiroz (arXiv:2604.23882, 2026), *Pair-Trace Absorption Certificates
for Regular Induced Subgraphs*, propose a calculus **not among the original 13** and
verified real (three independent checks, 3-0, with quoted text). Its core is an
*algebraic/modular* criterion rather than a structural assumption on $G$:

> **Lemma 2.2 (Terminal Modular Criterion).** If $U$ is $q$-modular (all internal degrees
> congruent mod $q$) and $|U|\le q$, then $G[U]$ is regular.

The program *lifts* modular regularity dyadically ($\bmod\,2 \to 4 \to 8 \to\cdots$) via
pair-trace absorption, and **Theorem 4.1** gives a *conditional reduction*: if the $q\to 2q$
lifts can be performed with polynomial loss and exact modular-witness size, then
$M(2^r,2^r)\le 2^{A(r+1)^2}$ and consequently $F(n)/\log n\to\infty$. The paper explicitly
does **not** prove the lifting steps and disclaims improving the lower bound (verified 3-0).

*Assessment.* This is the most novel item found: it recasts #82 as a **modular-arithmetic
lifting problem** and is assumption-free on $G$ (the whole point — it does not require the
host to have structure the extremals lack). It matches the one avenue our own analysis
flagged as not-obviously-dead (the polynomial/modular method). **Obstacle:** the reduction
is conditional on unproven lifting lemmas whose difficulty is exactly the log$\to$poly gap;
proving the $q\to2q$ lift with polynomial loss is plausibly as hard as the conjecture. Still,
it is a concrete new *attack surface* — the first framework in this survey that is both
assumption-free and aimed squarely at the lower bound.

## §7. Tools probing the wrong dimension

### 7.1. Topological data analysis [Carl]

The clique complex $K(G)$ encodes cliques as simplices; persistent homology computes the rank of $H_k$ along filtrations. These invariants count *aggregate* topological features (components, cycles, voids), not the existence of specific vertex subsets with prescribed combinatorial structure.

We searched the TDA literature: no work bounds $F(G)$ via topological invariants, and we are not aware of any natural invariant that would. The signature of a regular induced subgraph is highly variable across $d$ and structure (a $2$-regular subgraph is a disjoint union of cycles; a $d$-regular subgraph for $d \geq 3$ has rich and varied homology). Failure on axes (B) and (C).

### 7.2. Graph limits / graphons [Lov]

Lovász and Szegedy's theory of graphons interprets sequences of dense graphs as limits in the cut metric: every Cauchy sequence converges to a measurable function $W : [0,1]^2 \to [0,1]$. Subgraph densities (homomorphism counts of fixed $H$) extend continuously.

The natural extension of $F$ to graphons is unclear. One candidate:
$$F(W) := \sup\bigl\{\mu(U) : U \subseteq [0,1] \text{ measurable},\ x \mapsto \textstyle\int_U W(x, y)\, dy \text{ is constant on } U\bigr\}.$$
For most $W$ this is either trivial (measure-zero $U$ satisfies vacuously) or undefined in a useful sense. Even if a sensible extension is found, the round-trip discrete $\to$ continuum $\to$ discrete via concentration loses logarithmic factors that #82 cannot afford. Failure on axes (B) and (C).

## §8. Synthesis: properties #82-extremals lack

The thirteen failures listed above all reduce to the absence, in the #82-extremal graphs, of one or more of the following structural properties:

1. **Density boundedness** away from natural density thresholds (DRC, additive combinatorics).
2. **Induced $H$-freeness** for some $H$ (containers).
3. **Pseudorandomness/jumbledness** in a specified spectral or combinatorial sense (CFZ, sparse regularity).
4. **Stability** in the model-theoretic sense (Malliaris-Shelah).
5. **Matroidal substructure** of the relevant set system (Lorentzian polynomials).
6. **Submodular decomposition** of the property in question (entropy method, containers).
7. **Continuum or topological extension** that preserves discrete information (graphons, TDA).
8. **Quantitative gap accessible by relaxation** (near-regular to exact, KSSS scalar to vector).

The Bollobás-AKS construction — which establishes the upper bound $F(n) \leq O(n^{1/2} \log^{3/4} n)$ — provably violates all of these. It is dense but not bounded-density-extreme; it is not $H$-free for any fixed $H$; it is structurally heterogeneous (not jumbled); it contains induced half-graphs (not stable); it has no a priori matroidal subset structure; the "regular induced" property is not submodular on its edge set; and it has no useful topological or continuum extension.

This is the structural core of why #82 has remained open for seventy years: the extremal graphs lack precisely the properties that the modern combinatorial toolkit exploits.

## §9. What kind of tool would work?

Any resolution of #82 in the high-clique regime must operate without:

- An imposed structural hypothesis on $G$ (the toolkit cannot assume what is not there).
- A reduction to near-regular followed by integer refinement (the gap does not close).
- A factorization or submodular decomposition of the regularity property over edges.
- A scalar anti-concentration argument (the property is multivariate and concentrative).
- A continuum or topological lift (these lose discrete-existence information).

This does not preclude resolution. It specifies the form that a successful tool would take: one that operates directly on the discrete combinatorial existence question, in a graph without assumed structure, producing a multivariate concentration on the diagonal of the degree-in-$S$ vector. We are not aware of such a tool in the current literature.

A possibility worth flagging: *generative search*. The recent framework of Romera-Paredes et al. [FunSearch] uses program search guided by a language model, with an evaluator computing the objective on candidates, to find new constructions for combinatorial optimization problems. For #82, the objective $F(G)$ is computable in moderate $n$ via integer programming. The structural intractability identified above suggests that the path forward may be construction-driven rather than theorem-driven: search directly in the space of candidate extremal graphs without imposing structural priors, using $F(G)$ as the evaluation function. This is the converse of every tool in §3-§7, all of which assume structure to derive existence; here we use absence-of-structure (computational search) to derive examples that may suggest the structure new theorems should expose.

We make no claim that this approach will resolve #82. We observe only that, *given* the systematic failure of structure-assuming tools, structure-discovering tools — search, learned construction, computational extremal exploration — are the natural complement.

## §10. Honest limitations of this note

We have not proved that #82 is intractable. We have catalogued thirteen tools and given, for each, a structural reason for non-applicability or non-efficacy. The catalog is not exhaustive: tools we have not surveyed include hypergraph regularity, fractional edge-density methods, semidefinite relaxations, and approaches via the polynomial method (Croot-Lev-Pach, Ellenberg-Gijswijt). We expect — but have not verified — that these reduce to one of the failure modes already identified.

The "structural reasons" we identify are necessary obstructions, not formal impossibility theorems. A clever combination of two failed tools, or a slight modification of one, could in principle bridge a gap. We have argued that obvious bridges fail; we have not proved no bridge exists.

## References

- [AKS] N. Alon, M. Krivelevich, B. Sudakov. *Large nearly regular induced subgraphs*. SIAM J. Discrete Math. 22 (2008), 1325-1337.
- [AKS80] M. Ajtai, J. Komlós, E. Szemerédi. *A note on Ramsey numbers*. J. Combin. Theory A 29 (1980), 354-360.
- [AKS-NR] (alias of [AKS]).
- [BH] P. Brändén, J. Huh. *Lorentzian polynomials*. Ann. of Math. 192 (2020), 821-891.
- [Bl] T. F. Bloom. *Erdős Problem #82*. https://www.erdosproblems.com/82.
- [Carl] G. Carlsson. *Topological pattern recognition for point cloud data*. Acta Numerica 23 (2014).
- [CFZ] D. Conlon, J. Fox, Y. Zhao. *Extremal results in sparse pseudorandom graphs*. Adv. Math. 256 (2014).
- [CG] F. Chung, R. Graham. *Erdős on Graphs: His Legacy of Unsolved Problems*. AK Peters, 1998.
- [DM] P. W. Dyson, B. D. McKay. *Ramsey numbers for regular induced subgraphs*. arXiv:2604.08215 (2026).
- [FS] J. Fox, B. Sudakov. *Dependent random choice*. Random Structures Algorithms 38 (2011).
- [FunSearch] B. Romera-Paredes et al. *Mathematical discoveries from program search with large language models*. Nature 625 (2024), 468-475.
- [JS] O. Janzer, B. Sudakov. *Resolution of the Erdős-Sauer problem on regular subgraphs*. Forum of Math. Pi 11 (2023).
- [KSSS] M. Kwan, A. Sah, L. Sauermann, M. Sawhney. *Anticoncentration in Ramsey graphs and a proof of the Erdős-McKay conjecture*. Forum of Math. Pi 11:e21 (2023). arXiv:2208.02874.
- [KSW] M. Krivelevich, B. Sudakov, N. Wormald. *Regular induced subgraphs of a random graph*. arXiv:0808.2023 (2008).
- [Lov] L. Lovász. *Large Networks and Graph Limits*. AMS Colloquium Publications 60 (2012).
- [MS] M. Malliaris, S. Shelah. *Regularity lemmas for stable graphs*. Trans. AMS 366 (2014). arXiv:1102.3904.
- [MSS] R. Morris, W. Samotij, D. Saxton. *An asymmetric container lemma and the structure of graphs with no induced $H$*. arXiv:1806.03706.
- [MT] M. Madiman, P. Tetali. *Information inequalities for joint distributions, with interpretations and applications*. IEEE Trans. Inform. Theory 56 (2010), 2699-2713.
- [Sh83] J. B. Shearer. *A note on the independence number of triangle-free graphs*. Discrete Math. 46 (1983), 83-87.
- [Tao] T. Tao. *Higher order Fourier analysis*. Graduate Studies in Math. 142, AMS 2012.

---

*Draft v0, prepared with computer-assisted research and exposition. Not for circulation pending review of mathematical statements and reference accuracy. The claimed contribution is descriptive: a structural map of failure modes. No new lower bound on $F(n)$ is established.*
