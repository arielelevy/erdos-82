# 145 · Mapa de `Part015.lean`

24/12/2026. Un agente (Opus 5.6), sin subagentes. **Sin gate.** Fuente: `~/howe82/Conjectures/Erdos/P82/` (existe; sólo
lectura, nada recompilado). `NNN:l` es la línea `l` de `PartNNN.lean`; sin número de parte, es `Part015`. La sesión
anterior no dejó archivo: esto se hizo entero en la segunda.

**Cobertura.** El archivo tiene 2045 líneas y **138 declaraciones: 113 teoremas y 25 definiciones** (24 `def` y una
`structure`). Leí los 138 enunciados y recorrí las pruebas. Seguí la cuenta sólo en las que fijan constantes (§3 y §6).
Acá se describen 20.

## 1. Qué hace

1. Prueba `PoolLemma` (000:555) a partir de `SplitLemma` y del Marton entrópico `GGMT 2 C`: es `pool_of_ggmt` (1900).
2. Convierte «matriz de rango bajo sobre `F₂` cercana a `G`» en «norma chica»: parte cada lado en trozos sin
   concentración en cosets (`Cap`). En cada par de trozos, o el error es `≥ ρ/4`, o la forma bilineal decae.
3. Usa esa dicotomía dos veces: `Extraction` (rango `D log n`, norma `n^{−ξ}`) y `Reassembly` (rango
   `D(1+log₃ n)log n`, norma `err/2`).
4. Trae la teoría general que hace falta: bicaracteres, cocientes por núcleos, truncado `L∞ → L²` y conteo de patrones
   de filas en `ZMod m`. Una parte la reusa Part033, con `m ≥ 3`.
5. Cierra con un bloque aparte (`Selection.Law`, 1905–2045): cotas de unión y pruebas adaptadas a la historia, que
   consumen Part017, 027 y 035.

## 2. Declaraciones principales (20)

| Línea | Nombre | Enunciado en una frase |
|---|---|---|
| 11 | `ordinary_split` | En `W ⊆ R` ancho hay un `HasSplit` con pérdida `power n (step B n)`, rango `allowance D B n` y error `err³/2000` |
| 62 | `get_ordinary` | Para `n` grande, todo `S ⊆ R` con `\|S\| ≥ n^{1−σ/32}` tiene `⌈(log log n)^B⌉` clases de densidad `exp(−log n/log log n)`, con norma `≤ err n M` entre pares |
| 113 | `pool_lemma` | `SplitLemma`, `Extraction` y `Reassembly` implican `PoolLemma` |
| 148 / 194 | `Division` / `Tiles` | Partición de `S`; grilla de rectángulos que son grandes y de norma `≤ ε`, o caen en un presupuesto de masa `≤ κ\|S\|\|T\|` |
| 256 | `Tiles.select` | Si `κ = 1/2` y el error medio es `≤ δ/4`, algún rectángulo bueno tiene error `≤ δ` |
| 324 | `Tiles.norm` | De una grilla sale `NormLE S T (sign A) (ε + √κ)` |
| 441 | `bil_power` | `‖bil K a b‖^{2^i·2^j·2} ≤ energy(dyad p i)·\|F\|·energy(dyad q j)` |
| 471 | `bil_le` | Si las dos energías son `≤ e^{−3R/4}`, con `\|F\| = e^R`, entonces `‖bil‖ ≤ rate R j = exp(−R/(4·4^j))` |
| 657 | `avg_operator` | Pasa de funciones acotadas a `L²` y pierde un factor 4 en el exponente: `opRate R j = 3·exp(−R/(16·4^j))` |
| 704 | `few_patterns` | Si `B` tiene pocos tipos de fila (salvo traslación) y `A` es rica, difieren en al menos `ρ/(2m)·\|S\|\|T\|` lugares |
| 750 | `rich_graph` | `IsRich` de `G` da `RichOn` de su incidencia en `ZMod m`, `m ≥ 2`, con excepción `\|R\|^{1/8}` |
| 955 | `low_order` | `few_patterns` para una forma bilineal cuyo cociente por el núcleo tiene pocos elementos |
| 1139 / 1181 | `capped_maximizer` / `greedy_piece` | El coset que maximiza `\|S_{H,a}\|·\|H\|^{−l}` cumple `Cap … l` y conserva una fracción `≥ \|F\|^{−l}` |
| 1409 / 1432 | `affine_dot_le` / `affine_dot_norm` | Entre trozos con cap, si `100·C·log 8 ≤ l·j`, la suma de caracteres es `≤ rate` y la norma `≤ opRate`, con `R = log\|cociente\|` |
| 1540 | `fixed_piece_rate` | Para `j` fijo existe `ξ > 0` con `opRate (log n/4) j ≤ n^{−ξ}` para `n` grande |
| 1562 | `piece_dichotomy` | Entre trozos con cap de tamaño `≥ n^{1−σ/4}`: error `≥ ρ/4`, o norma `≤ opRate (log n/4) j` |
| 1683 | `affine_tiles` | Aplica la dicotomía a toda la grilla y arma `Tiles` con `κ ≥ 2p + (4/ρ)δ` |
| 1713 | `extraction_of_ggmt` | `GGMT 2 C ⇒ Extraction` |
| 1836 | `reassembly_budget` | Para `n` grande hay `p, l, j` que cumplen a la vez tamaño, masa y norma con rango `D(1+log₃ n)log n` |
| 1884 / 1900 | `reassembly_of_ggmt` / `pool_of_ggmt` | `GGMT 2 C ⇒ Reassembly`; `GGMT 2 C` y `SplitLemma` dan `PoolLemma` |

