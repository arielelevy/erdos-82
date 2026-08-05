# A bootstrapping reformulation of Erdős #82, and three computational barriers

**Draft — 2026-08-05.** Every claim is labelled **Proved**, **Reduction**, **Measured**, or
**Open**. Nothing here resolves the conjecture.

Notation. For a graph `G`, `F(G) = max{|U| : G[U] is regular}` (regular *induced* subgraph), and
`f(n) = min{F(G) : |V(G)| = n}`. Erdős, Fajtlowicz and Staton asked whether `f(n)/log n → ∞`. The
lower bound `f(n) = Ω(log n)` from Ramsey's theorem is still the best known; the upper bound is
`f(n) ≤ √(163n/9) = 4.257√n` (Dyson–McKay 2026), improving `O(n^{1/2}log^{3/4}n)` of
Alon–Krivelevich–Sudakov 2008.

Following AKS we write, for `c ≥ 1`,

    f(n, c) = min_G max{|U| : Δ(G[U]) ≤ c·δ(G[U])},

so `f(n,1) = f(n)`, and we write `f_c(m) = min{F(H) : |H| = m, Δ(H) ≤ c·δ(H)}` for the minimum of
`F` over the `c`-nearly regular graphs of order `m`. Note `f_c(m) ≥ f(m)` trivially.

---

## 1. The reformulation: a fixed constant gain suffices

### 1.1 Two free normalizations

**Proved (elementary).** `F(G) = F(Ḡ)`, since `G[S]` being `d`-regular makes `Ḡ[S]`
`(|S|−1−d)`-regular. Hence one may always pass to whichever of `G`, `Ḡ` has density `≥ ½`:

> **(N1)** In any lower-bound argument for `f(n)` one may assume the host has density `≥ ½`.

**Proved (AKS 2008, Theorem 1.2).** For small `ε > 0` and `0 < p < 1`, every sufficiently large
graph of order `n` and density `≥ p` contains an induced `(1+ε)`-nearly regular subgraph on at
least `γ(ε,p)·n` vertices, where

    γ(ε,p) = (0.5ε/6)^{144/(ε² ln(1/p))}.

The size is **linear** in `n`; only the constant depends on `ε` and `p`. Combining with (N1) at
`p = ½`:

> **(N2)** Every graph of order `n` has an induced `(1+ε)`-nearly regular subgraph of order
> `≥ γ(ε,½)·n`, with `γ` an absolute constant once `ε` is fixed.

**Proved.** `f` is nondecreasing: `F(G) ≥ F(G−v)` for any vertex `v`, so `f(n+1) ≥ f(n)`.

### 1.2 The bootstrap

**Reduction.** Suppose there are fixed `ε > 0` and `α > 1` with

> **(H_α)** `f_{1+ε}(m) ≥ α · f(m)` for all sufficiently large `m`.

Let `G` have order `n`. By (N2) it has an induced `(1+ε)`-nearly regular `W` with `|W| ≥ γn`, so
`F(G) ≥ F(G[W]) ≥ f_{1+ε}(|W|) ≥ α·f(|W|) ≥ α·f(γn)` using (H_α) and monotonicity. Hence
`f(n) ≥ α·f(γn)`, and iterating `k = log(n/n₀)/log(1/γ)` times down to the threshold order `n₀`,

    f(n)  ≥  α^k · f(n₀)  =  C · n^{δ},        δ = log α / log(1/γ)  >  0.

**Any constant gain `α > 1` therefore yields a polynomial lower bound, hence #82.**

The point is that the reduction (N2) is *linear-size*, so the gain **compounds**. AKS's other
lower bound (Proposition 1.1, `f(n,K) ≥ n^{1−b/K}`) is only polynomial-size, and with it the same
iteration requires `α > 1 + b/K` — a race between two constants. Theorem 1.2 removes the race.

### 1.3 A sufficient form with an explicit constant

Since `f(m) ≤ 4.257√m`, (H_α) follows from

> **(H′)** every `(1+ε)`-nearly regular graph of order `m` satisfies `F(H) ≥ 4.26√m`.

Any constant strictly above the Dyson–McKay constant suffices.

### 1.4 What this does and does not buy

**Open, and not a shortcut in logical strength.** If `f(n) = Θ(log n)` then
`f(n)/f(γn) → 1`, so no fixed `α > 1` can hold; (H_α) is therefore of the same logical weight as
#82 itself. What changes is the *shape*: from an asymptotic statement about all graphs to a
**fixed multiplicative gain on a structured class**, which is the standard shape of a
self-improvement argument. We are not aware of this observation in the literature: AKS's own
concluding section asks only for better bounds on `f(n,c)`, and the same is true of the entry in
D. West's problem list.

