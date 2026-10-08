# F4 — El paso (ii) sobre el cociente primo: selector anclado, halving y lo que de verdad decide

**Autor: Claude Fable 5.1, agente F4, tanda 2 del equipo 2026-10-07 (noche). SIN GATE.**
Instrumentos propios: `codigo/equipo_2026-10-07/F4_cociente.jl` (descomposición modular literal, invariancia
exhaustiva, extensión prima, injerto), `F4_selector_primo.py` (cuatro selectores sobre el cociente primo,
LP con GLOP y CP-SAT), `F4_cota_afin.py`, `F4_n6_banda_vs_opt.py`. Logs y JSON en la misma carpeta
(`F4_cociente.log`, `F4_selector_primo.log`, `F4_resultados/selector_primo.json`). Criterio de corte fijado
ANTES de medir en `TANDA2_PIZARRA.md` [F4 23:05]. Etiquetas: **Probado** (cuenta escrita acá),
**Reducción**, **Medido** (n ≤ 26, sin poder asintótico), **Abierto**.

## 0. Resumen en diez líneas

1. **Los cocientes primos no se pueden re-extraer en cada paso de la cadena** (Probado, aritmética):
   con el exponente de F2, cada re-extracción cuesta una potencia ½ y la cadena muere en `log log n`
   pasos. La cadena entera corre dentro de UN cociente `Q` (|Q| ≥ n^{1/2−o(1)}, F(Q) ≤ (2+o(1))K log|Q|);
   el filtro de 4 operaciones se paga una vez. Primalidad = invariancia del enunciado, no hipótesis.
2. **La familia afín de C3 está enterrada como instrumento del paso (ii)** (Probado + 9/9):
   para todo selector afín `x = ρ1 − αf/s` con control sobre `V`, `2ρ − 1 ≤ 2·Δq_ext/s²`, donde `Δq_ext`
   es la diferencia de «suma de grados de vecinos» entre un vértice de grado máximo y uno de grado mínimo.
   En hosts de perfil aditivo `q` es plano y ninguna cota sobre el residuo `r` lo repara.
3. **El selector que sí da el paso en los extremales es la BANDA de grados** `S = {u : a ≤ d_Q(u) ≤ b}`
   (entero, determinista, sin redondeo, O(m²)): `ρ_band = 0,625–0,789` en los 9 extremales (mediana 0,75),
   igual al óptimo entero `B_Q(⌊s/2⌋)/q` en 5/9. En el modelo aditivo da `1/√2` por cálculo.
4. **El LP fraccional libre con control sobre todo V da 0,65–0,79**: mi predicción «el control sobre todo
   V mata» FALLÓ; lo que mataba era la familia afín. Su dual es el certificado anclado exacto del halving
   fraccional: una medida con signo, balanceada, cuya imagen por `A` cubre `V` a nivel 1 (§5).
5. **Obstrucción exacta de la banda y del LP**: hosts bimodales (n=6, grados (3,3,3,1,1,1)): banda = LP = ½,
   óptimo = 2/3. El lema faltante tiene que MEZCLAR clases de grado; la banda es un proxy, no el objeto.
6. Lema faltante escrito con cuantificadores (§4), transporte por k copias e injerto con aristas (§6, con
   lema de contención del cociente, Probado + exhaustivo).
7. ⚠ Todo lo medido es a `n ≤ 26`, donde los modelos (que NO tienen F chico) dan los mismos márgenes que los
   extremales: la medición RANKEA FAMILIAS de selectores; no separa F chico de azar ni dice nada asintótico.

## 1. Marco y el ajuste de la tanda

Sea `G` con `F(G) ≤ K log n`. Por la cota de ancho modular (C1) con el exponente de F2
(`p*(s) = (1+o(1)) ln s/ln ln s`), `G` tiene un cociente primo inducido `Q` con `|Q| ≥ n^{1/2−o(1)}` y
`F(Q) ≤ F(G) ≤ (2+o(1))K log|Q|`. La parada superlogarítmica de C3 (`C3_superlog_reduccion.md` §3) se aplica
a `Q` como host, con constante `L = (2+o(1))K`: hace falta `P_L` sobre los inducidos de `Q`, con retención
`(1+ε_L)/2` y `L·log₂(1+ε_L) → ∞`.

