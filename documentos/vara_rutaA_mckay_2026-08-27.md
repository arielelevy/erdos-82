# Ruta A ESCRITA: McKay 2011 (Thm 7, subgrafo INDUCIDO) da el lema de fibras entero, con C absoluta — y (SW-2w) se DISUELVE

> **Qué es esto (27/08; segunda iteración, la composición completa).** La «Ruta A» de
> `vara_sw2_probado_2026-08-27.md` §1. La cita correcta NO es MW1990 (que no admite pins)
> sino **B.D. McKay, *Subgraphs of dense random graphs with specified degrees*,
> Combin. Probab. Comput. 20 (2011) 413–433 = arXiv:1002.3018** — y el objeto exacto que
> el lema de fibras necesita es su **Teorema 7 (subgrafo inducido)**, citado textual en
> §1ter. La composición completa está en §2ter: **el lema de fibras con `C < 4`
> ABSOLUTA, para todo `t` relevante, incluyendo el rincón salvaje** — (SW-2w) se
> disuelve vía pinneo de filas salvajes, y **β deja de ser bloqueante** (con `C`
> absoluta el régimen fino llega a `t = Θ(k)` sin ajuste).
>
> Etiquetas: **cita LEÍDA (Thm 3–4 y Thm 7, textuales) / composición: PROBADO módulo la
> cita (escrita en §2ter; gate pendiente) / test de forma a k=7: CRITERIO FALLADO,
> lectura en §5 (no toca la conclusión consumida, que tiene su test propio PASADO)**.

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

## 1ter. El Teorema 7 (subgrafo INDUCIDO), leído — el objeto exacto del lema de fibras

Bajo las condiciones del Thm 3, si `m = O(n^{1/2+ε})` y `x_{m+1} = ⋯ = x_n = 0`
(el patrón vive en los primeros `m` vértices):

```
P(G[los m vértices] = X^{[m]})  =  λ^X (1−λ)^{C(m,2)−X} ·
      exp( (2ω₁₁ − ω₀₂)/(4An) + m²/(2n) + ⋯ + O(n^{−b}) )
```

con `X = ½Σx_j` (aristas del patrón), `ω_{k,ℓ} = Σ_{j≤m}(d_j−d̄)^k(x_j−λ(m−1))^ℓ`,
`A = ½λ(1−λ)`, `λ = d̄/(n−1)`; el `O(n^{−b})` **uniforme** sobre las secuencias y
patrones que cumplen las condiciones. ⟹ es literalmente `P(G[S₀] = H)` con `m = t`,
`X = e(H)`.

✅ **Los «⋯», LEÍDOS DEL PDF** (27/08 tarde; archivado en
`paper/publicados/mckay2011_subgraphs_dense_1002.3018.pdf`, Thm 7 en p. 7). El
exponente completo es:
```
(2ω₁₁−ω₀₂)/(4An) + m²/(2n) + (1−2λ)ω₀₁/(4An) + (4ω₁₀ω₀₁−ω₀₁²−2ω₁₀²)/(8An²)
 + (2ω₁₁−ω₂₀−ω₀₂)m/(4An²) − (1−2λ)(ω₀₃+3ω₂₁−3ω₁₂)/(24A²n²) + O(n^{−b})
```
Magnitudes en nuestra aplicación (`n = r`, spread típico `s* = O(√(k log k))`,
`t ≤ Θ(log k)`): `ω₁₁/(4An) = O(t²√(log k/k))` · `ω₀₂/(4An) = O(t³/k)` ·
`m²/2n = O(t²/k)` · `ω₀₁/(4An) = O(t²/k)` · `ω₁₀²/(8An²) = O(t²log k/k)` ·
`ω₂₀m/(4An²) = O(t²log k/k)` · `ω₂₁/(24A²n²) = O(t²log k/k)` — **TODOS `o(1)`** ✓.
⚠ Decaen LENTO (`√(log k/k)`): a `k` chico son `Θ(1)`-o-más y dominan la forma — ver
§5bis. ★ Bonus del PDF: **Corollary 8** da la forma limpia
`λ^X(1−λ)^{C(m,2)−X}·exp(ω₁₁/(2An) − ω₀₂/(4An) + o(1))` bajo
`m(m + max_{j≤m}|d_j−d̄|) = o(An)` — que acá es `t·s* = √k·log^{3/2}k = o(k)` ✓ con
margen: **la cita más directa para la composición**. Y la nota del paper tras Thm 7:
«within the stated error term, the probability is independent of `d_{m+1},…,d_n` except
inasmuch as they contribute to `d̄` and `λ`» — exactamente lo que la suma sobre la
rebanada necesita.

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

