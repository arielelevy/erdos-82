# Ruta A: McKay 2011 (Thm 7, subgrafo INDUCIDO) — GATEADA: la composición §2ter tenía un BLOQUEANTE; queda como confirmación del caso todo-moderado, y (SW-2w) VUELVE A ABIERTO con un esquema nuevo (mini-pinneo + Ruta B)

> **Qué es esto (27/08; tercera iteración, POST-GATE).** La «Ruta A» de
> `vara_sw2_probado_2026-08-27.md` §1. Cita correcta: **B.D. McKay, *Subgraphs of dense
> random graphs with specified degrees*, CPC 20 (2011) = arXiv:1002.3018**, Thm 7
> (subgrafo inducido), textual en §1ter, PDF archivado.
>
> ⚠⚠ **GATE de §2ter (27/08 noche): 1 BLOQUEANTE + 2 GRAVES + 4 menores.** El
> bloqueante: la composición mezclaba DOS umbrales de salvajismo — `Ω` definido a
> `εq̄ = Θ(k)` mientras Thm 3 exige TODOS los no-pinneados en `O(n^{1/2+ε})`; el barrido
> de umbrales del gate muestra que **ningún umbral único repara pinneo + ruteo a la
> vez** (`s·τ² ≤ k^{3/2+3ε}` vs `≫ k²log k`, incompatible para `ε < 1/6`), y la banda
> `(k^{1/2+ε}, εq̄]` queda sin ruta (poblada: el pool es `e^{Θ(k)}`). ⟹ **«(SW-2w)
> DISUELTO» RETIRADO** (§3 reescrito abajo con el esquema que SÍ tiene forma de cerrar:
> mini-pinneo de `S₀∩W` + Ruta B). Graves: el conteo de bits salvajes era
> `t_w·t + C(t_w,2)` y el correcto es `C(t,2) − C(t_t,2)` (reparado, y da `C = 2`);
> «`t₁ = Θ(k)` vía McKay» es falso (Thm 7 capea `t = O(k^{1/2+ε})` y las correcciones
> piden `t = o((k/log k)^{1/4})`; el enunciado honesto es `t ≤ k^{1/5}`).
> **Lo verificado por el gate**: pasos 1/3/5 (pinneo estructural, `Σd′` fijo ⟹ `λ′`
> constante, Bayes con referencia `2^{−C(t,2)}` exacta), §1ter término a término contra
> el PDF, la aritmética interna del complemento, y un bonus: en `P_t` el lema hace falta
> para UNO solo de los dos cores del par.
>
> Etiquetas: **cita LEÍDA / §2ter: composición GATEADA — vale como lema para cores
> TODO-MODERADOS (§2ter′), NO cubre el rincón salvaje / §3: el esquema combinado
> (Esquema, sin gate) / test de forma k=7: criterio FALLADO, §5bis**.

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
- **Presupuesto de pins**: `X = C(t,2) = O(t²) ≪ n^{1+2ε}` ✓ hasta `t = O(k^{1/2+ε})`
  (⚠ gate M1: el «todo `t ≤ εk`» previo era falso — a `t = εk`, `t² ≫ k^{1+2ε}`; el
  tope operativo lo fijan las correcciones: `t ≤ k^{1/5}`).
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

## 2ter. LA COMPOSICIÓN, post-gate: el lema para cores TODO-MODERADOS (§2ter′) y por qué NO se extiende al rincón salvaje

> **Lema (fibras vía McKay, caso todo-moderado — §2ter′).** Sea `𝒲` la clase ventana
> sobre `r` vértices (ventanas de ancho 2, conteo global de altos fijo, densidad
> `q̄/r ∈ [ε₀, 1−ε₀]`), con **TODOS los `γ_u` en `|γ_u − q̄| ≤ C₁√(k log k)`** salvo un
> conjunto `Ω` con `|Ω| ≤ √k` y `|γ_u − q̄| ≤ r^{1/2+ε}` para `u ∈ Ω`… — es decir,
> spread global `O(n^{1/2+ε})` como Thm 3 EXIGE (⚠ gate: esto es una HIPÓTESIS, no sale
> de la banda `εq̄`). Sea `S₀` de tamaño **`t ≤ k^{1/5}`** (⚠ gate: no `Θ(k)`; las
> correcciones de Thm 7 piden `t = o((k/log k)^{1/4})`) y `H` cualquier patrón. Entonces:
> `P(compat | G[S₀]=H) ≤ C^{C(t,2)} · P(compat) · e^{o(1)}` con **`C = 2` absoluta**
> (⚠ gate: el conteo correcto de bits que tocan `Ω` es `C(t,2) − C(t_t,2)`; par
> moderado cuesta `2max(λ′,1−λ′) < 2`, par pinneado cuesta exactamente `2`).

