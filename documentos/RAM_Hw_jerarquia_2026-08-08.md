# (H_w) formalizada: la jerarquía de gaps XOR es una norma de grupo, y su bola son los XOR-módulos

**2026-08-08 (noche, cierre del frente).** Formalización del casillero (H_w) del Teorema
Ψ (`R2_Rcount_capa2_2026-08-08.md`), con la palanca de P27b (promovida en la revisión de
planes). El patrón de R1 se repite un nivel más arriba: **otra norma de grupo**, con el
núcleo ya medido por el proyecto y las fallas con estructura de coset.
Etiquetas: **Probado / Medido / Conjetura**.

## 1. La identidad lineal y la norma

Para `c ⊆ [m]`, el conjunto impar es la imagen de un mapa lineal sobre F₂:

```
O_c = supp(A·1_c)   (fuera de c),      ‖x‖_A := wt(A·x) .
```

`‖·‖_A` es **norma de grupo** en `F₂^m` (`‖x+x'‖ ≤ ‖x‖+‖x'‖`, por subaditividad del
peso). Su núcleo es `ker_{F₂}(A)` — **ya medido por el proyecto**: corank mediana 2,
plano hasta `n = 1024` (la medición del lift de Gallai). La jerarquía completa es:

> **(H_w)**: los vectores de peso `w` no entran en la bola-`ε` de `‖·‖_A` ni en su
> co-bola (`‖x‖_A ≥ (1−ε)m`), salvo una fracción `δ_w`.

- `w = 1`: `‖e_u‖_A = deg(u)` — **es la normalización** (N1)+(N2). Probado como hipótesis.
- `w = 2`: `‖e_u ⊕ e_v‖_A = |D_uv|` — **es el gap de gemelos** (Lema D, `x̄ ≈ 0.5` medido).
  La hipótesis que M2-min ya carga.
- `w ≥ 3`: nueva. Una falla de orden `w` dice: existe `u` y `c′` con `|c′| = w−1` tal que
  `dist(A_u, Σ_{u'∈c′}A_{u'}) ≤ εm` — **un XOR-gemelo de orden w**: una fila que es
  combinación XOR aproximada de `w−1` otras. Es la generalización exacta de "gemelo"
  (`w = 2`: fila ≈ otra fila).

## 2. La estructura de las fallas — bola ⟹ coset

Por la norma: si `c` y `c'` son fallas-`ε` del lado bajo, `c Δ c'` es falla-`2ε` — las
fallas se **acumulan en subespacios aproximados** (el mismo fenómeno que R1 un nivel
abajo). En el contraejemplo canónico las fallas son exactamente el coset "subconjuntos
pares de `Y`" (los bloques cancelan el término `𝟙_{A₀}`). **Medido**
(`codigo/medir_hw_colas.py`, colas `P(β_c > 3·piso)`, piso `= √(2/πm)`):

```
                      w=1     w=2     w=3     w=4     w=5     w=6
3 minimizadores      .01–.11  .01–.02  .015    .02     .03     .04
G(40,½)              .07     .016    .02     .03     .017    .025
contraejemplo        .477    .428    .118    .127    .036    .043
```

Los hosts reales tienen colas finas (≈ gaussianas a `3σ`); el contraejemplo carga **la
mitad de la masa** en la cola exactamente en `w = 1, 2` — sus XOR-módulos, donde la
teoría los pone — y decae a lo normal en `w ≥ 5`. (El `w=1` de `h = 0.05` refleja la
heterogeneidad de grados del modelo — consistente.)

⚠ **Caveat de escala** (misma lección que Ψ-q): el umbral del Teorema Ψ es `y^{−2}`,
**asintótico** — a `m` computable el piso `√(2/πm) ≈ 0.13` lo excede. La jerarquía se
valida a `m` finito por sus colas relativas al piso (arriba), no por el umbral absoluto;
el teorema pide `m ≫ log⁴m`, que es gratis asintóticamente.

## 3. El candidato de formalización (P27b): no-graphon cuantitativo

Los XOR-módulos de orden bajo son la firma algebraica de estructura de bloques
(blow-up/step-graphon: bloques ⟹ filas iguales por bloque ⟹ cancelaciones XOR exactas).
El enunciado candidato que uniría todo:

> **Conjetura (H ⟸ no-step).** Si `G` está a distancia de corte `≥ η` de todo
> step-graphon con `≤ K` bloques, entonces (H_w) vale para todo `w ≤ w₀(K, η)` con
> `ε(η)` y `δ_w` exponencialmente chica.
>
> Y el recíproco estructural: una falla de (H_w) con masa `δ_w` grande produce un
> casi-módulo/casi-blow-up ⟹ la rama N5 (recursión) o A1 (gemelos) absorben.

Con esto la dicotomía de M2-min quedaría **a nivel de host y con un solo parámetro**
(distancia de corte a steps): los hosts cerca de steps van a la rama estructural (que el
proyecto tiene probada para blow-ups exactos), los lejos cumplen (H_w) y el Teorema Ψ
corre. La conjetura es del tamaño de un lema de regularidad débil cuantitativo — trabajo
técnico con literatura (Frieze–Kannan), no idea faltante.

## 4. Estado

```
O_c = supp(A·1_c); ‖·‖_A norma; núcleo = ker A     PROBADO   (corank ≈ 2 ya medido)
(H_1) = normalización, (H_2) = gap de gemelos       PROBADO   son las hipótesis existentes
Falla de orden w = XOR-gemelo (fila ≈ XOR de w−1)   PROBADO   identidad, no estimación
Fallas ⟹ coset (bola de norma)                      PROBADO   cerradas bajo Δ hasta 2ε
Colas medidas: reales finas, contraejemplo gordo     MEDIDO    exactamente en w = 1,2
(H ⟸ no-step) — el puente P27b                      CONJETURA la pieza de formalización
```

**La foto final de la noche**: los tres niveles del problema — sesgo de una frecuencia
(R1: `rank(M_a)`), balance de un conjunto impar ((H_w): `wt(A·x)`), y estructura de host
(casi-módulos / distancia a steps) — resultaron ser **la misma álgebra lineal sobre F₂ en
tres escalas**, cada una con su norma de grupo, su núcleo chico (paridad; ker A) y sus
fallas en cosets. Lo que queda de M2-min: el ensamblaje (bookkeeping) y la conjetura
(H ⟸ no-step) — un lema tipo Frieze–Kannan, con dueño y literatura.