Del bloque de selección, las que se usan después son `prob_exists_le` (1917), `prob_paired` (1944),
`stopped_test_bound` (1949), `fresh_coordinate_bound` (1971), `adaptive_tests` (1979), `message_bound` (1987) y
`surviving_schedule` (2028).

**Sin ninguna otra mención en Part015 a Part036** (`grep` por nombre): `uniform_le` (1104), `cap_sign_moment` (1324),
`history_bound` (1924) y `bulk_failure_bound` (1996). `Bounds.one` y `Bounds.replay` (017:404, 440) rehacen por su
cuenta un argumento como el de la última.

## 3. Constantes y parámetros

Escribo `x = log log n`. `C` es la constante de `GGMT 2 C`, salvo donde diga otra cosa.

| Qué | Valor | Línea |
|---|---|---|
| Error del split ordinario | `err n M³/2000`, pidiendo `SplitLemma` con `M+2`; `τ(w) = (log log w)^{−(B+4)}`, `step = x^{−(B+2)}` | 25, 69–70; 014:1671–1677 |
| Condición sobre `B` | `2^{B+4} ≤ x²` | 15, 76 |
| Tamaño mínimo y ancho | `n^{1−σ/32}`; `wide = n^{1−σ/16}`; hace falta `1/x ≤ σ/32` | 48–50 |
| Densidad ordinaria | `exp(−log n/x)`, en `⌈x^B⌉` clases | 67 |
| Bloques chicos | `m = 3` vueltas, `α = σ/1024` | 117–118 |
| Energía pedida | `e^{−3R/4}` de cada lado, o sea `100·C·log 8 ≤ l·j` | 471–476, 1336 |
| `rate`, `opRate` | `exp(−R/(4·4^j))`, `3·exp(−R/(16·4^j))`; truncado en `e^{R/(16·4^j)}` | 468, 513, 644 |
| Corte de la dicotomía | `log\|K\| < log n/4`; excepción de riqueza `n^{1/8}` | 1483, 1586 |
| Error mínimo de rango bajo | `ρ/(2m)`, que con `m = 2` es `ρ/4` | 712, 1578 |
| Trozos | `\|S\| ≥ n^{1−σ/4}`; `CappedPiece` y `pieceSize = \|S\|/2·\|F\|^{−l}` | 1126–1132, 1568 |
| `l` de la extracción | `min(1, (α/4)/(D log 2))` | 1498–1503 |
| `j` y `p` de la extracción | `j = ⌈100·C·log 8/l⌉`, `p = 1/8`, `κ = 1/2` | 1716, 1730 |
| `ξ` | `1/(128·4^j)` | 1541–1543 |
| `c`, `K`, `b` del reensamblado | `c = min(1, σ/(16·D·log 2))`, `K = 100·C·log 8/c`, `b = 2(2K+1)log 2` | 1846–1855 |
| `l`, `j`, `p` del reensamblado | `l = c/(1+log x)`, `j = ⌈K(1+log x)⌉`, `p = e^{−4x^M}`, `4^j ≤ x^b` | 1757–1767, 1868 |