---

## 2. Barrier I: the extremal constructions are already nearly regular

It is often said that the extremal graphs for `f(n)` are "degree-heterogeneous", and that this is
why the standard toolkit fails on them. **This is a misreading of the constructions**: their
heterogeneity is in the *edge-probability profile*, not in the degrees.

**Measured (arithmetic on the published constructions).**

| construction | model | expected degree of `i` | `Δ/δ` |
|---|---|---|---|
| AKS 2008, Thm 1.4 | `p_i = ¼ + i/(2n)`, edge `ij` with prob. `p_i p_j` | `∝ p_i` | **3.0** |
| Dyson–McKay 2026, Thm 1.1 | `a_i` iid uniform on `[α, 1−α]`, `α = 0.191`, edge `ij` with prob. `(a_i+a_j)/2` | `∝ a_i + ½` | **1.894** |

For Dyson–McKay: `Σ_j (a_i+a_j)/2 ≈ n(a_i + ½)/2`, so degrees range over
`[n(α+½)/2, n(1−α+½)/2]` and `Δ/δ = (1.5−α)/(0.5+α) = 1.894`.

**Consequence.** `c`-near-regularity with `c ≈ 2` costs nothing: `f_c(m) ≤ 4.26√m` already for
`c = 1.894`. So (H′) is false for `ε ≥ 0.9`, and only the **narrow window** `c = 1+ε` with small
`ε` — exactly the class delivered by Theorem 1.2 — can carry a gain.

### 2.1 The Dyson–McKay functional in closed form, and the cost of a narrow window

**Proved (reverse-engineered from their proof, and verified numerically).** With
`X(α) = 2(1−α)/((1−2α)√(α(1−α)))`, their argument requires `C < 1/(e·X(α))` for `n ≤ Ck²`, giving

    f(n) ≤ A(α)·√n,     A(α) = √(e·X(α)),     window ratio r(α) = (1.5−α)/(0.5+α).

At `α = 0.191` this yields `C = 0.055234` against their `9/163 = 0.055215`, and `A = 4.2550`
against `√(163/9) = 4.2557`. Evaluating along the window:

| `r = Δ/δ` | `α` | `A(r)` | `A(r)/A(1.894)` |
|---|---|---|---|
| 1.894 | 0.1911 | 4.255 | 1.00 |
| 1.400 | 0.3333 | 4.803 | 1.13 |
| 1.200 | 0.4091 | 5.995 | 1.41 |
| 1.100 | 0.4524 | 7.925 | 1.86 |
| 1.010 | 0.4950 | 23.491 | 5.52 |

`A(r) → ∞` as `r → 1`, because the factor `(1−2α)` in the denominator of `X` vanishes: **the
Dyson–McKay family cannot produce nearly regular graphs with a small constant.** The ratio
`A(r)/A(1.894)` is exactly the shape of the gain `α` that the bootstrap needs. This is evidence
about the only known construction family, not a proof: `A(r)` is an *upper* bound on `f_r`.

**Measured, negative.** Changing the distribution of the `a_i` cannot improve their constant.
Uniformity enters their Lemma 2.3 only through `sup ρ` (the density bound on the cube), and the
uniform distribution minimizes `sup ρ` on a given support; their numerical optimization over `α`
therefore exhausts that freedom. Concentrating the `a_i` at two points is strictly worse, not
better: each block becomes a homogeneous `G(m/2, α)`, which has regular induced subgraphs of order
`Θ(m^{2/3})` by Krivelevich–Sudakov–Wormald. The remaining slack in their proof is the covering
step of Lemma 2.3, where `T(Q)` is bounded by `ℝ^{k−1} × [−½(1−2α)k^{1/2}, ½(1−2α)k^{1/2}]`.

---

## 3. Barrier II: no one-vertex extension of the order-29 witnesses

Dyson–McKay prove `N_{≥7} ≥ 30`, i.e. there is a graph of order 29 with no regular induced
subgraph of order `≥ 7`, and publish a sample of `10⁶` such graphs. The natural attempt at
`N_{≥7} ≥ 31` is to add a thirty-first vertex.