**Lema 1.1 (no se re-extrae; Probado, aritmética).** Si después de cada paso se vuelve a tomar el cociente
primo máximo del host obtenido, el tamaño tras `j` re-extracciones es `≥ n^{(1/2−o(1))^j}`, que es `O(1)`
para `j ≥ log₂ log n`. Con el exponente viejo de C1, `1/(2 log₂ F)`, dos re-extracciones bastaban para matar
(`n = 2^{1000}`, `F ≤ 10⁴`: `2^{37}` y luego `2^{1,4}`). ⟹ la cadena corre dentro de un único `Q`, sobre
inducidos `H ⊆ Q` que no son primos. El filtro de 4 operaciones se paga una sola vez: las operaciones no
tocan `Q` y la cadena es función de `Q` solamente.

**Consecuencia para el enunciado.** El paso (ii) sobre `Q` no puede usar «Q es primo» (coincide con lo de F3
y COORD: la extensión prima por códigos no es F-segura, `F(G') ≤ B_G(k)+k`; lo verifiqué por mi cuenta,
§7.3). Lo único que usa de la descomposición: `F(Q) ≤ F(G)`, `|Q| ≥ n^{1/2−o(1)}`, y el levantamiento
`S ⊆ Q ↦ ∪_{i∈S} M_i` (§6).

## 2. Los estadísticos sobre Q y su invariancia exacta

Sobre un cociente primo `Q` de orden `q`, con grados INTERNOS `d_Q`, `s = spread`, `f = d − d̄`, `V = ‖f‖²`,
`q⃗ = Af`, `λ = fᵀAf/V`, `r = q⃗ − (V/q)1 − λf` (⊥ 1, f), `R = range(r)`:

| estadístico | definición | simetría por complemento |
|---|---|---|
| `Σ_Q`, `Σ_Q^sym` | C3 §12/13, con `t = |λ|/s` y `t_sym = max(|λ|,|λ+1|)/s` | `Σ^sym` sí (`λ̄ = −λ−1`, `r̄ = r`) |
| `ρ_aff*` | máx `ρ` sobre `x = ρ1 − αf/s ∈ [0,1]^Q`, `range_V(Ax) ≤ s/2` (LP en `(ρ,α)`) | sí |
| `ρ_LP*` | máx `Σx/q` sobre `x ∈ [0,1]^Q`, `range_V(Ax) ≤ s/2` (LP) | sí |
| `ρ_band` | máx `|S|/q` sobre ventanas `S = {a ≤ d_Q ≤ b}` con `spread(Q[S]) ≤ ⌊s/2⌋` | sí (misma `S`, `d̄_S = |S|−1−d_S`) |
| `ρ_opt` | `B_Q(⌊s/2⌋)/q`, óptimo entero (CP-SAT OPTIMAL) | sí |
| `ρ_band^w` | banda en grados pesados `d^w(i) = Σ_{j∼i}|M_j|`, retención en masa `Σ|M_i|` | **no** (término `w_i`) |

**Proposición 2.1 (invariancia; Probado + exhaustivo).** El CONJUNTO de pares `{stats(Q), stats(Q̄)}` sobre
los cocientes primos es invariante exacto bajo k copias, complemento, `G⊔Ḡ` y `G⊔(G∨G)`. Prueba: es la de C1
§2 (las cuatro operaciones sólo agregan nodos serie/paralelo; el complemento complementa cada cociente), más
las simetrías de la tabla. Verificación con `F4_cociente.jl`, descomposición literal (componentes,
co-componentes, partición prima por clausura de pares, control de uniformidad entre hijos), racionales
exactos: **todos los grafos etiquetados n ≤ 6 (33.867), 0 discrepancias; n = 7: muestra de 300.000 grafos
(semilla fija, `F4_cociente_muestra.log`), 0 discrepancias; el exhaustivo n = 7 (2.097.152) seguía corriendo al
cierre (PID 15272, ~100 min, escribe en `F4_cociente.log`).** Dos trampas que pagó el instrumento: la clave tiene que ser conjunto (las
copias repiten) y simétrica por complemento (`G⊔Ḡ` agrega `Q̄`); y la banda PESADA no es simétrica (en `Q̄`
el grado pesado es `W − w_i − d^w(i)`), así que va en el par pero no en la aserción.

