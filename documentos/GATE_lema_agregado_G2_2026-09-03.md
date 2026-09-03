# GATE G2 del Lema Agregado (H∞) — Pasos 3, 4, 5, 5′b, 6 de §3, la versión de anclas de §3bis y §4

> **Qué es esto (03/09).** Gate adversarial del vector «error, masa admisible, CS por clases, cociente,
> anclas condicionadas, exponentes» de `documentos/lema_agregado_Hinf_2026-09-03.md`. Código:
> `codigo/gate_lema_agregado_g2.py` (fase 1: `python gate_lema_agregado_g2.py --m 32 40 --n 12`; fase 2:
> `--fase2 --m 32 40 48 --n 8`; el bloque de clases/exponentes: `contraejemplo_clases()`). Logs:
> `codigo/resultados_funsearch/gate_lema_agregado_g2_base.log`, `..._fase2.log`, `..._clases.log`.
> Predicado de compatibilidad: copia literal de `lema_host_anclas.celda` (`compat_slice`), y un `Π_T`
> ANALÍTICO validado contra la enumeración de los `2^s` patrones: **7599/7599 T, 0 diferencias** en
> `|Π_T|`, `μ(Π_T)` (1e-12) y las masas por configuración `h` de las anclas (gnp, perfil, `w = 2, 3`).
>
> **Veredicto global: 1 BLOQUEANTE (§3bis, «condicionar a las otras anclas es gratis» — FALSO en la
> masa y la cadena `(1+ε)^w` sólo cubre `w ≤ 0,21k`, no la franja media), con CORRECCIÓN que lo repara
> (la versión FIRMADA del conteo directo: error ABSOLUTO, cubre todo `w`); 3 GRAVES (Paso 4: el
> exponente de la masa es `≈ −0,62c`, no `−c/2`, y la cota es sobre el PROMEDIO por `T` admisible, no
> por `S`; Paso 5/5′: el obstáculo `γ^s` y la cláusula de `L` niveles son artefactos de la forma (CD)
> con peso producto — la forma directa (DIR) no los tiene, y la desigualdad con `√(#clases)` es FALSA
> para el peso producto; Paso 6: «para todo `t`» falla en las colas de `t`, hay que restringir al
> bulk); el resto OK. Exponente final corregido: `(1,62c − 1)/2 + η = −0,08 + η` (c = 0,52), condición
> de cierre `c < 0,62` (T1 y T2 adentro, con margen `0,06–0,07`, no `0,10`).

---

## 0. Qué se midió (y qué NO se midió)

Hosts `gnp` `m = 32, 40, 48`, casi-regular `ε = 0,2` (`m = 48`), «ancho (P1)» `p_i ∈ [0,27, 0,71]`
(`m = 48`); `k = 6, w = 2` con TODAS las `T` (`C(M, r−1)` por celda, 8–12 celdas); tendencia en `k`
con `k = 7, 8` (`m = 32, 40`) y `w = 2, 3, 4` a `k = 8`. Todo con el modelo producto **con el perfil
del host** (`p_i = deg_i/m`). ⚠ `m ≤ 48` y `k ≤ 8`: los exponentes se leen por AJUSTE `a + b/k`
sobre tres `k`, no por lectura directa (regla del `m` chico). No se midió nada del «término principal
= ensemble» (no es el vector).

## 1. Identidades que SÍ pasan (OK)

- **(CD) es una tautología**: izquierda = derecha = `Σ_T Σ_{Π_T} N^{D∖T}(π)·N^{D^c∖T}(π)` en
  **174/174 (celda, t)** (enteros). Y **(DIR)** `(t+1)|A_{t+1}| = Σ_{T:|T′∩D|=t} Σ_{Π¹_T} N^{D∖T}(π)`,
  `(r−t)|A_t| = Σ_T Σ_{Π⁰_T} N^{D^c∖T}(π)`: **174/174 exacta**. ⟹ todo el contenido del lema está en
  comparar `Σ_{Π} N(π)` con `Σ_{Π} m·μ̄(π)` (A2 §1 ya lo decía); el movimiento `Φ` no aporta nada.