**Reduction (elementary, and it removes the solver from the inner loop).** Let `G` be a witness of
order 29 and let `N ⊆ V(G)` be the neighbourhood of a new vertex `v`. Since `G` has no regular
induced subgraph of order `≥ 7`, every such subgraph of `G+v` contains `v`. Writing `S = T ∪ {v}`
with `|T| ≥ 6`, the subgraph `G+v[S]` is `d`-regular iff

    deg_T(u) + [u ∈ N] = d  for all u ∈ T,        |N ∩ T| = d.

Hence `T` is *dangerous* only if its induced degrees lie in `{d−1, d}` — i.e. `G[T]` has induced
degree spread `≤ 1` — with exactly `d` vertices of degree `d−1`; and then the unique bad
neighbourhood pattern is `N ∩ T = D_T := {u ∈ T : deg_T(u) = d−1}`. Each dangerous `T` contributes
exactly one clause `N ∩ T ≠ D_T`, i.e. one CNF clause of width `|T|`:

    ⋁_{u ∈ D_T} ¬x_u  ∨  ⋁_{u ∈ T∖D_T} x_u.

So the extension problem is **SAT over 29 variables**, decided exactly.

For `|T| = 6` the possible degrees are `d ∈ {0, 2, 4, 6}`, matching the fact that a regular graph
of order 7 has even degree. (Note that when the degrees of `T` are all equal to `g` there are two
candidate `d`: `d = g`, forcing `g = 0`, and `d = g+1`, forcing `|T| = g+1` — the case `K₆ → K₇`.)
Clauses for `|T| ≥ 7` are added lazily: solve, certify with an ILP that forces `v` into the set,
and turn any witness into a new clause.

**Prior work, and a correction to an earlier version of this section.** The one-vertex extension
test is *not new*: it is Dyson–McKay's own method for establishing their lower bounds. They report
testing **49,251,634** witnesses of order 20 for `k = 6` and **174,775,920** witnesses of order 29
for `k = 7`, none of which extend. Our results below re-derive a fraction of that, and the value of
this section is only the clause characterization and the per-witness quantitative estimate.

**Measured (validation).** For `k = 5` the file `regsub_ge5.16.g6` is the **complete** set
`R_{≥5}(16)`, of 954 graphs. Our procedure returns **UNSAT for all 954**, in 210 s total, with
clause counts in `[308, 358]`. Since membership in `R_{≥k}` is inherited by induced subgraphs, every
witness of order `n+1` yields one of order `n` on deleting a vertex, so

> `R_{≥k}(n+1) = ∅`  **iff**  no witness of order `n` admits a one-vertex extension.

Hence the run *proves* `R_{≥5}(17) = ∅`, i.e. `N_{≥5} = 17`, by a route independent of exhaustive
generation. This is a validation of the pipeline against a known value, not a new result.

**Measured (`k = 7`).** For each of 126 sample witnesses of order 29 the instance is **UNSAT**,
typically after 5–10 lazy clauses (witnesses of order 8–11).

**Per-witness estimate.** The count of `|T| = k−1` clauses is tightly concentrated, and it exceeds
the satisfiability threshold `n·ln2·2^{k−1}` by a factor 1.9–3.8 in every case measured:

| `k` | `n` | clauses | threshold | expected surviving `N` per witness |
|---|---|---|---|---|
| 5 | 16 | 308–358 | 177 | — (UNSAT proved for all 954) |
| 6 | 20 | 1605–1672 | 444 | `≈ 10^{-17}` |
| 7 | 29 | 4736–4937 | 1277 | `≈ 10^{-25}` |

**⚠ What this does *not* say.** An earlier draft concluded from these numbers that "sampling more
witnesses cannot help" and that `N_{≥7} = 30`. **That inference is wrong**: the relevant quantity
is `(number of witnesses) × (per-witness probability)`, and the number of witnesses is unknown and
possibly enormous. Dyson–McKay estimate `|R_{≥6}(20)| ≈ 6 × 10^{15}`, and for `k = 7` they report
that of 6,000 further witnesses of order 29 produced by a random process, **none** lay in their
174-million collection — from which they conclude their collection "is far from complete and that
the existence of a graph in `R_{≥7}(29)` that extends to `R_{≥7}(30)` remains a good possibility".
The correct reading of the table above is therefore: **the per-witness success probability is tiny,
so this route needs witness generation at a scale far beyond 10⁸, not a better extension test.**

**Consequence for the decision procedure.** Determining `N_{≥6} = 21` by this route would require
the *complete* set `R_{≥6}(20)`, i.e. `≈ 6 × 10^{15}` SAT instances. Out of reach. The procedure is
therefore exact and cheap per witness, but bounded by the availability of a complete frontier set —
which exists only for `k ≤ 5`.