## 2ter. LA COMPOSICIÓN, escrita — el lema de fibras con `C` absoluta, salvajes incluidos

> **Lema (fibras, vía McKay).** Sea `𝒲` la clase ventana sobre `r` vértices (ventanas
> de ancho 2, conteo global de altos fijo, densidad `q̄/r ∈ [ε₀, 1−ε₀]`), donde el
> conjunto salvaje `Ω := {u : |γ_u − q̄| > εq̄}` cumple **`|Ω| ≤ √k`**. Sea `S₀` de
> tamaño `t ≤ Θ(log k)` y `H` cualquier patrón. Entonces, con la medida ambiente
> uniforme (aristas iid ½):
> `P(compat | G[S₀]=H) ≤ C^{C(t,2)} · P(compat) · e^{o(1)}`, con
> **`C = 4·max(λ, 1−λ) < 4` ABSOLUTA**.

**Prueba (composición).**
1. **Pinneo de filas salvajes.** Sea `ρ` = las filas completas de `Ω ∪ (S₀∩Ω)`. Entonces
   `P(H | compat) = E_ρ[ 1[ρ ⊇ H_Ω] · P(H_tt | compat, ρ) ]` donde `H_Ω` son los bits de
   `H` que tocan vértices salvajes y `H_tt = H` restringido a `S₀∖Ω`.
2. **Los bits salvajes, por la cota trivial**: `1[ρ ⊇ H_Ω] ≤ 1 = 2^{#H_Ω} · 2^{−#H_Ω}`
   con `#H_Ω ≤ t_w·t` — contra la referencia uniforme `2^{−C(t,2)}` esto cuesta un
   factor `≤ 2^{t_w t + C(t_w,2)} ≤ 2^{C(t,2)}`-parte, absorbido en la base `C = 4`
   (= `2 · 2max(λ,1−λ)` repartido). **Acá muere (SW-2w): la tolerancia del consumidor
   admite CUALQUIER base constante, y los pares salvajes sólo aportan base 2.**
3. **La clase condicionada es del mismo tipo**: `{G : compat, filas(Ω) = ρ}` es una
   clase ventana sobre `r − |Ω|` vértices (compat es función del vector de grados;
   los grados restantes quedan en ventanas corridas por los bits de `ρ`, corrimiento
   `≤ |Ω| ≤ √k`), con `Σd′` FIJO (el original `Σd = Σγ + L` es fijo y `ρ` determina lo
   que se resta) ⟹ `λ′` constante sobre la clase, `λ′ = λ + O(√k/r)` ∈ franja media.
4. **Thm 7 sobre la clase condicionada**: hipótesis: `n′ = r − |Ω| ≥ r/2` ✓; spread de
   los `d_j` restantes `≤ O(√(k log k)) + √k = O(n′^{1/2+ε})` ✓ (todos típicos ±
   corrimiento); densidad en rango ✓; `m = |S₀∖Ω| ≤ t = O(log k) = O(n′^{1/2+ε})` ✓;
   correcciones `o(1)` (§1ter). Por secuencia de grados `d′` de la clase, y sumando la
   rebanada con `λ′` constante (paso 3):
   `P(H_tt | compat, ρ) = λ′^{e(H_tt)}(1−λ′)^{C(t_t,2)−e(H_tt)}·e^{o(1)}
   ≤ max(λ′,1−λ′)^{C(t_t,2)}·e^{o(1)}`, **uniforme en `ρ`**.
5. **Reensamble**: `P(H|compat) ≤ max(λ′,1−λ′)^{C(t_t,2)}·e^{o(1)}` por 1+4, y
   `ratio = P(H|compat)·2^{C(t,2)} ≤ (2max(λ′,1−λ′))^{C(t_t,2)} · 2^{t_w t + C(t_w,2)}
   · e^{o(1)} ≤ C^{C(t,2)}·e^{o(1)}`. ∎