- **(PAR)** Parseval con el modelo producto en el sub-host `D = N(i)` sobre `S∖{i}`:
  `max|N − |U|μ̄(1+D)| = 3,6e-15`. ✓ §2 del doc es exacto.
- **La CS por `T` se respeta**: `|L/M − 1| ≤ √(Σ_T e_T / Σ_T μ_T)` en **0/108 violaciones en cada lado** (fase 1,
  (CD) por sub-host) y **0/142** (fase 2, forma directa sobre `U = V∖S` con Parseval en `U`), como
  debe (es un teorema). Cota/error real mediana **42–108×**: la CS es MUY floja a estos tamaños
  (informativo, no criterio).
- **La versión FIRMADA** `|Σ_T Σ_{Π_T} χ(π)(N − |U|μ̄)| / Σ_T |U|μ(Π_T) ≤` la MISMA cota CS:
  **0/40 violaciones** (`χ = (−1)^{Σ_i h_i(π)}`, `|χ| = 1`). Es la base de la corrección de §5 abajo.

## 2. Paso 4 — la masa admisible `μ(Π_S) ≥ m^{−c/2}`: **GRAVE** (exponente y cuantificador)

**(a) Qué es `Π_S` exactamente (derivado, y validado por el analítico).** Con `T = F∖x`, `base_u :=
deg_T(u) + A_{au} + A_{bu}`, rebanada `(q, p_a, p_b)`: `π_u` está **forzada a 1** si `base_u = q−1`,
**forzada a 0** si `base_u = q+1`, **libre** si `base_u = q` (`n₀` coordenadas); el resto de `T` con
`base ∉ {q−1,q,q+1}` mata la rebanada. Los bits `(π_a, π_b)` de `x` entran por `α = a_T + π_a`,
`β = b_T + π_b` y por el grado de `x`; para cada `(π_a,π_b)` y candidato `(p_a,p_b)` el número de
unos `j` entre las libres queda fijado por `D_x ∈ {q, q+1}` y por `#bajos + p_a + p_b = q + 1`
(a lo sumo 2 valores de `j`). ⟹ `|Π_S| = Σ C(n₀, j)` y `μ(Π_S) = w_{ab}·w_{forz}·[z^j]Π_{libres}(q_u + p_u z)`
(`poly_free`). Todo depende sólo de `(S, rebanada)` ✓ (doc Paso 2).

**(b) Medido, promedio UNIFORME sobre `T` admisibles** (el que entra en la CS sobre `T`, ver §4):

| host | `k` | `log₂⟨μ(Π_T)⟩_adm / k` | `|Π_T|` p10/med/p90 | `n₀/(k−1)` | frac. `μ ≥ 2^{−k/2}/k` |
|---|---|---|---|---|---|
| gnp m=32 | 6 | −0,840 | 2/2/6 | 0,41 | 0,555 |
| gnp m=40 | 6 | −0,811 | 2/6/6 | 0,44 | 0,533 |
| gnp m=48 | 6 | −0,874 | 2/2/6 | 0,39 | 0,416 |
| casireg ε=0,2 m=48 | 6 | −0,870 | 2/2/6 | 0,40 | 0,437 |
| ancho P1 m=48 | 6 | −0,863 | 2/2/6 | 0,40 | 0,473 |
| gnp m=32 | 7 | −0,818 | 2/6/6 | 0,38 | 0,513 |
| gnp m=40 | 7 | −0,799 | 2/6/6 | 0,41 | 0,563 |
| gnp m=32 | 8 | −0,781 | 2/6/20 | 0,38 | 0,531 |
| gnp m=40 | 8 | −0,770 | 2/6/20 | 0,42 | 0,604 |

Sobre los `S` que salen de cores (ponderado por `#x`, fase 1): `log₂⟨μ⟩/k = −0,66 … −0,73`, frac.
`0,78–0,81`. **Criterio prefijado del encargo (mediana `≥ 2^{−k/2}/k` en ≥ 90 % de los `S`): FALLA
en todas las variantes** (42–60 % uniforme, 59–75 % realizados, 78–81 % ponderado por `#x`).