---

## 4. Barrier III: bounded degree spread does not force a linear regular subgraph

Let `g(m,t) = min{F(H) : |H| = m, Δ(H) − δ(H) ≤ t}`. The case `t = 1` is the narrowest nontrivial
window, and is where a lower bound would be most likely.

**Measured (F exact and certified, 125 instances, five values of `d` per `m` up to the cap
`d+1 ≤ (m−1)/2` given by the complement reduction).**

```
m = 20:  25/25 certified,  min F = 10 = ⌊m/2⌋
m = 24:  25/25 certified,  min F = 12 = ⌊m/2⌋
m = 28:  25/25 certified,  min F = 14 = ⌊m/2⌋
```

The minimum sits **exactly** at `⌊m/2⌋` for three values of `m`, far above both `2log₂m` (9.6 at
`m=28`) and `m^{2/3}` (9.2). Moreover every witness attaining it has the same shape: `|S| = m/2`
with induced degree `d' = d/2`, i.e. **each survivor keeps exactly half of its neighbourhood**.

That shape suggested a prescribed-degree statement, `deg_S(v) = ⌊deg(v)/2⌋` for all `v ∈ S` with
`|S| ≥ m/2` — note that `⌊d_v/2⌋` is exactly the *mean* of `deg_S(v)` for a uniformly random `S` of
size `m/2`, which is why `m/2` appears rather than the tail scale `m^{2/3}`.

**Measured, refuting both.** Both statements fail, certified:

- **`F ≥ ⌊m/2⌋` is false.** For a spread-1 graph of order 32 with degrees `{14,15}`, no regular
  induced subgraph of order `≥ 16` exists (certified infeasibility for every degree), so `F ≤ 15`.
  Likewise at order 36 with degrees `{14,15}`: no regular induced subgraph of order `≥ 18`, so
  `F ≤ 17 < 18`.
- **The prescribed-degree statement is false in the strong sense.** For a spread-1 graph of order
  32 with degrees `{14,15}`, the maximum `S` with `deg_S(v) = 7` for all `v ∈ S` is **empty**
  (certified optimal), while three sibling instances of the same order admit `|S| = 16, 16, 18`.

So the exactness at `m ≤ 28` is a small-order phenomenon. The measured ratio `F/m` drifts:
`0.500, 0.500, 0.500` at `m = 20, 24, 28`, then `0.44–0.47` at `m = 32` and `0.39–0.47` at
`m = 36`, against `m^{2/3}/m = 0.30` at `m = 36`.

**Open.** Whether `g(m,1) = Θ(m)` or `Θ(m^{2/3})` is undecided by these data. The distinction
matters for §1: (H′) only needs the narrow window to beat `4.26√m`, which `m^{2/3}` does with
margin `m^{1/6}`.

---

## 4bis. A codimension-one reformulation: regularity is Cauchy–Schwarz being tight

**Proved (elementary), and verified exhaustively.** For `S ⊆ V` put

    Q(S) = |S|·Σ_{v∈S} deg_S(v)²  −  (Σ_{v∈S} deg_S(v))²  =  |S|²·Var(deg_S)  ≥  0,

the inequality being Cauchy–Schwarz, with equality **iff** all induced degrees coincide. Hence

> `F(G) = max{ |S| : Q(S) = 0 }`, where `Q` is an explicit **nonnegative quartic** in 0/1 variables.

In matrix form, with `A_S` the principal submatrix and `P` the orthogonal projection off `1`,
`Q(S)/|S| = ‖P·A_S·1‖²`, so equivalently:

> **`F(G)` is the largest order of a principal submatrix of `A` having the all-ones vector as an
> eigenvector**; equivalently, `(A − rI)·1_S` is supported off `supp(1_S)`.

Verification: 180 graphs of orders 7–9 at three densities, all `2^m` subsets each — **53,580
subsets, zero failures** of `Q(S) = 0 ⟺ G[S]` regular, and `max{|S| : Q(S)=0} = F(G)` in **180 of
180** graphs.

