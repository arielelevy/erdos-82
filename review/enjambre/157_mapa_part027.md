# 157 · Mapa de `Part027.lean`

24/12/2026, objetivo `17442acd`. Lectura de un agente, sin gate y sin compilar. Archivo leído entero:
`~/howe82/Conjectures/Erdos/P82/Part027.lean`, 2229 líneas, 17 secciones, 103 teoremas y 60 definiciones o estructuras.
`027:N` es la línea N de ese archivo; `034:N`, la de `Part034.lean`, etc.

## 1. Qué hace

1. `from_direct` (027:7) reduce #82 a `Update.Trials`: junta `Marton.exists_ggmt` (026) con `limit_of_trials` (017).
2. El resto son piezas **finitas** para armar la ley de los paquetes de vértices: dado un bloque de `N` coordenadas
   independientes, se borran pocas y se fija un registro (conteos y etiquetas), sin que ningún corte de `≤ p`
   coordenadas gane más de un factor `D` (`survivor_bound`, 027:882).
3. `deplete` (027:114) mezcla esas leyes, que viven en conjuntos `W` de masa `≥ κ`, hasta recuperar la media uniforme.
4. El bloque `Packet` (027:1301–1943) da la parte combinatoria: sumas módulo `m`, ajuste local con peso y
   `packet_exception` (027:1910), que acota los vértices `y` para los que el paquete no realiza casi todo patrón.
5. Cierra con la interfaz `OnePacket` (027:1952) y la contabilidad para pegar paquetes de largos distintos.

## 2. Definiciones y lemas principales

| # | Línea | Nombre | Enunciado en una frase |
|---|---|---|---|
| 1 | 7 | `from_direct` | `Update.Trials` implica `F(n)/log n → ∞`. |
| 2 | 114 | `deplete` | Si para todo `W` con `μ(W) ≥ κ` hay una `ν_s ≤ C·μ` soportada en `W`, y `2κ < 1 ≤ C`, una mezcla de las `ν_s` aproxima a `μ` con error `2κ` en todo test `[0,1]`. |
| 3 | 170 | `frequent_mass` | Descartar los largos de probabilidad `< t` cuesta masa `≤ #H·t`. |
| 4 | 243 | `mean_unbias` | Con pesos `∝ μ(s)/L(s)`, la media de `L·f` es `E[L]·μ(f)`. |
| 5 | 305 | `resampling_bound` | Condicionar a `G` y resortear en la celda elegida entre `#I` particiones da densidad `≤ #I·μ/μ(G)`. |
| 6 | 355 | `resampling_restricted` | Lo mismo con `#L` si la elección cae siempre en `L ⊆ I`. |
| 7 | 410 | `repetition_bound` | Prob. de paquete malo o etiqueta repetida entre paquetes: `≤ #I·a + #I²·L·b`. |
| 8 | 474 | `specification_bounds` | Condicionar a un evento de falla `≤ ε/4` lleva la densidad a `2C` y el error de `ε/2` a `ε`. |
| 9 | 512 | `budget` | `budget δ D a = 2·log((δ+a)/δ)/D`. |
| 10 | 546, 559 | `Pruned`, `exists_pruned` | Todo `A` contiene un `B` donde, si `μ(B) ≥ δ`, `μ(B ∧ V_k) ≤ D·μ(V_k)·μ(B)` para todo `k`; lo borrado cuesta `≤ budget·q` contra eventos con `μ(E ∧ V_k) ≤ μ(V_k)·q`. |
| 11 | 638 | `Record` | Registro que se lee en `S` y se actualiza al borrar `D ⊆ S`. |
| 12 | 722 | `stuck_bound` | Si `d + n·p ≤ \|S\| + p`, la prob. de no encontrar una celda podada de tamaño `≥ d` es `≤ budget^n`. |
| 13 | 882 | `survivor_bound` | `∏ν_i(W) ≤ P(éxito) + #R·budget^n + 2^N·#R·δ + N²·b`, con `N = #I` y `b` el átomo máximo. |
| 14 | 1022 | `coordinate_cap` | Una coordenada al azar del paquete tiene densidad `≤ C·N·μ` y vive en `W`. |
| 15 | 1227, 1249 | `card_data`, `realData` | El registro real tiene `(N+1)^k·(k+1)^{N·J}·Q^N` valores; `k = #X` es la cantidad de originales. |
| 16 | 1453 | `full_reach` | Si para cada `d ∈ [2, m]` hay `≥ m` posiciones con una diferencia no divisible por `d`, `m` posiciones cubren `Z/m`. |
| 17 | 1556 | `weighted_local` | Si `A` es `(p, r)`-aproximable y `r ≤ βp/8`, todo `S` tiene `W ∈ A` a distancia `≤ r` en tamaño y pérdida pesada `≤ (β/8)·Σ\|b_j\|`. |
| 18 | 1663, 1763 | `blocked_bound`, `extension_mass` | Prob. de bloqueo en `T`: `≤ δ^{\|T\|}`. Si `2^h(Aδ + Bδ^{r+1}) ≤ 1/2`, un patrón se extiende salvo `r` posiciones con prob. `≥ 1/2`. |
| 19 | 1910 | `packet_exception` | Las `y` sin `(p, r)`-aproximación por palabras de prob. `≥ γ` son `≤ 4^h·L₀` (`h = #I`; `L₀` es el `L` del Lean, umbral de `Split`). |
| 20 | 1952, 2081 | `OnePacket`, `mean_lengths` | Interfaz del paquete (largo, control, registro fijo, densidad, media, etiquetas) y media correcta al pegar paquetes. |