**(c) Exponente.** Ajuste `a + b/k` sobre `k = 6, 7, 8`: **`a = −0,61` (m=32), `−0,65` (m=40)**, o sea
`⟨μ(Π_T)⟩_adm ≈ m^{−0,62c}`, no `m^{−c/2}`. Explicación estructural: sobre `T` admisibles UNIFORMES
la fracción de coordenadas libres es `n₀ ≈ 0,40(k−1)` (no `≈ k/2` como en los `T` que salen de
cores, `0,49`): un `T` admisible cualquiera tiene sus `base_u` repartidos entre los TRES valores de la
ventana, y sólo el del medio es libre. `2^{−s}·E[2^{n₀}]` con `n₀ ∼ Bin(k−1, 0,4)` da `2^{−0,6k}`,
lo medido. El «`≈ Θ(1/√k)·¼`» del doc es el promedio ponderado por realizaciones (cores), que es
`μ(Π_T)`-sesgado hacia arriba; **no es el que la CS consume**.

**(d) Cuantificador.** «`μ(Π_S) ≥ m^{−c/2}` para TODO `S`» es falso: `p10(|Π_T|) = 2` en todos los
hosts, o sea `μ ≈ 2·2^{−s} = m^{−c+o(1)}` en un 10 % de los `T`. Lo que la CS necesita (§4) es el
**promedio sobre `T` admisibles** — que incluye `T` ADMISIBLES NO REALIZADOS (con `Π_T ≠ ∅` pero
ningún vértice de `U` con patrón en `Π_T`: aportan `−mμ̄` al error y `0` al conteo; a `m = 48` son
el 40 % de los admisibles; asintóticamente casi todos se realizan porque `m·2^{−s} = m^{1−c} ≫ 1`,
pero el promedio es sobre TODOS igual).

**(e) Consecuencia en el exponente**: `√(e/⟨μ⟩) = m^{(c−1+2η+0,62c)/2} = m^{(1,62c−1)/2+η}`:
**`−0,080+η` (c=0,52), `−0,068` (T1), `−0,078` (T2)**; cierre **`c < 0,62`** (no `2/3`). Sobrevive,
con el margen a la mitad. ⚠ Y sigue siendo MEDIDO: para que el lema sea Probado hay que PROBAR una
cota inferior de `⟨μ(Π_T)⟩_{T adm}` (un enunciado sobre la familia ventana-regular, no sobre el
host), que hoy no está en ningún documento.

## 3. Pasos 5 / 5′ / 5′b — el `γ^s`, la CS por clases y la cláusula de `L` niveles: **GRAVE** (artefacto de la forma)

**(i) El obstáculo `γ^s` no existe en la forma directa.** En (DIR) el peso es `μ̄` a la primera
potencia y `|Σ_{Π_T} μ̄ D| ≤ √(μ(Π_T))·√(Σ_{Π_T} μ̄ D²) ≤ √(μ(Π_T)·e(S))` **sin ninguna hipótesis sobre
el perfil**: es exactamente la desigualdad que el encargo escribe con `√(#clases)`, y vale con
`#clases = 1`. La CS por clases, `Σ_{clase} μ̄_cl D² ≤ e` (ítem (i) del encargo), es correcta y
superflua.

**(ii) Con el peso producto de (CD) (`w = μ̄^D μ̄^U ≈ μ̄²`) la pérdida REAL es `√(disp_T)`**, con
`disp_T := (Σ_Π μ̄³)(Σ_Π μ̄)/(Σ_Π μ̄²)² ≥ 1` (CS exacta: `|Σ_Π μ̄² D| ≤ √(Σ_Π μ̄³)·√e`, saturada por
`D ∝ μ̄` sobre `Π`). Medido: **`disp_T` mediana 1,04–1,06, máx 1,40** en todos los hosts, incluido el
ancho `p₊/p₋ = 2,4`; `log₂(disp)/k ≈ +0,01`. La cota del doc `γ^{2s}` vale **250–712** en los mismos
hosts: **sobreestima la pérdida en más de dos órdenes**, porque supone que las `s` coordenadas varían
libremente cuando sólo varían las `n₀ ≈ 0,4k` libres con `#unos` fijo. La pérdida asintótica en el
peor caso `p_i ∈ {p₋, p₊}` es `≤ ((p₊q₋)/(p₋q₊))^{n₀/2}` ⟹ en el error `m^{+0,04}` a `ε = 0,2`, no
`m^{+0,23}`. ⟹ **(5′a) «`ε ≲ 0,07`» y (5′b) «`L = O(1)` niveles» son cláusulas INNECESARIAS**: hay
que borrarlas del enunciado del lema y de (P3).

