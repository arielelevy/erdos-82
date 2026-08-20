# T5 (el teorema de tipos): el segundo momento inhomogéneo, REDUCIDO a un solo lema — y es el lema que el type-based ya anunció

> **Qué es esto.** El ítem 1 de las tareas pre-LaTeX del esqueleto: completar (o acotar
> con precisión) el segundo momento inhomogéneo del Teorema 3 de `teorema_pendiente`
> (`F ≥ m^{1/2−o(1)}` para grafos por tipos ⟹ #82 vale para todas las construcciones
> extremales conocidas). Resultado: leída la prueba REAL de KSW (arXiv:0808.2023,
> extraída del PDF), **toda la adaptación a la ventana es mecánica salvo UNA pieza**, que
> queda aislada con nombre — y es **el mismo lema perturbativo (McKay–Wormald en ventana
> casi homogénea) que el paper type-based ya anunció como trabajo en curso**. Una deuda,
> dos consumidores.
>
> Etiquetas: **lectura verificada (KSW §2–3 transcritos) / la adaptación: Derivada pieza
> por pieza / T5 queda como REDUCCIÓN al Lema L2.2-ventana / nada Probado nuevo hoy.**

---

## 1. La estructura real de KSW (extraída del PDF, no del abstract)

- `X = Σ_{|A|=k} X_A` cuenta los `k`-conjuntos `(k−1)/2`-regulares; `E[X] = C(n,k)·p_k`
  con `p_k = ((1+o(1))√(πk/2))^{−k}`; `E[X] = ω(1)^k` para `k = o(n^{2/3})`.
- **Chebyshev** (no Paley–Zygmund): `P[X>0] ≥ 1 − Var/E²` ⟹ whp si `Var = o(E²)`.
- `Var/E² ≤ Σ_i [C(k,i)C(n−k,k−i)/C(n,k)]·(p_{k,i}/p_k)` con
  `p_{k,i} = max_H P[regular | G[i] = H]`.
- **Lemma 3.1** (la cota de correlación): exponer `H → X` (cada vértice de `H` paga a lo
  sumo el binomio central: `≤ C/√(k−i)` por vértice) y después la probabilidad de que
  `G[X]` tenga la secuencia de grados requerida, acotada por **Lemma 2.2**:
  `P[G(k,½) tiene secuencia d] = O(p_k)` para TODA `d`.
- **Lemma 2.2 se prueba por bootstrapping genérico**: la secuencia más probable o es
  central (⟹ **Theorem 2.1** = enumeración McKay–Wormald, válida para densidades
  `λ ∈ (1/3, 2/3)` con desvíos `O(k^{1/2+ε})`) o tiene un vértice desviado (⟹ cola
  binomial `e^{−Ω(k^{2ε})}` + inducción con `p_{k−1}/p_k = Θ(√k)` — contradicción en
  `≤ k/2` pasos).
- Warm-up: eso solo da `k = o(√n)`. El `o(n^{2/3})` pleno usa su **Theorem 5.1**
  (enumeración de regulares que contienen un subgrafo dado — la parte dura del paper).

## 2. La adaptación a la ventana, pieza por pieza

Escenario post-banda (Fase 1 de `teorema_pendiente` §3.2): bloque de `M = m^{3/4}`
vértices, aristas independientes con `p_uv ∈ [q − w/2, q + w/2]`, `w = L·m^{−1/4}`,
objetivo `y = m^{1/2} = M^{2/3}`, `d = round(q(y−1))` con paridad. **El parámetro que
ordena todo**: `w·√y = L` — la ventana está EXACTAMENTE en la escala deriva ≍ fluctuación.

