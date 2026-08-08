# R2: la suma de Gauss en el slice — supermartingala de exposición y la contabilidad correcta

**2026-08-08 (madrugada, sesión #82).** La pieza central de R2
(`R2_gauss_rango_2026-08-08.md` §5.1): acotar `|E_{|S|=y}[(−1)^{Q_B(S)}]|` para el slice
ralo. Tres avances y una corrección de contabilidad que cambia el plan.
Etiquetas: **Probado / Esquema / Abierto**.

## 1. Lema S2 (supermartingala de exposición) — **Probado, tres líneas**

Exponer `S` secuencialmente (`v_1, …, v_y` uniformes sin reemplazo). El paso `j` suma a
`e_B(S)` el flip `L_j = e_B(v_j, S_{j−1}) mod 2`. Por torre de esperanzas condicionales:

> **Lema S2.** `|E[(−1)^{e_B(S)}]| ≤ E[ Π_{j=1}^{y} g_j ]`, donde
> `g_j = |1 − 2π_j(S_{j−1})|` y `π_j = P_{v_j}(L_j impar | S_{j−1})`.
>
> *Prueba.* `E[(−1)^{e_B(S)}] = E[Π_j (−1)^{L_j}]`; condicionando paso a paso,
> `|E[(−1)^{L_j} | S_{j−1}]| = |1−2π_j|`, y `|E[XY]| ≤ E[|X|·|E[Y|ℱ]|]` itera. ∎

Exacta, sin pérdida, y válida para cualquier `B` y cualquier medida de exposición.

## 2. La reducción a UNA dimensión (Esquema)

`π_j` = fracción de vértices `v` fuera de `S_{j−1}` con `deg_B(v, S_{j−1})` **impar** —
equidistribución de paridad de UN grado, no del vector. Falla sólo si:

- **soporte localizado**: los `v` con `deg_B(v) ≲ m/y` nunca ven a `S_{j−1}`. Para la
  frecuencia `a` con `B_a` = aristas cruzantes de `(A₀, A₁)`: pasa cuando
  `|A₁| ≲ m/(ηy) = m^{1−c+o(1)}` — exactamente las frecuencias que se **marginalizan**
  (`S ∩ A₁ = ∅` con probabilidad `1−o(1)`); el umbral de la dicotomía
  spread/localizada **emerge solo**: `m/(ηy)`.
- **correlación estructural**: muchos `v` con paridad correlacionada ⟺ filas de `B`
  casi-iguales ⟺ **rango/gemelos** (el motor de Gauss-rango del §2 de la nota anterior)
  ⟹ A1. La fairness-whp por paso se prueba con el segundo momento sobre `T` (las
  paridades de dos vértices se decorrelacionan salvo filas gemelas).

## 3. ★ La corrección de contabilidad (el hallazgo de la pasada)

La cuenta ingenua NO cierra y hay que saberlo: S2 da a lo sumo factor `½` por paso ⟹
`|F| ≤ 2^{−y} = m^{−c}`, y el CLT local tiene `2^y = m^{c}` frecuencias: la unión queda
**exactamente en el borde**. La contabilidad correcta es **por coordenada de la
frecuencia**, no por paso:

> Para `a` de peso `w` (número de coordenadas no nulas), el decaimiento verdadero es
> `≈ (1−2η)^{y·w}` con `η` = cota de densidad de pares del host (`q ∈ [η, 1−η]`):
> **cada coordenada** de `a` aporta un factor `m^{−c·log₂(1/(1−2η))}` (el caso `w = 1`
> es elemental: `|E[(−1)^{deg_S(v)}]| ≈ |1−2q̄|^{y−1}`). La suma sobre frecuencias
> ```
> Σ_w C(y,w)·(1−2η)^{yw} ≈ y·m^{−c·κ(η)} → 0
> ```
> converge **con margen**, para cualquier `η > 0`.

El trabajo técnico queda donde debe: las **interacciones** entre coordenadas de `a` (que
el decaimiento por coordenada no se cancele entre sí) — y eso es exactamente la estructura
de covarianzas de codegrees `(σ²−ρ)(I+J)` **que el proyecto ya modeló y midió** (el
determinante de §4octies, sd 0.160 contra conteo exhaustivo). La maquinaria empírica
existente es el andamio de la prueba.

## 4. Estado del programa R2 tras esta pasada

```
Lema S2 (exposición, exacto)                     PROBADO
Reducción a paridad 1-dim + umbral m/(ηy)        ESQUEMA   (segundo momento sobre T)
Marginalización de frecuencias localizadas       ESQUEMA   (S∩A₁ = ∅ whp; formalizar)
Correlación estructural ⟹ rango/gemelos ⟹ A1     ESQUEMA   (motor Gauss-rango + Lema 7.2)
Contabilidad por coordenada ((1−2η)^{yw})        ESQUEMA   caso w=1 elemental; interacciones =
                                                          covarianza de codegrees (medida)
Ensamblaje ⟹ M2-min (hosts sin gemelos)          ABIERTO   la redacción con cuantificadores
```

**La foto**: la pieza central de R2 ya no es una esperanza — tiene una desigualdad exacta
(S2), un umbral de dicotomía que emerge solo (`m/(ηy)`), la contabilidad correcta
identificada (por coordenada, con margen), y todos los modos de falla con dueño
(localizado → marginalizar; correlacionado → gemelos → A1). Lo abierto es ensamblaje con
cuantificadores — la clase de trabajo que este proyecto sabe hacer y donde encuentra sus
errores. El orden: (1) fairness-whp (segundo momento), (2) `w = 1` riguroso en el slice,
(3) interacciones vía covarianza, (4) ensamblar M2-min sin gemelos, (5) enchufar T v2 para
el caso gemelo, y con eso **Teorema (RAM) módulo M1 + banda rala**.