**Los cores con `|Ω| > √k`** (la única exclusión): fracción
`≤ C(r,√k)·(e^{−Θ(ε²k)})^{√k} = e^{−Θ(ε²k^{3/2})}` de los cores (Hoeffding + unión) —
se rutean por **crudo × fracción**: `e^{−Θ(ε²k^{3/2})} · e^{βk log k} → 0` para
CUALQUIER `β = O(1)` ⟹ ni siquiera hace falta fijar β para esto. ⟹ **β deja de ser
bloqueante en toda la cadena**: con `C < 4` absoluta, el régimen fino de (n3) llega a
`t₁ = ln m/(2 ln 4) = Θ(k)` ≫ `t₂` sea cual sea la constante de `1/P` (la partición
original de n3 §2 vuelve a valer tal como estaba escrita).

## 3. Consecuencias sobre el mapa

- **(SW-2w) DISUELTO** (paso 2: cota trivial + base absorbida). El residuo de
  `vara_sw2_probado` §6 se cierra por esta vía.
- **«Fijar β» baja de bloqueante a cosmético** (sólo para specs numéricos del crudo).
- La **tercera clase de pares** (core salvaje / `S₀` limpio, gate 3) queda absorbida por
  el corte `|Ω| ≤ √k`: umbral más fino que el `δ₅r` del ruteo hipergeométrico previo.
- El lema resultante es MÁS FUERTE que el que (n3) §3 pedía: `C` absoluta y `t` hasta
  `Θ(log k)` con margen (las hipótesis de Thm 7 tolerarían hasta `t = O(n^{1/2+ε})`).

## 4. Qué queda (escritura menor + gate)

1. **Gate adversarial de §2ter** (regla del repo para todo Probado).
2. ✅ HECHO (27/08 tarde): PDF archivado
   (`paper/publicados/mckay2011_subgraphs_dense_1002.3018.pdf`) y los «⋯» de Thm 7
   LEÍDOS: todos los términos son `o(1)` en la aplicación (§1ter), y Corollary 8 da la
   cita directa.
3. Encajar en (n3): reemplazar el «lema de fibras C^{t²}» de `vara_n3_decorrelacion` §3
   por el Lema de §2ter (con su hipótesis `|Ω| ≤ √k` y el ruteo del complemento).

## 5. Qué queda de la Ruta B (el switching) tras esto

La Ruta A da el lema entero con `C` absoluta y sin (SW-2w). La Ruta B (flips + (SW-1) +
(SW-2) típico probado y gateado en `vara_sw2_probado`) queda como: (a) camino
autocontenido, (b) la evidencia mecánica verificada (MCMC k=20), y (c) respaldo si el
punto 4.2 (los «⋯» del PDF) revelara algo no visto. No se descarta (regla: conservar
alternativas).

## 5bis. Test de forma a `k = 7`: CRITERIO FALLADO — y la lectura

`codigo/vara_fibras_forma_mckay.py` (criterios F-1/F-2 prefijados): la predicción
asintótica `log₂ P(H|compat)` lineal en `e(H)` con pendiente `log₂(λ/(1−λ))` **NO se ve
a `k = 7`**: R² mayormente < 0,15 y pendientes con signo cambiado (celda 6: medida
−2,10 vs predicha +0,40 con R² 0,91 — lineal fuerte en la dirección CONTRARIA).
**(F-2) predijo «acuerdo direccional» y FALLÓ.** Lectura: a `k = 7` los términos de
corrección de Thm 7 son `Θ(1)`–`Θ(3)` (`m²/2n ≈ 0,64`; `ω₁₁/(4An)` hasta ≈ 3) y dominan
la forma — el signo de celda 6 es cualitativamente el término `ω₁₁` (presupuesto de
grados de `S₀`) — **hipótesis Medida-consistente, no verificada**. El test NO toca al
teorema (asintótico, probado en el paper) ni a la conclusión consumida (el cociente
`C^{t²}`, cuyo test exhaustivo propio a `k = 6,7` está PASADO con `C ≈ 1,5–2`
decreciente en `k` — `vara_n3_fibras.py`); sí registra que el régimen `o(1)` no se
alcanza a tamaños enumerables, coherente con el decaimiento `√(log k/k)` de §1ter.
Log: `resultados_funsearch/vara_fibras_forma_mckay.log`.