Los testigos `X = K4⊔K2`, `Y` de C3 (mismo F, spread, grados, distinto `q`): `X` no tiene cociente primo
(cografo, `n ≤ αω = 8`, nunca F chico), `Y` tiene `Q = P5` con `λ = −4/15`, `R = 1`, `Σ = −11/15`,
`ρ_band = 2/5`. Ya no hay paradoja: el entierro de C3 era sobre conteos GLOBALES; los cocientes separan a
`X` de `Y` trivialmente, pero no por eso deciden nada (§4).

## 3. La familia afín, enterrada con cota exacta

**Lema 3.1 (Probado).** Sea `H` con spread `s > 0`, `u⁺` de grado máximo, `u⁻` de grado mínimo, y
`x = ρ1 − αf/s` con `0 ≤ x ≤ 1` y `range_V(Ax) ≤ s/2`. Entonces `|α| ≤ 1` y
```
ρ − 1/2 ≤ α (q_{u⁺} − q_{u⁻}) / s²     para TODO par (u⁺,u⁻) de grados extremos,
```
luego `ε_aff := 2ρ_aff* − 1 ≤ 2·Δq_ext/s²`, con `Δq_ext = min_{pares extremos} |q_{u⁺} − q_{u⁻}|`.

*Prueba.* `x_{u⁻} − x_{u⁺} = α(f_{u⁺} − f_{u⁻})/s = α`, y `0 ≤ x_{u⁺}`, `x_{u⁻} ≤ 1` dan `|α| ≤ 1`. Y
`(Ax)_{u⁺} − (Ax)_{u⁻} = ρs − (α/s)(q_{u⁺} − q_{u⁻}) ≤ s/2`. ∎

**Verificación (`F4_cota_afin.py`, 9/9):** el `ε_aff` medido por el LP exacto está entre el 60 % y el 90 %
de la cota (`0,0085 ≤ 0,0099` en `G_n20_s1`; `0,1156 ≤ 0,1888` en `n16_t4`). La cota es ajustada.

**Qué significa para «qué cota sobre `r_Q` hace falta».** `Δq_ext = λs + (r_{u⁺} − r_{u⁻})`: el afín necesita
`λs + (r_{u⁺} − r_{u⁻}) ≥ (ε/2)s²` con `ε ≫ 1/L`, o sea `q⃗` tiene que CRECER con el grado a razón `≫ s/L`.
No es una cota superior sobre `R`: es un SIGNO y una magnitud en los dos extremos. En el perfil aditivo
(`p_uv = (a_u+a_v)/2`, el de los extremales según O2) `E q_u = (a_u/2)Σf + Σ_v a_v f_v/2 = const`: `q⃗` es
plano salvo fluctuación, `Δq_ext = O(√m)` y `ε_aff = O(m^{−3/2})` para `s = Θ(m)`. Medido: `ε_aff` mediana
`0,078 / 0,072 / 0,048` a `n = 16/20/24` en el aditivo. **Ninguna cota sobre el residuo salva al afín donde
los extremales viven.** (Enterrado como familia; `Σ_Q^sym < 0` en 9/9 es sólo el síntoma.)

## 4. La banda de grados: el selector que sí da el paso, y el lema faltante

**Lema 4.1 (descomposición exacta; Probado, trivial).** Para una ventana `S` y `T = V∖S`, con
`e_u(T) = |N(u) ∩ T|` y cualquier `β ∈ [0,1]`:
```
spread(H[S]) = range_{u∈S}(d_u − e_u(T)) ≤ (1−β)(b−a) + range_{u∈S}(e_u(T) − β d_u).
```
La banda funciona por DOS mecanismos: (i) concentración de grados (la ventana de ancho `θs` contiene
`ρ m` vértices), y (ii) **pendiente de poda** `β`: los vértices de mayor grado pierden más aristas hacia la
cola podada. Con residuo `ζ s := range_S(e_u(T) − βd_u)`, basta `(1−β)θ + ζ ≤ 1/2`.

**Proposición 4.2 (modelo aditivo; cuenta en esperanza).** Con `p_uv = (a_u+a_v)/2`,
`e_u(T) = (|T|/m)(d_u − Σa/2) + Σ_T a_v/2 + O(1)`: la pendiente es exactamente `β = |T|/m = 1 − ρ` y
`ζ → 0`. Con perfil uniforme, `θ = ρ`, y la condición es `ρ² ≤ 1/2`: **`ρ_band → 1/√2 ≈ 0,707`**, ventaja
`ε ≈ 0,41` constante, sin ruido ni redondeo. Medido: mediana `0,75` en el aditivo a `n = 16, 20, 24`
(94 % ≥ 0,6); los extremales, de perfil aditivo, dan `0,625–0,789`.