**Prueba (composición).**
1. **Pinneo de filas salvajes.** Sea `ρ` = las filas completas de `Ω` (⚠ gate M2: el
   «`Ω ∪ (S₀∩Ω)`» previo era redundante). Entonces
   `P(H | compat) = E_ρ[ 1[ρ ⊇ H_Ω] · P(H_tt | compat, ρ) ]` donde `H_Ω` son los bits de
   `H` que tocan vértices salvajes y `H_tt = H` restringido a `S₀∖Ω`.
2. **Los bits pinneados, por la cota trivial** (⚠ conteo CORREGIDO por el gate — el
   previo `t_w·t + C(t_w,2)` sobreconta y rompe la cadena en `t_w = t`):
   `1[ρ ⊇ H_Ω] ≤ 1 = 2^{#H_Ω}·2^{−#H_Ω}` con `#H_Ω = C(t,2) − C(t_t,2) =
   t_w·t_t + C(t_w,2)` exacto ⟹ cada par que toca `Ω` aporta base exactamente `2`.
3. **La clase condicionada es del mismo tipo**: `{G : compat, filas(Ω) = ρ}` es una
   clase ventana sobre `r − |Ω|` vértices (compat es función del vector de grados;
   los grados restantes quedan en ventanas corridas por los bits de `ρ`, corrimiento
   `≤ |Ω| ≤ √k`), con `Σd′` FIJO (el original `Σd = Σγ + L` es fijo y `ρ` determina lo
   que se resta) ⟹ `λ′` constante sobre la clase, `λ′ = λ + O(√k/r)` ∈ franja media.
4. **Thm 7 sobre la clase condicionada**: hipótesis: `n′ = r − |Ω| ≥ r/2` ✓; spread de
   los `d_j` restantes: **`≤ C₁√(k log k) + √k = O(n′^{1/2+ε})` SÓLO por la hipótesis
   todo-moderado del lema** (⚠ gate: con la banda `εq̄` de la versión previa esto era un
   non sequitur — `εq̄ = Θ(n′)` está polinomialmente fuera de Thm 3); densidad en rango
   ✓; `m = t_t ≤ t ≤ k^{1/5} = O(n′^{1/2+ε})` ✓; correcciones `o(1)` a `t ≤ k^{1/5}`
   (§1ter, chequeadas término a término por el gate). Por secuencia `d′` y sumando la
   rebanada con `λ′` constante (paso 3):
   `P(H_tt | compat, ρ) ≤ max(λ′,1−λ′)^{C(t_t,2)}·e^{o(1)}`, **uniforme en `ρ`**.
5. **Reensamble**: `ratio = P(H|compat)·2^{C(t,2)} ≤ (2max(λ′,1−λ′))^{C(t_t,2)} ·
   2^{C(t,2)−C(t_t,2)} · e^{o(1)} ≤ 2^{C(t,2)}·e^{o(1)}`. ∎

**⚠ Por qué esto NO cubre el rincón salvaje (el bloqueante del gate).** El complemento
de la hipótesis todo-moderado NO es ruteable por fracción×crudo: con umbral de pinneo
`τ` y tope de pins `s`, el pinneo exige `s, τ ≤ O(n^{1/2+ε})` (Thm 3 + el corrimiento
entra al spread) ⟹ `s·τ² ≤ k^{3/2+3ε}`, y el ruteo exige `s·τ²/k ≫ k log k` ⟹
`s·τ² ≫ k² log k` — **incompatible para `ε < 1/6`** (y McKay no da `ε ≥ 1/6`: su `ε(a,b)`
es «sufficiently small»). La banda de deviaciones `(k^{1/2+ε}, εq̄]` queda sin dueño, y
está poblada (pool `e^{Θ(k)}` ⟹ deviación máxima `Θ(k)`). La Ruta B no tiene este
problema: su switching tolera `δ₅r` salvajes a banda `εq̄` SIN pinnearlos.

