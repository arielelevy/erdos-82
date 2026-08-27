# Ruta A VERIFICADA a nivel de enunciado: McKay 2011 da el lema de fibras entero (y probablemente el rincón salvaje)

> **Qué es esto (27/08).** La «Ruta A» de `vara_sw2_probado_2026-08-27.md` §1 decía:
> «enumeración MW/LW con aristas especificadas daría el lema de fibras de una — VERIFICAR
> LEYENDO el enunciado». Está leído. La cita correcta NO es MW1990 (que no admite pins)
> sino **B.D. McKay, *Subgraphs of dense random graphs with specified degrees*,
> Combin. Probab. Comput. 20 (2011) 413–433 = arXiv:1002.3018**, Teoremas 3–4.
>
> Etiquetas: **cita LEÍDA (enunciado exacto abajo) / chequeo de magnitudes: Cuenta /
> la composición final: ESCRITURA (pasos nombrados, §4)**.

## 1. El enunciado, leído (arXiv:1002.3018, Thm 3–4)

Hipótesis (Thm 3): constantes `a, b > 0` con `a + b < 1/2`; existe `ε = ε(a,b) > 0` tal
que si `d_j − d̄, x_j = O(n^{1/2+ε})` uniformemente, `X = O(n^{1+2ε})` (X = #aristas del
grafo pinneado, con `x_j` su secuencia de grados), y `min{d̄, n−d̄−1} ≥ n/(3a log n)`,
entonces, con `λ = d̄/(n−1)`:

```
P(G ∩ X = ∅)  =  (1−λ)^X · miss(d,X)          [G uniforme con secuencia de grados d]
P(X ⊆ G)      =  λ^X · hit(d,X)                [vía G(d−x, X)/G(d)]
```

con (Thm 4, completo):

```
miss = exp( λX/((1−λ)n) + λX₂/(2(1−λ)n) + λ(1−2λ)X₃/(6(1−λ)²n²) + λX²/((1−λ)n²)
            − D/(λ(1−λ)n²) − C₁₁/((1−λ)n) − (1−2λ)C₁₂/(2(1−λ)²n²) − C₂₁/(2(1−λ)²n²)
            + O(n^{−b}) )
hit  = exp( (1−λ)X/(λn) − (1+λ)X₂/(2λn) − (1+λ)(1+2λ)X₃/(6λ²n²) + (1−λ)X²/(λn²)
            − L/(λ(1−λ)n²) + C₁₁/(λn) + (1+2λ)C₁₂/(2λ²n²) − C₂₁/(2λ²n²) + O(n^{−b}) )
```

`X₂ = Σx_j²`, `X₃ = Σx_j³`, `δ_j = d_j − d̄ + λx_j`, `C₁₁ = Σδ_j x_j`, `C₁₂ = Σδ_j x_j²`,
`C₂₁ = Σδ_j² x_j`, `L = Σ_{jk∈X}(δ_j−x_j)(δ_k−x_k)`, `D = Σ_{jk∈X} δ_j δ_k`.

## 2. Chequeo de magnitudes para el lema de fibras — **Cuenta**

Aplicación: `n = r = k − w ≈ k/2` (el core), clase = rebanada ventana con anclas típicas,
pin = las `C(t,2)` aristas internas de `S₀` con la asignación `H` (contener las de `H`,
evitar las otras: la fórmula combinada es `G(d − x_H, X_{S₀})/G(d)`, presente en el paper
según su propio abstract/estructura — es el objeto `G(d−x, X)`).

- **Densidad**: franja media ⟹ `λ ∈ [c, 1−c]` ≫ `1/(3a log n)` ✓ holgadísimo.
- **Spread**: anclas típicas ⟹ `d_j − d̄ = O(√(k log k)) = O(n^{1/2+ε})` ✓ — y en forma
  de FRACCIÓN (todas salvo `δ₅r` peor que eso) la falla pesa `e^{−Θ(δ₅ k^{1+2ε})}`,
  superexponencial. **La banda que McKay pide es MUCHO más ancha que la `εq̄` del
  switching de `vara_sw2_probado`** — la tipicalidad se abarata.