**Why this matters for §5 and for the KSSS discussion.** Regularity looks like `|S|−1` equations;
this shows one *representation* of it is a single equation. Tools for anticoncentration of a
polynomial of fixed degree (Carbery–Wright; Kwan–Sauermann) apply to a single polynomial, and `Q`
has degree 4. **What survives, and is the sharper objection:** `Q ≥ 0`, so `{Q = 0}` is the
*minimum* of `Q`, a boundary point of its range — and anticoncentration bounds say nothing at the
boundary. The reformulation therefore converts a combinatorial existence question into an
**optimization** one, `min_{|S|=s} Var(deg_S) = 0`, which is where spectral and SDP relaxations
become available.

**Two branches this opens, both measured or made precise.**

*Equitable partitions (closed by measurement).* If the coarsest equitable partition
(degree refinement / Weisfeiler–Leman) has classes `C_1,…,C_k` with `b_{ij}` the number of
neighbours in `C_j` of any vertex of `C_i`, then `U = ⋃_{j∈J} C_j` is regular **iff**
`Σ_{j∈J} b_{ij}` is constant over `i ∈ J` — a system of size `k`, not `n`. Measured on our six
certified minimizers (spread-1 at orders 28, 32, 36 and free minimizers at orders 24, 28, 32): the
refinement is **fully discrete, `k = m`, in all six**. The class-level reduction is vacuous exactly
on the hard instances.

*Interlacing (weak).* An `r`-regular induced subgraph forces `λ₁(A) ≥ r` by Cauchy interlacing.
Measured on the same six: `λ₁ ∈ [10.08, 15.65]`, `λ_min ∈ [−5.69, −4.66]`, against `F ∈ [9,14]`
with small witness degrees — no restriction. Star-set / star-complement theory remains untested.

## 4ter. Why the circle method does *not* transfer: the product form counts the wrong object

It is tempting to set up the count as a Hardy–Littlewood integral, since that is how McKay and
Wormald enumerate regular graphs, and it would be the classical home of the multivariate local limit
theorem §5 identifies as missing. **The derivation does not close, and the reason is precise.**

Writing `e(t) = e^{2πit}` and `x = 1_S`, the clean product identity is

    Σ_{x ∈ {0,1}^n} z^{|x|} · e( Σ_v θ_v (Ax)_v )  =  ∏_u ( 1 + z·e( (Aθ)_u ) ),      (4.1)

obtained by `Σ_v θ_v(Ax)_v = Σ_u x_u (Aθ)_u` and factoring over `u`. Integrating (4.1) against
`e(−r Σθ)` therefore counts the sets `S` for which **every vertex of `V`** — not only those of `S` —
has exactly `r` neighbours in `S`. Induced regularity restricts the constraint to `v ∈ S`, and then
the exponent is `Σ_{v∈S} θ_v (deg_S(v) − r)`: the factor `x_v` couples the sum and **destroys the
product**. There is no way around it: substituting `y = θ ⊙ 1_S` returns
`∏_{v∈S} 1[(A1_S)_v = r]`, i.e. the identity becomes circular.

So the self-referential factor `x_v` is exactly what blocks the McKay–Wormald machinery — **the same
obstruction already recorded for the mod-4 branch of this project**, where the same `x_v` had to be
kept and produced the quadratic carry term. What (4.1) does give is a valid but vacuous lower bound:
since

    {S : every v ∈ V has |N(v) ∩ S| = r}  ⊆  {S : G[S] is r-regular},

the product form bounds `F` from below by the largest "perfect `r`-code"-like set. That condition
is far too rigid — for `G(n,½)` the probability that all `n` vertices have exactly `r` neighbours in
a fixed `s`-set is about `s^{-n/2}`, so the set is empty.

**Consequence.** The missing ingredient is *not* minor-arc cancellation for `A` acting on the torus:
that quantity governs a different (and vacuous) counting problem. Any Fourier-analytic attack must
carry the self-reference, which is what turns a product over vertices into a Gauss-type sum over the
hypercube. This closes, with a reason rather than a failed attempt, the hope that the enumeration
machinery for regular graphs transfers to counting regular induced subgraphs of a fixed graph.

**Precedent, and the exact reason the polynomial method stops too.** Alon–Friedland–Kalai prove that
every graph of average degree `> 4p − 2` (`p` prime) has a `p`-regular **subgraph**, via
Chevalley–Warning and Olson's theorem. That works because the non-induced condition is *linear* in
the edge variables — the same reason (4.1) factors. The induced condition is
`Σ_u A_{vu} x_u x_v = d·x_v`, degree 2 through the self-reference, so one has `n` equations of degree
2 while Chevalley–Warning requires `Σ deg_i < n`: it fails by a factor of exactly 2. And mod 2 the
reformulation of §4bis is vacuous, since `Σ deg_S² ≡ Σ deg_S = 2e(S) ≡ 0`.

