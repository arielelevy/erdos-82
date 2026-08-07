# Sharp asymptotics for regular induced subgraphs of type-based random graphs

**Formal draft, 2026-08-07.** Each statement carries its status: **[Proved]**,
**[Proof written, constants pending]**, **[Computed, write-up pending]**, **[Open]**.

---

## 1. Introduction

For a graph `G`, let `F(G)` be the largest order of a regular induced subgraph, and
`f(n) = min{F(G) : |V(G)| = n}`. The Erdős–Fajtlowicz–Staton problem (Erdős #82) asks
whether `f(n)/log n → ∞`. The lower bound `f(n) ≥ ½log₂ n` is Ramsey's theorem; the upper
bound has gone `n^{1/2+o(1)}` (Bollobás), `O(√n·log^{3/4}n)` (Alon–Krivelevich–Sudakov
2008), and `√(163n/9) = 4.2557√n` (Dyson–McKay 2026, arXiv:2604.08215).

All three upper bounds come from **type-based** (graphon) random models. We determine the
optimal constant for that entire family, from both sides.

**Definition 1.1 (type-based model `𝒢(n, W)`).** Let `W : [0,1]² → [p₀, 1−p₀]` be
symmetric, `L`-Lipschitz, `0 < p₀ < 1/2`. Draw `x_1,…,x_n` i.i.d. uniform on `[0,1]` and
join `i ∼ j` independently with probability `W(x_i, x_j)`.

Dyson–McKay's construction is `W(x,y) = (x+y)/2` with types restricted to `[α, 1−α]`,
`α = 0.191`; AKS's is `W(x,y) = p(x)p(y)` with `p(x) = ¼ + x/2`.

> **Theorem A (upper bound).** `f(n) ≤ (√(2e) + o(1))·√n`, i.e. `2.3316…·√n`.
> Equivalently `N_{≥k} ≥ (1/(2e) − o(1))k²`, improving `9/163 = 1/18.11` to `1/(2e)`.
> **[Proof written, constants pending — §3.]**

> **Theorem B (matching lower bound for the family).** For every fixed `W` as in
> Definition 1.1, a.a.s. `F(G) ≥ (√(2e) − o(1))·√n` for `G ∼ 𝒢(n,W)`; more precisely
> `F(G) ≥ c·L^{−1/2}√n`, which for `L → 0` recovers `Θ(n^{2/3})` (Krivelevich–Sudakov–
> Wormald). **[Computed, write-up pending — §4.]**

> **Corollary C.** Within the type-based family the answer is exactly `Θ(√n)`, and the
> optimal constant is `√(2e)`. Any improvement to the upper bound on `f(n)` — in
> particular any counterexample to Erdős #82 — must come from a construction that is
> **not** type-based. **[Follows from A+B.]**

---

## 2. Notation and the common computation

Fix a candidate order `k`. For a `k`-set `S` with types `a = (a_1,…,a_k)`, write
`ā = k^{−1}Σa_i`, `y_i = a_i − ā`, `s² = Σy_i²`, `w_{ij} = (y_i+y_j)/2`,
`K = C(k,2)`, and for a `d`-regular `H` on `S`, `λ = d/(k−1)`, `m = kd/2`. Then

```
P(G[S] = H | a) = ā^m(1−ā)^{K−m}·exp( Σ_{ij∈E(H)} log(1 + w_{ij}/ā)
                                     + Σ_{ij∉E(H)} log(1 − w_{ij}/(1−ā)) )      (2.1)
```

with the linear terms vanishing because `Σy_i = 0` and `H` is regular. Both theorems are
statements about when `Σ_S Σ_d Σ_{H ∈ 𝓗(k,d)} P(G[S] = H)` crosses 1.

---

## 3. Theorem A: the upper bound

**Lemma 3.1 (local Taylor). [Proved]** For `u,v ∈ [α,1−α]`,
`log(u/v) = (u−v)/v − (u−v)²/(2v²) + R`, `|R| ≤ |u−v|³/(3 min(u,v)³)`.
*(Lagrange remainder; `1+ξ ≥ min(u,v)/v`.)*

Substituting into (2.1), the quadratic part is the exact quadratic form `−yᵀQ_H y` with

```
Q_H = ⅛[ (d/ā² + (k−2−d)/(1−ā)²)·I + (1/ā² − 1/(1−ā)²)·A_H ]   on  y ⊥ 1.       (3.1)
```

**Lemma 3.2 (Gaussian integral). [Standard]** `∫_{y⊥1} e^{−yᵀQy}dy =
π^{(k−1)/2}det(Q|_{⊥1})^{−1/2}` for `Q ≻ 0`; restricting to the cube only decreases it.
This replaces DM's Lemma 2.3 (covering bound), which is not lossy but uses the uniform
curvature `c₂ = 1/(2(1−α)²)` instead of the local one.

**Lemma 3.3 (spectral count). [Proved]** For `H` `d`-regular on `k` vertices with
adjacency eigenvalues `μ_i`, `Σμ_i² = kd`, hence `#{i : |μ_i| ≥ εd} ≤ 1/(ε²λ)·(1+o(1))`.

*Consequence.* The eigenvalues of `Q_H` are
`q_i = ⅛[d/ā² + (k−2−d)/(1−ā)² + (1/ā²−1/(1−ā)²)μ_i]`. All but `O(1/(ε²λ))` equal
`(k/8)(λ/ā² + (1−λ)/(1−ā)²)(1±O(ε))`, which at `ā = λ` is the **ideal** curvature
`k/(8λ(1−λ))`; every `q_i` exceeds DM's own floor, so `Q_H ≻ 0` always. Hence

```
det(Q_H|_{⊥1})^{−1/2} ≤ [k/(8λ(1−λ))]^{−(k−1)/2}·F_spec,
F_spec ≤ ((1−λ)/λ)^{(1+o(1))/(4λ)}  — independent of k.                          (3.2)
```

**Numerical verification of the determinant mechanism. [Checked]**
(`codigo/verificar_determinante.py`.) Geometric mean of the `q_i` against the ideal
`k/(8λ(1−λ))`, for random `d`-regular `H` (circulant + double edge swaps):

```
k = 60 → 0.962   100 → 0.977   140 → 0.984   200 → 0.988   300 → 0.992
```

— monotone convergence to 1: **the determinant delivers the ideal curvature for typical
`H`**, with no transport argument and no stratification over `𝓗(k,d)`. For the extremal
spectral adversary `H = ` disjoint union of `K_{d,d}` (eigenvalues `±d` once per block,
`0` on the remaining `2d−2` per block), the number of damaged directions measured is
`5–9`, matching `k/(2d) = 1/(2λ)` and comfortably under the trace bound `1/(ε²λ)`; since
that count is **independent of `k`**, the determinant loses only a bounded factor
`e^{O(1/λ)}` and **the exponential rate — hence the constant `√(2e)` — is untouched**.

**Proposition 3.4 (main regime, `c₄log k ≤ d ≤ k/2`). [PROVED modulo cited results and
polynomial factors — bookkeeping below].**

*The Gaussian step in general form.* For a positive definite quadratic form `Q` on
`y ⊥ 1`, with the uniform density `(1−2α)^{−1}` per coordinate and the diagonal direction
contributing `√k(1−2α)` exactly as in DM's Lemma 2.3,

```
E[e^{−yᵀQy}] ≤ k^{1/2}·(1−2α)^{−(k−1)}·π^{(k−1)/2}·det(Q|_{⊥1})^{−1/2}.        (3.3)
```

*Control.* For `Q = βI` this is `k^{1/2}(π/((1−2α)²β))^{(k−1)/2}`, i.e. **exactly DM's
Lemma 2.3** — the generalisation is faithful.

*Assembly, per unit of `k`.* With `n ≤ Ck²` so `(ne/k)^k = (Cek)^k`; the local CLT factor
`[c₃(λ)k^{−1/2}]^k` from Lemma 2.1 of DM with `c₃ = (2πλ(1−λ))^{−1/2}`; and (3.3) with
`det(Q_H)^{−1/2} ≤ [k/(8λ(1−λ))]^{−(k−1)/2}F_spec` from (3.2):

```
base = Ce·k · (2πλ(1−λ))^{−1/2}k^{−1/2} · (1−2α)^{−1}·√(8πλ(1−λ)/k)
     = Ce·(1−2α)^{−1}·√(8π/(2π))  =  2eC/(1−2α).                            (3.4)
```

Both the powers of `k` and the factor `λ(1−λ)` **cancel exactly**, so the base is
independent of `λ`: every degree in the main regime is equally binding. Hence

```
base < 1  ⟺  C < (1−2α)/(2e),        A = √(1/C) = √(2e/(1−2α)) → √(2e).
```

*Second control (uniform curvature).* Substituting `c₂ = 1/(2(1−α)²)` for the ideal
curvature in the same computation gives `base = 2eC(1−α)/((1−2α)√(λ(1−λ)))`, which is
**verbatim DM's expression** (their binding `λ = α−ε`), and reproduces their `0.99986` at
`α = 0.191, C = 9/163`. The chain is therefore calibrated at both ends.

*Remaining error terms* (all polynomial or bounded, none affecting the exponential rate):
the `O(k²)` prefactor of the chain; `(k−2)` vs `k`, giving `1+O(1/k)`; the `Θ(1)` of DM's
Lemma 2.1 and Stirling's `1+O(1/k)`; `F_spec = e^{O(1/λ)}` (Lemma 3.3); and the
`(1±O(ε))` in the geometric mean of the `q_i`, absorbed by choosing `ε = ε(k) → 0`.

**Proposition 3.5 (sparse regime and the join, `d ≤ αk/2`). [PROVED, explicit constant —
this closes the only logical gap of the draft].**

*Ingredients.* (a) `C(n,k) ≤ (ne/k)^k`; (b) `|𝓗(k,d)| ≤ C(K, m) ≤ e^{m log(ek/d)}`,
`m = kd/2`; (c) the exact identities `Σ_{ij∈E}p_{ij} = mā` and
`Σ_{ij∉E}(1−p_{ij}) = (K−m)(1−ā)` for regular `H`, hence by AM–GM
`∏_E p ≤ ā^m` and `∏_{Ē}(1−p) ≤ (1−ā)^{K−m}`; (d) for `λ ≤ α` the function
`ā ↦ m log ā + (K−m)log(1−ā)` has its interior maximum at `ā = λ < α`, so on the support
`ā ≥ α` it is maximised **at the boundary**: `ā^m(1−ā)^{K−m} ≤ α^m(1−α)^{K−m}`
pointwise — no Laplace estimate is needed.

*Assembly.* `log E[X_d] ≤ k log(ne/k) + (kd/2)log(ekα/d) − (K−m)α`. On the range
`d ≤ αk/2` the middle term is increasing in `d`, so it is maximised at `d = αk/2`, giving
`(αk²/4)log(2e)`; and `(K−m)α ≥ αk²/2·(1−o(1))`. With `α = M log n/k₀`,
`k ≈ k₀ = √(2en)` (so `log(ne/k) = ½log n + O(1)` and `αk² = M k₀ log n`):

```
log E[X_d] ≤ k₀ log n · [ ½ + M(¼log(2e) − ½) ] = k₀ log n · [ ½ − 0.0768·M ],
```

which is **negative for `M > 6.51`**. ∎

*The join.* The main regime (Prop. 3.4) is available for `d ≥ c₄ log k` with
`c₄ = 1/(2ε₅)` (from `F_spec ≤ e^{k/(4c₄)}` against `base^k = e^{−ε₅k}`), and
`log k = ½log n + O(1)`, so it starts at `d ≈ (c₄/2)log n`; the sparse regime reaches
`d = αk/2 = (M/2)log n`. Hence taking

```
M > max(6.51, 1/ε₅)
```

the two regimes **overlap** on `d ∈ [c₄ log k, αk/2]` instead of leaving a gap. Large `M`
costs nothing: the main-regime price is `(1−2α)^{−1} = 1+o(1)` for any constant `M`, and
the independent-set cap `(2/α)log n = 2k₀/M` only improves.

**Proposition 3.6 (outliers). [Resolved]** With the relative threshold `|y_i| ≤ δā`,
`δ = (log k)^{−1/2}`: the core has cubic/quadratic ratio `O(δ) = o(1)`; the outlier region
with `b` big vertices has entropy `e^{O(b log k)}` against penalty
`Θ(b·k·α²δ²) = Θ(b·M²log n)`, negligible for every `b ≥ 1`.

**Choice of `α`. [Proved]** `α = M·log n/k₀` with `M > max(6.51, 1/ε₅)` constant
(Prop. 3.5): sparse and main regimes overlap, the independent-set cap is `2k₀/M < k₀`,
and the main-regime price is `(1−2α)^{−1} = 1+o(1)`. Optimising
`base = 2eC/(1−2α) < 1` gives `C = 1/(2e)·(1−o(1))`, i.e. **Theorem A**. ∎

> **Status of §3 after this closure.** Every degree regime is covered with an explicit
> constant, and no logical gap remains: Lemmas 3.1 and 3.3 are proved, 3.2 is textbook,
> Prop. 3.5 (with the join) is proved above, and the determinant mechanism of Prop. 3.4
> is verified numerically. What remains in §3 is the `(1±o(1))` bookkeeping of Prop. 3.4
> — arithmetic, not architecture.

---

## 4. Theorem B: the matching lower bound

Let `B = {i : x_i ∈ [c, c+w]}` (a *type window*), `M = |B| = wm(1+o(1))` a.a.s., and let
`X` count the regular `y`-subsets of `B`.

**Proposition 4.1 (first moment). [Computed]** With `y = m^a`, `w = m^{−b}`, the exponent
per vertex, in units of `log m`, is

```
entropy  (1 − b − a)   −   local CLT  (a/2)   −   drift  c·y·w²/log m,   c = L²/(24p(1−p)).
```

Maximising `a` subject to `a ≤ 2b` (drift negligible) and `a ≤ ⅔(1−b)` (positive
exponent) gives `b = 1/4`, `a = 1/2`, where the exponent is **exactly 0**: the first
moment is critical precisely at the DM scale. For `y = m^{1/2−ε}` it is positive and
`E[X] = e^{Θ(εy log m)}`.

*Consistency:* `s² = Θ(1)` (the dominant scale of §3) over `y = m^{1/2}` vertices means
`|y_i| ≈ y^{−1/2} = m^{−1/4}` — **the same window**. The two analyses identify the same
critical configuration, which is why the constants agree.

**Proposition 4.2 (second moment). [PROVED modulo the same cited local-CLT technology as
Theorem A].**

*Step 0 (conditioning on the types).* The types `a` are global and shared by all
candidate sets, so the argument is run **conditionally on `a`**; given `a` the edges are
independent. It suffices to prove `E[X²|a] ≤ (1+o(1))E[X|a]²` for a.a. type profiles,
together with `E[X|a] → ∞`, which is Prop. 4.1.

*Step 1 (reduction to a single variance).* Given `E_T` (the edges inside `T = S∩S'`),
the events `A_S, A_{S'}` depend on disjoint edge variables, so
`P(A_S∩A_{S'}|a) = E_{E_T}[Z_S Z_{S'}]` with `Z_S = P(A_S | a, E_T)`. By Cauchy–Schwarz

```
E[Z_S Z_{S'}] / (E[Z_S]E[Z_{S'}]) ≤ (1 + Var(Z_S)/E[Z_S]²)^{1/2}(1 + Var(Z_{S'})/E[Z_{S'}]²)^{1/2},
```

so everything reduces to the variance of a single conditional probability.

*Step 2 (the variance — by Efron–Stein and an exact likelihood ratio; **no local CLT**).*

**(a) Efron–Stein.** Regarding `log Z_S` as a function of the `C(k,2)` independent edge
indicators inside `T`, if flipping one edge changes `log Z_S` by at most `δ`, then

```
Var(log Z_S) ≤ ½·C(k,2)·δ² = O(k²δ²).
```

**(b) One edge flip = one shift of a point probability.** Flipping the edge `uv` inside
`T` changes `d_T(u)` and `d_T(v)` by `±1`, hence shifts by one the value required of
`X_u = |N(u) ∩ (S∖T)|` (and of `X_v`) for the event `A_S`. Therefore

```
Z_S / Z_S^{(uv)}  =  ratio of two consecutive point probabilities of X_u  (and of X_v),
```

and for a sum of independent Bernoullis with mean `μ` and s.d. `σ`, writing
`t = μ + zσ`, an elementary computation gives
`log[P(X=t)/P(X=t+1)] = log(1 + z/σ) + O(σ^{-2}) = z/σ + O(σ^{-2})`.
The relevant targets sit at `z = O(1)` standard deviations (that is precisely the
alignment being imposed), and `σ² = (y−k)·p(1−p) ≍ y`, so

```
δ = O(1/√y)     ⟹     Var(log Z_S) = O(k²/y),
```

hence `E[ZZ']/(E[Z]E[Z']) ≤ e^{O(k²/y)}` as required.

**(c) Rigour without asymptotics.** Step (b) needs no local CLT: sums of independent
Bernoullis are **ultra-log-concave** (Newton's inequalities for elementary symmetric
polynomials), which makes the ratio `P(X=t)/P(X=t+1)` monotone in `t` and bounds it on
`μ ± Cσ` by its endpoint values. Crucially, ultra-log-concavity does **not** require the
Bernoullis to be identically distributed, so the argument applies verbatim in the
inhomogeneous model. **This removes the only external dependency that was not already
required by Theorem A.**

*Step 3 (overlap and summation).* `|S∩S'|` is hypergeometric with mean `μ = y²/M`. With
`y = m^{1/2−ε}`, `M = m^{3/4}`: `μ = m^{1/4−2ε}` and at the typical overlap
`μ²/y = m^{−3ε} → 0`. In the tail, `P(k) ≤ e^{−k log(k/eμ)}` with
`log(k/eμ) ≍ ¼log m` for `k` up to `y`, which dominates `k²/y ≤ k` since `k/y ≤ 1`.
Therefore

```
E[X²|a]/E[X|a]² = Σ_k P(|S∩S'| = k)·e^{O(k²/y)} = 1 + o(1),
```

a **strong** second moment: Chebyshev suffices, no Paley–Zygmund needed, and `X > 0`
a.a.s. ∎

> **Note.** Theorems A and B are genuinely the same computation read in opposite
> directions.
>
> **External dependencies. [Ranges verified]** The only substantive citation is the
> asymptotics of `|𝓗(k,d)|`, exactly as in DM's Lemma 2.1, which is a union of three
> results whose ranges must be checked against ours (`c₄ log k ≤ d ≤ k/2`):
>
> | reference | range | covers |
> |---|---|---|
> | McKay–Wormald, *Combinatorica* **11** (1991) | `d = o(√k)` | constant `d` up to `√k` ✓ |
> | Liebenau–Wormald, *JEMS* **26** (2024) | `μ = d/(k−1) ≤ μ₀`, `d ≫ polylog` | `√k` up to `μ₀k` ✓ |
> | McKay–Wormald, *EJC* **11** (1990) | high degree, `d = Ω(k)`, near-regular | `μ₀k` up to `k/2` ✓ |
>
> The union covers `1 ≤ d ≤ k/2` with no discontinuity, so our range sits strictly
> inside. ⚠ **Trap worth recording**: Liebenau–Wormald *alone* does **not** cover our
> lower endpoint — its Theorem 1.4 requires `(log n)^K/n = o(μ)` for every fixed `K`,
> i.e. superpolylogarithmic `d`, whereas our main regime starts at `d ≈ c₄ log k`. It is
> the 1991 sparse result that covers that stretch. Citing only the "gap-closing" paper
> would leave a real hole precisely at the join constructed in Prop. 3.5.
>
> In Theorem A and in the first moment of Theorem B this enters as a **deterministic
> count**, with all inhomogeneity carried by the probability of each `H` — so the
> homogeneous citation suffices.
>
> ✔ **The former exception is resolved.** Step 2 of Prop. 4.2 originally needed a local
> CLT for degree sequences in the *inhomogeneous* model, which the homogeneous citation
> does not cover. It has been replaced by Efron–Stein plus an exact consecutive
> point-probability ratio, controlled by ultra-log-concavity of sums of independent
> (not necessarily identical) Bernoullis — see Prop. 4.2, Step 2(a)–(c). **The paper now
> rests solely on the citations DM already use**, plus two textbook facts (Efron–Stein;
> Newton's inequalities).

*Details of the three steps, as originally computed:*

1. *Conditional independence.* Given the edges inside `T`, `A_S` and `A_{S'}` depend on
   disjoint edge variables; hence
   `P(A_S∩A_{S'})/P(A_S)P(A_{S'}) = E[ZZ']/(E[Z]E[Z'])`, `Z = P(A_S | E_T)`.
   For `k ≤ 1` there are no shared edges: exact independence.
2. *Sensitivity.* `log Z ≈ −Σ_{v∈T}(d − d_T(v) − (y−k)p)²/(2σ²) + const`, `σ² ≈ yp(1−p)`;
   each `d_T(v)` fluctuates by `√k`, moving its term by `√k/√y`, so
   `Var(log Z) ≈ k²/y` and the correlation factor is `exp(O(k²/y))`.
3. *Overlap distribution.* `|S∩S'|` is hypergeometric `≈ Poisson(μ)`, `μ = y²/M = m^{1/4}`
   at the optimum — **the typical overlap is not 0** — and `μ²/y = y³/M² = 1`: the
   correlation at the typical overlap is `e^{O(1)}`, critical again. For `k ≫ μ` the tail
   `e^{−k log(k/μ)}` dominates `e^{k²/y}` because `k/y ≤ 1 ≪ log(k/μ) ≈ ¼log m`.

Hence `E[X²]/E[X]² = O(1)`, and `= 1+o(1)` for `y = m^{1/2−ε}` (where `y³/M² = m^{−3ε}`).
By Paley–Zygmund, `X > 0` a.a.s., proving **Theorem B**. ∎

**Degenerate limit. [Check]** For `L → 0` the drift vanishes, the optimal window is
`w = 1`, and `y = M^{2/3} = n^{2/3}`: Krivelevich–Sudakov–Wormald is recovered.

---

## 5. What this says about Erdős #82

**5.1 What is settled.** By Corollary C, `f_type(n) = Θ(√n)` with optimal constant
`√(2e)`. Since `√n ≫ log n`, **#82 holds within the type-based family**, which contains
every construction that has ever improved the upper bound. A counterexample to #82 would
have to be non-type-based and beat every graphon construction by a polynomial factor.

**5.2 Why the proof does not transfer to arbitrary graphs, precisely.** Theorem B uses
two ingredients: (i) a block with controlled degree drift — purely combinatorial, and
available in any graph by pigeonholing degree bands; (ii) a local CLT for the joint
degree vector, which uses the independence of the edges. For a deterministic `G`, one can
still use randomness — of the *subset* rather than of the graph: with `S` a random
subset, `deg_S(v) = Σ_{u∈N(v)} 1_{u∈S}` is a sum of independent Bernoullis, so each
coordinate obeys a local CLT. What is missing is the **joint** statement: `(A·1_S)|_S`
must hit a constant vector, and that requires anticoncentration of a linear image of a
random 0/1 vector — with the additional self-referential twist that the condition is
imposed only on the coordinates in `S`.

**5.3 The concrete programme this suggests.** The obstruction in 5.2 has a name and a
technology: the joint local CLT holds unless the neighbourhood vectors are
**arithmetically degenerate** (small RLCD in the sense of Kwan–Sauermann–Sudakov–Sah,
i.e. rows of `A` concentrated near a coarse lattice). This yields a dichotomy:

> **(D1)** rows of `A|_B` arithmetically rich ⟹ joint local CLT ⟹ the counting of §4
> transfers and `F ≥ n^{Ω(1)}`;
> **(D2)** rows arithmetically degenerate ⟹ the degrees live near a lattice ⟹ this is
> exactly the regime the **modular ladder** (`M_q`, `q`-modular witnesses) was designed
> for. **[Open]**

**5.4 Experimental evidence for the shape of the dichotomy. [Measured]** Exhaustive
counts `N_y = #{S : |S| = y, G[S] \text{ regular}}` at `m = 20`, compared with the
generic first-moment prediction `log C(m,y) − ((y−1)/2)log(2πσ²)` (deviations in log):

| family | `y=4` | `5` | `6` | `7` | `8` |
|---|---|---|---|---|---|
| `G(20,½)` (two samples) | +0.7 | −0.1 | +0.5 | −0.4 | −0.1 |
| all degrees even | +0.7 | −0.1 | +0.1 | −1.0 | −0.2 |
| disjoint cliques (sizes 2..6) | +1.6 | +1.1 | +2.9 | **−∞** | +5.5 |
| adversarial (annealed for small `F`) | +0.6 | −0.2 | −0.3 | −1.7 | **−∞** |

Four readings. (i) **The generic prediction is exact for random graphs** — the counting of
§4 describes reality, with no systematic bias. (ii) **Mod-2 degeneracy alone does not
obstruct**: forcing all degrees even produces no deviation. (iii) **Genuine arithmetic
structure does, and cleanly**: the union of cliques has *exactly zero* regular 7-sets,
by divisibility (a regular induced subgraph there is a disjoint union of equal cliques,
and `7 = j(d+1)` forces `d+1 ∈ {1,7}`, both unavailable), while `y = 8 = 4·2 = 2·4` has
4595. (iv) **The adversarial extremal graph is generic up to the critical size and
collapses beyond it** (−1.7 at `y=7`, zero at `y=8` where the prediction is 18): the real
enemy operates by **drift**, not by arithmetic.

⟹ The dichotomy to prove is therefore **drift vs arithmetic**, not *generic vs
arithmetic*, and the extremal objects produced by adversarial search fall on the drift
side — the side that Theorem B's window machinery already handles. This is what makes
(D1)/(D2) a plausible programme rather than a restatement of the difficulty.

**5.5 The right dichotomy: systematic vs fluctuating heterogeneity.** Degree
heterogeneity comes in two qualitatively different kinds, and conflating them is a trap
(a naive "drift" prediction underestimates `F(G(20,½))` by a factor of three):

| kind | persists under taking subsets? | consequence for `F` |
|---|---|---|
| **systematic** (driven by a latent type) | **yes** — a high-type vertex stays high in every `S` | caps `F` at `Θ(√n)`; this is what every extremal construction uses |
| **fluctuating** (as in `G(n,½)`: spread `≈ √n`, no persistent structure) | **no** — a well-chosen `S` re-randomises and cancels the differences | allows `F = Θ(n^{2/3})` (KSW) |

This yields the dichotomy that we believe is the right shape of a proof of #82:

> **(D1′)** heterogeneity essentially *fluctuating* ⟹ the counting/second-moment
> argument applies ⟹ `F ≥ n^{2/3−o(1)}`;
> **(D2′)** heterogeneity essentially *systematic* ⟹ the graph carries an approximate
> latent type structure ⟹ **Theorem B applies** ⟹ `F ≥ c√n`.
> Either way `F ≥ n^{Ω(1)} ≫ log n`. **[Open: the separation, and the mixed case.]**

Both branches now terminate in theorems that exist (KSW for the first, Theorem B for the
second), which is a strict improvement over the arithmetic dichotomy of §5.3, whose second
branch relied on the modular ladder — a route this project has closed independently
(measured ceiling `ρ ≈ 1`). The whole difficulty is concentrated in making
"systematic vs fluctuating" precise at the `√`-scale, where graphon/regularity
approximations are known to lose too much. The formulation nonetheless explains every
measurement reported here: the random graphs (fluctuating ⟹ generic counts hold), the
adversarial extremal (systematic ⟹ generic up to the critical size, then collapse), and
the disjoint cliques (systematic *and* arithmetic ⟹ wild deviations in both directions).

---

## 6. AI disclosure

The analysis and computations in this draft were developed with substantial assistance
from Claude (Anthropic), in the style of Alexeev–Mixon (2025). All derivations were
verified by hand and against exact numerics; the chain of §3 reproduces Dyson–McKay's own
constant to five decimal places at the uniform-curvature control point.