**(iii) La desigualdad con `√(#clases)` es FALSA para el peso producto** (`contraejemplo_clases`):
dos clases con pesos `(1, δ)` y tamaños `(1, 1/δ²)`; error relativo real (sup exacto) vs la cota
`√(#cl/μ(Π))`, ambos por `√e`:

| δ | real | «doc» | doc/real |
|---|---|---|---|
| 0,5 | 0,612 | 0,816 | 1,33 |
| 0,1 | 0,524 | 0,426 | **0,81** |
| 0,01 | 0,503 | 0,141 | **0,28** |

(`doc/real < 1` ⟹ la cota no es cota). La correcta es `√(disp_T·e/μ(Π))`. Con la cláusula de `L`
niveles: `#clases = Σ_{n₁∈{q,q+1}} C(n₁+L−1, L−1) ≤ 2(k+1)^{L−1}` — la cuenta del doc (ii) es
correcta pero no arregla (iii). Sin la cláusula (`p_i` continuos): `#clases = |Π_T|` genérico
(medido: mediana 4, máx 20 a `k=6`) y `√(#cl)` costaría `2^{k/4} = m^{c/4}` — de nuevo, sólo en la
forma equivocada.

**(iv) Término cúbico.** En la forma directa NO hay término cruzado ni cúbico. En (CD) el cruzado
`Σ w D^D D^U / W ≤ √(disp)·√(e^D e^U)/μ(Π) = m^{1,62c−1+2η} = m^{−0,16+2η}` (con la masa medida;
`m^{−0,22}` con la del doc): subdominante. Un «`Σ N̄(1+D)D²`» cúbico sólo aparece si se hace la CS con
peso `N` en vez de `N̄`, y ahí entraría `max|D| ≤ m^{0,144+η}` — con la masa medida daría
`(−0,48+0,144+0,31)/2 = −0,01+1,5η`, que NO cierra. No hay que hacerlo: **el exponente final es el del
término lineal, `−0,08+η` con la masa medida (`−0,11+η` con la del doc)**; no aparece ningún `3η`.

## 4. Paso 6 — del error por `S` al cociente: **GRAVE** (falta el paso, y «para todo `t`» es falso)

**(a) Lo que falta (una línea, pero hay que escribirla).** El error de `L_t := Σ_{T∈𝒯_t} Σ_{Π¹_T} N(π)`
contra `M_t := Σ_{T∈𝒯_t} Σ_{Π¹_T} |U|μ̄(π)` NO es el promedio de errores relativos por `S`: es
`|L_t − M_t|/M_t ≤ Σ_T √(μ¹_T e_T) / Σ_T μ¹_T ≤ √(Σ_T e_T / Σ_T μ¹_T) ≤ √(max_T e / ⟨μ¹_T⟩_{𝒯_t})`
(CS sobre `T`; `𝒯_t` = los `T` con `|T′∩D| = t` y `Π¹_T ≠ ∅`). Lo mismo para el denominador con `Π⁰`
y `D^c`; el cociente hereda la suma de los dos errores. ⟹ el enunciado correcto pide una cota
inferior del **promedio de `μ(Π^{bit}_T)` sobre los `T` admisibles de la rebanada `t`**, y la
frase «para TODO `S` (no sólo típico: (H∞) es uniforme)» debe reemplazarse por «(H∞) da `e_T`
uniforme; la masa entra en promedio».

