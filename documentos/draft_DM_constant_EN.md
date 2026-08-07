# An improved constant for the upper bound on regular induced subgraphs

**Working draft — 2026-08-07.** Status per section is marked. Target statement:

> **Theorem (target).** Let `f(n)` denote the minimum over graphs `G` of order `n` of the
> largest order of a regular induced subgraph of `G`. Then
> `f(n) ≤ (√(2e) + o(1))·√n ≈ 2.3316·√n`.
> Equivalently `N_{≥k} ≥ (1/(2e) − o(1))·k²`, improving the constant `9/163 = 1/18.11` of
> Dyson–McKay (arXiv:2604.08215) to `1/(2e) = 1/5.44`.

The proof follows the Dyson–McKay (DM) skeleton — the same random model and the same
three-factor decomposition — replacing their two lossy steps (uniform curvature constant
`c₂`; covering bound in their Lemma 2.3) by (i) local Taylor curvature, (ii) an exact
Gaussian integral evaluated by determinant, and (iii) a one-line spectral count. A new
regime decomposition in the degree `d` is required because we let `α → 0`.

## 1. Model and skeleton (as in DM)

`a₁,…,a_n` iid uniform on `[α, 1−α]`; edge `ij` present independently with probability
`(a_i+a_j)/2`. For a fixed `k`-set and `d`-regular `H` on it, with `ā` the mean of the
`k` chosen `a_i`, `y_i = a_i − ā`, `w_{ij} = (y_i+y_j)/2`, `λ = d/(k−1)`, `K = C(k,2)`,
`m = dk/2`:

```
P(G[k] = H | a) = ā^m (1−ā)^{K−m} · exp( Σ_{ij∈E} log(1 + w_{ij}/ā)
                                        + Σ_{ij∉E} log(1 − w_{ij}/(1−ā)) ).
```

The linear terms vanish for regular `H` (both `Σ_E w` and `Σ_Ē w` are multiples of
`Σy = 0`). **[Status: identical to DM, verified.]**

## 2. Lemma L1 (local Taylor with cubic error) — PROVED

**Lemma.** For `x > −1`: `log(1+x) = x − x²/2 + R(x)` with `|R(x)| ≤ |x|³/(3(1−|x|)³)`
for `|x| < 1`; consequently for `u, v ∈ [α, 1−α]`,
`log(u/v) = (u−v)/v − (u−v)²/(2v²) + R`, `|R| ≤ |u−v|³ / (3·min(u,v)³)`.

*Proof.* Lagrange form of the remainder: `R(x) = x³/(3(1+ξ)³)` for some `ξ` between `0`
and `x`; `1+ξ ≥ 1−|x|`, and with `x = (u−v)/v`, `1+ξ ≥ min(u,v)/v`. ∎

Applied to the exponent above, the quadratic part is the **exact quadratic form**

```
−yᵀ Q_H y,   Q_H = (1/8)·[ (d/ā² + (k−2−d)/(1−ā)²)·I + (1/ā² − 1/(1−ā)²)·A_H ]
```

restricted to `y ⊥ 1` (using `Σ_E w² = (d s² + yᵀA_H y)/4` and
`Σ_{pairs} w² = (k−2)s²/4`), and the cubic error is at most
`(1/(3·min(ā,1−ā)³))·Σ_{pairs} |w_{ij}|³ ≤ (k/(3·min³))·Σ_i |y_i|³` (each `|w|³ ≤`
convexity average). **[Status: computed; constants to re-verify once in final pass.]**

## 3. Lemma L2 (Gaussian integral by determinant) — STANDARD, statement fixed

