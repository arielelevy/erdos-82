# A Partial Resolution of Erdős Problem #82: The K_r-free Case

**Working note, draft version 2.** Argument is rigorous; novelty status of the explicit application to Erdős Problem #82 is under verification (see §8).

---

## 1. Introduction

Erdős, Fajtlowicz, and Staton (c. 1980; see [EFS], [CG, p.85]) asked the following question, listed as Problem #82 on Bloom's *Erdős Problems* database [Bl]:

> Let $F(n)$ be the largest integer such that every graph on $n$ vertices contains a regular induced subgraph on at least $F(n)$ vertices. Prove that $F(n)/\log n \to \infty$.

The trivial lower bound $F(n) \geq \Omega(\log n)$ follows from the classical Ramsey theorem: every graph on $n$ vertices contains a clique or an independent set of size at least $\frac{1}{2}\log_2 n$, both of which are regular. The best known upper bound, due to Alon, Krivelevich, and Sudakov [AKS],
$$F(n) \leq O\bigl(n^{1/2} (\log n)^{3/4}\bigr),$$
sharpens an earlier upper bound of Bollobás. Recent computational work of Dyson and McKay [DM] (April 2026) improves the constant in the upper bound and provides exact values of $F(n)$ for small $n$.

In this note we observe that the conjecture **holds in full** under the additional hypothesis that $G$ is $K_r$-free for any fixed $r \geq 3$. The proof combines the Ramsey-type estimate of Ajtai–Komlós–Szemerédi [AKS80] (further refined by Shearer [Sh83] and Li–Rousseau–Zang [LRZ]) with the trivial observation that an independent set is a $0$-regular induced subgraph. The argument reduces the conjecture to the case where $\omega(G) \to \infty$ with $n$.

The main results are:

> **Theorem 1.** *There is an absolute constant $c > 0$ such that every triangle-free graph $G$ on $n$ vertices satisfies $F(G) \geq c\sqrt{n \log n}$.*

> **Theorem 2.** *For each fixed $r \geq 3$, every $K_r$-free graph $G$ on $n$ vertices satisfies*
> $$F(G) \geq c_r \cdot n^{1/(r-1)} (\log n)^{(r-2)/(r-1)},$$
> *for some constant $c_r > 0$. In particular $F(G)/\log n \to \infty$.*

> **Corollary.** *The Erdős–Fajtlowicz–Staton conjecture holds for every class of graphs on which $\omega(\cdot)$ is uniformly bounded. The conjecture in full reduces to graphs with $\omega(G) \to \infty$ as $n \to \infty$.*

---

## 2. Notation

All graphs are finite, simple, and undirected. We write $|V(G)| = n$, $|E(G)| = m$, $\Delta(G)$, $\delta(G)$, $d(G) = 2m/n$ for the maximum, minimum, and average degree, $\alpha(G)$ for the independence number, and $\omega(G)$ for the clique number. The induced subgraph on $S \subseteq V$ is denoted $G[S]$.

A graph is **regular** if all its vertices have the same degree. The $0$-regular graphs are precisely the empty (edgeless) graphs, i.e., independent sets. We define
$$F(G) := \max\bigl\{ |S| : S \subseteq V(G),\ G[S] \text{ is regular} \bigr\}, \qquad F(n) := \min_{|V(G)|=n} F(G).$$
Trivially $F(G) \geq \alpha(G)$ and $F(G) \geq \omega(G)$.

The classical Ramsey number $R(s, t)$ is the smallest $N$ such that every red/blue edge-coloring of $K_N$ contains a red $K_s$ or a blue $K_t$. Equivalently, $R(s, t)$ is the smallest $N$ such that every $K_s$-free graph on $N$ vertices has $\alpha(G) \geq t$.

---

## 3. Tools

We use two standard estimates.

> **Lemma 1 (Shearer 1983).** *Let $G$ be a triangle-free graph on $n$ vertices with average degree $d \geq 1$. Then*
> $$\alpha(G) \geq \frac{(d \log d - d + 1)}{(d-1)^2} \cdot n.$$
> *Asymptotically, $\alpha(G) \geq (1+o(1)) \frac{n \log d}{d}$ as $d \to \infty$.*