**(b) «Para todo `t` con `A_t ≠ ∅`» es falso en las colas.** Medido (fase 1, `⟨μ(Π^{bit=1})⟩,
⟨μ(Π^{bit=0})⟩` por `t`): gnp m=40 `t=0: (0,027, 0,014)`, `t=3: (0,008, 0,025)`; ancho P1 m=48
`t=0: (0,020, 0,0008)`. En el extremo `t = 0` la masa del bit `0` es **25× menor** que en el bulk
(y el bit `1` a `t = r−1`, simétrico): el ancla con `|T′∩N(i)| = 0` casi no admite patrones con
`π_i = 0`. Asintóticamente `⟨μ^{bit}⟩` decae exponencialmente al alejarse `t` de su media ⟹ el error
`√(e/μ)` NO es `m^{−0,08}` uniforme en `t`. Corrección: enunciar el cociente para `|t − t̄| ≤ C√r`
(el bulk, que es todo lo que (L-marg) consume: el sesgo `b_i` es una media sobre `t`, y las colas
pesan `e^{−Ω(C²)}`).

**(c) Medido a `m ≤ 48`, informativo:** `|A_{t+1}|/|A_t|` vs modelo producto con perfil: error
relativo mediana `0,00–0,20`, `p90` hasta `+1,0` (Poisson a `|A_t| ≈ 10–100`). No decide nada.

## 5. §3bis — anclas condicionadas y la cadena `(1+ε)^w`: **BLOQUEANTE** (con corrección)

**(a) El movimiento con flip compensado es correcto pero vacío.** `π′ = π ⊕ e_i ⊕ e_u ∈ Π⁰_T`
siempre (`i` alto→bajo, `u` bajo→alto, `#bajos` y `D_x` intactos), o sea `Π′_S ⊆ Π_S`: el «conjunto
admisible desplazado» es un subconjunto del admisible, de masa `≤ μ(Π⁰_T)`. Y el conteo doble es
bilineal en `N` (`Σ_{Π¹} N(π)·Σ_u N(π⊕e_i⊕e_u)`), la misma tautología que (CD), con el mismo peso
producto de §3. Lo que vale es la forma directa `Σ_T Σ_{Π^{(h)}_T} N(π)` (cuenta exacta, ya
verificada), y ahí «el análisis del error es EL MISMO de §3» es cierto **con las correcciones de
§§2–4 de este gate**.

**(b) «Condicionar a los bits de las otras anclas es gratis»: FALSO en la masa.** Medido
(`Π_T^{(h)}` analítico, fracción de la masa admisible total por configuración `h ∈ {0,1}^w`):

| host | `w` | fracciones por `h` | `max/2^{−w}` |
|---|---|---|---|
| gnp m=48 k=6 | 2 | 0,34 / 0,25 / 0,26 / 0,15 | 1,35 |
| gnp m=40 k=7 | 2 | 0,25 / 0,31 / 0,23 / 0,20 | 1,26 |
| gnp m=32 k=8 | 3 | 0,05 … 0,18 | 1,44 |
| gnp m=32 k=8 | 4 | 0,003 … 0,30 (55 T) | 4,9 |

Cada ancla cuesta un factor `≈ ½` de masa **en promedio sobre `T`** (libre: reparte los patrones;
forzada: la mitad de los `T` no admiten esa configuración). Para el cociente de dos puntos de `h_i`
condicionado a `h_{J₀∖i}`, las dos masas `μ(Π^{(1,h′)}_T), μ(Π^{(0,h′)}_T)` son cada una `≈ ⟨μ⟩·2^{−w}`
(medido a `w=2`: `0,15–0,34` de `⟨μ⟩` cada una). ⟹ el error CS de cada condicional es
`√(e/(μ·2^{−(w−1)})) = 2^{(w−1)/2}·m^{−0,08+η}`, NO `m^{−0,08+η}`.