```
pieza                                  estado en la ventana
────────────────────────────────────  ─────────────────────────────────────────────
E[X] → ∞                               SOBREVIVE: el costo es e^{−O(L²)} POR VÉRTICE
                                       (deriva²/fluctuación² = y·w² = L² constante) —
                                       y es EXACTAMENTE lo que R1_p1_auditoria MIDIÓ
                                       (e^{−Θ(y)}, no e^{−Θ(y²)}); absorbido por la
                                       base ω(1) de E[X] = ω(1)^y
per-vértice de H (Lemma 3.1, parte 1)  SOBREVIVE: max punto de una Poisson-binomial
                                       ≤ C/σ (Rogozin/Berry–Esseen) — estándar
el ratio p_{k−1}/p_k = Θ(√k)           SOBREVIVE dado el caso central (misma cuenta)
bootstrapping de Lemma 2.2             GENÉRICO: cola Poisson-binomial + inducción —
                                       sólo consume el caso central
★ EL CASO CENTRAL (Theorem 2.1)        LA PIEZA: enumeración McKay–Wormald para el
                                       modelo VENTANA (p_uv variable con w√k = O(1))
balance de exponentes del Var          idéntico al de KSW una vez que el caso central
                                       da el factor C^t
Theorem 5.1 (para el n^{2/3} pleno)    misma situación: la versión ventana hereda de
                                       la pieza central
```

## 3. ★ El lema aislado — y su convergencia con el type-based

> **Lema L2.2-ventana (A PROBAR).** Para el modelo de aristas independientes con
> `p_uv ∈ [q − w/2, q + w/2]`, `q ∈ (1/3, 2/3)` constante, `w·√k ≤ L`: para toda
> secuencia `d`, `P[deg-seq = d] ≤ C(L)·k^{O(1)}·p_k^{hom(q)}` — el análogo del
> Lemma 2.2 de KSW, cuyo único insumo no genérico es la **enumeración McKay–Wormald
> con probabilidades en ventana casi homogénea**.

**Y ese es un lema que el repo ya debe**: la «ruta perturbativa de (LLT) (ventana casi
homogénea sobre McKay–Wormald / Liebenau–Wormald)» quedó **anunciada como trabajo en
curso en el paper type-based v2** (estado §0quater) y es pariente directo de (TRANS).
⟹ **probar L2.2-ventana paga DOS papers a la vez** (el condicional del type-based y el
T5 de éste).
✅ **La limitación de densidad quedó LEVANTADA el mismo día (PDF de LW leído)**: el
Theorem 2.1 de KSW pide `λ ∈ (1/3, 2/3)`, pero **Liebenau–Wormald (arXiv:1702.08373)
prueban la Binomial Approximation Conjecture para TODAS las densidades** (`1 ≤ d ≤ n−2`;
fórmula regular explícita transcrita del paper) ⟹ el caso central homogéneo vale en todo
`[p₀, 1−p₀]` usando LW en lugar de MW-1990 ⟹ **T5 se enuncia para `W` con valores en
cualquier `[p₀, 1−p₀]`** — cubre AKS (`¾`) y Dyson–McKay. La única pieza sigue siendo la
versión VENTANA (inhomogénea) del caso central.

## 4. Consecuencia para el esqueleto (la decisión de T5, ahora informada)

```
opción (a)  probar L2.2-ventana        = el trabajo matemático real; paga type-based + T5;
                                         género MW/LW perturbativo (anunciado, con dueño)
opción (b)  T5 como "Theorem modulo    honesto y estándar: el lema queda enunciado con
            Lemma L2.2-window"           su fuente esperada (methods of MW/LW)
opción (c)  T5 como sketch citado      la opción mínima del esqueleto original
```

La recomendación técnica: **(b)** para el paper A (el lema aislado y bien enunciado es
una contribución en sí — nombra la pieza), y **(a)** como línea propia después, porque
cobra doble. ⚠ Con la lección del gate fresca: (b) exige que el enunciado del lema en el
paper sea EXACTAMENTE el de §3, con la restricción de densidad declarada.

## 5. Fuentes

KSW arXiv:0808.2023 (PDF leído: Thm 1.1, Thm 2.1, Lemma 2.2 con prueba, §3 con (2) y
Lemma 3.1, warm-up). Liebenau–Wormald arXiv:1702.08373 (ya citado en el repo — chequear
rango de densidades antes de apoyarse). `R1_p1_auditoria_2026-08-17.md` (el costo
e^{−Θ(y)} por vértice, medido — el insumo empírico de E[X] en ventana).