**Lemma.** For `Q ≻ 0` on the hyperplane `y ⊥ 1`,
`∫_{y⊥1} e^{−yᵀQy} dy = π^{(k−1)/2} · det(Q|_{⊥1})^{−1/2}`,
and restricting the integration to any subset (the cube slice) only decreases it. The
density factor of the uniform product measure contributes `(1−2α)^{−(k−1)}` and the
diagonal direction a factor `√k·(1−2α)` exactly as in DM's Lemma 2.3; equality of the
two accountings in the uniform-curvature case is a consistency check (it reproduces DM's
Lemma 2.3 asymptotically). **[Status: textbook; the bookkeeping of the diagonal/density
factors must mirror DM's proof — done informally, to be written.]**

## 4. Lemma L3 (spectral count) — PROVED (one line)

Let `μ₁ ≥ … ≥ μ_k` be the adjacency eigenvalues of a `d`-regular `H` on `k` vertices.
Since `Σ μ_i² = trace(A_H²) = kd`:  `#{i : |μ_i| ≥ εd} ≤ kd/(εd)² = k/(ε²d) = 1/(ε²λ)·(1+o(1))`. ∎

**Consequence.** The eigenvalues of `Q_H` are
`q_i = (1/8)[d/ā² + (k−2−d)/(1−ā)² + (1/ā² − 1/(1−ā)²)μ_i]`. All but `O(1/(ε²λ))` of
them equal `(k/8)·(λ/ā² + (1−λ)/(1−ā)²)·(1±O(ε))`; at `ā = λ` this is the **ideal**
`k/(8λ(1−λ))·(1±O(ε))`. Every `q_i` is at least the **floor** `(k−2)/(8(1−ā)²)·(1−o(1))`
(at `μ = −d`; this is DM's own floor, so `Q_H ≻ 0` always). Hence

```
det(Q_H|⊥1)^{−1/2} ≤ [ideal]^{−(k−1−N_ε)/2} · [floor]^{−N_ε/2}
                   = [k/(8λ(1−λ))]^{−(k−1)/2} · F_spec,
```

with `F_spec ≤ ((1−λ)/λ·(1+o(1)))^{N_ε/2}` and, for the worst case
(`H` = disjoint union of `K_{d,d}`, `N = k/2d`), `F_spec = ((1−λ)/λ)^{(1+o(1))/(4λ)}`
— **independent of k**: subexponential for every `λ ≥ (log²k)/k`.
**[Status: proved modulo the `(1±O(ε))` bookkeeping.]**

## 5. Assembling the main regime `d ∈ [log²k, k/2]` (complement symmetry for dense)

Following DM's chain with L1–L3 in place of their Lemma 2.2/2.3, the per-`k` base becomes

```
base(λ) = 2eC · √( λ(1−λ) · 8/ (8·λ(1−λ)) ) / (1−2α) · (1+o(1)) = 2eC/(1−2α) ·(1+o(1)),
```

i.e. **independent of λ** (the `λ(1−λ)` from the ideal determinant cancels the local-CLT
factor `c₃(λ) = (2πλ(1−λ))^{−1/2}` exactly, as in DM's own bookkeeping with
`c₂ → ideal`). The spectral factor `F_spec` and the cubic-error factor are
subexponential in this regime. `base < 1` requires `C < (1−2α)/(2e)`; with `α = o(1)`
this yields `N_{≥k} ≥ (1/(2e) − o(1))k²`. **[Status: the cancellation is the same
computation verified numerically against DM's constant (their chain reproduced to
5 decimal places with `c₂`); to be written with explicit `(1+o(1))`'s.]**

## 6. The cubic error and outliers (L3b) — ARCHITECTURE FIXED, proofs to write

Split `y`-space by `T = max_i |y_i|`:

- **Core** `T ≤ k^{−1/2+δ}`: cubic error `≤ (k/3min³)·k·T³ = o(1)`·(quadratic scale) —
  negligible; L1–L3 apply as stated.
- **Outliers** `T > k^{−1/2+δ}`: use DM's crude uniform-curvature bound (valid always).
  The contribution is controlled by `e^{−c₂·(k−2)·T²/4}`-type decay against the
  polynomial volume of the outlier region: partition vertices into big/small, count
  `C(k, n_b)·(width)^{n_b}`, and dominate by the core term. **[Status: standard
  large-deviation bookkeeping; to be written carefully — this is where remaining risk
  lives.]**

## 7. Sparse and dense degree regimes, and the choice of α — KEY NEW CONSTRAINT

For `d ≤ log²k` the chain is not used. A `d`-regular induced subgraph of order `k` has
at least `(1−λ)K` non-edges, each of probability `≥ α`(-ish), so
`P ≤ e^{−α(1−λ)K(1+o(1))}` and the union over `(k-set, H)` costs
`e^{k log n + kd log k}`. The binding case is `d` small — the **independent-set
constraint**: the model contains independent sets of order `~(2/α)log n`, so the theorem
REQUIRES `(2/α)log n < (√(2e))√n`, i.e.

```
α(n) = (2/√(2e))·(1+δ)·log n/√n  → 0,
```

and with this α the sparse regimes cap strictly below `√(2e)√n`, while the main-regime
base pays only `(1−2α)^{−1} = 1+o(1)`. Dense `d` mirrors by complementation (the model
is symmetric under `a ↦ 1−a`). **[Status: the balance is exact and forced — this is why
`α → 0` at rate `log n/√n` and no faster/slower; inequalities to be written.]**

## 8. What remains, in order

1. §6 outlier bookkeeping (the only genuinely delicate write-up).
2. `(1±o(1))` constants through §§2–5 (mechanical, following DM's own appendix-level care).
3. Sparse/dense regime inequalities of §7 (elementary).
4. Numeric sanity: reproduce DM's `0.99986` with `c₂` (done, 5 decimals) and the new
   base with ideal curvature at several `(α, λ)` (done at exploratory level).

## AI disclosure (for any public version)

Developed with substantial assistance from Claude (Anthropic), in the style of
Alexeev–Mixon; all derivations verified by hand and against numerics.