En la aplicación final `M = 1100` y `B = 83` (001:1381). El `D` de `reassembly_budget` es `D_split·(1+(B+4))` (71).

## 4. Los `∀ᶠ`

Hay seis enunciados con `∀ᶠ`, todos en `n`. `pool_lemma` (120) y las dos instancias (1722, 1887) filtran sin escribirlo.

| Línea | Enunciado | Condición efectiva |
|---|---|---|
| 65 | `get_ordinary` | Umbral de `SplitLemma` con `τ = tau B`; `Reassembly`; `step_cost B`; `error_window`; `n > 1`; `n^{1−σ/16} ≥ 4`; `x ≥ 2`; `x ≥ 32/σ`; `x² ≥ 2^{B+4}` (72–77) |
| 1472 | `piece_rich_scale` | `log n ≥ 2 log 2/σ` y `n > 1` |
| 1540 | `fixed_piece_rate` | `log n ≥ 2 log 3·64·4^j = 128·log 3·4^j` |
| 1564 | `piece_dichotomy` | La de 1472 y `n > 1`; uniforme en `j, l, d` |
| 1685 | `affine_tiles` | La de 1564 |
| 1838 | `reassembly_budget` | `n > 1`; `x > 0`; `log x ≥ 1`; `x^M ≥ log 12`; `e^x/x^M ≥ 64/σ`; `e^x/x^{b+M} ≥ 128`; `e^{−x^M} ≤ ρ/2` y `≤ 1/16` (1860–1867) |

Filtros sin `∀ᶠ` en el enunciado:
- `pool_lemma` (120): `get_smalls`, `get_ordinary` y `n > 1`.
- `extraction_of_ggmt` (1722–1724): los de 1685 y 1540, `n > 1`, `err n M < ρ` y `log n ≥ 4 log 16/α`.
- `reassembly_of_ggmt` (1887): los de 1685 y 1838.

`err_vanishes` (1551) es un `Tendsto`. Las alturas de estas filas están en `M_umbrales.md`, filas 129 a 134.

## 5. Dependencias

**Hacia atrás** (importa sólo Part014; el resto llega por transitividad):
- Part000: definiciones (`RankLE`, `NormLE`, `MeanLE`, `Ordinary`, `IsRich`, `SplitLemma`, `PoolLemma`, `Law`, `product`).
- Part005: `GGMT` (462), `Cap` (598), `dyad` y `energy` (139, 144). Part006: `RankLE.mono`, `NormLE.mono`.
- Part008: `cap_decay` (72), `cap_energy` (100), `Bichar` (128), `parseval` (199), `major_pow` (265).
- Part014: escalas `power`, `err`, `wide`, `step`, `tau`, `allowance`; `local_splits` (1143), `iter_classes` (1008),
  `total_cost` (1715), `rank_cost` (1735), `error_window` (1797), `side_compare` (1827), `get_blocks` (1862),
  `get_smalls` (1930); enunciados `Extraction` (1197) y `Reassembly` (1211).

**Hacia adelante** (`grep` de los tres principales en Part016 a Part036):
- `pool_of_ggmt`: **un solo uso**, 017:563 (`limit_of_trials`). Es la única salida del bloque del pool.
- `piece_dichotomy` y `reassembly_of_ggmt`: ningún uso fuera de Part015.

Otras salidas del archivo:
- **Hacia Part033** (`m ≥ 3`): `low_order` (033:1883), `affine_dot_le` (033:1890), `sum_over_pieces` (033:1912, 1917),
  y `RichOn`, `incidence`, `CappedPiece`, `pieceSize`, `rate`.
- **Hacia Part017**: `fresh_coordinate_bound` (410), `adaptive_tests` (415), `stopped_test_bound` (416),
  `message_bound` (446), `surviving_schedule` (473), `paired` (377).
- **Hacia Part027 y Part035**: `prob_exists_le` y `fresh_coordinate_bound` (027), `prob_paired` y `paired` (035).
- Los `message_bound` de Part028 a Part030 y de Part035 son homónimos o de otro espacio de nombres, no el de acá.

En los recortes del enjambre, `Flat03` y `Todo40` reemplazan `pool_lemma` y la extracción, pero **siguen llamando a
`get_ordinary` y a `reassembly_of_ggmt` sin cambios** (`_gate_lean/Flat03.lean`:555, `_gate40/Todo40.lean`:1230).