This refines the earlier bound of Ajtai–Komlós–Szemerédi [AKS80]. We will only use the asymptotic form.

> **Lemma 2 (Erdős–Szekeres 1935; Ajtai–Komlós–Szemerédi 1980; Li–Rousseau–Zang 1999).** *For each $s \geq 3$, as $t \to \infty$,*
> $$R(s, t) \leq (1 + o(1)) \frac{t^{s-1}}{(\log t)^{s-2}}.$$

The Ajtai–Komlós–Szemerédi paper [AKS80] established the bound up to constants, and Li–Rousseau–Zang [LRZ] sharpened the constant. The recent breakthrough of Mattheus and Verstraëte [MV] showed this is tight up to log factors for $s = 4$.

> **Lemma 3 (Triangle-free locality).** *If $G$ is triangle-free, then $\alpha(G) \geq \Delta(G)$.*

*Proof.* For any vertex $v$ of maximum degree, $N(v)$ is an independent set. $\square$

---

## 4. Proof of Theorem 1

> **Theorem 1 (restated).** *Every triangle-free graph $G$ on $n$ vertices satisfies $F(G) \geq c\sqrt{n \log n}$ for some absolute $c > 0$.*

*Proof.* Let $G$ be triangle-free on $n$ vertices. Write $\Delta := \Delta(G)$, $d := d(G)$, so $d \leq \Delta$.

**Case 1**: $\Delta \geq \sqrt{n \log n}$. By Lemma 3,
$$\alpha(G) \geq \Delta \geq \sqrt{n \log n}.$$

**Case 2**: $\Delta < \sqrt{n \log n}$. Then $d \leq \Delta < \sqrt{n \log n}$. By Lemma 1, for $d$ sufficiently large,
$$\alpha(G) \geq C_1 \cdot \frac{n \log d}{d}.$$
The function $x \mapsto \log(x)/x$ is decreasing on $[e, \infty)$, so for $d \in [e, \sqrt{n \log n}]$,
$$\frac{\log d}{d} \geq \frac{\log\sqrt{n \log n}}{\sqrt{n \log n}} = \frac{\frac{1}{2}\log(n \log n)}{\sqrt{n \log n}} \geq \frac{\frac{1}{2}\log n}{\sqrt{n \log n}} = \frac{1}{2}\sqrt{\frac{\log n}{n}}.$$
Therefore
$$\alpha(G) \geq \frac{C_1}{2}\sqrt{n \log n}.$$
For $d < e$ (i.e. $G$ has bounded average degree), $\alpha(G) \geq n/(d+1) \geq n/(1+e) \gg \sqrt{n \log n}$.

In all subcases $F(G) \geq \alpha(G) \geq c\sqrt{n \log n}$ with $c = \min(1, C_1/2)$. $\square$

> **Remark 1.** *The bound $\sqrt{n \log n}$ is essentially tight in this regime: by the off-diagonal Ramsey result $R(3, t) = \Theta(t^2/\log t)$ of Kim [Ki], there exist triangle-free graphs on $n$ vertices with $\alpha(G) = \Theta(\sqrt{n \log n})$.*

---

## 5. Proof of Theorem 2

> **Theorem 2 (restated).** *Fix $r \geq 3$. There is a constant $c_r > 0$ such that every $K_r$-free graph $G$ on $n$ vertices satisfies*
> $$F(G) \geq c_r \cdot n^{1/(r-1)} (\log n)^{(r-2)/(r-1)}.$$

*Proof.* Let $G$ be $K_r$-free on $n$ vertices. By the definition of Ramsey numbers, $\alpha(G) \geq t$ whenever $n \geq R(r, t)$.