**Lema faltante (BAND_L), cuantificadores exactos.** Para `L > 0`: existe `ε_L > 0` con
`L·log₂(1+ε_L) → ∞` y `m₀(L)` tales que para todo `H` con `|H| = m ≥ m₀(L)`, `F(H) ≤ L log m` y
`spread(H) = s > 1`, existe una ventana `[a,b]` con `S = {u : a ≤ d_H(u) ≤ b}`,
```
|S| ≥ (1+ε_L) m/2     y     spread(H[S]) ≤ s/2.
```
Suficiente: existen `θ, β ∈ [0,1]`, `ζ ≥ 0` con `(1−β)θ + ζ ≤ 1/2` y una ventana de ancho `≤ θs`,
`≥ (1+ε_L)m/2` vértices y `range_S(e_u(T) − βd_u) ≤ ζs`. Con esto, la parada de C3 sobre `Q` (constante
`2K`) cierra #82 módulo el endgame Q. **Abierto; sin evidencia de que F chico lo fuerce**, igual que P_L.

**Lo que la banda NO cubre (exacto, `F4_n6_banda_vs_opt.py`).** A `n = 6`, entre los 3.480 hosts con
`spread > 1` y `F = 3` (el mínimo): 240 tienen `ρ_band = 1/2` con `ρ_opt = 2/3`, y ahí también
`ρ_LP* = 1/2`. Testigo: filas `(38,21,11,4,2,1)`, grados `(3,3,3,1,1,1)`: dos clases de grado, el óptimo toma
4 vértices MEZCLANDO clases, ninguna ventana ni ningún `x` con control sobre todo `V` lo hace. En general:
dos clases de grado a distancia `s` con cross-grados de rango `> s/2` matan la banda; el paso existe mezclando.
⟹ **el objeto del lema es `B_H(⌊s/2⌋)` (el óptimo entero), la banda es el proxy barato que coincide con él
en 5/9 extremales y vale como blanco de adversario.** Y la versión «todo V» del LP tampoco es el objeto.

## 5. Medición contra el criterio prefijado

Los 9 extremales certificados de O2 (`Q = G` en los nueve: **primos**, predicción (a) ✓):

| host | n | F | s | λ | R | Σ^sym | ρ_aff* | ρ_LP* | ρ_band | ρ_opt | ventana |
|---|---|---|---|---|---|---|---|---|---|---|---|
| tabu_n16_t4 | 16 | 4 | 7 | −0,439 | 9,87 | −0,121 | 0,558 | 0,688 | 0,625 | 0,750 | [7,11] |
| esc_n17 | 17 | 5 | 9 | −0,025 | 14,37 | −0,069 | 0,512 | 0,716 | **0,706** | 0,706 | [7,12] |
| esc_n18 | 18 | 5 | 11 | −0,338 | 14,99 | −0,064 | 0,548 | 0,694 | 0,722 | 0,833 | [3,10] |
| esc_n19 | 19 | 5 | 10 | −0,709 | 16,55 | −0,095 | 0,521 | 0,737 | **0,789** | 0,789 | [5,12] |
| esc_n20 | 20 | 6 | 11 | −0,671 | 20,22 | −0,106 | 0,533 | 0,725 | **0,750** | 0,750 | [8,16] |
| esc_n21 | 21 | 6 | 12 | −0,764 | 19,73 | −0,073 | 0,534 | 0,714 | **0,762** | 0,762 | [5,12] |
| esc_n22 | 22 | 6 | 15 | +0,300 | 22,67 | −0,014 | 0,532 | 0,659 | **0,773** | 0,773 | [2,12] |
| esc_n23 | 23 | 6 | 16 | +0,297 | 24,45 | −0,014 | 0,523 | 0,652 | 0,783 | 0,826 | [5,14] |
| n20_s1_sa | 20 | 6 | 11 | −0,187 | 11,36 | −0,020 | 0,504 | 0,700 | 0,700 | 0,750 | [3,11] |

(negrita: banda = óptimo). Modelos, 200 semillas apareadas iguales a C3 (`ρ_opt` sobre 30):