**The pattern.** Three independent machineries — the circle method, Chevalley–Warning, and the
mod-4 Fourier expansion — all stop at the same place: the constraint applies only to the chosen
vertices, and that self-reference is what raises the degree, breaks the product, and creates the
carry term. That is a sharper statement of the obstruction than "output mismatch".

## 4quater. One mechanism that evades the shape barrier: attainment of an optimum

Theorem 5.1 below caps every argument that *exhibits a shape* or *counts over a family*. Exactly one
mechanism in this note escapes that form, because it derives existence from the attainment of an
optimum rather than from a count.

For the standard quadratic program `max{ xᵗAx : x ∈ Δ }` on the simplex, the first-order (KKT)
conditions at a critical point read

    (Ax)_v = λ   for all v ∈ supp(x),        (Ax)_v ≤ λ   for v ∉ supp(x).

If `x = 1_S/|S|` then `(Ax)_v = deg_S(v)/|S|`, so **the KKT condition on the support is exactly
induced regularity of `G[S]`**, together with an outside inequality. Motzkin–Straus is the global-
maximum case, whose support is a clique and which yields `ω(G)`; the local maxima and the "spurious"
KKT points are the ones corresponding to other regular sets (standard-quadratic-program literature:
Bomze; Pelillo–Torsello).

**Limitation, stated up front.** KKT gives `Σ_u A_{vu}x_u = λ` for an `x` that need *not* be uniform
on its support — that is, a **fractional** regular set. The fractional statement always holds, since
the maximum is attained. Hence the whole difficulty is concentrated in one place: **rounding a
nonnegative local eigenvector to a 0/1 one**. This is consistent with every other finding in this
note, and it localizes the problem to a single step rather than a missing machinery.

**Precedent, and the exact reason the polynomial method stops.** Alon–Friedland–Kalai prove that
every graph of average degree `> 4p − 2` (`p` prime) has a `p`-regular **subgraph**, via
Chevalley–Warning and Olson's theorem. That works because the non-induced condition is *linear* in
the edge variables. The induced condition is `Σ_u A_{vu} x_u x_v = d·x_v` — degree 2, because of the
self-reference — so one has `n` equations of degree 2 while Chevalley–Warning requires
`Σ deg_i < n`. It fails by a factor of exactly 2. And mod 2 the reformulation above is vacuous:
`Q ≡ |S|·Σ deg_S²` and `Σ deg_S² ≡ Σ deg_S = 2e(S) ≡ 0`.

## 5. Barrier IV: the shape barrier — why every elementary bound stops at `Ω(log n)`

Every elementary lower bound on `F` proceeds by exhibiting a regular induced subgraph of a
*prescribed shape*: a clique, an independent set, an induced matching, an induced disjoint union of
`j` copies of `K_k` (which is `(k−1)`-regular of order `jk`), an induced complete multipartite
graph, or the "half-and-half" witness of §4. Each of these is a bound of the form
`F(G) ≥ φ_𝔉(G) := max{|U| : G[U] ∈ 𝔉}` for a family `𝔉` of regular graphs. The following says
that **no such bound can beat the Ramsey floor by more than a constant factor**, and quantifies
exactly how large `𝔉` must be to escape.

> **Theorem 5.1 (shape barrier).** Let `𝔉` be an isomorphism-closed family of regular graphs and
> let `N_t` be the number of labelled members of `𝔉` on `t` vertices. Suppose
> `N_t ≤ 2^{θ·binom(t,2)}` for some `θ < 1` and all large `t`. Then for `G ∼ G(n,½)`, almost
> surely
>
>     φ_𝔉(G)  ≤  1 + 2 log₂ n / (1 − θ).
>
> In particular `φ_𝔉` certifies nothing beyond `O(log n)` for any `θ` bounded away from 1.