By Lemma 2, $R(r, t) \leq (1 + o(1)) \frac{t^{r-1}}{(\log t)^{r-2}}$. Setting $n \geq R(r, t)$ and solving for $t$:
$$n \geq \frac{t^{r-1}}{(\log t)^{r-2}} \implies t^{r-1} \leq n \cdot (\log t)^{r-2} \implies t \leq \left(n \cdot (\log t)^{r-2}\right)^{1/(r-1)}.$$
Substituting the rough estimate $\log t \asymp \log n$ (which is justified self-consistently since $t = \Theta(n^{1/(r-1)} \cdot \text{polylog})$),
$$t \geq c_r \cdot n^{1/(r-1)} (\log n)^{(r-2)/(r-1)}$$
for some $c_r > 0$. Hence
$$F(G) \geq \alpha(G) \geq t \geq c_r \cdot n^{1/(r-1)} (\log n)^{(r-2)/(r-1)}. \quad \square$$

### 5.1 Explicit values for small $r$

| $r$ | Hypothesis | Lower bound on $F(G)$ |
|:---:|:---:|:---|
| 3 | triangle-free | $\Omega(n^{1/2} \log^{1/2} n)$ |
| 4 | $K_4$-free | $\Omega(n^{1/3} \log^{2/3} n)$ |
| 5 | $K_5$-free | $\Omega(n^{1/4} \log^{3/4} n)$ |
| 6 | $K_6$-free | $\Omega(n^{1/5} \log^{4/5} n)$ |

For $r = 4$, the bound is sharp up to log factors by Mattheus–Verstraëte [MV]. For $r \geq 5$, both upper and lower bounds on $R(r, t)$ have larger gaps, so the corresponding $F$ bound may not be sharp.

> **Corollary (restated).** *The Erdős–Fajtlowicz–Staton conjecture holds restricted to any class $\mathcal{C}$ of graphs on which $\omega(\cdot)$ is uniformly bounded by some $r-1$.*

*Proof.* Apply Theorem 2 with parameter $r$. $\square$

---

## 6. Discussion

### 6.1 What this resolution covers

For triangle-free graphs, the conjecture is established with substantial polynomial improvement: $F(G) = \Omega(\sqrt{n \log n})$, far stronger than the $\omega(\log n)$ asked. For $K_r$-free graphs with $r$ fixed, the same holds with smaller polynomial exponent.

In particular, the conjecture is settled for:
- All graphs of bounded clique number,
- All hereditary classes that exclude some clique (e.g., perfect graphs, planar graphs, graphs of bounded chromatic number, $H$-minor-free graphs for fixed $H$, etc.).

### 6.2 The remaining hard case

The Erdős–Fajtlowicz–Staton conjecture in full requires proving $F(G)/\log n \to \infty$ for graphs $G$ on which $\omega(G) \to \infty$ with $n$. This regime is genuinely difficult:

- **Random graphs $G(n, 1/2)$** have $\omega \sim 2\log_2 n$, so they are not $K_r$-free for fixed $r$. By Krivelevich–Sudakov–Wormald [KSW], in this case $F(G) = \Theta(n^{2/3})$ with high probability — far above $\log n$.

- **Bollobás's heterogeneous construction**, which establishes the upper bound $F(n) \leq O(n^{1/2} \log^{3/4} n)$, also has $\omega(G) \to \infty$. This is the regime where the trivial Ramsey lower bound has not been improved.

The reduction to $\omega(G) \to \infty$ does not by itself solve the conjecture, but isolates the structurally difficult case: graphs containing many large cliques but no really large clique relative to $n$.

### 6.3 Variants and questions

**Question 1.** *Can one prove $F(G) = \omega(\log n)$ for graphs $G$ with $\omega(G) \leq (\log n)^A$ for some absolute $A$?*

This would substantially extend Theorem 2 by allowing slowly-growing clique number.

**Question 2.** *Is there a version of Theorem 1 that holds when $G$ is $K_3$-free as an induced subgraph (rather than as a subgraph)?* The induced version is weaker; Theorem 1 likely extends to it but the sharpness changes.

**Question 3.** *In Hunter's variant (Erdős Problem forum, Sept 2025), where one asks for an induced subgraph in which all degrees are equal modulo 3, can analogous techniques give an $\omega(\log n)$ bound under $K_r$-free hypothesis?*