El resto son lemas de apoyo de estas filas (`heavy_large`, `budget_step`, `cell_cut`, `period_obstruction`,
`maximize_dense`, `popular_word`, `bundling_*`, `relabel_*`, …).

**Sin uso** en todo el proyecto, según `_gate38/_tmp/deps.tsv` (un informe ajeno) y `grep`: `frequent_given` (185), `trimmed_test` (214),
`unbias_test` (261), `independent_test` (270), `density_product` (394), `group_law` (1174), `relabel_wt` (2178) y
`relabel_terminal` (2209). No conviene mejorarlos.

## 3. Constantes y parámetros

El archivo **no elige ningún parámetro asintótico**: todos entran como hipótesis. Lo único que fija es:

| Línea | Constante |
|---|---|
| 7–8 | `m = 2` en `exists_ggmt` |
| 78, 114 | paso `δ = κ/C`, `⌈(1−2κ)C/κ⌉` pasos; error `2κ` |
| 214, 1952 | error `3κ` (`2κ` de `deplete` y `κ` de recortar largos) |
| 474 | falla `≤ ε/4`, éxito `≥ 1/2`, densidad `×2` |
| 512 | factor `2` en `budget` |
| 1549 | diferencia corta `≤ 2r + 1` |
| 1556 | `r ≤ (β/8)·p` |
| 1763, 1861 | masa `1/2`; `2^h·γ < ρ^h/2` |
| 1910 | `(2^h)²` |
| 1952 | largo del paquete en `[d, 2d]`; densidad global `1/δ` |

Los valores los ponen los consumidores (leídos ahí):

| Parámetro | Valor | Dónde |
|---|---|---|
| `N` | `2d` | 035:179, 035:339 |
| `D` | `e^{L/16}` | 035:179 |
| `δ` de la poda | `e^{−(A'+10)L}`, `A' = A·log(2d+1)` | 035:179 |
| rondas `n` | `⌈d/p⌉ ≥ 32(A'+2)` | 035:78–82 |
| `p` | `⌊√(2d)⌋` | 033:438 |
| `r` | `⌈2B + 8⌉`, `B = (A+4)·log(2d+1) + 11` | 033:435, 441 |
| `δ` de `Split` | `e^{−L/2}` | 032:1786 |
| `κ`, `t` | `ε/100`, `κ/(N+1)` | 035:339 |

## 4. `∀ᶠ`

**Ninguno.** El `grep` de `∀ᶠ` da cero. El único filtro es el `Tendsto … atTop atTop` del enunciado de `from_direct`
(027:7). Coincide con la fila «027» del informe 47. Las hipótesis finitas que después se pagan con umbrales son tres:
`hlen` y el margen de `survivor_bound` (882), y `hm`, `hsmall` de `packet_exception` (1910).

## 5. Dependencias

**Hacia atrás** (`deps.tsv`; las líneas, por `grep`):
- 000: `Law`, `product`, `given`, `cylinder_probability` (1191), `resample_one` (1146), y `Erdos82.F`.
- 005: `Ent.GGMT`. 015: `paired`, `prob_exists_le` (1917), `fresh_coordinate_bound` (1971). 016: `topSet` (2040).
- 017: `Update.Trials` (512), `limit_of_trials` (561). 026: `exists_ggmt` (1890).

