# A modular-lifting attack on Erdős #82, with a proved base and a localized open lemma

> ## ⚠ ERRATUM — 2026-07-30, **REVISED 2026-07-31**. DO NOT CIRCULATE AS IT STANDS.
>
> **Read this revision first: the erratum below is itself over-drawn.**
>
> The identity is real and re-verified: $M_q\ge F$ for all $q$, hence $M_{q^\*}=F$ exactly.
> What is retracted is the conclusion that lower bounds on $M_q$ "constrain $F$ not at all".
> That holds only for the **absolute** form. Minimality of $k^\*$ supplies free information,
> $M_{2^{k^\*-1}}>2^{k^\*-1}$, giving a **second** bound
> $$\text{(B2)}\qquad F=M_{2^{k^\*}}\;\ge\;M_{2^{k^\*-1}}/C\;>\;2^{k^\*-1}/C,$$
> which needs a **ratio** hypothesis $M_{2q}\ge M_q/C$ rather than a density bound. The same
> inequality in absolute form yields $O(1)$; in ratio form it yields $f\ge\sqrt n/4$. The
> guaranteed bound is $\min_k\max(\text{B1},\text{B2})$, attained at the crossing. The sharp
> crossover $F\ge\min(q,M_q)$ is still false, but the 14-vertex counterexample fails it by
> **exactly one level's loss** and satisfies (B2).
>
> Consequently §8/§8bis are **not** refuted: the dictionary $f\ge n^{1/(1+\log_2C)}$ is the tied
> special case of $f\ge\Theta\!\big(n^{1/(1+\beta)}C^{*-\beta/(1+\beta)}\big)$. The correct
> budget, verified against brute-forced $F$ on 63 graphs with 0 violations, is
> $$\log_2 f\;\ge\;\frac{N-x-x^2}{1+x},\qquad C=2^x,\;N=\log_2 n .$$
> Per-level **polylog loss suffices** (giving $f\ge2^{\Theta(\log n/\log\log n)}$); the exact
> threshold is $C\le2^{\sqrt{\log_2 n}}$, so §9(f) is wrong in a different way than stated —
> the admissible class is quasi-polynomial in $q$, not "any sub-exponential". The calibrations
> are **inverted**: $O(n^{2/3})$ forces $C\ge\sqrt2$ and $O(\sqrt n)$ forces $C\ge2$. With
> Dyson–McKay's $f\le4.26\sqrt n$, $C\ge2$ is forced and the route has no slack.
>
> The replacement objective is **not** $W_q$ with the $|U|\le q+3$ cap (stronger than needed —
> the cap exists only to keep the loss at 1). It is the **crossing gap**
> $C^*(n)=\max_G\max\{M_q/F: q \text{ dyadic},\,q\ge F/2\}$, with $f\ge\Theta(\sqrt{n/C^*})$
> under modular density, and the elementary equivalent: *a graph of order $m$ whose degree set
> has size $k$ satisfies $F\ge m/g(k)$* (the terminal criterion is $k=1$). Certified lower
> bounds on $C^*$: 2.86 ($n{=}20$), 2.36 (26), 2.46 (32), 3.33 (40), 3.00 (48).
>
> Also settled 2026-07-31: a mod-4 theorem alone constrains $F$ not at all (98 graphs at
> $n{=}14$ and 98 at $n{=}16$ with all degrees $\equiv0\bmod4$ have $M_2=M_4=n$ exactly and
> $F$ between 6 and 8); the weighted Fourier criterion is **vacuous** (ceiling 0.097 vertices);
> and the FK local family is not an easier subproblem (dilution audited `CORRECT`, with $k\ge20$
> the real threshold and "universal centre" a free hypothesis).
>
> ---
>
> ### Erratum of 2026-07-30, as originally written (superseded above, kept for traceability)
>
> The central framing of this note is **refuted**. Since the largest regular induced
> subgraph has all degrees *equal*, it is $q$-modular for **every** $q$, hence
> $$M_q(G)\;\ge\;F(G)\qquad\text{for all }q.$$
> Consequently $q^\*\ge F$ always, and combined with the terminal criterion,
> $M_{q^\*}=F(G)$ **exactly**: Corollary 3.2 is an *identity with zero slack*, not a
> lower-bound tool. Lower bounds on $M_q$ are compatible with any value of $F$ and
> therefore constrain $F$ not at all.
>
> Specifically refuted, and to be deleted before any circulation:
> §8 and §8bis (the dictionary $f(n)\ge n^{1/(1+\log_2 C)}$), §9(b) (MD $\Rightarrow
> f=\Theta(\sqrt n)$), the $C\ge2$ / $C=\sqrt2$ calibrations, and §9(f) (MD-weak, "any
> sub-exponential decay suffices"). The enabling step $F\ge\min(q,M_q)$ has three
> exhaustively verified counterexamples; the sharpest is a 14-vertex graph with
> $M_2=M_4=M_8=14=n$ — a *perfect* zero-loss modular theorem at three consecutive dyadic
> levels — and $F=7$. Also: $M_q$ is monotone only along divisibility ($q\mid q'$), not in
> general, so $\{q:M_q\le q\}$ is not upward closed. The free floor is
> $\tfrac12\log_2 n$, not $\log_2 n$.
>
> **What replaces it.** The terminal criterion consumes only $q$-modular sets of size
> $\le q+3$, so maximizing $|U|$ is counterproductive. The correct functional is
> $W_q=\max\{|U|:U\ q\text{-modular},\ |U|\le q+3\}$, with $F\ge\min(W_q,q+1)$, and #82 is
> equivalent to $W_q=\omega(\log n)$ for a single $q=\omega(\log n)$ — a small-witness
> problem, not a density problem, and one the 21-copy dilution barrier does not cover.
>
> Full record, proofs and verified numbers: `refutacion_marco_cruce_2026-07-30.md`.
> Independent verification: `codigo/verify_crossover_identity.py` (34 584 graphs, 0
> failures of the identity; all three counterexamples confirmed).
>
> Sections that survive intact: §1, §2, the terminal criterion (Prop. 3.1), complement
> invariance, Gallai / Ferber–Krivelevich as theorems, and the small-value table.

*Working note for circulation. Prepared with AI-assisted analysis and computation
(Ariel Levy, 2026). Claims are labeled **[Proved]**, **[Reduction]**, **[Open]**, or
**[Conditional]**. The contribution is a reformulation with a proved base case and a single
precisely-stated open lemma; it does not resolve the conjecture.*

---

## 1. Problem

For a graph $G$, let $F(G)=\max\{|U|:U\subseteq V(G),\ G[U]\text{ regular}\}$ and
$f(n)=\min_{|V(G)|=n}F(G)$. Erdős–Fajtlowicz–Staton conjecture $f(n)/\log n\to\infty$.
The general lower bound has not improved asymptotically past the Ramsey bound. Dyson–McKay [DM]
prove $f(n)\le\sqrt{163n/9}$ for all sufficiently large $n$. Their threshold results imply
$f(16)=4$, $f(17)=\cdots=f(20)=5$, and $5\le f(n)\le6$ for $21\le n\le29$.

## 2. Small values and computational witnesses

**Lemma 2.1 (monotonicity).** $f$ is non-decreasing. *Proof.* Given any $(n{+}1)$-vertex $G$,
delete a vertex to get $G'$; $G'$ has a regular induced subgraph on $\ge f(n)$ vertices,
which is induced in $G$. So $F(G)\ge f(n)$ for all such $G$, i.e. $f(n{+}1)\ge f(n)$. $\square$

**Dyson–McKay thresholds [Proved externally].** $N_{\ge5}=17$, $N_{\ge6}\ge21$, and
$N_{\ge7}\ge30$. Inverting $f(n)=\max\{k:n\ge N_{\ge k}\}$ gives the values and intervals above.

**Local computation [Witnesses only].** The search found graphs with $F(G)=6$ at orders
$21,22,23$. They prove $f(n)\le6$ there but not equality. An earlier draft incorrectly combined
these witnesses with $f(17)=6$; the correct value is $f(17)=5$.

## 3. The modular reformulation

For $q\ge 2$ define
$$M_q(G)=\max\{|U|:\exists c,\ \deg_{G[U]}(v)\equiv c \pmod q\ \forall v\in U\}$$
(the largest induced subgraph whose internal degrees are all congruent mod $q$). Note
$M_q$ is non-increasing in $q$ and $M_q=F$ once $q>\Delta(G)$.

**Proposition 3.1 (terminal criterion) [Proved].** If $U$ is $q$-modular and $|U|\le q$,
then $G[U]$ is regular. *Proof.* Internal degrees lie in $\{0,\dots,|U|-1\}\subseteq
\{0,\dots,q-1\}$; congruent mod $q$ in that range means equal. $\square$

**Corollary 3.2 [Proved].** Let $q^\*=\min\{q:M_q(G)\le q\}$ (well-defined since $M_q$
decreases and eventually $=F<q$). Then $F(G)\ge M_{q^\*}(G)$.

**Reformulation.** $f(n)/\log n\to\infty$ follows if $q^\*(G)=\omega(\log n)$ for all $G$;
more generally, if $M_q(G)\ge q$ persists up to $q=\omega(\log n)$.

Empirically $F(G)=\max_q\min(M_q(G),q)$ holds with equality on the computed low-$F$ candidate
graphs tested. This is evidence about those instances, not an extremal theorem.

## 4. The base case is a theorem

**Theorem 4.1 (Ferber–Krivelevich [FK]).** Every graph without isolated vertices has an
induced subgraph on $\ge n/10000$ vertices with all degrees odd.

**Corollary 4.2 [Proved].** $M_2(G)=\Omega(n)$ for every graph $G$ (no isolated vertices).

This places the base of the modular ladder on solid ground, *unconditionally and worst-case*,
without any structural assumption on $G$ — precisely the property that the standard toolkit
(dependent random choice, containers, regularity, spectral, etc.) cannot supply here.
Landscape: $M_2$ linear worst-case [FK]; $M_q$ linear for **random** hosts, all $q$
(Ferber–Hardiman–Krivelevich [FHK]); **$M_q$ worst-case for $q\ge3$ is open** — this is where
#82 lives.

## 5. The lifting step is a 2-adic (Hensel) climb; the carry is an $\mathbb F_2$ quadratic form

To climb from a $2^k$-modular set $U_k$ to a $2^{k+1}$-modular subset $U_{k+1}=U_k\setminus R$,
write $\deg_{U_{k+1}}(v)=\deg_{U_k}(v)-e(v,R)$, $e(v,R)=|N(v)\cap R|$. Because integer
subtraction carries, this is a lift in $\mathbb Z/2^{k+1}$ ($\mathbf{not}$ a field), i.e. a
Hensel step, not naïve bitwise $\mathbb F_2$ algebra.

**Identity 5.1 [Proved, verified].** For $s=|N(v)\cap R|$,
$$s \bmod 4 \;=\; 2\,Q_v(\mathbf 1_R) + L_v(\mathbf 1_R)\pmod 4,\qquad
L_v(y)=\!\!\sum_{u\in N(v)}\!\! y_u \ (\mathrm{mod}\ 2),\quad
Q_v(y)=\!\!\sum_{u<u'\in N(v)}\!\! y_u y_{u'}\ (\mathrm{mod}\ 2),$$
using $\mathrm{bit}_1(s)\equiv\binom{s}{2}\pmod2$. *The carry is the second elementary
symmetric form over $N(v)$ — an $\mathbb F_2$ quadratic form.* (Checked on $2000$ random
instances.)

## 6. L1: mod-2 → mod-4 as an $\mathbb F_2$ linear+quadratic system [Reduction]

Start from $U_0$ with all degrees odd ($|U_0|=\Omega(n)$, Cor. 4.2); write
$U_0=A\sqcup B$, $A=\{d\equiv1\ (4)\}$, $B=\{d\equiv3\ (4)\}$. To obtain $U_1=U_0\setminus R$
with all degrees $\equiv1\ (\mathrm{mod}\ 4)$, it suffices (Identity 5.1) that for every
survivor $v\in U_0\setminus R$:
$$L_v(\mathbf 1_R)=0\quad(\text{bit }0,\ \text{linear}),\qquad
Q_v(\mathbf 1_R)=\begin{cases}0,&v\in A\\ 1,&v\in B\end{cases}\quad(\text{bit }1,\ \text{quadratic}).$$
So **L1 = find a sparse $\mathbf 1_R\in\mathbb F_2^{U_0}$ solving a linear + quadratic system,
with the constraints imposed only on the complement of the support** (the self-referential
feature shared with [FK]).

## 7. L1a: the open lemma, and its tool

**Open Lemma L1a.** In the regime of interest ($C$-Ramsey / extremal hosts), the system of §6
has a solution with $|R|=o(|U_0|)$, so that $M_4$ inherits a $\Omega(n)$ bound with bounded
loss.

*Approach (reserve–absorb).* Reserve $W\subseteq U_0$; solve the system approximately on
$U_0\setminus W$ leaving few "bad" survivors; correct them by toggling $W$. Correctness needs
the absorber map $z\mapsto(e(v,\cdot)\bmod 4)_{v\in\text{bad}}$ to be surjective per bad
vertex — a **non-singularity (Hensel) condition**, which for the quadratic bit $Q_v$ is
in general a **quadratic anticoncentration / quadratic Littlewood–Offord** statement
(Kwan–Sauermann [KS]).

### 7.1 Splitting L1a, and a proved absorption lemma

Decompose L1a into:
- **L1a-i (bulk).** Choose $R_0\subseteq U_0\setminus W$ so that all but $k$ survivors already
  satisfy the mod-4 condition. *(Open; this is where the difficulty concentrates.)*
- **L1a-ii (absorption).** Correct the $k$ remaining bad vertices using $W$.

**Lemma 7.1 (private-neighbour absorption) [Proved].** *Let $v_1,\dots,v_k$ be the bad
vertices and $W$ an absorber. Suppose each $v_i$ has at least $3$ neighbours in $W$ that are
**private**, i.e. adjacent to no $v_j$ with $j \ne i$. Then for every target vector
$(t_1,\dots,t_k)\in(\mathbb Z/4)^k$ there exists $R\subseteq W$ with
$|N(v_i)\cap R|\equiv t_i \pmod 4$ for all $i$.*

*Proof.* For each $i$ fix three private neighbours of $v_i$ in $W$ and include exactly
$t_i - |N(v_i)\cap R_0| \bmod 4 \in\{0,1,2,3\}$ of them. Privacy means these choices do not
change $|N(v_j)\cap R|$ for $j\ne i$, so the $k$ corrections are independent. $\square$

**Significance.** Lemma 7.1 replaces the need for quadratic anticoncentration in the
absorption phase by an **elementary, countable structural hypothesis** (three private
neighbours per bad vertex inside the absorber). Guaranteeing that hypothesis is a
counting problem: with $|W|=\varepsilon|U_0|$ and $k$ small relative to the minimum degree,
private neighbours are abundant. Note the extremal graphs have **growing minimum degree**
($2,3,3$ for $n=16,18,20$), the regime where this is plausible.

**Caveat (measured).** At the small sizes available ($n\le24$, $|W|\le10$) the
hypothesis of Lemma 7.1 is *rarely satisfied* — neighbourhoods overlap too much — although
correction usually exists anyway for weaker reasons (11/12 sampled cases). One sampled case
(extremal $n=20$, $k=3$, $|W|=10$) admitted **no** correcting $R$: absorption genuinely can
fail at these parameters. Lemma 7.1 is sufficient, not necessary; making its hypothesis hold
requires the large-degree regime, and verifying that requires larger extremal graphs.

*Evidence.* (i) $M_4(G)=\Omega(n)$ is robust under adversarial search (min $M_4/n\approx
0.38$–$0.46$, non-decreasing, $n\le22$). (ii) The feared obstruction — poorly-connected
survivors — is absent in extremal graphs (min degree $2,3,3$ and growing for $n=16,18,20$).
(iii) The corrected absorber test (fixing $k=3$ bad vertices, full $\mathbb F_2$ row rank)
succeeds with rate increasing in $n$ ($70\%\to90\%$). None of this is a proof; all of it is
consistent with L1a holding.

*Status.* L1a for worst-case hosts is **open** and appears to be of the same order of
difficulty as [FHK]'s random-host result. The value here is that it is now a single,
named lemma with an identified tool, downstream of a proved base.

## 8. Conditional consequence [REFUTED 2026-07-30 — see erratum at top]

> **This section is invalid.** It computes $q^\*$ as the crossing of the *assumed
> lower-bound curve* with $q$, but $q^\*\ge F$ always and $M_{q^\*}=F$ identically, so the
> crossing of the assumed curve is not $q^\*$. Counterexample to the enabling inequality
> $F\ge\min(q,M_q)$: $n=14$, degrees $4^{12}12^2$, with $M_8=14>8$ and $F=7$.
> Kept for the record only. See `refutacion_marco_cruce_2026-07-30.md` §3–§4.

**Claim 8.1.** Suppose the per-level lift holds with a constant factor: from any
$2^k$-modular set of size $m$ one can extract a $2^{k+1}$-modular subset of size $\ge m/C$
($C$ absolute). Then $M_q(G)\ge \Omega(n)/C^{\log_2 q}=n/q^{\log_2 C}$, so $q^\*(G)\ge
n^{1/(1+\log_2 C)}$ and hence $f(n)\ge n^{\Omega(1)}$ — far beyond $\omega(\log n)$.

This mirrors, and makes explicit, the conditional reduction of Ramos–Hulak–de Queiroz [RHdQ]
(arXiv:2604.23882), whose "dyadic lifting" hypotheses are exactly the per-level lifts, left
unproven there. The present note pins the first lift (L1a) to a concrete $\mathbb F_2$
quadratic system + Kwan–Sauermann.

**Empirical support for the constant-$C$ premise.** The per-level loss factor
$M_{2^k}/M_{2^{k+1}}$ appears bounded (order $1.3$–$2.0$) on extremal graphs, with the
two-level accumulated loss $M_2/M_8$ noticeably more stable (order $2.3$–$2.7$) than the
individual steps. **This single measurable quantity — the asymptotic per-level loss factor —
is the empirical crux of the entire program**: bounded ⟹ $f(n)\ge n^{\Omega(1)}$.

*Reproducibility note.* When computing $M_q$ by integer programming, the returned set must be
**checked** to be genuinely $q$-modular: the auxiliary variables $k_v$ encoding
$\deg=c+q k_v$ are integral, and under a time limit a solver may return a relaxed solution with
fractional $k_v$, which that constraint satisfies for any degree. With the check in place every
reported value is a valid lower bound on $M_q$ (possibly suboptimal, never an overestimate);
all figures here are of that kind. Settling constant-vs-growing needs larger extremal graphs
(Gurobi-scale), which remains the main computational bottleneck.

## 8bis. The loss constant $C$ determines the exponent [REFUTED 2026-07-30]

> **This section is invalid**, including the boxed dictionary and the whole calibration
> table. In the only surviving framework the correct budget is $F\ge n/s(n)$, under which
> polylog loss per level is *worthless* ($n^{1-A\log_2\log n}\to0$) and what is needed is a
> constant $C<2-\Theta(\log\log n/\log n)$ held to $q\sim n$. The $O(\sqrt n)$ upper bound
> forces $C\ge\sqrt2$, not $C\ge2$. For $G(n,1/2)$ the true profile is
> $M_q\sim\max(en/q,n^{2/3})$ — no uniform $C$ describes it — and the true $q^\*=\Theta(n^{2/3})
> \gg\sqrt n$, so plugging the true $q^\*$ into MD yields $O(n^{1/3})$ while this section
> claims $\sqrt n$ and the truth is $n^{2/3}$: three different exponents.
> See `refutacion_marco_cruce_2026-07-30.md` §4.



Suppose the universal per-level inequality $M_{2q}(G)\ge M_q(G)/C$ holds for all graphs and
all $q$ (this is the per-level lift; $q=2\to4$ is L1). Writing $\alpha=\log_2 C$, induction
from $M_2=\Omega(n)$ gives $M_q\ge \Omega(n)\,(2/q)^{\alpha}$, and the crossover
$M_{q}=q$ occurs at $q^\*=\Theta\!\left(n^{1/(1+\alpha)}\right)$. Hence by Cor. 3.2:
$$\boxed{\;f(n)\;\ge\;\Theta\!\left(n^{\,1/(1+\log_2 C)}\right).\;}$$

| $C$ | exponent | meaning |
|-----|----------|---------|
| $2^{1/2}\!\approx\!1.41$ | $n^{0.67}$ | matches $F(G(n,1/2))=\Theta(n^{2/3})$ [KSW] (random hosts) |
| $\approx 1.53$ | $n^{0.62}$ | our measured small-$n$ value (see below) |
| $2$ | $n^{0.50}$ | **matches the Dyson–McKay order bound** |
| $4$ | $n^{0.33}$ | |
| $\to\infty$ | $\to$ polylog | conjecture false |

**Consequences of this dictionary.**
1. **#82 becomes a single quantitative statement:** $f(n)/\log n\to\infty$ holds if the
   per-level modular loss factor $C$ stays **bounded** (any bounded $C$ gives a *polynomial*
   lower bound, far beyond $\omega(\log n)$).
2. **Consistency constraint from Dyson–McKay.** Since $f(n)=O(n^{1/2})$, necessarily
   $1/(1+\alpha)\le 1/2$, i.e. $\boxed{C\ge 2}$ asymptotically. No proof in this framework can
   yield $C<2$; conversely $C=2$ is the best possible outcome, and it would give
   $f(n)=n^{1/2\pm o(1)}$ — **closing the 70-year gap up to polylog factors.**
3. **Cross-check with random hosts.** $C=2^{1/2}$ reproduces exactly the Krivelevich–Sudakov–
   Wormald value $n^{2/3}$ for $G(n,1/2)$. That an independent known theorem lands on the
   dictionary is evidence the framework is calibrated correctly.

**Measured values (verified solver).** On extremal graphs the two-level accumulated loss
$M_2/M_8$ is strikingly stable — $2.40,\,2.33,\,2.33$ for $n=16,18,19$ — even though the
individual steps fluctuate ($M_2/M_4=2.00,1.75,1.56$ and $M_4/M_8=1.20,1.33,1.50$): the steps
*compensate*, so the product is conserved. Geometric mean per level $\approx1.53$, i.e.
exponent $0.62$; this is only a finite-size calibration against measured values of $F(G)$. Since
Dyson–McKay forces
$C\ge2$ asymptotically, the observed $C\approx1.53$ must be a small-$n$ effect and the decay
must steepen — measuring *where* it steepens is the decisive experiment.

## 8ter. The Modular Density Conjecture — the clean statement

Everything above collapses into a single inequality.

> **Conjecture MD (Modular Density).** There is an absolute constant $c>0$ such that every
> $n$-vertex graph $G$ (no isolated vertices) satisfies
> $$M_q(G)\;\ge\;c\,\frac{n}{q}\qquad\text{for all } q\ge 2 .$$

**(a) Its $q=2$ case is a theorem — with the sharp constant $c=1$, and it does not even need
[FK].** Gallai's theorem gives a partition into two all-even parts, so the larger part is a
$2$-modular set of order $\ge n/2$:
$$M_2(G)\;\ge\;n/2\qquad\text{for every graph } G,$$
which is precisely MD at $q=2$ with $c=1$. ([FK] is the harder *odd* statement; MD allows any
residue class, so the classical and elementary Gallai bound suffices and gives the better
constant.) So MD is a genuine *generalization of a proved theorem*, and its base case holds with
exactly the constant MD asks for — not a shot in the dark.

**(b) It implies $f(n)=\Theta(\sqrt n)$, hence resolves #82.** — **REFUTED 2026-07-30.**
The step below solves $cn/q=q$ for the crossing of the *assumed* curve and calls it $q^\*$;
but $q^\*\ge F$ always, and for $G(n,1/2)$ the true $q^\*=\Theta(n^{2/3})\gg\sqrt{n}$, giving
$cn/q^\*=O(n^{1/3})$ against a truth of $n^{2/3}$. MD as stated implies only $f(n)\ge O(1)$
(apply it at $q=n$). Kept for the record. The crossover
(Cor. 3.2) occurs where $cn/q=q$, i.e. $q^\*=\sqrt{cn}$, giving
$$f(n)\ \ge\ M_{q^\*}\ =\ \frac{cn}{q^\*}\ =\ \sqrt{cn}\ =\ \Omega(\sqrt n),$$
which **matches the Dyson–McKay upper bound in order**. In the
dictionary of §8bis this is exactly the $C=2$ case — the best outcome the framework allows,
and the one the current upper bound forces.

**(c) The $n/q$ rate is the natural one (first-moment heuristic).** For a random host, the
expected number of $q$-modular sets of size $m$ is $\approx\binom nm q^{-m}\approx (en/mq)^m$,
which is $\ge1$ precisely when $m\lesssim n/q$. So $n/q$ is not an arbitrary guess: it is where
the counting turns over.

**(d) Numerical support.** Writing $c(G,q)=M_q(G)/(n/q)$:

| family | range | worst observed $c$ |
|---|---|---|
| extremal graphs ($M_q$ ILP-verified) | $n=16\ldots24$, $q=2,4,8,16$ (24 points) | **1.45** |
| AKS disjoint-clique union ($M_q$ exact by formula) | $n$ up to $53\,248$, $q$ up to $128$ | **1.8** |

Moreover $c$ is *smallest at $q=2$* (1.45–1.60) and grows with $q$ (2.3–5.3 at $q=8,16$):
**the tightest instance of MD is precisely the case already proved.** For the structured family
the slack is enormous ($c$ up to 59 at $q=128$).

*The constant matters: $c=1$ is too aggressive.* Since $n/q$ is exactly where the first-moment
count turns over (item (c)), the value $c=1$ sits **at** the threshold, and for a binomial
random host it need not be attained: a feasibility search for a $4$-modular set of size
$\lceil n/4\rceil=10$ in $G(40,1/2)$ did not succeed. That is consistent with MD — which asserts
only *some* constant $c>0$ — but it means the conjecture should not be read with $c=1$, and that
random hosts (not the extremal ones) are where the constant is smallest at moderate $q$.

**(e) Independent calibration at large $n$.** For the disjoint-clique family, $M_q$ is exactly
computable by
$M_q=\max_c\sum_i\max\{k\le s_i: k\equiv c{+}1 \ (q)\}$,
bypassing the ILP bottleneck entirely. Its measured per-level loss factor decreases with $n$
($1.248,1.198,1.146,1.113$ for $n=448\ldots53\,248$), predicting exponent $0.867$ via §8bis
against the true $\log F/\log n=0.828$ — the dictionary is accurate at $n\approx5\times10^4$,
far beyond ILP reach. (This family has $F=\Theta(n/\log n)$, hence small $C$; it is not the
hard case, but it validates the machinery.)

**What MD would need.** A proof for general $q$ with the constant independent of $q$. The
$q=2$ case is [FK]; the first lift $q=2\to4$ is L1/L1a (§7); the hypergraph reformulation
(§7.2) recasts each further bit as a parity condition in a derived $3$-uniform hypergraph.

**(f) MD is far stronger than needed — the threshold is merely sub-exponential decay.**
— **REFUTED 2026-07-30.** Every row of the table below solves $M_q=q$ on the assumed curve
and reads off $f(n)$ from the crossing, which is not $q^\*$. None of these rates implies
anything about $f$: they are all compatible with the identity $M_{q^\*}=F$ for any $F$.
Solving the crossover $M_q=q$ for various rates:

| assumed rate $M_q\ge$ | crossover $q^\*$ | resulting $f(n)\ge$ | resolves #82? |
|---|---|---|---|
| $c\,n/q$ | $\sqrt{cn}$ | $n^{1/2}$ | yes — matches Dyson–McKay in order |
| $n/q^{3}$ | $n^{1/4}$ | $n^{1/4}$ | **yes** (polynomial) |
| $n/q^{10}$ | $n^{1/11}$ | $n^{1/11}$ | **yes** (polynomial) |
| $n/2^{\sqrt q}$ | $(\log n)^2$ | $(\log n)^2$ | **yes** ($\omega(\log n)$) |
| $n/2^{q}$ | $\log n$ | $\log n$ | no (trivial bound) |

So the conjecture actually needed for #82 is only
$$\textbf{MD-weak:}\qquad M_q(G)\;\ge\;n\,/\,2^{o(q)},$$
i.e. **any sub-exponential-in-$q$ modular decay resolves the conjecture.** The measured decay
is polynomial with a large margin: on the structured family $q$ grows by a factor $64$
($2\to128$) while $M_q$ drops only by a factor $2$ ($49153\to24703$); on extremal graphs $q$
grows $\times8$ while $M_q$ drops $\times2.6$. This robustness — the target may be weakened by
an exponential amount and still suffice — is the strongest argument that the crossover program
is worth pursuing.

**(g) Complete verified ladder (extremal graphs).** All values verified $q$-modular:

| $n$ | $M_2$ | $M_4$ | $M_8$ | $M_{16}$ | $F$ | $M_2/n$ | $M_2/M_8$ |
|-----|-------|-------|-------|----------|-----|---------|-----------|
| 16 | 12 | 6 | 5 | 5 | 5 | 0.75 | 2.40 |
| 18 | 14 | 8 | 6 | 6 | 6 | 0.78 | 2.33 |
| 19 | 14 | 9 | 6 | 6 | 6 | 0.74 | 2.33 |
| 20 | 16 | 8 | 6 | 6 | 6 | 0.80 | 2.67 |
| 22 | 16 | 10 | 7 | 7 | 7 | 0.73 | 2.29 |
| 24 | 18 | 11 | 7 | 7 | 7 | 0.75 | 2.57 |
| 26 | 18 | 13 | 8 | 8 | 8 | 0.69 | 2.25 |

Two stable signals: $M_2/n\approx0.75$ throughout (versus the proved constant $1/10000$ in
[FK] — the truth is far better than the proof), and the two-level accumulated loss
$M_2/M_8\approx2.41$ with **no upward trend** over $n=16\ldots26$. Also $M_{16}=M_8=F$ in every
row: the crossover is attained by $q^\*\le16$ at these sizes.

### 8quater. Partial results toward MD [Proved]

**Proposition A (self-complementarity).** *For every graph $G$ and every $q$,
$M_q(G)=M_q(\bar G)$.*

*Proof.* For $U\subseteq V$ and $v\in U$, $\deg^G_U(v)+\deg^{\bar G}_U(v)=|U|-1$, a constant
independent of $v$. Hence the $G$-degrees on $U$ are all congruent mod $q$ iff the
$\bar G$-degrees are (with $c'=|U|-1-c$). So $U$ is $q$-modular in $G$ iff in $\bar G$.
$\square$ *(Verified: 400 random graphs $\times$ moduli $2,3,4,8$, no discrepancy.)*

**Consequence.** MD is a self-complementary statement: one may assume **without loss of
generality that $G$ has density $\le 1/2$**. (The same argument gives $F(G)=F(\bar G)$.)

**Proposition B (MD holds in full for blow-ups).** *Let $G$ be any graph without isolated
vertices and let $G[t]$ denote the $t$-blow-up (each vertex replaced by $t$ non-adjacent
copies, adjacency inherited). Then for every $k\ge1$, with $t=2^{k-1}$ and $N=tn$,*
$$M_{2^k}\bigl(G[t]\bigr)\;\ge\;t\cdot M_2(G)\;=\;\Omega(N).$$

*Proof.* By [FK] there is $U\subseteq V(G)$, $|U|=\Omega(n)$, with all degrees in $G[U]$ **odd**.
In $G[t]$ take $U\times[t]$: each copy of $v$ has degree $t\cdot\deg_{G[U]}(v)=2^{k-1}\cdot(\text{odd})
\equiv 2^{k-1} \pmod{2^k}$ — the same residue for every vertex. $\square$
*(Verified on blow-ups of factor 2 and 4.)*

So the **entire conjecture MD (all $q=2^k$) is a theorem for blow-up graphs**, obtained from
[FK] alone. This isolates the source of difficulty: *multiplicity makes mod-$2^k$ easy*, and
the hard instances — Ramsey-type graphs — are precisely those with no twins. Any proof of MD
in general must therefore exploit something other than vertex multiplicity.

### 7.2 What the quadratic bit is — and one route that does *not* work

Since $Q_v(\mathbf 1_U)=\binom{s}{2}$ with $s=\deg^G_U(v)$, the "carry" is a *function of the
degree itself*, not an independent combinatorial statistic. Consequently:

**A hypergraph route does not give leverage.** One is tempted to read $Q_v$ as a degree in the
derived $3$-uniform hypergraph with hyperedges $\{v,u,u'\}$, $u,u'\in N(v)$, and then ask for a
Ferber–Krivelevich theorem for hypergraphs. This is circular: the quantity $\binom{s}{2}\bmod2$
is determined by $s\bmod4$, so "odd hypergraph degree" *is* a condition on $s \bmod 4$ — the
thing we are trying to produce. (Also, $\{v,u,u'\}$ is not well defined as an unlabelled
hyperedge: a triangle yields the same triple from three different centres.) Identity 5.1 is a
re-encoding of $s\bmod 4$ into two bits, not a new structure.

**What does survive: the polynomial method.** As a *polynomial in the indicator variables*
$y_u$, $Q_v(y)=\sum_{u<u'\in N(v)}y_uy_{u'}$ is a genuine quadratic form over $\mathbb F_2$.
So L1 really is a system of $\mathbb F_2$ equations of degree $\le2$, and tools for such systems
apply. In particular, on the **absorption subsystem** (few constraints, many variables) the
total degree is $3k$ against $|W|$ variables, so $3k<|W|$ puts one in the Chevalley–Warning /
Ax–Katz regime — precisely the regime where the polynomial method fails on the *global* problem
(total degree $\approx2n$ versus $n$ variables). That inversion is the one genuine opening here.

### 7.3 The polynomial method: what it gives, and the exact point where it stops

Write the absorption system over $\mathbb F_2$ in the variables $y_u$, $u\in W$ ($m=|W|$):
for each constrained vertex $v_i$, $L_i(y)=a_i$ (degree 1) and $Q_i(y)=b_i$ (degree 2).

**Chevalley–Warning is not enough by itself.** With $k$ constrained vertices the total degree is
$3k$; if $3k<m$ then the number of solutions is $\equiv0\pmod 2$ — which excludes $N=1$ but not
$N=0$. Existence needs a count, not a divisibility.

**Lemma 7.2 (rank criterion for absorption) [Proved via $\mathbb F_2$ Gauss sums].** *Let
$v_1,\dots,v_k$ be vertices with prescribed targets $t_i\in\mathbb Z/4$. Suppose the linear
forms $L_i$ are linearly independent and, for every non-empty $T\subseteq[k]$, the symmetric
bilinear form associated with $Q_T=\sum_{i\in T}Q_i$ has $\mathbb F_2$-rank $r_T\ge 4k+2$. Then
there exists $R\subseteq W$ with $|N(v_i)\cap R|\equiv t_i \pmod 4$ for every $i$.*

*Proof sketch.* Expanding indicators,
$N=2^{-2k}\sum_{y}\prod_i(1+(-1)^{L_i(y)-a_i})(1+(-1)^{Q_i(y)-b_i})
=2^{m-2k}+\mathrm{err}$, and each error term is an exponential sum of an $\mathbb F_2$
quadratic form, which is either $0$ or $\pm2^{m-r_T/2}$. Hence
$|\mathrm{err}|\le 2^{m-2k}\sum_{T\ne\emptyset}2^{-r_T/2}<2^{m-2k}$ under the rank hypothesis,
so $N>0$. $\square$ *(Verified: 60 random instances, no violation.)*

Note $Q_i$'s bilinear form is $J-I$ on $N(v_i)\cap W$, whose $\mathbb F_2$-rank is
$|N(v_i)\cap W|$ or that minus one. So the hypothesis says, in essence, **each constrained
vertex needs $\gtrsim 4k$ absorber-neighbours** — strictly weaker than the privacy hypothesis
of Lemma 7.1 (no disjointness required).

**Where it stops: self-reference.** Lemma 7.2 solves "hit prescribed residues at $k$
*designated* vertices". Full absorption is different: toggling $W$ also moves the degrees of the
*already-correct* survivors, so the constraints apply to **every** survivor, and the leftover
absorber vertices $W\setminus R$ are survivors too. Thus $k\approx|U_0|$ while $m=|W|<|U_0|$,
giving $3k\gg m$: the counting inverts and Lemma 7.2 no longer applies. The constraint set
depends on the very set being chosen.

**This pins down what a proof of L1 must do.** The difficulty is a *self-referential* system
(constraints on the set being selected) carrying a *quadratic* term. Linear algebra handles the
self-reference but not the quadratic term (this is exactly why [FK] works at $q=2$ and stops
there); the polynomial method handles the quadratic term but not the self-reference. Neither
tool covers both, and covering both simultaneously is the genuinely new ingredient required.

### 7.4 What [FK]'s proof actually uses — and the sharp form of L1

Reading the proof of [FK] (arXiv:2009.05495v3) identifies the two engines, and neither is the
kind of ad-hoc linearisation one might guess.

**Engine 1 — Gallai's theorem** (classical; [FK, Thm 1]): *every graph admits a partition
$V=V_1\cup V_2$ with all degrees even in **both** $G[V_1]$ and $G[V_2]$; and a partition
$V=V_o\cup V_e$ with all degrees even in $G[V_e]$ and all odd in $G[V_o]$.* This is an
$\mathbb F_2$ linear-algebra fact, and it immediately gives an all-even induced subgraph on
$\ge n/2$ vertices (tight for a path).

**Engine 2 — the random-parity trick.** Repeatedly, for a set $D$ and a *uniformly random*
$D'\subseteq D$, one uses $\Pr[\,d(u,D')\text{ odd}\,]=\tfrac12$ *exactly* (a non-zero
$\mathbb F_2$ functional takes each value with probability $1/2$), then applies linearity of
expectation. E.g. [FK, Lem 2.2]: $f_o(G)\ge\alpha(G)/2$; [FK, Lem 2.3]: a semi-induced matching
with expansion $k$ gives $f_o(G)\ge k/4$.

**The architecture** is a structural dichotomy on $L=L(G;\beta)$, the set of vertices having a
neighbour whose neighbourhood differs substantially. If $|L|$ is small, [FK, Lem 2.5] constructs
pairwise anticomplete blocks $U_i$ covering a linear mass. Each block contains a dense core
$R_i=({v_i}\cup N(v_i))\setminus L$ with a universal centre; the cores, rather than the full
blocks, are the objects with a near-clique guarantee. Otherwise matchings with expansion apply.

**Consequence — the sharp form of L1.** A mod-4 analogue needs both engines:
- *Engine 2 generalises.* For a random $D'$, $|N(v)\cap D'|\sim\mathrm{Bin}(d,\tfrac12)$, whose
  distribution mod 4 converges to uniform exponentially in $d$; so
  $\Pr[\,\cdot\equiv c\ (4)]=\tfrac14+O(2^{-\Omega(d)})$. This costs constants and needs degrees
  bounded below — acceptable in the relevant regime.
- *Engine 1 is the crux.* One needs a **Gallai theorem mod 4**: *every graph has an induced
  subgraph on $\Omega(n)$ vertices with all degrees $\equiv0\pmod 4$.*

This is the sharp reformulation: **L1 is essentially "generalise Gallai's theorem from mod 2 to
mod 4"**. That is a self-contained, classical, elementary-looking statement about a 60-year-old
theorem whose $\mathbb F_2$ proof is completely understood — a far better-defined target than
"extend [FK]". Note it is also exactly MD at $q=4$ specialised to the residue $c=0$.

**Why Gallai works, and the precise triple failure mod 4 [derived and verified].** Writing
$x=\mathbf 1_{V_1}$, the requirement "both sides all-even" is $(Ax)_v=(1+x_v)d_v$ over
$\mathbb F_2$, i.e. the *linear* system
$$(A+D)x=d,\qquad D=\mathrm{diag}(d \bmod 2).$$
Solvability follows from a clean lemma: *for $M$ symmetric over $\mathbb F_2$ with
$\delta=\mathrm{diag}(M)$, the system $Mx=\delta$ is always solvable* — because
$z^\top Mz=z^\top\delta \pmod 2$ (the cross terms $2\sum_{i<j}M_{ij}z_iz_j$ vanish), so
$Mz=0\Rightarrow z^\top\delta=0$, giving $\delta\perp\ker M$ and hence $\delta\in\mathrm{Im}\,M$.
*(Verified: solvable in 300/300 instances; the identity holds in all; the resulting partition has
both sides all-even in 60/60.)*

Over $\mathbb Z/4$ the identity acquires exactly the carry term of Identity 5.1,
$$z^\top Mz=z^\top\delta+2\,Q(z)\pmod 4,$$
*(verified, 0 failures)* — the obstruction is literally the same quadratic form $Q$ found
independently in §5. But **three** ingredients fail at once, not one: (i) the cross terms no
longer vanish; (ii) the duality step $\delta\perp\ker M\Rightarrow\delta\in\mathrm{Im}\,M$ is a
*field* fact and is invalid over the ring $\mathbb Z/4$; (iii) the constraint $x\in\{0,1\}$ is
free over $\mathbb F_2$ but a genuine restriction over $\mathbb Z/4$. Consistently, an attempt to
salvage (i) alone via isotropic subspaces of $Q$ fails: over 40 instances, $Q\equiv0$ on
$\ker M$ did **not** predict solvability (12 cases with $Q\equiv0$ and no solution).

**Important correction to the target: the partition form does not generalise.** Brute force shows
the mod-4 *partition* statement (both sides all $\equiv0$) is usually **unsolvable**. Since [FK]
only needs the *subset* form, the correct target is
> **Gallai mod 4 (subset form).** Every graph has an induced subgraph on $\Omega(n)$ vertices
> with all degrees $\equiv0\pmod4$.

which is what the data below supports. Attempting to prove a mod-4 partition analogue would be
wasted effort.

**Numerical evidence for Gallai mod 4 (subset form).** Largest induced subgraph with *all degrees $\equiv0$*
(so residue $c=0$ only, the strict analogue of Gallai's all-even statement), computed and
verified on random hosts:

| $n$ | Gallai mod 2 | Gallai mod 4 |
|-----|--------------|--------------|
| 20 | $0.77n$ | $0.47n$ |
| 26 | $0.62n$ | $0.35n$ |
| 32 | $0.56n$ | $0.28$–$0.38n$ |

The mod-2 column validates the measurement (Gallai guarantees $\ge n/2$). The mod-4 column stays
solidly linear at $\approx0.3n$ — the behaviour the engine requires. (These are verified lower
bounds; short time limits depress them, e.g. a 25 s run reported $0.16n$ at $n=32$ where 200 s
gives $0.28$–$0.38n$, so the apparent decay with $n$ is largely a solver artefact.)

### 7.4bis Multiplicity-based modulus reduction: Gallai mod 4 for blow-ups [Proved]

The five failures of §7.5 all try to extend linear algebra to $\mathbb Z/4$. The following
instead **circumvents** $\mathbb Z/4$, using graph structure to lower the modulus.

**Proposition C.** *Let $H$ be any graph and $G=H[2]$ its $2$-blow-up (each vertex replaced by
two non-adjacent copies). Then $G$ has an induced subgraph on $\ge|V(G)|/2$ vertices with all
degrees $\equiv0\pmod4$.*

*Proof.* Choose $S\subseteq V(H)$ inducing all-even degrees with $|S|\ge|V(H)|/2$ (Gallai). Let
$U=\{$both copies of $v: v\in S\}$. For $v\in U$ with class $\bar v$,
$\deg_G(v,U)=2\deg_H(\bar v,S)$, which is $\equiv0\pmod 4$ exactly because
$\deg_H(\bar v,S)$ is even. And $|U|=2|S|\ge|V(G)|/2$. $\square$
*(Verified on 12 instances; ratios $|U|/n=0.50$–$0.82$.)*

The mechanism is worth naming, because it is the only one here that survives contact with mod 4:

> **Multiplicity-based modulus reduction.** A twin class of size $2$ makes every degree even by
> construction, so the factor $2$ *absorbs one level of the modulus*: a mod-$2^{k}$ condition on
> $G$ becomes a mod-$2^{k-1}$ condition on the quotient. Iterating lands in $\mathbb F_2$, where
> linear algebra works. **No arithmetic over $\mathbb Z/4$ is required at any point.**

This aligns with [FK]'s own architecture, and suggests attacking Gallai mod 4 along the same
dichotomy:

| [FK] branch | status for mod 4 |
|---|---|
| $|L|$ small: anticomplete blocks with dense universal-centre cores | **Proposition C handles exact blow-ups**, but [FK, Lem 2.5] does not itself produce boundedly many twin classes; the dense cores require a separate mod-4 lemma |
| $|L|$ large: matchings with expansion | open |

Two bounded gaps rather than a wall: (i) prove a mod-4 lemma for the dense cores produced by
[FK, Lem 2.5]; (ii) find the mod-4 analogue of the expansion branch ([FK, Lem 2.3]), where the
random-parity trick generalises (§7.4) but the Gallai application inside it does not yet.

**Gap (i) is now sharply localised.** [FK, Lem 2.5] produces sets $U_i$ that are pairwise
disjoint **with no edges between different blocks**, cover at least $n/14$ vertices, and satisfy
$|U_i|\le39|R_i|/20$ for cores $R_i\subseteq U_i$. Hence the cores are pairwise anticomplete and
have total mass at least $10n/273$. Each $G[R_i]$ has a universal centre, and the definition of
$L$ gives the derived bound
$$
\Delta(\overline{G[R_i]})<\frac{10}{171}(|R_i|-1).
$$
The full $U_i$ need not be a near-clique: every vertex in $U_i\setminus R_i$ is nonadjacent to
the centre, and the shell may have size as large as $19|R_i|/20$.

It is therefore enough to prove that every graph $H$ of order $s$ with a universal vertex and
$\Delta(\overline H)<10(s-1)/171$ satisfies $M_4(H)\ge s/\operatorname{polylog}s$. Applying this
inside each $R_i$ and retaining the most frequent of the four output residues gives a global set
of size at least $5n/(546\operatorname{polylog}n)$. No prescribed local residue is needed.

*The earlier blow-up experiment remains evidence for a stronger, different statement.* Adding random edge flips to a
blow-up (i.e. breaking exact twinhood) degrades the ratio gracefully rather than destroying it:

| blow-up | $N$ | flips $0$ | $2$ | $5$ | $10$ |
|---|---|---|---|---|---|
| $H_8[2]$ | 16 | $0.88$ | $0.62$ | $0.56$ | $0.50$ |
| $H_{10}[2]$ | 20 | $0.80$ | $0.60$ | $0.60$ | $0.50$ |
| $H_8[3]$ | 24 | $0.79$ | $0.67$ | $0.58$ | $0.46$ |

(entries are $|U|/N$ for the largest verified all-$\equiv0\bmod4$ set). The conclusion stays
**linear** under this sampled near-twin noise. These instances do not model the exact FK cores,
which need not have a twin quotient.

### 7.4ter Gap (ii): a mod-4 mechanism for the expansion branch

[FK, Lem 2.3] handles the large-$|L|$ branch: given a semi-induced matching with parts $U,W$ and
$|N(U)\setminus(W\cup N(W))|\ge k$, one gets $f_o(G)\ge k/4$. Its two moving parts are
(a) each $u\in U_0$ owns a **private $+1$ toggle** (its matching partner, adjacent to nothing else
covered), which repairs $u$'s parity; and (b) the far side $X$ is fixed by Gallai (even inside)
plus odd degree into $U_0$.

The mod-4 translation replaces each part:
- (a) a private $+1$ toggle becomes **three private neighbours**, giving a shift in
  $\{0,1,2,3\}=\mathbb Z/4$ — exactly Lemma 7.1;
- (b) the nested Gallai call would be *circular* at mod 4 (it would need the very statement being
  proved). Taking $X_1$ **independent** removes it: internal degrees are $0\equiv0$, so the
  residue of $x$ is entirely $\deg(x,U_0)$, and one keeps the residue class
  $X_1=\{x: \deg(x,U_0)\equiv1 \ (4)\}$, of expected size $|X|/4$.

Then each $u$ is repaired by including $(1-\deg(u,X_1))\bmod4\in\{0,1,2,3\}$ of its private
neighbours, and those private neighbours themselves have degree $1\equiv1$. Every degree is
$\equiv1\pmod 4$.

**Numerical check of the mechanism** (all degrees $\equiv1\bmod4$, verified):

| $|U|$ | $|X|$ | $n$ | $|S|$ | $|S|/n$ |
|---|---|---|---|---|---|
| 4 | 12 | 28 | 16 | 0.57 |
| 6 | 20 | 44 | 20 | 0.45 |
| 8 | 28 | 60 | 28 | 0.47 |
| 10 | 40 | 80 | 36 | 0.45 |
| 12 | 60 | 108 | 44 | 0.41 |

The ratio stays bounded below, i.e. the output is **linear**.

**What this does and does not establish.** It shows the *mechanism* transfers: given the
structure, mod 4 is achievable with a linear-sized output, and the circularity is avoidable. It
does **not** show a general graph contains the structure. In [FK] that is the content of the main
proof — large $|L|$ forces a semi-induced matching with expansion. The mod-4 requirement is
stronger: three $U$-private neighbours per $u$ rather than one. (Note "private" is relative to
$U$, not degree-1 in $G$, so it is not excluded in Ramsey-type hosts; the model above used literal
pendants only for cleanliness.) **Establishing that large $|L|$ forces a 3-private-neighbour
system with expansion is the remaining step of gap (ii).**

**A dichotomy that supplies the structure.** [FK]'s Theorem 3 grows the matching by a process:
$X_i=N(U_i)\setminus(W_i\cup N(W_i))$, $V_i=V\setminus N(U_i\cup W_i)$, run while $|V_i|\ge n/2$,
maintaining $|X_i|\ge|V\setminus V_i|/40$, with three exits ($|X_i|$ large $\to$ Lem 2.3; many
isolated vertices $\to$ Lem 2.2; $|L|$ small $\to$ Lem 2.5). Crucially $V_i$ vertices have **no**
neighbours among covered vertices, so to grow a *$3$-star* at $u\in V_i$ it suffices that
$N(u)\cap V_i$ contain **three pairwise non-adjacent** vertices — then each of the three has $u$
as its only covered neighbour, exactly the private-toggle hypothesis of Lemma 7.1.

So either some $u$ has three independent neighbours — and the $3$-star process runs — or
$\alpha(G[N(u)])\le2$ for every $u$. In the latter case $\overline{G[N(u)]}$ is triangle-free, so
by Ramsey $\omega(G[N(u)])=\Omega(\sqrt{d(u)})$, giving a clique of order $\Omega(\sqrt{\Delta})$;
and **cliques settle mod 4 for free**: a clique of order $k$ has all degrees $k-1$, so keeping
$k\equiv1\pmod4$ vertices gives all degrees $\equiv0\pmod4$.

*Measured:* the structure is not merely present but abundant — in $G(30,\frac12)$, $G(40,\frac12)$,
$G(30,0.8)$ and Paley$(29)$, Paley$(37)$, **every** vertex has three independent neighbours.

**But the bookkeeping reveals a genuine extra requirement, not just constants.** Running the
process with $3$-stars, the far side $X=N(U)\setminus(W\cup N(W))$ must now escape *three*
neighbourhoods instead of one. Measured on random hosts (one step, $u$ of maximum degree with
three independent neighbours):

| $n$ | $p$ | $d(u)$ | $|X|$, 1 mate | $|X|$, 3 mates |
|---|---|---|---|---|
| 40 | 0.35 | 20 | 9 | **1** |
| 40 | 0.5 | 24 | 13 | **1** |
| 100 | 0.35 | 45 | 27 | 14 |
| 100 | 0.5 | 62 | 33 | 12 |

For a binomial host the expectation is $d(u)(1-p)^3$ — a constant fraction, so no collapse, and
constant losses are irrelevant to linearity. The instances with $|X|=1$ show the risk, however:
nothing prevents three independent neighbours from *jointly* covering $N(u)$.

So gap (ii) needs one thing beyond arithmetic: a **joint-witness selection rule**. [FK] secures the
single-mate case by taking the edge $uv$ that witnesses $v\in L$, i.e.
$|N(u)\setminus N(v)|\ge\beta|N(u)\cup N(v)|$; the $3$-star version needs three independent mates
$w_1,w_2,w_3$ with
$$\Bigl|N(u)\setminus\bigl(N(w_1)\cup N(w_2)\cup N(w_3)\bigr)\Bigr|\;\ge\;\beta'\,d(u).$$
Whether large $|L|$ forces such a triple is the open point — a sharper and more tractable question
than L1 itself, but a genuine one rather than bookkeeping.

**Two facts about the joint witness.**

*Unconditionally the escape set is non-empty.* If $w_1,w_2,w_3\in N(u)$ are pairwise
non-adjacent then $w_i\notin N(w_i)$ and $w_i\notin N(w_j)$ for $j\ne i$, so
$\{w_1,w_2,w_3\}\subseteq N(u)\setminus\bigl(N(w_1)\cup N(w_2)\cup N(w_3)\bigr)$: the mates
themselves escape, giving escape $\ge3$ always. That is not proportional, but it rules out
degeneracy.

*Numerically the escape is a constant fraction, for every vertex.* Taking for each $u$ the best
independent triple in $N(u)$ and recording
$|N(u)\setminus\bigcup_i N(w_i)|/d(u)$, the **minimum over all $u$** is:

| host | $G(50,0.2)$ | $G(50,0.35)$ | $G(50,0.5)$ | $G(80,0.5)$ | $G(50,0.7)$ | Paley(37) | Paley(41) |
|---|---|---|---|---|---|---|---|
| min escape | 0.636 | 0.438 | 0.318 | 0.294 | 0.150 | 0.278 | 0.250 |

So $\beta'\approx0.15$ holds across densities and, notably, on Paley graphs — the pseudorandom,
Ramsey-like hosts that are the relevant regime. The fraction shrinks with density, as expected,
but density is precisely where $\alpha(G[N(u)])\le2$ takes over and the clique branch applies.
This is evidence, not proof, that the last link holds.

**The joint witness cannot hold unconditionally — and the exception is exactly the clique branch.**
Restated inside the neighbourhood, with $H=G[N(u)]$ on $d$ vertices, one needs three independent
vertices of $H$ whose $H$-neighbourhoods leave $\ge\beta' d$ uncovered. Take
$H=\overline{T}$, the complement of a triangle factor ($d/3$ disjoint triangles). The only
independent triples of $H$ are the triangles of $T$, and each covers all but its own three
vertices, so the escape is exactly $3$:

| $d$ | 9 | 15 | 24 | 30 | 36 |
|---|---|---|---|---|---|
| max escape / $d$ | 0.333 | 0.200 | 0.125 | 0.100 | 0.083 |
| $=3/d$ | ✓ | ✓ | ✓ | ✓ | ✓ |
| $\omega(H)/d$ | 0.333 | 0.333 | 0.333 | 0.333 | 0.333 |

The escape ratio tends to $0$, so no unconditional proportional bound is possible. But
$\omega(H)=d/3$ throughout: the family that defeats the joint witness is precisely one carrying a
**proportional clique**, which settles mod 4 for free. So the correct statement is a dichotomy:

> **Conjecture JW (joint witness).** There are constants $\beta',\gamma>0$ such that for every
> graph $H$, either some independent triple of $H$ leaves $\ge\beta'|V(H)|$ vertices uncovered, or
> $\omega(H)\ge\gamma|V(H)|$.

Verified on complements of triangle factors and of $K_4$-factors, and on random hosts.

**However, JW in that universal form is false, and the failure mode identifies the correct
statement.** Let $T$ be triangle-free and $H=\overline T$. Then $\alpha(H)=\omega(T)=2$, so $H$ has
**no independent triple at all** and the first branch is vacuous; and $\omega(H)=\alpha(T)$, which
for an optimal triangle-free $T$ is only $\Theta(\sqrt{d\log d})=o(d)$ (Ramsey $R(3,t)$), so the
second branch fails too. *(Verified on $H=\overline{\text{Petersen}}$: $d=10$, $\alpha(H)=2$, no
independent triple, $\omega(H)=4$.)*

But this family cannot occur in the regime that matters. If $\alpha(H)\le2$ then $\overline H$ is
triangle-free, so $\omega(H)=\alpha(\overline H)=\Omega(\sqrt{d\log d})$ — a clique of order
$\Omega(\sqrt{d\log d})$ inside $N(u)$, hence in $G$. In a $C$-Ramsey host $\omega(G)=O(\log n)$,
so $\sqrt{d\log d}=O(\log n)$ forces $d=O(\log^2 n)$: **only low-degree vertices can have
$\alpha(G[N(u)])\le2$.** Equivalently, in a Ramsey host every vertex of degree $\ge\mathrm{polylog}$
does have independent triples in its neighbourhood. *(Verified: $\omega(H)/\sqrt d=0.89,1.26,1.73$
on $\overline{C_5}$, $\overline{\text{Petersen}}$, $\overline{\text{matching}}$.)*

> **Conjecture JW$'$ (corrected form — the single remaining open link).** There is $\beta'>0$
> such that every graph $H$ on $d$ vertices with $\omega(H)\le\sqrt d$ has an independent triple
> $w_1,w_2,w_3$ with
> $$\bigl|V(H)\setminus(N(w_1)\cup N(w_2)\cup N(w_3))\bigr|\;\ge\;\beta' d .$$

The hypothesis $\omega(H)\le\sqrt d$ excludes exactly the counterexample family (which needs
$\omega\ge c\sqrt{d\log d}$) and is satisfied automatically in the Ramsey regime where #82 lives.
Measured escape in that regime: $0.231$, $0.176$ on Paley$(13)$, Paley$(17)$ and $0.375$, $0.450$
on $G(16,\frac12)$, $G(20,\frac12)$.

**A second counterexample sharpens it further, and gives the final form.** In the complement
$K=\overline H$ the quantity is transparent: three independent vertices of $H$ form a *triangle* of
$K$, and the escape set is their set of **common neighbours in $K$**. Now take $H$ to be the Turán
graph, complete multipartite with $p$ parts of size $d/p$: then $\omega(H)=p$ is small — even
$p=\log d$, the Ramsey range — while the independent triples all lie inside a single part, so the
escape is exactly $d/p-3$. *(Verified: escape $\cdot\,p = 1.00$ on the nose for
$(d,p)=(30,3),(40,5),(60,6),(80,8)$.)* Hence escape$/d\to0$ and JW$'$ fails.

But $\alpha(H)=d/p$ there is enormous, and for $H=G[N(u)]$ inside a $C$-Ramsey host one has
$\alpha(H)\le\alpha(G)=O(\log n)$. So this family is not realizable either. What both
counterexamples show is that **$H$ must be assumed Ramsey on *both* sides** — which is exactly what
$H=G[N(u)]$ inherits from a Ramsey $G$:

> **Conjecture JW$''$ (final form — the single remaining open link).** There is $\beta'>0$ such
> that every graph $H$ on $d$ vertices with $\max\bigl(\alpha(H),\omega(H)\bigr)\le d^{o(1)}$ has an
> independent triple $w_1,w_2,w_3$ with
> $$\bigl|V(H)\setminus(N(w_1)\cup N(w_2)\cup N(w_3))\bigr|\;\ge\;\beta' d .$$

The two-sided hypothesis excludes both counterexample families (complement-of-triangle-free needs
$\omega\gtrsim\sqrt{d\log d}$; Turán multipartite needs $\alpha=d/p$) and holds automatically for
$G[N(u)]$ when $G$ is $C$-Ramsey.

**The constant has a predicted value.** In a random-like $H$ a vertex avoids all three
neighbourhoods with probability $(1/2)^3=1/8$, so $\beta'=1/8$ is the natural target; taking the
best triple should exceed it. Measured escape, with $\alpha,\omega$ both $O(\log d)$:

| $H$ | Paley(13) | Paley(17) | Paley(29) | Paley(37) | Paley(41) | Paley(53) |
|---|---|---|---|---|---|---|
| escape$/d$ | 0.231 | 0.176 | 0.172 | 0.189 | 0.171 | **0.170** |

The ratio **stabilises near $0.17$ rather than decaying**, comfortably above the predicted $0.125$;
random hosts $G(d,\frac12)$ give $0.500,0.433,0.325$ for $d=20,30,40$, descending toward the same
constant from above.

Note what JW$''$ is *not* about: it mentions neither $F$, nor $M_q$, nor mod-4 arithmetic, nor #82.
It is a statement about independent triples in a Ramsey graph — **markedly more elementary than
anything upstream of it in the chain**, with a predicted constant and no numerical evidence against
it.

### 7.6 A proof strategy for JW$''$: averaging reduces it to a $K_4$ count

Work in $K=\overline H$, where the escape set of an independent triple of $H$ is the common
neighbourhood in $K$ of the corresponding triangle. Counting pairs (triangle, common neighbour) —
each $K_4$ contributes exactly four — gives the identity
$$\sum_{\text{triangles } xyz \text{ of } K}\bigl|N(x)\cap N(y)\cap N(z)\bigr| \;=\; 4\,K_4(K),$$
hence the **average** common neighbourhood over triangles is $4K_4(K)/T_3(K)$, and some triangle
attains at least the average. Since trivially $T_3(K)\le d^3/6$:
$$\boxed{\;K_4(K)=\Omega(d^4)\ \Longrightarrow\ \text{some triangle has } \Omega(d) \text{ common neighbours}\ \Longrightarrow\ \text{JW}''.\;}$$

So JW$''$ reduces to a **counting statement**: does a Ramsey graph $K$ (i.e. $\alpha(K),\omega(K)\le
d^{o(1)}$) contain $\Omega(d^4)$ copies of $K_4$? This is squarely a **Ramsey–Turán** question, a
developed area: graphs with small independence number and density above the Ramsey–Turán threshold
are forced to contain $K_4$, and supersaturation upgrades one copy to many. Note plain density does
*not* suffice — the Turán density of $K_4$ is $2/3$ — which is exactly why the small-$\alpha$
hypothesis is doing the work.

**Numerical check of the averaging bound** (it is a guaranteed lower bound on the max escape):

| $H$ | $d$ | $T_3(K)$ | $K_4(K)$ | $4K_4/T_3$ | $/d$ | measured max escape$/d$ |
|---|---|---|---|---|---|---|
| Paley(29) | 29 | 406 | 203 | 2.00 | 0.069 | 0.172 |
| Paley(37) | 37 | 888 | 555 | 2.50 | 0.068 | 0.189 |
| $G(20,\frac12)$ | 20 | 104 | 45 | 1.73 | 0.087 | 0.400 |
| $G(30,\frac12)$ | 30 | 500 | 425 | 3.40 | 0.113 | 0.333 |

The bound stabilises at $\approx0.07d$, comfortably $\Omega(d)$ and (as expected for a bound) below
the actual escape. The $K_4$ density is itself stable, $K_4(K)/d^4\approx3\cdot10^{-4}$, consistent
with $K_4=\Omega(d^4)$. (For Paley(13), Paley(17) the bound is vacuous because $\omega(K)=3$ leaves
no $K_4$ at all — a small-$d$ artefact: in the Ramsey regime $\omega(K)=\alpha(H)\to\infty$.)

### 7.7 The $K_4$ count closes, via classical Ramsey numbers [Derivation]

The required $K_4$ count does not need Ramsey–Turán machinery — plain Ramsey numbers suffice.

**Step 1.** If $K$ is $K_4$-free with $\alpha(K)\le s$, then by definition of the Ramsey number
$d<R(4,s+1)$. Since $R(4,t)=O(t^3)$, this gives $d=O(s^3)$, i.e. $s=\Omega(d^{1/3})$.

**Step 2.** Hence a host with $\alpha(K)\le d^{o(1)}\ll d^{1/3}$ **cannot be $K_4$-free**. More: since
$\alpha$ is monotone under taking subsets, *every* subset of size $m\ge R(4,s+1)=O(s^3)=d^{o(1)}$
already contains a $K_4$.

**Step 3 (counting).** Each $K_4$ lies in exactly $\binom{d-4}{m-4}$ subsets of size $m$, and every
such subset contains at least one, so
$$K_4(K)\;\ge\;\frac{\binom{d}{m}}{\binom{d-4}{m-4}}\;=\;\frac{d(d-1)(d-2)(d-3)}{m(m-1)(m-2)(m-3)}\;\approx\;\Bigl(\frac dm\Bigr)^{4}\;=\;d^{4-o(1)} .$$

**Step 4 (averaging, §7.6).** Therefore some triangle of $K$ has at least
$4K_4(K)/T_3(K)\ge 4d^{4-o(1)}/(d^3/6)=d^{1-o(1)}$ common neighbours:
$$\textbf{escape}\;\ge\;d^{1-o(1)}.$$

*(Consistency check: all $K_4$-free graphs tested have $\alpha$ far above $d^{1/3}$ —
$\alpha/d^{1/3}=1.75,2.77,2.29,3.22$ for triangle factors $t=4,8$ and Turán $T(18,3),T(30,3)$.)*

So JW$''$ holds in the slightly weakened form escape $\ge d^{1-o(1)}$ rather than $\beta'd$ — and
**that weakening is affordable**: by the threshold analysis of §8ter(f) the programme tolerates
losses far larger than $n^{o(1)}$ (anything sub-exponential in $q$ suffices), so an $n^{o(1)}$ factor
does not endanger the polynomial conclusion. The numerics are consistent with the stronger constant
form as well ($\approx0.17$ on Paley), but only $d^{1-o(1)}$ is *derived*.

**Status of the chain — what is closed and what is not.** With §7.7 the last *conjectural* link is
discharged: JW$''$ (weakened) is a consequence of classical Ramsey bounds plus the averaging
identity. The chain is nevertheless **not** a proof of #82. What remains is written-out
verification, not new ideas:
1. **Gap (i) — a genuine gap, not bookkeeping (corrected).** The primary-source extraction of
   [FK, Lem 2.5] gives anticomplete blocks $U_i$ and dense cores $R_i$, not near-twin clusters.
   The cores have universal centres, total mass at least $10n/273$, and
   $\Delta(\overline{G[R_i]})<10(|R_i|-1)/171$. Two earlier attempts on the broader
   near-clique model and why they do not close this core lemma are:
   - *Discard the defective pairs.* With exact twins every chosen pair contributes $0$ or $2$ to each
     degree; a near-twin pair can contribute $1$, and writing
     $\deg_U(v)=2e_v+t_v$ the defect $t_v$ must be controlled. Each noise edge spoils $O(1)$ pairs
     (measured: $\approx1$–$2$ spoiled pairs per flip), so discarding costs $O(\text{noise})$ — fine
     for $O(1)$ noise, but fixed positive defect density can spoil linearly many pairs, so the
     discard can cost linear mass. **Fails.**
   - *Use a clique inside the core.* A graph whose complement has fixed positive maximum-degree
     ratio need not contain a proportional clique, even though a clique of order
     $k\equiv1\ (4)$ would settle mod 4. In the broader synthetic family, the measured ratios were
     $\omega/s=0.60,0.50,0.35,0.21$ for $s=20,40,80,160$ at $10\%$ missing — decaying.
     So this yields $o(s)$ in that family. **Fails.**

   A sufficient replacement is now exact: every graph $H$ with a universal vertex and
   $\Delta(\overline H)<10(|H|-1)/171$ should satisfy
   $M_4(H)\ge |H|/\operatorname{polylog}|H|$. The direct mod-4 analogue of [FK, Lem 2.1]
   ($f_o(G)\ge\Delta(G)/2$) remains circular because its proof applies **Gallai to a
   neighbourhood**. This is the most serious gap in the programme.

   *Historical tests on the broader synthetic family.* (a) Discarding defective pairs fails when
   the synthetic noise is proportional. (b) Extracting a clique from the near-clique family fails:
   a near-clique missing a fixed fraction can have $\omega/s\to0$ (measured $0.21$ at $s=160$).
   (c) Passing to the synthetic complement, whose cap was $0.15s$, and taking an independent set
   fails because that yields only $O(1)$ vertices. (d) Hoping the branch is vacuous in the Ramsey
   regime fails: it does activate. Concretely $|L(G;1/20)|/n=0$ for $K_{30}$ while it is $1$ for
   $K_{12}$ and for the Paley and binomial hosts tested. For exact cliques the construction keeping
   $k\equiv1\pmod4$ vertices does give a constant fraction (measured $0.62$--$1.00$). These tests do
   not settle the corrected FK core lemma above.
2. **Gap (ii) bookkeeping.** [FK]'s process must be rerun with $3$-stars, checking the invariant
   $|X_i|\ge c|V\setminus V_i|$ survives when each step consumes four vertices and the escape is
   $d^{1-o(1)}$ rather than proportional.
3. **The induction beyond $q=4$.** L1 gives mod-2 $\to$ mod-4; MD needs every level, i.e. the same
   argument iterated up the $2$-adic tower with the losses controlled. *(The accumulation is
   computed in §7.8 below; the per-level construction is what remains to be written.)*

**Revised assessment.** Item 3 is done (§7.8). Item 2 is plausibly bookkeeping: the mechanism is
verified and the structure is now derived (§7.7), leaving the invariant recomputation. Item 1 is
**not** bookkeeping — it carries an unresolved circularity (a mod-4 analogue of [FK, Lem 2.1] would
itself require Gallai mod 4). So the programme has one genuine conceptual gap remaining, in the
small-$|L|$ branch, and an earlier draft of this note understated it.

### 7.8 Accumulation up the tower: the losses are affordable, but only just

Two losses occur per level $2^k\to2^{k+1}$:
- **Residue selection.** A degree already $\equiv c \pmod{2^k}$ is one of two values mod $2^{k+1}$
  ($c$ or $c+2^k$), so keeping the right class costs a factor $2$ — *independent of $k$*.
- **Escape.** In a $C$-Ramsey host $\alpha(G)=O(\log n)$, so in §7.7 one has $s=O(\log n)$ and
  $m=R(4,s{+}1)=O(\log^3 n)$, giving $K_4\ge(d/m)^4$ and
  $$\text{escape}\;\ge\;\frac{4K_4}{T_3}\;\ge\;\frac{c\,d}{\log^{12} n}.$$
  So the loss is **polylogarithmic in $n$**, not $d^{o(1)}$ in a vague sense.

Write $L=2c^{-1}\log^{12}n$ for the per-level factor. Then $M_q\ge n/L^{\log_2 q}$, and the crossover
$M_q=q$ gives
$$\log q^\*=\frac{\log n}{1+\log_2 L}=\Theta\!\Bigl(\frac{\log n}{\log\log n}\Bigr),
\qquad\text{i.e.}\qquad q^\*=n^{\Theta(1/\log\log n)} .$$
Since $\log q^\*/\log\log n=\Theta\bigl(\log n/(\log\log n)^2\bigr)\to\infty$, we get
$q^\*/\log n\to\infty$: **the conjecture would follow, with the quasi-polynomial bound
$f(n)\ge n^{\Theta(1/\log\log n)}$** — far short of the $\sqrt n$ of sharp MD, but far beyond
$\log n$.

**Where the threshold actually lies.** Evaluating $\log q^\*=\log n/(1+\log_2 L)$ for different
per-level losses:

| per-level loss $L$ | $1+\log_2L$ | $\log q^\*$ | verdict |
|---|---|---|---|
| $\log^a n$ (polylog) | $O(\log\log n)$ | $\Theta(\log n/\log\log n)$ | **wins**: $q^\*=n^{\Theta(1/\log\log n)}$ |
| $2^{(\log n)^b},\ b<1$ | $\Theta((\log n)^b)$ | $\Theta((\log n)^{1-b})$ | wins for $b<1$ |
| $n^{\varepsilon}$ | $\Theta(\varepsilon\log n)$ | $\Theta(1/\varepsilon)=O(1)$ | **loses**: $q^\*=O(1)$ |

So the real threshold is a *quasi-polynomial* per-level loss, and the Ramsey derivation lands
comfortably on the good side — but a loss of $n^{\varepsilon}$ for any fixed $\varepsilon>0$ would
destroy the argument entirely. This is the sharpest quantitative constraint in the programme, and it
is why §7.7 needed $m=O(\log^3 n)$ rather than a generic $d^{o(1)}$.

**Quantitative caveat.** The conclusion is asymptotic with an enormous threshold: with
$L=2\log^{12}n$ the ratio $q^\*/\log n$ only exceeds $1$ around $n\approx10^{320}$ (values
$0.043,0.034,0.040,0.093,0.77,66$ for $n=10^{20},\dots,10^{640}$). Legitimate for a conjecture about
limits, but of no numerical content.

### 7.4quater Route 5: the gap localises to the second bit of the defect count

Inside the earlier paired near-clique model, pair up `U` into `P_1,...,P_m` and choose a subset `S` of pairs. For a
surviving vertex `v` set `e_v = #{j in S : v sees both}` and `t_v = #{j in S : v sees exactly one}`
(the defect). Then `deg_U(v) = 2e_v + t_v`, so
$$\deg_U(v)\equiv0\ (4)\iff t_v\equiv0\ (2)\ \wedge\ e_v+t_v/2\equiv0\ (2).$$
*(Decomposition verified on 2688 vertices.)*

Crucially **both `e_v` and `t_v` are linear forms in `1_S` over F₂** — their coefficients depend
only on the graph, not on `S` (verified). Hence:
- the first condition, `t_v` even, is **linear** over F₂ — Gallai territory;
- the second needs `t_v/2 mod 2`, the **second bit of the defect count**, which by Identity 5.1
  is $\binom{t_v}{2}\bmod2$ — **quadratic** in `1_S`.

So route 5 does not close the gap but pins it down: *the entire mod-4 difficulty of the small-|L|
branch sits in the second bit of the defect count*, now over `m = s/2` variables (pairs) rather
than `s`. Were the pairs choosable with `t_v = 0` exactly (not merely even), condition two would be
linear and the branch would close.

### 7.4quinquies Earlier broad-family tests are inconclusive for the FK core lemma

It matters whether the small-$|L|$ conclusion holds at all. Three successive experiments were run
on synthetic near-cliques with complement-degree cap $0.15s$. The source audit above shows that
this is a broader family than the actual cores of [FK, Lem 2.5]: the FK cores have a universal
centre and cap $10(s-1)/171$. Thus the experiments remain stress tests for a stronger statement,
but the core question is *not settled* at accessible sizes.

| version | construction | result | why it does not settle the question |
|---|---|---|---|
| v1 | complement filled to a uniform cap | ratios $0.34$–$1.00$ | complement came out near-**regular**, making the host near-regular and mod 4 trivial (one instance returned $1.000$) |
| v2 | complement degrees uniform in $[0,\text{cap}]$ | $0.34$–$0.65$ | a $1/\text{cap}$ fraction of vertices had complement-degree $0$; those form a **clique**, and a clique of order $k\equiv1\pmod4$ settles mod 4 for free |
| v3/v4 | complement degrees in $[1,\text{cap}]$, cap scaled to $0.15s$ | $|U|\approx\omega$ at the larger sizes ($s{=}32$: $|U|=14$ vs clique $13$; $s{=}44$: $22$ vs $21$) | at these $s$ the complement max degree is only $3$–$5$ in absolute terms, so $\alpha(\overline{U})$ is still large and **the clique explains the whole answer** |

For that broader family, the decisive regime is $s$ large enough that $\Delta_{\overline U}=0.15s$ is large *in absolute
terms*; then $\alpha(\overline U)\approx1/0.15\approx6.7$ is **constant**, so cliques give only
$O(1)$. If $|U|\approx\omega$ persists there, then $|U|=O(1)$ and **the branch fails** — which
would put MD itself in question. Reaching that regime needs $s\gtrsim100$ with exact $M_4$, i.e.
Gurobi-scale computation; CBC does not get there.

**So the earlier claim in this note that "the branch is true, the gap is only one of proof" was
premature and is withdrawn.** What is established is only that the broad-family tests at reachable
sizes are dominated by the clique term. A faithful test must impose the universal centre and the
smaller cap $10(s-1)/171$.

### 7.5 Approaches ruled out by explicit test [negative results]

Four natural routes were attempted and each fails for an identified, *measured* reason. Recording
them should save duplicated effort.

1. **Work over $\mathbb F_p$, $p$ prime (a field), instead of $\mathbb Z/4$.** Fails: the
   indicator vector must lie in $\{0,1\}$, which is *free* over $\mathbb F_2$ but a genuine
   constraint in $\mathbb F_p$ for $p>2$; linear algebra returns solutions in all of $\mathbb F_p$.
2. **Read the carry as a hypergraph degree and invoke a hypergraph [FK].** Fails: circular
   (§7.2).
3. **Kill the self-reference with a global surrogate**, e.g. $(A+I)x=0$ over $\mathbb F_2$
   together with $Q_v(x)=0$ for all $v$. Fails badly: exhaustive enumeration over 14 random
   graphs found **no non-zero solution at all**; moreover $\ker_{\mathbb F_2}(A+I)$ is trivial
   for $\approx44\%$ of random graphs, so this surrogate cannot even reproduce the $q=2$ theorem.
4. **Greedy iterative deletion** (repeatedly delete a vertex whose current degree is
   $\not\equiv c$). Fails: the surviving set collapses to size $O(1)$ — measured means
   $2.0,1.5,1.5,1.2$ for $n=40,80,160,320$ at $q=2$ — off by a factor $n$ from the truth, so it
   cannot be the mechanism even for parity.

## 9. Limitations

The reformulation does not reduce the difficulty of #82: proving $q^\*=\omega(\log n)$ is
equivalent to the conjecture. What is genuinely gained is (a) a **proved, structure-free base**
($M_2=\Omega(n)$), (b) an **explicit algebraic form of the obstruction** (the carry is an
$\mathbb F_2$ quadratic form), (c) a **single localized open lemma** (L1a) with a **named tool**
(quadratic anticoncentration). The hard case
(sparse Ramsey hosts) remains open; the dense/random case is essentially [FHK].

## References
- [DM] P. W. Dyson, B. D. McKay. *Ramsey numbers for regular induced subgraphs.* arXiv:2604.08215v2 (2026).
- [AKS] Alon, Krivelevich, Sudakov. *Large nearly regular induced subgraphs.* SIAM J. Discrete Math. 22 (2008). arXiv:0710.2106.
- [FK] Ferber, Krivelevich. *Every graph contains a linearly sized induced subgraph with all degrees odd.* Adv. Math. (2021). arXiv:2009.05495.
- [FHK] Ferber, Hardiman, Krivelevich. *On subgraphs with degrees of prescribed residues in the random graph.* Random Structures Algorithms (2023). arXiv:2107.06977.
- [KS] Kwan, Sauermann. *(quadratic Littlewood–Offord / anticoncentration.)* arXiv:2312.13826.
- [RHdQ] Ramos, Barros Hulak, de Queiroz. *Pair-Trace Absorption Certificates for Regular Induced Subgraphs.* (2026) arXiv:2604.23882.
- [Data] Dyson–McKay regular-induced-subgraph samples; erdosproblems.com/82.