## 6. Dónde se pierde

| Línea | Pérdida | Tamaño |
|---|---|---|
| 1716 → 1541 | `1/ξ = 128·4^j` con `j ≍ C·D/α` | Exponencial en `D/α`. Viene de `cap_decay`, que gana sólo `1 − Θ(l/C)` por paso |
| 117 | Tres vueltas con `α ← min(α/2, ξ/4)` (014:1949) | Una exponencial por vuelta: es la torre que elimina 03 |
| 1855, 1864 | `4^j ≤ x^b`, `b ≍ C·D/σ` | Pide `x ≳ (b+M)log(b+M)`: `n ≥ exp₂(Õ(C·D/σ))` |
| 72 (014:1797) | `error_window`: `x ≥ 1 + 2 log 2 + √(2^M(3+log 2000))` | Con `M = 1100`, `x ≳ 10^{166}`; absoluto en `C` |
| 15, 76 | `2^{B+4} ≤ x²` | Con `B = 83`, `x ≥ 1,2·10^{13}`; absoluto |
| 454, 468 | Momento `2^{i+j+1}` con `i = j` | Factor `4^{−j}` en el exponente |
| 657 | Truncado `L∞ → L²` | Factor 4 en el exponente (de `R/4` a `R/16`) |
| 1586 | Corte en `log n/4` | Se podría cortar en `5·log n/8` (§7, punto 2) |
| 67 (014:1715) | Densidad `exp(−log n/x)` | La prueba tiene `exp(−2 log n/x²)` y la afloja con `2 ≤ x` |
| 1801 | Error `err³/64` para obtener norma `err/2` | Potencia fija; la raíz sale de `Tiles.norm` (324) |

- No hay factoriales.
- Las potencias altas de `x` son `M`, `B`, `B+2`, `B+4` y `b+M`; sólo `b` depende de `C` del problema, a través de `D/σ`.
- La pérdida de tamaño por trozo, `|F|^{−l} = n^{−l·D·log 2}`, no es un problema: `l` se elige para que sea
  `≥ n^{−α/4}`. Es justamente lo que obliga a `l ≍ α/D` y, por el decaimiento lento, a `j ≍ C/l`.

## 7. Tres cambios baratos

**1. Profundidad rápida también en `Reassembly`** (1757 `dynamic_depth`, 1836 `reassembly_budget`). PARCIAL: cuenta en
papel, sin Lean.
- El informe 40 prueba `cap_energy_fast` y `piece_dichotomy_fast` (`_gate40/Todo40.lean`:531, 620): alcanza
  `j = 2k` con `k ≥ (13C+1)·log(4/l)`. Lo aplica al bloque de los cuatro, pero `Todo40`:1230 conserva
  `reassembly_of_ggmt` con el `j` viejo.
- Con `l = c/(1+log x)` igual que hoy, `4^j ≤ 16·(4(1+log x)/c)^{(13C+1)·4·log 2}`. La condición `e^x/x^{b+M} ≥ 128`
  pasa a ser `x ≥ log 128 + M log x + j·log 4`.
- El umbral baja de `x ≳ (C·D/σ)·log(C·D/σ)` a `x = O(M log M + C log(D/σ) + C log C)`, con `C` la constante absoluta
  de `GGMT`. En altura, para `D/σ` polinomial en la constante del problema, esa fila baja de `exp₂` a `exp₁` de un polinomio.
- **No baja el umbral total hoy:** el informe 40 deja la rama `SplitLemma` en `exp₃`, por encima. Saca a esta fila de la
  lista si se recorta esa rama.
- Trabajo: cambiar la hipótesis `100·C·log 8 ≤ l·j` por `Deep C l j` en `affine_tiles` y rehacer `dynamic_depth` y
  `dynamic_rate`. Las demás condiciones de 1860 no dependen de `j`.

**2. Dos constantes de `ξ`** (644 `truncate_rate`, 1481 `piece_low_scale`). PROBADO en papel; sin Lean.
- *Truncado.* `avg_truncate` (625) da `B²ε + 2/B` con `ε = e^{−R/(4·4^j)}`. Con `B = ε^{−1/3}` los dos términos quedan en
  `e^{−R/(12·4^j)}`: `opRate` puede ser `3·exp(−R/(12·4^j))` en vez de `/16`.