**Hacia adelante:** lo usan 028, 029, 030, 031, 032, 034, 035 y 036; 033, no.

| Lema | Usos |
|---|---|
| `survivor_bound` | 034:1278 (`success_floor`) y 034:1387 (`half_success`) → `raw_exists` → `packet_criterion` y `select_packet` (035) |
| `packet_exception` | 032:1814 (`graph_exception`) → `PriorityBound.of_graph` → 034:850 |
| `deplete` | 034:1309 (`packet_mixture`) |
| `OnePacket` | 028:288 y 1461, 032:1888, 034:2100, 035:124 y 581 |
| `resampling_bound`, `_restricted` | 034:1154 y 034:1170 |
| `card_data` | 035:198 |
| `full_reach` | 029:41 |
| `weighted_local`, `short_gap` | 030:1455 y 030:1707 |
| `from_direct` | 036:262 (el teorema final) |

Ojo al buscar: hay otros `budget` (por ejemplo, 028:1764) que no son `Selection.budget`.

## 6. Dónde se pierde

Ordenado por lo que pesa después. `A` es la constante de `k = ⌈A·L⌉` originales (028:1579).

1. **Largo del paquete libre en `[d, 2d]`** (`success`, 027:851; `Cut.short`, 622; `OnePacket.length`, 1952). Como el
   largo es cualquiera del intervalo, `layout_fits` (034:503) necesita que `D` sea múltiplo de `(2d_i)!`. Es la única
   pérdida de este archivo que se vuelve un factorial aguas abajo (034:481; la cuenta en `C` está en 04 §5).
2. **El registro guarda el conteo exacto de cada original** (`card_data`, 1227): `(N+1)^k` con `k ≈ A·L` cuesta
   `e^{A·log(N+1)·L}`. De ahí salen `δ`, `B ≍ A·log d`, el radio `r ≍ 2A·log d` y, por `short_gap`, los primos hasta `2r+1`.
3. **Unión sobre todos los subconjuntos** (`survivor_bound`, 882): `2^N·#R·δ` obliga a `δ < 1/(2^N·#R)`; y
   `resampling_bound` (305) deja densidad `2^N/γ`. El `2^N` es inocuo si `N ≪ L`.
4. **`κ^N`** del lado izquierdo de `survivor_bound`: pide `N·log(1/κ) ≤ L/4` (035:`selection_mass`).
5. **`4^h` y `2^h`** en `packet_exception`, `extension_mass`, `no_word_bound` (1845): sólo piden `h ≲ σL`.
6. **Potencia global `δ^{r+1}` contra `B`** (`extension_mass`): fija `r ≥ (exponente de B)/(exponente de δ)`.
7. **`#I²`** en `tag_collision` (812) y `repetition_bound` (410): polinomial.

No hay factoriales ni potencias de `log` escritas en el archivo. **`deplete` no pierde nada en `C`**: la constante sólo
decide cuántos pasos se dan y no aparece en la conclusión.

## 7. Tres cambios baratos

**Ninguno baja la altura actual (`exp₇`, o `exp₄` con los recortes).** Son lecturas en papel, sin compilar.

**(a) Borrar siempre exactamente `p` coordenadas** (`Cut`, 622; `miss`, 690; `success`, 851). Los largos caen en
`Λ = {d + jp}` y el factorial se cambia por `mcm(Λ)`. No es mío: es el lema de 04 §5, y el gate 34 da por cerrado el
lema local. Lo que el gate dejó sin decidir es el encaje: hay que bajar además `n` de `⌈d/p⌉` a `≈ 32(A'+2)`, y tres
lemas de 035 (144, 160, 181) piden `#I = 2d` como igualdad.