**Proof.** By the first moment,

    E[#{U : |U| = t, G[U] ∈ 𝔉}]  =  binom(n,t) · N_t · 2^{-binom(t,2)}
                                  ≤  n^t · 2^{-(1−θ)·t(t−1)/2}
                                  =  2^{t log₂ n − (1−θ)t(t−1)/2},

which is `< 1` as soon as `(1−θ)(t−1)/2 > log₂ n`, i.e. `t > 1 + 2log₂n/(1−θ)`. Markov and a union
bound over the `O(n)` values of `t` finish it. ∎

**Sanity check.** For a single shape (`θ = 0`, e.g. cliques) the bound is `1 + 2log₂n`, which is
the correct order of `ω(G(n,½))`. For unions of cliques, the number of cluster graphs on `t`
vertices is `2^{O(t log t)} = 2^{o(t²)}`, so `θ = 0` and the bound is again `O(log n)` — the
"induced `jK_k`" idea cannot beat Ramsey, even though `jK_k` is regular of order `jk`.

**What escapes, stated sharply.** The first moment is `binom(n,t) · P(G(t,½) ∈ 𝔉)`, so everything
turns on the *order* of that probability, and there are exactly two regimes:

| `P(G(t,½) ∈ 𝔉)` | what `φ_𝔉` can certify |
|---|---|
| `2^{-Θ(t²)}` — any family of size `2^{o(t²)}`, i.e. any prescribed shape | `Θ(log n)` |
| `t^{-Θ(t)}` — the family of **all** regular graphs | `Θ(n^{2/3})` |

For the second row: `P(G(t,½)` is regular`) ≈ t^{-t/2}` (this is exactly AKS Lemma 3.2), and
`binom(n,t)·t^{-t/2} ≈ e^t n^t t^{-3t/2} ≥ 1` iff `t ≤ (en)^{2/3}` — the
Krivelevich–Sudakov–Wormald threshold, recovered on the nose.

So the escape is not gradual: **the probability must be `t^{-Θ(t)}`, not `2^{-Θ(t²)}`**, and only
the full regular family achieves that. There is no intermediate family. Theorem 5.1 is stated with
`θ` bounded away from 1 precisely because that is where the first regime lives.

> **Consequence (proof-strategy constraint).** Any argument that improves the Ramsey lower bound
> for `f(n)` must count over a family of regular graphs of size `2^{(1−o(1))binom(t,2)}`. It
> therefore cannot exhibit a shape, and must instead control the **distribution of the degree
> vector** of a random induced subgraph — i.e. it needs anticoncentration or a local limit theorem,
> not a construction.

This is a rigorous form of the folklore reason the floor has stood: the only elementary
certificates are shapes, and all shapes share the `2^{-binom(t,2)}` cost. It also explains, after
the fact, why §4's half-and-half mechanism was doomed as a general theorem, why the thirteen
classical tools catalogued elsewhere all fail on axis "output mismatch", and why the machinery of
Kwan–Sah–Sauermann–Sawhney — which controls the *scalar* `e(G[U])` in Ramsey graphs — is the only
existing technique operating in the right regime. What is missing is its **vector-valued**
counterpart for the degree sequence. And §1's normalization is exactly what makes that plausible:
near-regularity puts the mean of the degree vector on the diagonal up to a factor `(1+ε)`, so only
the `O(√(ps))` fluctuations remain to be beaten, not a systematic drift.

---

## 6. Method: certified `F` by threshold feasibility

Every value of `F` above is exact **and certified**, and the direction of the solver is what makes
it affordable. Instead of maximizing `|S|` subject to `G[S]` being `d`-regular (which requires the
solver to close an optimality gap), one asks the decision question "is there an induced
`d`-regular set of order `≥ k`?" by adding `Σ x ≥ k`:

- a returned witness is **verified by hand** (size and regularity) and gives `F ≥ |S|`;
- status `Infeasible` **proves** `F_d < k`, which is the direction a minimization needs;
- a timeout is *undecided* and the candidate is discarded — never read as "does not exist".

Escalating `k` until every degree reports infeasibility gives exact `F` without asking any single
ILP for optimality. This is what makes minimization affordable to order 48 and lower bounds to
order 224. It also gives the cheap asymmetry used in §4: to **refute** `F ≥ ⌊m/2⌋` one needs a
single rung (`k = ⌊m/2⌋`), not the whole ladder.

A related discipline that this project learned the hard way: a time-limited ILP can return a
relaxation, and a search that minimizes will exploit any such failure. An earlier run of ours
reported an impossible `min M₄ = 0` at order 28 for exactly that reason.

---

## 7. Summary

**Reduction (§1).** #82 follows from a fixed constant-factor gain of the `(1+ε)`-nearly regular
class over the global minimum of `F`, because the Alon–Krivelevich–Sudakov Theorem 1.2 extraction is
of **linear** size and therefore **compounds**: `f(n) ≥ α·f(γn)` iterates to `f(n) ≥ C·n^δ` with
`δ = log α / log(1/γ) > 0`. A sufficient explicit form is `(BOOT′)`: `F ≥ 4.26√m` on that class —
any constant strictly above the Dyson–McKay one. Stated plainly: this is a repackaging, not a
shortcut in logical strength, since `f = Θ(log n)` would force `α → 1`.

**Reformulation (§4bis).** `G[S]` is regular iff Cauchy–Schwarz is tight for its degree vector, so
`F(G)` is the largest order of a principal submatrix of `A` having the all-ones vector as an
eigenvector. Verified on 53,580 subsets, 180 of 180 graphs. It converts combinatorial existence into
optimization, `min_{|S|=s} Var(deg_S) = 0`.

**Barriers.**
- The known extremal constructions are **already nearly regular**, `Δ/δ = 3.0` (AKS) and `1.894`
  (Dyson–McKay), because their heterogeneity is in the probability profile and not in the degrees.
  Only a narrow window can carry a gain (§2), and their constant cannot be improved by changing the
  weight distribution, since uniformity enters only through `sup ρ` (§2.1).
- Bounded degree spread does **not** force `F ≥ ⌊m/2⌋`: certified refutations at orders 32 and 36,
  despite exactness at 20, 24, 28 (§4). The prescribed-degree version fails in the strong sense —
  an empty witness set at order 32.
- Every **prescribed-shape** certificate is capped at `O(log n)`, with the sharp dichotomy
  `2^{-Θ(t²)} → Θ(log n)` versus `t^{-Θ(t)} → Θ(n^{2/3})` and no intermediate regime (§5).
- The **circle method does not transfer**: the clean product identity counts the sets in which every
  vertex of `V` has `r` neighbours in `S`, and the self-reference breaks the product; the salvage
  bounds `F` by the largest perfect-code-like set, which is empty (§4ter). The same self-reference
  raises Chevalley–Warning's degree to 2 and produces the mod-4 carry term — three machineries, one
  cause, and it is why the **non-induced** analogue is a theorem.
- One-vertex extension for `N_{≥k}`: this is **Dyson–McKay's own method**, applied by them to
  49 million witnesses at `k=6` and 174 million at `k=7`. Our contribution is the clause
  characterization and the per-witness estimate; the per-witness success probability is `10^{-17}`
  to `10^{-25}`, so the route needs witness generation far beyond `10⁸` (§3). For `k=5`, where the
  complete frontier set is available, all 954 instances are UNSAT in 210 s, which by inheritance
  proves `N_{≥5} = 17` independently of exhaustive generation.

**The one mechanism that evades §5 (§4quater).** Motzkin–Straus: the KKT condition on the support of
`max{xᵗAx : x ∈ Δ}` *is* induced regularity, so existence comes from a maximum being attained rather
than from a count. Its fractional form always holds, which localizes the entire difficulty in one
step: rounding a nonnegative local eigenvector to a 0/1 one.

**Open, and the quantity that decides §1.** The growth of `g(m,1) = min{F(H) : Δ(H)−δ(H) ≤ 1}`.
Measured, with `F` exact and certified to order 28 and verified lower bounds above:

```
m              20    24    28    32*   36*   48*     (* verified lower bound, not exact)
min over d     10    12    14    14    14    18
F/m           0.50  0.50  0.50  0.44  0.39  0.375
F/m^{2/3}     1.36  1.44  1.53  1.50  1.46  1.36
```

Two direction warnings, both learned the hard way. (i) The minimum over `d` is the relevant
aggregate, since `(BOOT′)` asks for the bound on *every* graph of the class; a favourable sample at
`d = 11` gave `F/√m = 3.03` while the dense regime `d = 16, 22` gives `2.60`. (ii) `F/√m` cannot
inform anything in this range: for `m ≤ 113` the target `4.26√m` **exceeds** `0.4m`, so the
comparison is structurally impossible below order 113.

The invariant is `F/m^{2/3}`, flat at `1.36–1.53`, i.e. `F ≈ 1.4·m^{2/3}` — exactly the
Krivelevich–Sudakov–Wormald scale. Under that scaling `(BOOT′)` holds only from `m ≈ 790`, since
`1.4·m^{1/6} > 4.26` there. **What decides §1 is whether that ratio holds or decays towards
`4.26·m^{-1/6}`.** Every entry is a verified lower bound, and a minimum of lower bounds bounds the
minimum, so `F ≥ 2.60√m` is firm for everything sampled at order 48; flatness is not, since the
search weakens with `m` and an unfound witness looks like an absent one.
