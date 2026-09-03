# (COLA-e): síntesis de las tres sesiones frescas + el test del host código-ventana contra la vara

> **Qué es esto (02/09, noche).** Ariel pidió sesiones frescas con objetivo (COLA-e) (la cola de
> la energía de sesgos sobre `k`-conjuntos, `lema_host_casi_regular` §9). Tres agentes
> independientes por tres vías (A1 segundo momento · A2 punto fijo en el switching · A3
> contabilidad `ν_w`), más mi test del host que A1 construyó, pasado por los tres instrumentos
> de la vara. Resultado en una línea: **(COLA-e) es FALSO en la clase, y la vara NO lo necesita**;
> lo que queda es una cota de primer momento con holgura polinomial, (4a-ν), medida `≈ 1` en
> todos los hosts incluido el que refuta (COLA-e).
>
> Documentos: `COLAe_A1_segundo_momento_2026-09-02.md`, `COLAe_A2_punto_fijo_2026-09-02.md`,
> `COLAe_A3_markov_layercake_2026-09-02.md`; scripts `codigo/colae_a{1,2,3}.py`; el test del
> host: `codigo/resultados_funsearch/codigo_ventana/`.

---

## 1. A1 — segundo momento: (COLA-e) es FALSO en la clase — **Probado + Construcción + Medido**

- **Teorema A1 (Probado, `X = σ`)**: `√Var_S(e) ≤ √2·E[e] + Σ_j C(k,j)√(D_j⁺ + 6/m³)`, con `D_j` el
  término de **4 filas distintas** de la identidad En-K de orden 4
  (`m⁴Σ_J bias_J⁴ = Σ_{uvwz} e_j(σ_u⊙σ_v⊙σ_w⊙σ_z)`, verificada exacta `1,6e−18`). Toda la
  estadística de orden 4 que hace falta es `D_j`; los términos de coincidencia dan el `√2`
  gaussiano sin hipótesis.
- **`D_j` NO está controlado por (RB), (H2), `L∞` ni casi-regularidad** (dos intentos refutados;
  la ruta `L∞` da a lo sumo `Var/E² = O(k log m)`).
- ★ **El host código-ventana**: `W`, `|W| = m/2`; las filas `u ∉ W` restringidas a `W` son
  palabras de un coset `v₀+𝒞` de un código lineal aleatorio de dimensión `log₂(s/g)`, `g` filas
  por palabra; `G[W]`, `G[V∖W]` gnp. Para `J ∈ 𝒞^⊥` de peso par, `|bias_J| = ½` (verificado:
  fracción `g/s` exacta, `|bias| = 0,502`). **Cumple P1–P4, (H1) (acuerdo `½ ≤ 0,86`), (H2)
  (`B_spec = O(1)`), layer-cake y (RB)**, con `hom` greedy y grados de gnp. Y
  `Var/E² ≈ 2^{1−k} + (g/16)·m·(3/8)^k`: **`m^{0,264}` en el régimen `k = 0,52 log₂ m`**.
  ⟹ «`Var ≤ C·E²`» y (COLA-e) son **falsos en la clase**. Ninguna cota espectral/Frobenius puede
  dar `D_j` (mismo `m`, misma Frobenius, `B_spec` de gnp, `D_4·m² = +15` contra `±0,03`).
- Alternativa declarada: hipótesis **(H4)** `Σ_{|J|=j} bias_J⁴ ≤ C·C(m,j)/m²` — pero su negación no
  es homogénea (el host tiene `hom` de gnp): ninguna dicotomía Ramsey la entrega. Sería hipótesis.

## 2. A2 — punto fijo en el switching: NO cierra, y deja tres cosas — **Cuenta + Medido**

- **Corrección al exponente**: el switching sólo visita patrones ADMISIBLES (mediana 6 de 128 a
  `k=6`, fracción `≈ m^{−c/2}`), así que la uniformidad RMS de Parseval se paga con `m^{c/4}`
  extra: error relativo `√(Λ_Π·E_S[ẽ]/⟨μ(Π)⟩)`, exponente `(3c/2 + b₀ − 1)/2 = −0,01` con
  `c = 0,52, b₀ = 0,20`. **Cierra sólo si `c < (2/3)(1−b₀) = 0,533`.** Margen finísimo; y `e`
  tiene que ser la centrada (los sesgos de orden 1 dan `Θ(1)`).