| n | modelo | primos | Σ^sym med | ρ_aff* med | ρ_LP* med | ρ_band med (≥0,6) | ρ_opt med |
|---|---|---|---|---|---|---|---|
| 16 | aditivo | 199/200 | −0,096 | 0,539 | 0,750 | 0,750 (0,93) | 0,812 |
| 16 | G(n,½) | 198/200 | −0,116 | 0,544 | 0,781 | 0,750 (0,81) | 0,812 |
| 20 | aditivo | 200/200 | −0,105 | 0,536 | 0,750 | 0,750 (0,94) | 0,850 |
| 20 | G(n,½) | 200/200 | −0,128 | 0,525 | 0,783 | 0,700 (0,83) | 0,850 |
| 24 | aditivo | 200/200 | −0,102 | 0,524 | 0,750 | 0,750 (0,94) | 0,833 |
| 24 | G(n,½) | 200/200 | −0,128 | 0,529 | 0,792 | 0,750 (0,79) | 0,833 |

**Lectura contra el criterio** ([F4 23:05]): (a) ✓ 9/9 primos. (b) ✓ `Σ^sym < 0` en 9/9 y en el 100 % de
las 1.200 muestras. (c) ✗ por poco: el afín EXACTO pasa ½ en 9/9 pero por `≤ 0,06`, y el Lema 3.1 dice por
qué no puede más. (d) ✗: `ρ_LP* = 0,65–0,79`; el control sobre todo V no era el cuello de botella.
(e) ✓ banda `≥ 0,6` en 9/9 y mediana 0,75 en el aditivo; ✗ en G(n,½) (predije `≤ 0,6`, da 0,70–0,75 con
cola pesada: mínimo 0,25). **Veredicto por el criterio: la banda queda como candidata viva para (ii); el
afín muere como familia.** ⚠ Y la lectura que el criterio no preveía: a `n ≤ 24` los modelos sin F chico dan
los MISMOS márgenes que los extremales (`ρ_opt` 0,81–0,85 contra 0,71–0,83). La medición ordena familias;
no tiene poder sobre la hipótesis F chico. Trampa del `m` chico, declarada.

**Hosts más grandes (n = 24–48, `F4_grandes.py`, `F4_grandes.log`; cociente primo máximo, CP-SAT OPTIMAL
en todos, ≤ 6,5 s):**

| host | n | q | s | λ | Σ^sym | ρ_aff* | ρ_LP* | ρ_band | ρ_opt |
|---|---|---|---|---|---|---|---|---|---|
| esc_n24 (F6) | 24 | 24 | 14 | −1,54 | −0,010 | 0,566 | 0,708 | **0,792** | 0,792 |
| esc_n25 (F6) | 25 | 25 | 16 | −1,14 | −0,028 | 0,575 | 0,680 | **0,800** | 0,800 |
| esc_n26 (F6) | 26 | 26 | 15 | +0,06 | −0,057 | 0,526 | 0,705 | 0,692 | 0,769 |
| base_DM_n32 (F10) | 32 | 32 | 17 | −0,82 | −0,120 | 0,519 | 0,734 | 0,688 | 0,781 |
| base_DM_n40 (F11) | 40 | 40 | 24 | −0,89 | −0,108 | 0,507 | 0,700 | 0,725 | 0,775 |
| base_DM_n48 (F12) | 48 | 48 | 27 | −0,53 | −0,116 | 0,510 | 0,698 | 0,729 | 0,750 |
| n32_cons_d0 (F≤10, ρ máx) | 32 | 32 | 17 | +3,89 | +0,102 | 0,628 | 0,734 | **0,812** | 0,812 |
| n40_cons_d0 (F≤11, ρ máx) | 40 | 40 | 24 | +3,56 | +0,023 | 0,608 | 0,700 | 0,725 | 0,825 |
| n48_cons_d0 (F≤12, ρ máx) | 48 | 48 | 27 | +3,09 | +0,047 | 0,575 | 0,711 | 0,771 | 0,792 |
| n32_libre (F18, ρ máx) | 32 | 24 | 11 | +2,69 | +0,010 | 0,617 | 0,771 | **0,833** | 0,833 |
| n40_libre (F21, ρ máx) | 40 | 34 | 20 | +5,19 | +0,013 | 0,618 | 0,706 | **0,824** | 0,824 |
| n48_libre (F24, ρ máx) | 48 | 44 | 23 | +8,84 | +0,115 | 0,665 | 0,739 | 0,818 | 0,841 |