**(b) Densidad por paquete, no uniforme.** `bundling_density_flat` (2135) y `packet_density` (028:94) ya admiten una `C_i`
por paquete. La pérdida está en `conditional_density` (028), que usa una sola `C` y la eleva a `#Z = H`; con
`densityCap` (030:693) eso da `log ≤ 104·y³`, `y ≥ H+1, ε⁻¹` (035:`selection_polynomial`).
- Cuenta: con `N_i = 2d_i` y `κ = ε/100`, `select_packet` da `log C_i = N_i·log(2N_i/κ) + log(2(N_i+1)/κ)`.
- Cada paquete mide al menos `N_i/2`, así que `Σ N_i ≤ 2H` y hay a lo sumo `H` paquetes.
- Queda `Σ log C_i ≤ 3H·log(200(N*+1)/ε)`, con `N* = 2·max d_i`: **de cúbico a lineal en `H`**, salvo el logaritmo.
- Hay que dejar que `C` dependa del tipo en 028 y rehacer `selection_polynomial`. No seguí a sus consumidores.

**(c) Usar `δ = e^{−3L/4}` en `Split`** en lugar de `e^{−L/2}` (`packet_exception` admite cualquier `δ`; se elige en
032:1786 y 032:1422).
- `Rich5` (000:531) deja `n^{1/5}` excepciones y hay `≥ n^{1−τ/256}` emisores, con `τ ≤ 1`. Alcanza, porque
  `1 − 1/256 − 3/4 > 1/5`.
- El primer término de `hm` queda `2^h·e^{L/8−3L/4}`, más chico que hoy.
- El segundo pide `r ≥ (4/3)(B + 7/16) − 1` en vez de `2(B+1) + 8`: el radio baja, para `B` grande, a **2/3**.
- `ScaleOK.small` (034:700) pide `r ≤ (β/100)·p` con `p ≈ √(2d)`, o sea `d ≥ 5000·r²/β²`: esa cota sobre `d` baja a
  4/9. Es una ganancia de constante, no de exponente. No revisé los otros usos de `radius` ni si `d` lo fija otra condición.

**Descartado: agrandar `D`** para acortar las `32(A'+2)` rondas. Con `β ≤ 1` y `p = ⌊√(2d)⌋`, la condición `small` ya
pide `p ≥ 100r ≥ 200(A+4)·log(2d+1)`, mientras que `count` (034:702) pide sólo `p ≳ 64A·log(2d+1)`. Las rondas no son
el cuello mientras `p` sea `√(2d)`.

**Control numérico de (b)** (segundos; no prueba nada asintótico): 20000 configuraciones al azar, 0 fallas.

```python
import math, random
for _ in range(20000):
    ds = [random.randint(1,60) for _ in range(random.randint(1,8))]
    pk = [(d, random.randint(d,2*d)) for d in random.choices(ds, k=random.randint(1,40))]
    H = sum(j for _,j in pk); e = random.uniform(1e-4,1); k = e/100
    s = sum(2*d*math.log(4*d/k) + math.log(2*(2*d+1)/k) for d,_ in pk)
    assert s <= 3*H*math.log(200*(2*max(d for d,_ in pk)+1)/e) + 1e-9
```

## Qué queda probado

Nada nuevo. Las tablas son transcripción de enunciados leídos en la fuente, y las cuentas de §7 (b) y (c) son
aritmética en papel, sin gate.

## Qué no

- Que (a), (b) o (c) compilen o mejoren el umbral final. Por lo que dicen 04 y 34, el cuello está en otra parte
  (`tilt_window`, `prior_density`, `pattern_uniform`), no en este archivo.
- Bajar el costo del registro (§6.2). La entropía conjunta de los conteos es `≤ k(½·log N + O(1))`, lo que sugiere la
  mitad de `B`, pero `survivor_bound` usa el **número** de registros y no su entropía: **ABIERTO**.
- Leí enteras las pruebas de 027. De los demás archivos, sólo los tramos citados. Di por buenos `deps.tsv` para las
  dependencias y los informes 04, 34 y 47 para lo que se les atribuye.

## Primer paso que falla o falta

En (a), el encaje con 035: `#I = 2d` como igualdad y `n = ⌈d/p⌉`. En (b), reenunciar `conditional_density` con `C_i`.

## Siguiente paso concreto

Escribir (b) en Lean, por ser el más local: cambiar `C : ℝ` por `C : Option T → ℝ` en la sección de 028:275–300 y ver
qué pide el consumidor de `2·densityCap^H` en 035. Sirve sólo si algún umbral con `H³` llega a ser el cuello.

ESTADO: PARCIAL — mapa de lectura: leídas las 163 declaraciones (103 teoremas, 60 definiciones); la tabla describe unas 25, y el resto figura como apoyo o sin uso.