## 3. El esquema que SÍ tiene forma de cerrar (SW-2w): MINI-PINNEO + RUTA B — **Esquema (sin gate)**

La rigidez de McKay está en el spread GLOBAL; la tolerancia del switching está en los
salvajes NO tocados por los flips. Combinarlas:

1. Para un overlap `S₀` con `S₀∩W ≠ ∅` (`W` = salvajes a banda `εq̄`, `|W∩core| ≤ δ₅r`
   por la tipicalidad en fracción ya gateada): **pinnear SÓLO las filas de `S₀∩W`**
   (`t_w ≤ t = O(log k)` filas — corrimiento de ventanas `≤ t`, DESPRECIABLE: no se
   invoca Thm 3 para nada).
2. Los pares de `H` que tocan `S₀∩W`: **cota trivial, base 2** (el conteo corregido del
   paso 2 de §2ter).
3. La fibra restante (`H_tt` sobre `S₀∖W`, extremos todos típicos) **por RUTA B**: los
   flips del 3bis + (SW-1) + (SW-2 típico, PROBADO Y GATEADO en `vara_sw2_probado`),
   aplicados a la clase condicionada — que es una clase ventana del mismo tipo
   (ancho 2, `Σd′` fijo, banda `εq̄ + O(log k)`, `|W'| ≤ δ₅r`, extremos de flips ∉ W′)
   ⟹ costo `O(1)` por flip ⟹ `C^{t²}` con `C` absoluta.
4. Cores con `> δ₅r` salvajes: fracción `e^{−Θ(δ₅ε²k²)}` × crudo (ya gateado,
   `vara_sw2_probado` §4.3).

**Bonus del gate**: en `P_t = E_H[P(compat_R|H)·P(compat_{R′}|H)]` el lema hace falta
para UNO solo de los cores del par ⟹ los pares irrecuperables son «ambos malos»,
fracción al cuadrado.

**Y la β-independencia se recupera por ESTA vía** (no por McKay): la Ruta B da `C`
absoluta con `t` hasta `δ₂²q̄/16 = Θ(k)` (hipótesis del teorema SW-2 típico) ⟹
`t₁ = ln m/(2 ln C) = Θ(k) ≫ t₂` para cualquier `β = O(1)`. ⚠ Módulo lo que la Ruta B
ya debe: la escritura de (SW-1) («elemental dado (SW-2)», n3 §3bis, sin escribir) y el
gate de ESTE esquema.

## 4. Qué queda (post-gate)

1. **Gate del esquema §3** (mini-pinneo + Ruta B) — el nuevo camino a (SW-2w).
2. Escribir (SW-1) (el insumo de Ruta B que sigue «elemental, sin escribir»).
3. ✅ PDF archivado y los «⋯» de Thm 7 leídos (§1ter); §2ter′ queda como lema del caso
   todo-moderado y confirmación independiente de la conclusión de Ruta B en ese caso.
4. Encajar en (n3) la versión final (Ruta B + mini-pinneo), no §2ter′.

## 5. Estado de las dos rutas tras el gate

**La portadora es la RUTA B** (switching): típico probado y gateado, tolerancias anchas
donde importa, y con el mini-pinneo de §3 cubre (SW-2w) módulo su gate. **La Ruta A
queda como**: (a) la cita leída y archivada, (b) el lema §2ter′ del caso todo-moderado
(confirmación independiente por saddle-point de lo que el switching da en ese caso), y
(c) los pasos estructurales verificados (pinneo por filas, `Σd′` fijo ⟹ `λ′` constante)
que el esquema §3 reusa. No se descarta (regla: conservar alternativas).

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