Lectura: (i) la banda sigue en `0,69–0,83` y el óptimo en `0,75–0,84` hasta `n = 48`, sin tendencia visible
en `n` (los F=6 de la escalera y los F=10–12 de las bases DM dan lo mismo); (ii) `Σ^sym > 0` y `ρ_aff*` sólo
despegan (`0,61–0,67`) en los extremos de fibra de O2 que MAXIMIZAN la asortatividad `λ = fᵀAf/Σf²` (λ de
+3 a +9), exactamente lo que predice el Lema 3.1 (`Δq_ext ≈ λs`); esos hosts tienen F alto y los libres
NO son primos (`q = 24/34/44 < n`, F5 lo vio: los switches crean gemelos). En los hosts de F mínimo `λ < 0`
y el afín queda en `0,51–0,58`. La palanca del afín es la asortatividad, y los hosts de F chico no la tienen.

**Dual del LP (Probado, dualidad fuerte; el certificado anclado exacto).** Con `s` el spread,
```
q·ρ_LP* = min { (s/4)·‖μ‖₁ + Σ_u (1 − (Aμ)_u)_+ : μ ∈ ℝ^V, Σμ = 0 }.
```
(Primal: `max Σx`, `lo ≤ Ax ≤ hi`, `hi − lo ≤ s/2`, `0 ≤ x ≤ 1`; dual con `y, z ≥ 0`, `Σy = Σz = γ`,
`μ = y − z`, `w = (1 − Aμ)_+`.) Un certificado de «sin margen fraccional» es una medida con signo,
balanceada, de masa `‖μ‖₁ ≈ 2m/s`, cuya imagen `Aμ` cubre casi todo `V` a nivel 1. Es la forma exacta de lo
que C3 llamó «signo, localización por pares y construcción de x»: ni un escalar ni un conteo global; una
medida anclada en vértices. No lo exploté: queda como objeto para el adversario (minimizar `ρ_LP*` es
construir `μ`).

## 6. Transporte: k copias, injerto disjunto, injerto con aristas

- **k copias y `G⊔B` disjunto (trivial sobre Q).** Los cocientes primos del core no cambian; `B` de orden
  `O(log n)` no puede alojar el cociente de tamaño `n^{1/2−o(1)}`. No hay recentrado: los grados de `Q` son
  internos. El `q_X(u) − q_X(v) = q_G(u) − q_G(v) + (d̄_G − d̄_X)(d_u − d_v)` de C3 §13 desaparece.
- **Lema 6.1 (injerto con aristas; Probado).** Sea `G` primo, `|G| = n ≥ 4`, y `B` de orden `t` con aristas
  arbitrarias hacia `G`. Entonces `G + B` tiene un nodo primo cuyo cociente `Q'` contiene a `G` como inducido
  y `|Q'| ≤ n + t`. *Prueba.* Si `M` es módulo de `G+B` con `|M ∩ V(G)| ≥ 2`, todo `x ∈ V(G)∖M` ve `M`
  uniformemente, luego ve `M ∩ V(G)` uniformemente: `M ∩ V(G)` es módulo de `G`, y por primalidad
  `M ⊇ V(G)`. Bajando por el árbol desde la raíz, `V(G)` está en un solo hijo hasta el primer nodo donde se
  parte; ahí cada hijo corta a `V(G)` en `≤ 1` vértice, los representantes inducen `G`, y el nodo no es
  serie ni paralelo porque `G` no es clique ni independiente. ∎
  Verificado (`F4_cociente.jl`, todos los patrones de adyacencia, `B` con y sin arista interna): `n = 4`
  (12 primos, 6.336 tests), `n = 5` (60 primos, 124.800 tests) y `n = 6` (60 primos, 495.360 tests):
  **0 fallas, `|Q'| − n ≤ t`** (`F4_cociente_muestra.log`).
- **Perturbación.** En `Q'`, los vértices de `Q` tienen grado `d_u + e_u(B')`, `0 ≤ e_u(B') ≤ t`, así que
  `s' ≥ s − t`. Un paso `S ⊆ Q` con `spread(Q[S]) ≤ s/2` sigue siendo un paso en `Q'` (`Q'[S] = Q[S]`) con
  `spread ≤ s'/2 + t/2` y retención `ρ·q/(q+t)`: para `t = O(log n)` y `s' ≫ log n` es `θ' = ½ + o(1)`,
  que la parada de C3 tolera (`θ_L < 1` cualquiera). No hace falta que `S` sea ventana de `Q'`.