- **Presupuesto de pins**: `X = C(t,2) = O(t²) ≪ n^{1+2ε}` ✓ para todo `t ≤ εk`, no sólo
  `t ≤ log k`.
- **Términos de corrección**, con `x_j ≤ t`, `|δ_j| = O(√(k log k) + t)`:
  `X/n = O(t²/k)` · `X₂/n = O(t³/k)` · `C₁₁/n = O(t²√(log k)/√k)` ·
  `C₂₁/n² = O(t² log k/k)` · `L/n² = O(t² log k/k)` · resto menores.
  **Para `t ≤ Θ(log k)` (todo lo que el ensamblaje consume, `vara_sw2_probado` §1a):
  TODOS son `o(1)`.** ⟹
```
P(G[S₀]=H | rebanada) = λ^{e(H)} (1−λ)^{C(t,2)−e(H)} · e^{o(1)}
⟹ ratio contra el uniforme 2^{−C(t,2)}:  ≤ (2·max(λ,1−λ))^{C(t,2)} · e^{o(1)}
⟹ LEMA DE FIBRAS con C = 2·max(λ,1−λ) < 2, ABSOLUTA
```
- **La rebanada**: `λ` es FIJO sobre la rebanada (`Σd` fijo — el mismo mecanismo de
  cancelación que `vara_8b_cita` §2) ⟹ el ratio es uniforme por secuencia y se suma. ✓
- Consistencia con lo medido: `C ≈ 1,5–2` del test exhaustivo de fibras
  (`vara_n3_fibras.py`: ratios `1,5 / 3,9` a `t = 2/3`) — `2·max(λ,1−λ)` con `λ` cerca de
  `1/2` da exactamente ese orden. ✓

## 3. El rincón salvaje (SW-2w), probablemente con la MISMA cita — **Cuenta (esquema)**

Para `S₀` con `t_w` vértices fuera de banda: **pinnear sus FILAS ENTERAS** como parte de
`X` (`|X| ≤ t_w·k + t² = O(k log k) ≪ n^{1+2ε}` ✓ el presupuesto de McKay lo banca).
Condicionado a las filas salvajes, la clase restante vive en `r − t_w` vértices TODOS
típicos (ventanas corridas en `≤ t_w`), y el pin restante es `H` sobre la parte típica ⟹
§2 aplica adentro; promediar sobre filas salvajes da la fibra completa. Falta escribir el
paso de promedio (la desigualdad por condicionamiento es por-fila, `sup` sobre filas
consistentes con `H`), pero no hay obstáculo de enunciado: **el rincón deja de necesitar
un argumento nuevo.**

## 4. Qué falta (escritura, pasos nombrados)

1. La fórmula combinada exacta `G(d−x_H, X_{S₀})/G(d)` citada con número de teorema del
   paper (leer el PDF; el HTML da Thm 3–4 y la estructura, el abstract confirma el objeto).
2. La suma sobre la rebanada (mecanismo `Σd` fijo, idéntico a `vara_8b_cita` §2).
3. El promedio del rincón salvaje (§3): condicionamiento por filas + sup.
4. Encajar en (n3): reemplaza al «lema de fibras C^{t²}» de `vara_n3_decorrelacion` §3
   en el rango `t ≤ Θ(log k)`, que por `vara_sw2_probado` §1a es todo lo que se consume.

## 5. Qué queda de la Ruta B (el switching) tras esto

La Ruta A, si la escritura de §4 no tropieza, **da el lema de fibras entero con C
absoluta y sin el residuo (SW-2w)**. La Ruta B (flips + (SW-1) + (SW-2) típico probado en
`vara_sw2_probado`) queda como: (a) camino autocontenido (sin cita externa más que MW/LW
que ya está), (b) la evidencia mecánica verificada (MCMC k=20), y (c) respaldo si la
fórmula combinada del paper tuviera alguna restricción no vista. No se descarta (regla:
conservar alternativas).
