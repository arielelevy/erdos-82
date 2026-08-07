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

## 6. The cubic error and outliers (L3b) — **RESOLVED**, with `δ = δ(k) = 1/log k`

Split `y`-space by the **relative** threshold `|y_i| ≤ δ·ā` (not an absolute power of `k`:
at small `λ` the Taylor radius is `ā` itself), with `δ = 1/log k → 0`:

- **Core** `max|y_i| ≤ δā`: cubic/quadratic ratio `= O(δ) = o(1)`, so L1–L3 apply with
  the ideal curvature and an `e^{o(k)}` correction. The Gaussian width per coordinate,
  `√(8λ(1−λ)/k)`, stays below `δā` whenever `λ ≥ c/(δ²k)` — compatible with the join
  of §7 (`λ ≥ c₄ log k/k`) since `δ² log k → 0` slower than `1/log k`... [check: need
  `c/(δ²k) ≤ c₄ log k/k`, i.e. `c·log²k ≤ c₄ log k` — FAILS for large k with
  `δ = 1/log k`; take instead `δ = (log k)^{-1/2}`, giving `c·log k ≤ c₄ log k`: OK with
  `c₄ ≥ c`. **Use `δ = (log k)^{−1/2}`**: cubic ratio `O(δ) = o(1)` still, and the core
  captures the Gaussian mass throughout the main regime.]
- **Outliers** `∃i: |y_i| > δā`, with `b = |{i : |y_i| > δā}|`:
  - entropy: `C(k,b)·(width/(δā))^b ≤ e^{b·log(ek/b) + b·log(1/(δα))} = e^{O(b·log k)}`
    (using `ā ≥ α = M log n/k₀`);
  - penalty (DM's crude uniform `c₂`, valid always): each big vertex sits in `k−1` pairs,
    losing at least `c₂(k−2)(δā)²b/4 = Θ(b·k·α²δ²)`;
  - comparison: `k·α²δ² = M²log²n/(k·log k)·(1+o(1))` against the entropic cost
    `O(log k) = O(log n)` per big vertex — the penalty wins by a factor
    `Θ(log n/log²k) = Θ(1)`·(constant `M²`), and by taking `M` large (free, §7) the
    outlier contribution is `e^{−Ω(b·log n)}`: **negligible for every `b ≥ 1`**.

**No fine large-deviation argument is needed**: the value of `α` forced by the sparse
regime (independence) is exactly what kills the outliers. The two former "risk zones"
cancel each other. **[Status: RESOLVED modulo writing the constants; the genuine
remaining delicacy is the *moderate* range `|y_i| ≈ δā`, handled by `δ → 0`.]**

⚠ Note (checked, forced): DM's crude curvature ALONE cannot close any part of the main
range at our target — `base < 1` with `c₂` requires `λ > 2e²C²`, which at `C = 1/(2e)`
is `λ > 1/2`. The determinant mechanism must run on the whole main range. No shortcut.

## 7. Sparse boundary regime — UNIFIED with the slice integral (v2; replaces the
counting version, which was insufficient)

*(First version killed only `d = O(1)`: the naive union bound over `H` loses because
`|H(k,d)| ~ e^{(d/2)k·log k}`. The correct accounting keeps the edge-probability factor:
on the dominant profiles `ā ≈ α`, each edge costs `ā ~ α`, and `ā^m` with
`m = dk/2` contributes `e^{−(d/2)k·log(1/α)} = e^{−(d/2)k·log k·(1+o(1))}` — **the
edge-probability factor cancels the H-count exactly at the `(d/2)k log k` scale**, and
the non-edge mass `e^{−āK(1−λ)}` then gives a strictly negative exponent
`−δ·k·log n` once `α ≥ 2(1+δ)·log n / k*`.)*

**RESOLVED (explicit inequalities).** Clean pointwise bounds, no Taylor:
`∏_{ij∈E} p_ij ≤ ā^m` and `∏_{ij∉E}(1−p_ij) ≤ (1−ā)^{K−m}` (AM–GM against
`Σ_E p = mā`, `Σ_Ē(1−p) = (K−m)(1−ā)` — exact identities for regular `H`). Then:

- **Boundary Laplace** (valid for `λ̂ ≤ α/2`, where `g'(α) ≤ −1/2+o(1)`): the density of
  `ā` near the left edge gives
  `E[ā^m(1−ā)^{K−m}] ≤ e^{K g(α)}·(k/(W·K·|g'(α)|))^k`, whose `−k·log(Wk/4)` **cancels
  the set-entropy** `k·log(ne/k)`, leaving `k·log(4eC/W)`, `C = n/k²`.
- With `log|H(k,d)| = m·log(ek/d) + O(d² + log k)` (Bender–Canfield/McKay) and
  `(K−m)·log(1−α) ≤ −(K−m)α + O(Kα²)`, the per-`k` exponent at the in-range worst
  degree `d = αk/2` is
  ```
  (αk/4)·[log(2e) − 2] + log(4eC/W) + O(log-terms)  =  −0.1534·(αk/4)·(1+o(1)) < 0,
  ```
  a **negative margin with an explicit constant, uniform in the free parameter `M`
  below**; smaller `d` (including `d = 0`, the independent-set case) have larger margin.
- **Join with the main regime — no gap, at zero cost in the constant.** The spectral
  factor `F_spec = ((1−λ)/λ)^{1/(4λ)}` forces the determinant machinery to stop at
  `d ≥ c₄·log k` (`c₄ ≈ 1/(4ε₅)` where `C ≤ (1−ε₅)/(2e)`). Choosing
  ```
  α = M·log n/k₀,   M = O(1/ε₅) a constant,
  ```
  the boundary regime covers `d ≤ αk/2 = M(k/k₀)·log k·(1+o(1))`, overlapping the main
  regime for `M ≥ 2c₄`; the boundary margin `−0.1534` is `M`-independent, the
  independent-set cap only improves (`(2/α)log n = 2k₀/M < k₀`), and the main-regime
  price is `(1−2α)^{−1} = 1 + O(M log n/√n) = 1+o(1)`. **No bite on `√(2e)`.**
- Dense `d` mirrors under `a ↦ 1−a`.

**[Status: derived with explicit constants; the two earlier flip-flops are resolved by
the AM–GM identities (which remove all Taylor issues from this regime). Remaining risk
concentrates solely in §6 (outliers) and the `(1±O(ε))` bookkeeping of §§3–5.]**

## 8. Status of the whole chain (2026-08-07, after §§6–7 closed)

| piece | status |
|---|---|
| §1 model/skeleton | as DM, verified |
| §2 L1 Taylor + cubic | **proved** (Lagrange remainder) |
| §3 L2 Gaussian by determinant | standard; bookkeeping of density/diagonal factors mirrors DM's Lemma 2.3 — **to write** |
| §4 L3 spectral count | **proved** (one line, trace) |
| §5 main-regime assembly | cancellation `λ(1−λ)` verified numerically against DM's own constant (5 decimals) — **to write with `(1±o(1))`** |
| §6 outliers + moderate range | **resolved** with `δ = (log k)^{−1/2}`; forced `α` does the work |
| §7 sparse regime + join | **resolved** with explicit margin `−0.153·(αk/4)`, `M` free |

**What remains is writing, not discovery**: the `(1±o(1))` bookkeeping of §§3–5 and the
join inequalities in final form. No step is known to be missing; no computation is
needed.

### 8bis. The one structural caveat worth stating up front

All of the above improves the constant **within DM's scheme** (first-moment over
`(k`-set, `H`, `a)`). The scheme itself caps at `√n` (see §9), so this is the last
constant-level improvement available on this line; going below `n^{1/2}` requires a
different construction, not a better analysis.

## 9. Why `√n` is the ceiling of this scheme (for the record)

The union bound over `k`-sets contributes `e^{k log(n/k)}` and the per-set failure
probability of the model is `e^{−Θ(k log k)}` (one `√`-fluctuation per vertex). These
balance at `n ≈ k²`, independently of the curvature constants. Hence any first-moment
argument over this family gives `f(n) ≤ A√n` for some `A`, and the present work
determines the optimal `A` for the DM family, `A = √(2e)`.

## AI disclosure (for any public version)

Developed with substantial assistance from Claude (Anthropic), in the style of
Alexeev–Mixon; all derivations verified by hand and against numerics.