## 7. Tres cosas más que dejó el instrumento

7.1 **Datos finitos (host entero, no cociente), `F4_cociente.log`:** mínimo de `ρ_band` entre hosts con
`spread > 1`, por `F`: `n=4`: 3/4 (F=3); `n=5`: 3/5 (F=3), 4/5 (F=4); `n=6`: **1/2** (F=3 y F=4), 5/6
(F=5). Compárese con la retención mínima exacta del halving de C3 (`3/4, 4/5, 2/3`): la banda ya pierde
contra el óptimo a `n=6` (§4). No se extrapola.

7.2 **Primos etiquetados:** 12 / 192 / 10.800 a `n = 4/5/6`; con cociente primo: 12 / 552 / 27.264 (de 64 /
1.024 / 32.768). En las muestras aleatorias de `n ≥ 16` prácticamente todo es primo (1.197/1.200). F5 lo
confirma con instrumento propio (12/12 extremales primos, 245/245 muestras salvo los extremos LIBRES de fibra
de O2, donde los switches crean gemelos y `F(G) > F(Q_max)`): a estos `n` el cociente primo ES el grafo y la
localización `n^{1/2−o(1)}` no muerde; mis `q = 24/34/44 < n` en los libres (§5) son el mismo fenómeno.

7.3 **Extensión prima por UN vértice (todos los grafos no primos, todos los patrones), `F4_cociente.log`:**
`n=5`: de 832 no primos, 172 no admiten extensión prima de un vértice; de los 660 que sí, **60 tienen
`min F(G') = F(G)+1`**. `n=6`: de 21.968 no primos, 2.984 no admiten extensión de un vértice; de los 18.984
que sí, **1.800 tienen `min F(G') = F(G)+1`** (peor exceso 1 en `n ≤ 6`; `F = 3 → 4`). Confirma por mi cuenta lo
de F3: la primalización no es F-segura ni siquiera con el mejor vértice; la dirección F-segura es sólo la
del cociente (`F(Q) ≤ F(G)`).

## 8. Qué queda y qué recomiendo

- **Probado:** Lema 1.1 (no re-extracción), Lema 3.1 (cota afín exacta, 9/9), Lema 4.1, Prop. 2.1
  (invariancia, exhaustivo n ≤ 6 + 300.000 a n = 7), Lema 6.1 (injerto, exhaustivo n ≤ 6), dualidad §5.
- **Medido:** la tabla de §5; la banda es el selector barato que da el paso en los extremales y en los
  modelos a `n ≤ 24`; sin poder asintótico.
- **Enterrado:** la familia afín como instrumento de (ii) (Lema 3.1 + perfil aditivo); «ninguna cota sobre
  `r_Q` alcanza» es la forma precisa. El control sobre todo `V` NO está enterrado (ρ_LP* ≈ 0,7), pero
  tampoco es el objeto (§4, bimodal).
- **Abierto (el problema):** (BAND_L), o en su forma general `B_H(⌊s/2⌋) ≥ (1+ε_L)|H|/2` para los inducidos
  del `Q` grande bajo `F(H) ≤ L log|H|`. Lo que la medición sugiere como mecanismo: pendiente de poda
  `β = 1 − ρ` (mezcla homogénea hacia las colas) + concentración de grados; lo que lo rompe: dos clases de
  grado con cross-grados dispersos. Un lema con contenido sería: «bajo F chico, las clases de grado no
  pueden ser pocas y separadas con cross-grados dispersos», que es un enunciado sobre la MATRIZ DE GRADOS
  CONJUNTOS anclada por vértice (`N_u(k)` = vecinos de `u` con grado `k`); `q_u` es su primer momento y
  `e_u(T)` su masa de colas. Ése es el estadístico anclado del paso (ii) para la banda, análogo al `S_u` de
  C3 para el afín.
- **Para F5:** adversario con F incremental que MINIMICE `ρ_band` (O(m²), sin solver) y, apareado por
  semilla, `B_H(⌊s/2⌋)` (CP-SAT por decisión) bajo `F ≤ F₀`, a `n = 32–48`; y crecer `n` para ver si el
  hueco banda/óptimo se abre. Para F3: la pregunta de la matriz de grados conjuntos bajo F chico.