**(c) La cadena no llega a la franja media.** Con error relativo `2^{(w−1)/2} m^{−x}` en cada
`P(h)` y la tolerancia de la vara `0,9414^r = 2^{−0,087 r}` sobre la paridad: `w = δk` cierra sólo si
`δ/2 − x/c ≤ −0,087(1−δ)`, o sea **`δ ≤ 0,21` con `x = 0,11` (doc) y `δ ≤ 0,11` con `x = 0,08` (masa
medida)**. La franja media de T-ens es `εk ≤ w ≤ (1−ε)k`: **la ley conjunta «a factor
`(1+O(m^{−0,11+η}))^w = 1+o(1)`» está probada sólo para `w ≤ 0,1–0,2 k`**, y la conclusión «T-ens +
esto = la vara del lado host» no se sigue de §3bis tal como está. BLOQUEANTE.

**(d) Corrección que lo repara (Cuenta; verificada numéricamente 0/40).** No encadenar
condicionales: escribir la PARIDAD como conteo directo firmado,
```
   Σ_{F∈𝔉} (−1)^{Σ_i h_i(F)}  =  (1/r) Σ_T Σ_{π∈Π_T} χ(π)·N_{S_T}(π) ,     χ(π) := (−1)^{Σ_{i∈J₀} h_i(π)} ,
```
(`h_i(π) = [base_i + π_i = q+1]` es función del patrón). Como `|χ| = 1`, la CS es la misma que la sin
signo: `|Σ_T Σ_Π χ μ̄ D| ≤ Σ_T √(μ(Π_T) e_T) ≤ √(e/⟨μ⟩)·Σ_T μ(Π_T)`. Dividiendo por `den = Σ_T mμ(Π_T)`:
**`|par_host − par_modelo| ≤ m^{−0,08+η}` ABSOLUTO, para todo `w`**, sin factor `2^{w/2}`. Y eso basta:
`m^{−0,08} = 2^{−0,152k} ≪ 0,9414^{r}` (`0,152 > 0,087` bits por `k ≥ r`) — margen `0,065` bits/k
(`0,124` con la masa del doc). ⟹ **(L-marg), (L-corr) y «la ley conjunta» se reemplazan por UN
enunciado: la paridad host es la del modelo producto con perfil, a error absoluto `m^{−0,08+η}`.**
⚠ Queda fuera de este gate (y sin verificar) que «modelo producto con el perfil del host» =
«ensemble de T-ens»: a `m = 48, k = 6` el `par_modelo` mediano es `0,06–0,14` y el `par_host`
`0,09–0,22` (nada concluye a este tamaño, y es la Cuenta de `ρ̄_q` que A2 §1 dejó fuera).

## 6. §4 — bookkeeping: **OK con la fórmula del doc, GRAVE con la masa medida**

Fórmula `(3c/2−1)/2 + η`: `c=0,52 → −0,110`, `T1 c=0,5356 → −0,098`, `T2 c=0,5224 → −0,108` ✓
(aritmética correcta; cruzado `3c/2−1+2η = −0,22+2η` ✓; `c < 2/3` ✓). Con `⟨μ⟩ ≈ m^{−0,62c}`:

| | `e(S)` | `⟨μ⟩` | error `√(e/μ)` | cierre |
|---|---|---|---|---|
| doc | `c−1+2η` | `−c/2` | `−0,110+η` / `−0,098` / `−0,108` | `c < 0,667` |
| **este gate** | `c−1+2η` | `−0,62c` | **`−0,080+η` / `−0,068` / `−0,078`** | **`c < 0,62`** |

La fila «perfiles desiguales: `γ^s` fatal salvo (5′a)/(5′b)» se BORRA (§3). El «margen 5–10× el de
A2» pasa a `≈ 7×` sobre `−0,01` — sigue siendo la ganancia real de (H∞) (que la energía sea uniforme
y sin `b₀`), no la de la masa.

## 7. Correcciones exactas al texto de `lema_agregado_Hinf_2026-09-03.md`

1. **Paso 3–5′b (reemplazar por la forma directa).** Sustituir (E) y todo el Paso 5/5′/5′b por:
   «Por (DIR), `(t+1)|A_{t+1}| = Σ_{T∈𝒯_t} Σ_{π∈Π¹_T} N_{S_T}(π)` con `N` sobre `V∖S_T`. Por Parseval y
   CS, `|Σ_{Π¹_T} μ̄ D| ≤ √(μ(Π¹_T)·e(S_T))`; por CS sobre `T`, `|L_t/M_t − 1| ≤ √(max_T e(S_T) /
   ⟨μ(Π¹_T)⟩_{𝒯_t})`.» Sin sub-hosts para las anclas, sin `γ^s`, sin clases, sin `L` niveles.