- **La forma `sup` de (4a) es FALSA ya a `j = 1`**: la selección individual de un vértice llega a
  `3,5×` (por su clase `c_v = |N(v)∩J₀| + a_v + b_v`, ventana binomial de dos puntos, factor 6
  entre `c_v ∈ {0,4}` y `c_v = 2` — predicho por el modelo producto). La forma **`L¹`** se mantiene:
  `Λ^{(j)}` mediana `0,99–1,02`, máx `1,37`.
- **Desacople `L¹`** (Probado): `Λ_Π − 1 ≤ max_j √(κ_j(μ_j − 1))`, `κ_j` = curtosis de sesgos de
  orden `j` (sólo host), `μ_j` = solape de dos cores compatibles (sólo familia). **La cola
  reaparece como `κ_j`**, dominada por cuádruplas aditivas de filas `r_u⊕r_v = r_w⊕r_z`: la
  **energía aditiva de filas = (RANK-R), rama B**. (H2) no la da.
- El bootstrap un-vértice-por-vez no cierra: el backward es puntual (`L∞`, (IND-D) un nivel
  abajo), y la recursión en tamaño reintroduce `Var[ẽ]/E[ẽ]²` = (COLA-e).

## 3. A3 — la vara NO necesita (COLA-e): sólo (4a-ν) — **Cuenta exacta + Medido**

- Por celda `s_c ≤ s_c^{typ} + φ_c` (fracción de cores atípicos). Con la ruta típica dando
  `u_typ ≤ 0,947(1−κ₀)` (medido `0,56–0,66`), para todo `u > 0,947`:
  `q_w(u) ≤ m^{−0,04}/2 + ν_w(φ_c ≥ η)`, `η = 0,947^r/2 = m^{−0,0327}/2` en el peor `w`.
- **Identidad clave** (exacta `2e−16`): `E_{ν_w}[φ_c] = Σ_{F atyp} D(F)/Σ_F D(F)`, con `D(F) =
  Σ_{J₀⊆F} den(J₀)` el «grado de pares» del core: la media `ν_w` de la fracción atípica es la
  fracción atípica bajo el peso `D`.
- Markov en `e`: `E_ν[φ] ≤ Λ^D·E_unif[e]/τ`, (RB) da `E_unif[e] ≤ m^{−0,28}`; exponentes
  `0,28 − 0,0327 − 0,04 = 0,207` de HOLGURA. ⟹ lo que la vara necesita es
  > **(4a-ν)** `Λ^D := E_{ν_w}[E_{F∈𝔉_c}[e(F)]]/E_{S unif}[e(S)] ≤ (τ/4)·m^{0,207}` — primer momento,
  > pesado por `den²`, con holgura POLINOMIAL (no `e^{O(1)}`). Medido `Λ^D/Λ = 0,998–1,022`, 32/32.
- Definición de «típico» estable bajo el switching, en dos niveles (fuente `e ≤ τ/2`, destino
  `e ≤ τ`), con la identidad `e(F−x+y) = e(F) − e_x(F) + e_y(F−x+y)`. ⚠ Corrección a mi
  encargo: cada vértice carga `≈ ½` de la energía del core (el orden dominante es `j ≈ k/2`), no
  `1/k`. Switching de §3.3 verificado 100 % (imagen compatible, mismo `(q,p_a,p_b)`, `h_i`
  flipeado); fuga de típicos `0–1,6 %` (`C = 2`), `5,7–10,1 %` (`C = 1,25`), una fila FALLADA
  al criterio `≤ 10 %` (10,08 %) y declarada.

## 4. El test decisivo: el host código-ventana contra la VARA — **Medido**

El host de A1 refuta (COLA-e) con cola `m^{0,26}`. Si la vara dependiera de la cola, tendría
que inflarse ahí. Tres instrumentos, `k = 6`, `w = 2`:

```
                         m=64: cv g=2 / g=4 (2 seeds)     gnp m=64 (3)      m=128: cv g=2 / g=4    gnp m=128 (2)
 tasa_lam OOS (Julia)    0,626 0,611 / 0,634 0,618       0,598–0,619       0,738 / 0,728          0,733 / 0,696
 hom (B&B exacto)        8–9                             8–9               8 / 9                  9 / 8
 Λ_j crudo j=1..6        0,93 1,01 1,02 1,06 1,01 1,01 (g=2) · 0,86 1,06 0,98 1,01 0,98 0,96 (g=4)   gnp: 0,98 1,08 0,97 1,00 1,00 0,99
 Λ_col                   1,009 / 1,004                   1,003
 Λ_marg/Λ (20 celdas)    0,14 / 0,16                     0,37              (ruidoso: 20 celdas)
```