- *Corte.* `piece_low_scale` sólo usa `log k + (log n)/8 ≤ (1−σ)log n`. Como `σ < 1/4`, vale con
  `log k ≤ (5/8)·log n`: el corte de 1586 puede ser `5·log n/8` en vez de `log n/4`.
- Juntos multiplican el exponente de la norma por `(16/12)·(5/2) = 10/3`, y `ξ` por lo mismo. Es una constante absoluta:
  no cambia ninguna altura. Sólo sirve para calcular la `c` de la tasa.

**3. `error_window` y `2^{B+4} ≤ x²`** (72–77). **No es nuevo:** ya está en 01 §5, lo revisó el gate 19 y hay una versión
en Lean, `error_window_u`, con umbral `x ≥ max(6, 2(M+2))` (`_gate38/_tmp/Tres.lean`:466; no la recompilé).
- Las dos usan `x ≤ 2·log log w`. Pero `w ≥ n^{1−σ/16}` da `log log w ≥ x − log(64/63)`.
- El requisito `2000·err(w, M+2) ≤ err(n, M)³` sigue de `(x−0,016)^{1102} ≥ 3x^{1100} + log 2000`. En una grilla de
  `x ∈ [1,02, 61]` deja de fallar en `x ≈ 6,5`; el de `tau_le_step`, en `x ≈ 1,6`. Es un control numérico, no una prueba.
- Baja un umbral absoluto de `10^{166}` a menos de `2204`. Después domina `reassembly_budget`, o sea el punto 1.

## 8. Controles numéricos

Cuentas de segundos, con `python3`; no prueban nada asintótico. `C = 512` sale de `L_contraste.md`, sin verificar acá.

| `D/σ` | `x` mínimo de `e^x ≥ 128·x^{b+M}` (hoy) | con el punto 1 |
|---|---|---|
| `1` | `5,9·10^7` | `1,3·10^5` |
| `10^3` | `8,2·10^{10}` | `2,6·10^5` |
| `10^6` | `1,1·10^{14}` | `3,9·10^5` |

```python
from math import *
H=512; M=1100
def cross(p,c):                       # umbral de x - p log x >= log c (paso 0,1 %)
    x=p*log(p)*3
    while x-p*log(x)>=log(c): x*=.999
    return x
for DS in (1,1e3,1e6):
    c=min(1,1/(16*DS*log(2))); b=2*(2*100*H*log(8)/c+1)*log(2)
    def ok(x):
        l=c/(1+log(x)); k=ceil((13*H+1)*log(4/l))
        return x>=log(128)+M*log(x)+4*k*log(2)
    lo,hi=1e3,1e9
    for _ in range(200):
        m=(lo+hi)/2
        lo,hi=(lo,m) if ok(m) else (m,hi)
    print(DS, cross(b+M,128), hi)
d=log(64/63); xs=[1.02+i*.001 for i in range(60000)]
f=lambda x:(M+2)*log(x-d)-M*log(x)-log(3+log(2000)/exp(min(700,M*log(x))))
print(max(x for x in xs if f(x)<0), max(x for x in xs if 87*log(x-d)<85*log(x)))
```

## Qué queda probado
- PROBADO en papel, para todo `0 < σ < 1/4`, `j` natural y `R ≥ 0`: las dos mejoras de constante de §7, punto 2.
- Lo demás de §§1–6 es lectura directa del código, con línea.

## Qué no
- El punto 1 de §7 es PARCIAL: depende de `cap_energy_fast`. El gate de 40 (informe 169) estaba recién empezado en mi copia.
- No seguí quién aprovecharía una densidad ordinaria mayor (§6); no la propongo como mejora.
- No releí las pruebas de Part005, 008 ni 014, salvo los tramos citados.

## Primer paso que falta
Escribir `reassembly_budget` con `Deep C l j`: es el único cambio de §7 que baja una altura y no encontré que esté hecho.

## Siguiente paso concreto
En una copia de `_gate40/Todo40.lean`, agregar `affine_tiles_fast` (la prueba de 1683 con `piece_dichotomy_fast`) y
`reassembly_budget_fast`, y cambiar la llamada de la línea 1230.

ESTADO: PARCIAL — mapa de lectura: 20 filas de declaraciones principales sobre 138 (113 teoremas y 25 definiciones), con los 138 enunciados leídos; sin gate.