2. **Paso 4.** Reemplazar «`μ(Π_S) ≥ m^{−c/2}`… `≥ Θ(1/√k)·¼`» por: «**Abierto/Medido**: se necesita
   `⟨μ(Π_T)⟩_{T adm} ≥ m^{−c′}`; medido `c′ ≈ 0,62c` (ajuste `a+b/k`, `k=6,7,8`), explicado por
   `n₀ ≈ 0,4(k−1)` coordenadas libres sobre `T` admisibles uniformes. La cota por `S` es falsa
   (`p10 |Π_T| = 2`).» Y en la línea de exponentes, `−c/2 → −0,62c`, `−0,11 → −0,08`, `c < 2/3 →
   c < 0,62`.
3. **Paso 6.** «para TODO `S`» → «en promedio sobre los `T` admisibles de la rebanada»; «para todo
   `t` con `A_t ≠ ∅`» → «para `|t − t̄| ≤ C√r`» (las colas tienen `⟨μ^{bit}⟩` exponencialmente menor).
4. **Enunciado del Lema Agregado.** Borrar «casi-regularidad con densidades en `L = O(1)` niveles»
   y «`c < 2/3`»; poner «`c < 0,62` (módulo la cota de masa del Paso 4)», error `m^{−0,08+η}`.
5. **§3bis, párrafo «Por qué la ley CONJUNTA … sale gratis».** Reemplazar entero por §5(d) de este
   gate: la paridad como conteo directo firmado, error ABSOLUTO `m^{−0,08+η}`, válido para todo
   `w`, y la comparación `0,152 > 0,087` bits/k contra la vara. Borrar «`(1+O(m^{−0,11+η}))^w`».
   Aclarar que `Π′_S ⊆ Π_S` y que el conteo doble con flip es tautológico.
6. **§4 tabla**: fila `μ(Π_S) ≥ m^{−c/2}` → `⟨μ⟩ ≈ m^{−0,62c}` (Medido); borrar la fila «perfiles
   desiguales»; `T1: −0,068+η`, `T2: −0,078+η`.
7. **§5 corolarios y §7.1**: (5′b) y la cláusula (P3) desaparecen del «qué queda»; entra «PROBAR
   la cota inferior de `⟨μ(Π_T)⟩_{T adm}` (familia, no host)» como el ítem abierto real del lema, y
   «modelo producto con perfil = ensemble» como Cuenta pendiente.

## 8. Criterios prefijados — resultado

| criterio | resultado |
|---|---|
| (G2-a) mediana `μ(Π_S) ≥ 2^{−k/2}/k` en ≥ 90 % | **FALLA**: 42–60 % (T adm), 59–75 % (realizados), 78–81 % (pond. `#x`) |
| (G2-a′) `log₂⟨μ⟩/k ∈ [−0,6, −0,4]` | **FALLA**: `−0,77 … −0,87`; asintótico ajustado `−0,61/−0,65` |
| (F2-0) `Π` analítico = fuerza bruta | OK 7599/7599 |
| (G2-cd)/(DIR) exactas | OK 174/174 |
| (G2-par) Parseval | OK (3,6e-15) |
| (G2-cs)/(F2-dir) CS respetada | OK 0/108 (×2 lados), 0/142 |
| (G2-disp) `log₂(disp)/k ≤ 0,10` y `γ^{2s} ≥ 4×` la real | OK: 0,009–0,014; `γ^{2s}/disp ≈ 250–700×` |
| (G2-cl) `√(#cl)` falla para `δ ≤ 0,1` | **CONFIRMADO** (doc/real = 0,81 a δ=0,1; 0,28 a δ=0,01) |
| (F2-h) masa condicionada `≈ 2^{−w}` | **CONFIRMADO** (max/2^{−w} = 1,2–1,5 a w=2,3) |
| (F2-sg) CS firmada 0 violaciones | OK 0/40 |