⟹ **el host con la cola más pesada de la clase tiene alineación al nivel gnp a `m = 64` y `128`,
`Λ_j ≈ 1` en todos los órdenes y `Λ_col = 1,00`.** La cota de RAZÓN que la vara necesita
((4a-ν)) se cumple donde (COLA-e) falla. (COLA-e) era un intermedio demasiado fuerte.

## 5. Estado de la vara tras la sesión

```
(COLA-e)                 FALSO en la clase (A1, host código-ventana)  ⟹  RETIRADO como intermedio
lo que la vara necesita  (4a-ν): Λ^D ≤ (τ/4)·m^{0,207}   (A3)   MEDIDO ≈ 1 en 7 familias, incl. la de cola pesada
forma sup de (4a)        FALSA (A2, selección individual 3,5×)  ⟹  el enunciado va en L¹/ν_w, como A3 lo escribe
ruta de prueba de (4a-ν) (i) switching agregado: exponente −0,01, pide c < 0,533 (A2) — margen finísimo
                         (ii) cota de razón P(W | F∈𝒜)/P(W) ≤ e^{O(1)} por clase atípica (A1 §6) — nuevo
                         (iii) via κ_j = O(1) = energía aditiva de filas = (RANK-R)/rama B (A2) — (H2) no alcanza
la ruta típica           CLT local k-dim sobre cores típicos (MW), con la definición estable de A3 — ESCRITURA técnica
```

## 6. La ruta (ii) testeada: la clase atípica NO mueve la ventana (03/09) — **Medido**

`codigo/k3_razon_atipica.py` (criterios RZ-1..4 prefijados). En el host código-ventana, para `J ⊆ W`
de tamaño 4 en el dual del código (`|bias_J| ≥ 0,4`; hay 2057/4002 de 35.960 en `g = 2/4`),
`r_J := P(W(F) | F ⊇ J)/P(W(F))` con `W(F)` = `G[F]` ventana-regular (grados internos en `{q,q+1}`),
contra `J` al azar del mismo tamaño en `W` (`|bias| < 0,25`); 25 `J` por clase, `F` exhaustivo/60k:

```
                    k=6: r_J duales  med/min/max      r_J azar med/min/max      sep    k=8: duales med      azar med    sep
 cv g=2 (m=64)      1,08 / 0,35 / 2,64                0,88 / 0,34 / 2,22        1,23   1,12               0,67        1,66
 cv g=4 (m=64)      0,75 / 0,18 / 3,88                0,74 / 0,12 / 1,81        1,01   0,99               0,72        1,38
 gnp (control)      0,83 (48 J "duales" espurios)     0,83 / 0,37 / 2,05        1,00   1,00               0,89        1,12
```

**RZ-1..4 pasan 6/6**: la razón de ventana condicionada a contener un `J` de sesgo ½ es
`e^{O(1)}` y **no se separa de la de un `J` al azar** más que `1,0–1,7×` en la mediana (la
dispersión `0,2–3,9` es la variación genérica `J`-a-`J` por la estructura interna de `G[J]`, igual
en gnp). ⟹ la conjetura de A1 §6 se confirma en su propio host: la clase atípica impone
PARIDAD, no ventana, y la cota de razón `P(W | F ∈ 𝒜)/P(W) = e^{O(1)}` — que es lo que (4a-ν)
consume — se cumple exactamente donde (COLA-e) falla.

**Lectura.** La sesión cerró un intermedio falso y lo reemplazó por el enunciado mínimo que la
vara consume, con holgura polinomial y medido a favor en el host que rompe la versión fuerte. El
abierto es (4a-ν). De las tres rutas, la (ii) es la que tiene forma de lema nuevo y test concreto
(el host código-ventana: calcular `P(W(F) | F ⊇ J)` para `J ∈ 𝒞^⊥`, que sólo impone PARIDAD de
`|N(u)∩J|` sobre media población, y ver que es `e^{O(j)}·P(W)`); la (iii) conecta la vara con la
rama B por segunda vez (la primera fue el eslabón 2 de `vara_1r_eta` §4: cuádruplas aditivas).