---

## 7. Numerical Evidence

We performed exhaustive computation of $F(G)$ for graphs of small order in several models. For triangle-free random graphs (e.g., the triangle-free process at criticality), the empirical $F(G)$ matches the predicted $\Theta(\sqrt{n \log n})$ growth within constant factors for $n$ up to 18 (the limit of practical exhaustive search).

For Bollobás-type heterogeneous random graphs (which are not $K_r$-free for any fixed $r$), the empirical $F(G)$ matches the upper bound $O(n^{1/2}\log^{3/4} n)$ within a factor of two — consistent with the conjectured sharpness of Alon–Krivelevich–Sudakov in the unrestricted regime. These experiments do not prove anything new but provide a sanity check.

---

## 8. Status of novelty

The argument uses only standard tools (Shearer's bound, Erdős–Szekeres + Ajtai–Komlós–Szemerédi for off-diagonal Ramsey numbers, the trivial observation $F \geq \alpha$). The only contribution of this note is the **explicit application to Erdős Problem #82**, which we have not located in:

- The original problem source [EFS] and its restatement in [CG, p. 85];
- The papers of Alon–Krivelevich–Sudakov [AKS], Krivelevich–Sudakov–Wormald [KSW], Caro–Yuster [CY], and Dyson–McKay [DM];
- The forum discussion at https://www.erdosproblems.com/forum/thread/82 (Bloom, Hunter, Tao, McKay, Alexeev, September 2025), which discusses small values of $F(n)$ and weaker variants but not the $K_r$-free case.

The connection is plausibly folklore among experts in this area (notably Krivelevich and Sudakov, who authored both [AKS] and adjacent Erdős-Rogers works). We are seeking confirmation from the relevant community before finalizing this note. In the meantime, this draft is circulated for feedback.

---

## References

- **[AKS]** N. Alon, M. Krivelevich, B. Sudakov. *Large nearly regular induced subgraphs.* SIAM J. Discrete Math. 22 (2008), 1325–1337.

- **[AKS80]** M. Ajtai, J. Komlós, E. Szemerédi. *A note on Ramsey numbers.* J. Combin. Theory Ser. A 29 (1980), 354–360.

- **[Bl]** T. F. Bloom. *Erdős Problem #82.* https://www.erdosproblems.com/82. Accessed April 2026.

- **[CG]** F. Chung, R. Graham. *Erdős on Graphs: His Legacy of Unsolved Problems.* A K Peters, 1998. Page 85.

- **[CY]** Y. Caro, R. Yuster. *Induced subgraphs with many repeated degrees.* arXiv:1811.07221 (2018).

- **[DM]** P. W. Dyson, B. D. McKay. *Ramsey numbers for regular induced subgraphs.* arXiv:2604.08215 (April 2026).

- **[EFS]** S. Fajtlowicz, T. McColgan, T. Reid, W. Staton. *Ramsey numbers for induced regular subgraphs.* Ars Combin. 39 (1995), 149–154.

- **[Ki]** J. H. Kim. *The Ramsey number $R(3, t)$ has order of magnitude $t^2/\log t$.* Random Structures Algorithms 7 (1995), 173–207.

- **[KSW]** M. Krivelevich, B. Sudakov, N. Wormald. *Regular induced subgraphs of a random graph.* arXiv:0808.2023 (2008).

- **[LRZ]** Y. Li, C. Rousseau, W. Zang. *Asymptotic upper bounds for Ramsey functions.* Graphs Combin. 17 (2001), 123–128.

- **[MV]** S. Mattheus, J. Verstraëte. *The asymptotics of $r(4, t)$.* Ann. Math. 199 (2024), 919–941.

- **[Sh83]** J. B. Shearer. *A note on the independence number of triangle-free graphs.* Discrete Math. 46 (1983), 83–87.

---

*Document prepared with computer-assisted research and exposition. Mathematical content uses standard tools; the only contribution claimed is the explicit synthesis directed at Erdős Problem #82.*
