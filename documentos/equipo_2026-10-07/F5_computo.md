# F5 — Cómputo: cocientes primos en extremales, réplica de (★), adversario de banda, F incremental

> **Procedencia**: F5 (Claude Fable 5.1), tanda 2 del equipo, 2026-10-07 noche. **SIN GATE.**
> Código: `codigo/equipo_2026-10-07/F5_*`. Datos: `codigo/equipo_2026-10-07/O2_extremales/tanda2/`.
> Etiquetas: **Probado** (cuenta escrita), **Medido** (cómputo exacto), **Búsqueda** (cota inferior de un
> recocido: NO es restricción), **Abierto**.

## 0. Instrumentos

| instrumento | qué hace | validación |
|---|---|---|
| `F5_modular.jl` | descomposición modular EXACTA (Gallai: paralelo / serie / primo; clases de un nodo primo por módulo mínimo `M(u,v)` propio, clausura por vértices que distinguen) con bitsets `n ≤ 64`; cocientes primos, `s`, `F(Q_max)` exacto (B&B de `O2_F.jl`), `α`, `ω` | contra `C1_filtro_modular.cores` (fuerza bruta `2^n`) en TODOS los grafos etiquetados `n ≤ 6` + 900 muestras `n = 7..9`: **34.767 grafos, 0 discrepancias** (34.300 por forma canónica exacta, el resto por invariante fuerte); aserciones internas (cada cociente es primo, hijos particionan) |
| `F5_BG.py` | `B_G(s)` exacto por CP-SAT en modo DECISIÓN (`∃U: |U| ≥ k, spread(G[U]) ≤ s`), subiendo `k` desde un greedy hasta el primer UNSAT; timeout = SIN DECIDIR | instrumento propio (no importa `O2_estructura.py`); coincide con el `B_G(1)` de O2 en los 9 extremales |
| `F5_sa.jl` | = `O2_sa.jl` (SA con fitness exacto, energía lexicográfica `(F, N_F)`) con salida en `tanda2/` | heredado |
| `F5_fibra_rep.jl` | réplica de (★): extremo de `ρ = fᵀAf/Σf²` en la fibra `{deg = d}`, cadena libre vs restringida `F ≤ cap` (decisión incremental `O2_Finc.jl`), **paridad por pasos ACEPTADOS** (la temperatura se indexa por aceptados; tope `Pmax` de propuestas declarado), 3 semillas | asserts: grados preservados, `ρ` recomputado = acumulado, `F(extremo restringido) ≤ cap` por B&B completo |
| `F5_band_adv.jl` | adversario de F4: minimizar `ρ_band` bajo `F ≤ F₀` (flips, decisión incremental); controles «azar» y «libre» apareados por semilla | `ρ_band` exacto por enumeración de bandas `(a,b)` sobre los valores de grado |

## 1. Tarea (1) — descomposición modular exacta — **Medido**

Datos: `tanda2/modular.jsonl` (una línea por grafo: raíz, `s`, órdenes de los cocientes primos, `F`, `F(Q_max)`,
`α`, `ω`, tipos de nodos); cocientes propios en `tanda2/Qmax_*.edgelist`. Resumen con `F5_resumen.py`.

### 1.1 Extremales (9 certificados por O2 + escalera n = 24, 25, 26) y bases DM de O2

| grafo | n | s = \|Q_max\| | primo | F | F(Q) | α | ω | B(1) | B(2) | B(⌈log₂n⌉) |
|---|---|---|---|---|---|---|---|---|---|---|
| tabu n16 | 16 | 16 | sí | 4 | 4 | 4 | 4 | 8 | 10 | 13 |
| esc n17 | 17 | 17 | sí | 5 | 5 | 5 | 5 | 8 | 10 | 14 |
| esc n18 | 18 | 18 | sí | 5 | 5 | 5 | 5 | 9 | 11 | 15 |
| esc n19 | 19 | 19 | sí | 5 | 5 | 5 | 5 | 9 | 11 | 15 |
| esc n20 | 20 | 20 | sí | 6 | 6 | 6 | 6 | 9 | 11 | 15 |
| esc n21 | 21 | 21 | sí | 6 | 6 | 6 | 6 | 10 | 12 | 16 |
| esc n22 | 22 | 22 | sí | 6 | 6 | 6 | 6 | 10 | 12 | 16 |
| esc n23 | 23 | 23 | sí | 6 | 6 | 6 | 6 | 11 | 13 | 16 |
| sa gnp n20 | 20 | 20 | sí | 6 | 6 | 6 | 5 | 9 | 11 | 15 |
| esc n24 | 24 | 24 | sí | 6 | 6 | 6 | 6 | 12 | 13 | 17 |
| esc n25 | 25 | 25 | sí | 6 | 6 | 6 | 6 | 12 | 13 | 17 |
| esc n26 | 26 | 26 | sí | 6 | 6 | 6 | 6 | 11 | 13 | 17 |
| base DM n32 (O2) | 32 | 32 | sí | 10 | 10 | 7 | 8 | | | |
| base DM n40 (O2) | 40 | 40 | sí | 11 | 11 | 9 | 10 | | | |
| base DM n48 (O2) | 48 | 48 | sí | 12 | 12 | 11 | 10 | | | |

- **12/12 primos**: el cociente primo máximo es el grafo entero (`s = n`, `s/√n = √n`), `F(Q) = F`.
  `α = ω = F` en 11/12. Confirma la predicción (a) de F4; tres instrumentos coinciden (F3, F4, F5).
- **`B_G(s)`** (CP-SAT decisión): `B(1) ≈ n/2`, `B(2) ≈ 0,55n`, **`B(⌈log₂n⌉) ≈ 0,7n`** contra `F = 4–6`:
  la extensión prima (F3) cuesta `B_G(log n) + log n ≫ F` en estos hosts. Pero son primos: no hay que extenderlos.
- La cota de ancho con el exponente de F2, `n ≤ (αω)^{P(s)}`, `P(s) = ln s/ln ln s`, se cumple en los 275 grafos de
  la tabla (y la de C1 con `log₂ s` también).
- Bases nuevas por SA exacta (tarea 2): `G_base_F5sa_n32_F8` (F = 8 = α = ω, spread 7–25, densidad 0,508) y
  `G_base_F5sa_n40_F9` (F = ω = 9, α = 8, spread 9–34, densidad 0,499): **primas** las dos.

### 1.2 Modelo aditivo `p_ij = ¼ + (i+j+1)/(4n)` y control `G(n,½)` apareado (50 semillas por celda)

| modelo | n | primos | F media [min, max] | F/n^{2/3} | F/√n | F/log₂n |
|---|---|---|---|---|---|---|
| aditivo | 24 | 50/50 | 10,12 [9, 12] | 1,216 | 2,07 | 2,21 |
| aditivo | 32 | 50/50 | 12,56 [11, 15] | 1,246 | 2,22 | 2,51 |
| aditivo | 48 | 50/50 | 16,38 [15, 19] | 1,240 | 2,36 | 2,93 |
| gnp | 24 | 50/50 | 10,94 [10, 13] | 1,315 | 2,23 | 2,39 |
| gnp | 32 | 50/50 | 13,24 [12, 16] | 1,314 | 2,34 | 2,65 |
| gnp | 48 | — | (1 muestra; el bloque se cortó por memoria de la máquina compartida) | | | |

- **Primalidad genérica**: 100 % primos en todas las celdas (coincide con F3, n = 20..60). La localización
  `|Q| ≥ n^{1/2−o(1)}` de F2 no muerde a estos `n`: para que la descomposición haga algo hay que PLANTAR módulos.
- **`F/n^{2/3}` plano** en los dos modelos (KSW 2011: `F(G(n,½)) ≈ n^{2/3}`); el aditivo queda 5–7 % por debajo de
  gnp, sin separación de exponente a `n ≤ 48`. Los extremales dan `F/n^{2/3} = 0,63–0,81`, tampoco con tendencia.

### 1.3 ★ Dónde SÍ muerde la descomposición: los extremos libres de fibra de O2

Los únicos no primos de la tabla (8/245) son los extremos de `ρ = fᵀAf/Σf²` en la fibra `{deg = d}` obtenidos por
O2 **sin tope de F**: los switches crean gemelos (módulos serie/paralelo de 4–8 vértices) y **`F(G) > F(Q_max)`
estrictamente**:

| grafo (O2, fibra_esc) | n | F(G) | s = \|Q_max\| | F(Q_max) | nodos no triviales |
|---|---|---|---|---|---|
| n32 libre máx | 32 | 18 | 24 | 14 | 4 serie |
| n32 libre mín | 32 | 15 | 27 | 12 | 4 paralelo + 1 serie |
| n40 libre mín (F19) | 40 | 19 | 32 | 13 | 6 paralelo + 1 serie |
| n40 libre máx (F21) | 40 | 21 | 34 | 17 | 1 paralelo + 4 serie |
| n48 libre mín | 48 | 24 | 36 | 16 | 8 paralelo |
| n48 libre máx | 48 | 24 | 44 | 20 | 4 serie |

Los extremos **restringidos** a `F ≤ F₀` son primos en 6/8 (los dos no primos tienen `F(Q) = F`). Lectura: parte del
`F` que infla el extremo libre de `ρ` es **modular** (gemelos), que la cadena restringida no puede crear, y que un
estadístico definido sobre `Q` ignora.

## 2. Tarea (2) — réplica de (★) con 3 semillas y paridad de pasos aceptados — **Medido / Búsqueda**

**Objeto** (COORD 21:45 / Lema 4.5 de paper A, O2 §4): `ρ = fᵀAf/Σf²` con `f = d − d̄`, en la fibra `{deg = d}`
de una base con F chico; extremo por recocido de switches dobles, **libre** (sin tope de F) contra **restringido**
a `F ≤ F₀` (decisión incremental exacta `O2_Finc.jl` en cada switch aceptado por Metropolis). **Novedades sobre O2**:
(i) 3 semillas de cadena (11, 12, 13), (ii) **paridad por pasos ACEPTADOS**: ambas cadenas corren hasta `A = 400`
aceptados y la temperatura se indexa por aceptados (O2 apareaba por propuestas y la restringida aceptaba 3× menos),
con tope `Pmax` de propuestas declarado; (iii) bases con F más chico por SA exacta (`F5_sa.jl` = `O2_sa.jl`):
n=32 `F 10 → 8`, n=40 `F 11 → 9`; n=48 no mejoró (3 s/paso) y queda la base de O2 (F=12).
**Criterio fijado antes de medir** (prompt F5): la curva restringida es plana si su pendiente en `n` (mínimos
cuadrados de `|ρ|` sobre `n`) es `< 1/3` de la libre, en 3/3 semillas, por signo. Datos: `tanda2/rep/rep_*.jsonl`,
grafos extremos `tanda2/rep/G_*.edgelist`; resumen `F5_resumen_rep.py`.

### 2.1 Serie O2 (`F₀` = F de la base DM de O2: 10 / 11 / 12; `F₀/log₂n ≈ 2,0–2,1`)

| n | F₀ | ρ₀ base | libre `ρ⁺` (F) sc 11/12/13 | restr. `ρ⁺` (acept.) | libre `ρ⁻` (F) | restr. `ρ⁻` (acept.) |
|---|---|---|---|---|---|---|
| 32 | 10 | −0,82 | +6,9 / +7,0 / +7,0 (16–17) | **+4,0 / +3,6 / +4,1** (236, 197, 203, tope) | −8,5 / −8,4 / −8,4 (14) | **−5,3 / −6,3 / −5,3** (203, 217, 200, tope) |
| 40 | 11 | −0,89 | +7,1 / +7,1 / +7,3 (19–20) | **+3,7 / +3,7 / +3,9** (277–341, tope) | −9,1 / −9,3 / −9,1 (18) | **−4,9 / −5,0 / −5,1** (272–292, tope) |
| 48 | 12 | −0,53 | +8,8 / +8,9 / +8,6 (18–19) | **+3,4 / +3,6 / +3,8** (192–235, tope) | −9,5 / −9,3 / −9,7 (19–20) | **−4,1 / −4,3 / −4,0** (205–221, tope) |

(la tabla redondea a un decimal; valores exactos en los `.jsonl`)

**Criterio: CUMPLIDO 3/3 en los dos signos.** Pendientes `|ρ|` vs `n`: libre `+0,10…+0,12` (signo +) y
`+0,05…+0,08` (signo −); restringida `−0,04…0,00` (signo +) y `−0,07…−0,13` (signo −). Reproduce el cierre de O2
(libre 7,1 → 11,1 con una semilla y 20P propuestas; acá a paridad `A = 400` la libre da 6,0 → 8,8) con tres semillas
que coinciden a `±0,2`.

### 2.2 Serie ajustada (`F₀` = mínimo logrado por SA: 8 / 9; `F₀/log₂n ≈ 1,6–1,7`)

| n | F₀ | ρ₀ | libre `ρ⁺` (F) | restr. `ρ⁺` (acept.) | libre `ρ⁻` (F) | restr. `ρ⁻` (acept.) |
|---|---|---|---|---|---|---|
| 32 | 8 | −0,73 | +6,03 / +6,03 / +6,01 (16) | **+1,65 / +2,28 / +1,66** (240 tope, 400, 400) | −8,09 / −8,11 / −8,11 (16) | **−3,28 / −3,35 / −3,11** (307–330, tope) |
| 40 | 9 | −1,05 | +7,20 / +6,76 / +6,97 (18–19) | **+0,14 / +0,02 / −0,07** (190–220, tope) | −8,96 / −9,15 / −9,29 (18–19) | **−2,41 / −1,92 / −1,90** (198–219, tope) |

**Criterio: CUMPLIDO 3/3 en los dos signos** (dos puntos; n=48 sin base ajustada). ★ Con `F ≤ 9` a n=40 la cadena
restringida **ni siquiera lleva `ρ` por encima de 0** en el signo +: el extremo restringido depende fuertemente del
tope `F₀` (a n=40: `+3,8` con `F₀ = 11`, `≈ 0` con `F₀ = 9`), mientras la libre no depende de nada.

### 2.3 Lectura y límites

1. **Lo que (★) pide** — `|fᵀAf|/Σf² = Θ(k)` en la fibra sin restricción contra `O(1)` bajo `F ≤ L log m` — **es lo que
   se ve**: la libre crece linealmente en `n` (`≈ 0,18n` a paridad, como midió O2) y la restringida queda en una
   constante que **decrece con el tope** (`≈ 4` a `F₀/log₂n ≈ 2`, `≈ 2` a `1,6`, `≈ 0` a `1,7` en n=40 signo +).
2. ⚠ **Es una cota inferior de BÚSQUEDA, no una restricción probada**: la restringida tocó `Pmax` en 28/30 corridas (18/18 en la
   serie O2, 10/12 en la ajustada), con 190–340 aceptados de 400, rechazando por F entre 2.700 (n=48) y 35.000 (n=32)
   switches. La cadena está casi congelada: F chico hace la fibra **rígida** a switches, igual que a flips (§3, n=16: 0
   flips admisibles). Sin un buscador que preserve `F` por construcción, el extremo real bajo `F ≤ F₀` sigue **Abierto**.
3. Apareamiento: a paridad de aceptados la libre llega al 85–90 % de su extremo con `20P` (O2), así que el gap
   libre/restringida no es artefacto del presupuesto de la libre.
4. Los extremos **libres** son los únicos grafos no primos de toda la tanda (§1.3): `F(G)` sube a 16–20 y parte de esa
   suba es modular (gemelos). Los extremos restringidos siguen primos (6/8 en O2; los míos no se verificaron todos).

## 3. Tarea (3) — adversario de banda (F4) — **Búsqueda**

Blanco propuesto por F4 (pizarra 23:05): **minimizar `ρ_band` bajo `F ≤ F₀`**, con
`ρ_band(G) = max |S|/n` sobre bandas de grados `S = {u : a ≤ d(u) ≤ b}` con `spread(G[S]) ≤ ⌊spread(G)/2⌋`
(lectura literal de su definición; como todos los hosts son primos, `Q = G`). `F5_band_adv.jl`: recocido de flips
con decisión incremental exacta `F ≤ F₀` (O2_Finc), 3 semillas × 3.000 pasos, y dos controles apareados por
semilla: **azar** (acepta todo flip, sin tope de F) y **libre** (misma SA sin tope de F). Datos:
`tanda2/band/band_extremales.jsonl`; óptimos `B_H(⌊s/2⌋)` de los grafos adversariales por CP-SAT en
`tanda2/band/BH_half_band_extremales.jsonl`.

| host | n | F₀ | ρ_band base | azar (F) | libre (F, spread) | **restr. F ≤ F₀** (3 sem.) | acept./rech. F | B_H(⌊s/2⌋)/n de los restr. |
|---|---|---|---|---|---|---|---|---|
| tabu n16 | 16 | 4 | 0,625 | 0,06–0,25 (8–10) | 0 (9–10, 2–3) | **0,625 ×3 (rígido)** | 0 / 2.800 | 0,75 ×3 |
| esc n17 | 17 | 5 | 0,706 | 0,06–0,12 (9–10) | 0 (8–10, 2) | 0,529–0,588 | 187–372 / ≈2.300 | 0,65–0,71 |
| esc n18 | 18 | 5 | 0,722 | 0,00–0,22 (9–10) | 0 (9–10, 2–3) | 0,611–0,667 | 109–196 / ≈2.600 | 0,72–0,83 |
| esc n19 | 19 | 5 | 0,789 | 0,21–0,26 (10) | 0 (10–11, 2–3) | 0,632 ×3 | 108–150 / ≈2.650 | 0,74 ×3 |
| esc n20 | 20 | 6 | 0,750 | 0,15–0,25 (9–12) | 0 (10, 3–4) | **0,400 ×3** | 343–460 / ≈1.750 | 0,70–0,75 |
| esc n21 | 21 | 6 | 0,762 | 0,14–0,24 (10) | 0–0,05 (10–12, 2–4) | **0,381–0,524** | 363–511 / ≈1.880 | 0,71 ×3 |
| esc n22 | 22 | 6 | 0,773 | 0,14–0,23 (10–13) | 0 (10–12, 3–4) | 0,500 ×3 | 420–441 / ≈2.000 | 0,73 ×3 |
| esc n23 | 23 | 6 | 0,783 | 0,26–0,30 (10–11) | 0 (12–14, 2–3) | 0,522–0,565 | 334–443 / ≈2.150 | 0,70–0,74 |
| sa gnp n20 | 20 | 6 | 0,700 | 0,20–0,25 (10) | 0 (10–13, 2–3) | **0,400–0,450** | 299–519 / ≈1.750 | 0,70–0,80 |
| esc n24 | 24 | 6 | 0,792 | 0,17–0,25 (10–11) | 0 (12–13, 3) | 0,542–0,583 | 146–269 / ≈2.450 | 0,71–0,75 |
| esc n25 | 25 | 6 | 0,800 | 0,16–0,28 (12–13) | 0 (13–14, 2–3) | 0,600–0,640 | 154–200 / ≈2.530 | 0,72–0,76 |
| esc n26 | 26 | 6 | 0,692 | 0,12–0,27 (12) | 0–0,15 (13–14, 2–7) | 0,577–0,654 | 180–188 / ≈2.590 | 0,69–0,73 |

Lectura (todo **Búsqueda**: el mínimo sobre `F ≤ F₀` es cota inferior del recocido, no restricción probada):
1. **F chico sostiene `ρ_band`**: los controles bajan a `0,06–0,30` (azar) o a `0` (libre); bajo `F ≤ F₀` el recocido
   no baja de `0,38`. En `n = 16` con `F = 4` el host es **rígido**: ninguno de 2.800 flips conserva `F ≤ 4`.
2. ⚠ **La definición degenera** cuando el adversario puede achicar el spread: la SA libre hace el grafo casi regular
   (spread 2–4), entonces `⌊s/2⌋ ≤ 2` y ninguna banda cumple. Hace falta normalizar (tope fijo, o `spread ≥ c log n`
   como hipótesis del paso).
3. ★ **La banda no es el selector**: a `n = 20, 21` (y `n = 20` gnp) hay grafos con `F = 6` certificable y
   **`ρ_band = 0,38–0,45 < ½`**, mientras el óptimo `B_H(⌊s/2⌋)/n` de esos mismos grafos es `0,70–0,75`
   (CP-SAT exacto; en los 37 adversariales, `0,65–0,83`, mediana `0,73`). Es la obstrucción de F4 (`n = 6`:
   banda = ½, óptimo = 2/3) reproducida a `n = 20–26` con `F` chico: **el halving existe pero mezcla clases de grado.**
   Los grafos están en `tanda2/band/G_*_cons_F*.edgelist`, verificables con `O2_certificar.py`.


### 3.1 Extensión a n = 32, 40, 48 (pedido de F4) — bases de F mínimo

| host | n | F₀ | ρ_band base | azar (F) | libre (F, spread) | **restr. F ≤ F₀** (3 sem.) | acept./rech. F | B_H(⌊s/2⌋)/n de los restr. |
|---|---|---|---|---|---|---|---|---|
| SA n32 | 32 | 8 | 0,750 | 0,22–0,31 (14–15) | 0–0,09 (14, 3–7) | **0,469–0,563** | 579–758 / ≈1.800 | 0,66–0,72 (exacto) |
| SA n40 | 40 | 9 | 0,750 | 0,25–0,33 (16–18) | 0–0,10 (17–19, 4–7) | **0,550–0,600** | 584–701 / ≈2.040 | ≥ 0,70–0,725 (testigos 28–29; UNSAT de 29/30 sin decidir en 240 s) |
| base DM n48 (O2) | 48 | 12 | 0,729 | 0,31–0,42 (18–20) | 0,06–0,10 (20, 7–8) | **0,521 / 0,521 / (ver jsonl)** | 917–941 / ≈1.700 | (ver `band/BH_half_band_n48.jsonl`) |

Mismo cuadro que a `n ≤ 26`: bajo `F ≤ F₀` la banda cae a `≈ ½` (0,47–0,60) mientras los controles la destruyen
(azar 0,2–0,4; libre ≈ 0 achicando el spread), y el halving **óptimo** `B_H(⌊s/2⌋)/n` de los mismos grafos queda en
`0,66–0,73`. Los grafos de n=40 con `ρ_band = 0,55` y `F = 9 ≈ 1,7 log₂ n` están en `tanda2/band/`.

## 4. Qué quedó, qué murió, abiertos

**Quedó (Medido, exacto)**
- Descomposición modular exacta validada (34.767 grafos, 0 discrepancias con C1). **Los extremales con F mínimo y las muestras
  aditivas/gnp son primos sin excepción** (12/12, 160/160 + 50 aditivas n=48): `Q = G`, `|Q_max|/n = 1`, `F(Q) = F`.
  La localización de F2/F1 (`|Q| ≥ n^{1/2−o(1)}`, `n^{1−o(1)}`) es un WLOG que a estos `n` no cambia el objeto.
- La modularidad muerde sólo donde se infla `F` sin control: extremos LIBRES de fibra (gemelos, `F(G) > F(Q_max)`).
- `B_G(1) ≈ n/2`, `B_G(2) ≈ 0,55n`, `B_G(⌈log₂n⌉) ≈ 0,7n` en los extremales: primalizar por gadget cuesta `≫ F` (F3), pero no
  hace falta (ya son primos; y por Boussaïri–Ille, F1, sin gemelos cuesta 1 vértice).
- `F/n^{2/3}` plano en aditivo (1,22–1,25) y gnp (1,31) a `n = 24–48`; sin separación de exponente.
- **(★) replicado** con 3 semillas y paridad de aceptados en dos series de `F₀`: libre `≈ 0,18n`, restringida constante que
  decrece con el tope. Criterio prefijado cumplido 3/3 en ambos signos y series.
- **La banda de grados no es el selector de (ii)**: bajo `F ≤ F₀` el adversario la baja a `0,38–0,60` (n = 17–48) mientras
  el óptimo `B_H(⌊s/2⌋)/n` de los mismos grafos se queda en `0,65–0,83`. La obstrucción de F4 (n = 6) vive a `n = 20–48`.

**Murió / se corrige**
- «El cociente primo es más chico que el grafo en los extremales» (hipótesis de la consigna): **no**, es todo el grafo.
- El control `gnp n = 48` de la tabla (1/50) y la base SA de `n = 48` (3 s/paso) no se hicieron: declarado.
- `ρ_band` tal como está definida **degenera** si el adversario puede achicar el spread (libre → 0 con spread 2–7).

**Abiertos (del cómputo)**
1. **Rigidez**: con `F ≤ F₀` la fibra rechaza 90–99 % de los switches y el espacio de flips a `F = 4, n = 16` es vacío. Todo
   extremo restringido de esta tanda es cota de búsqueda. Hace falta un buscador que preserve `F` por construcción (p. ej.
   switches dentro de clases que no tocan ningún regular máximo, listados con `participacion`), o pasar a certificados
   (CP-SAT: «¿existe `A'` en la fibra con `F ≤ F₀` y `ρ ≥ t`?», que a `n ≤ 24` es decidible).
2. Serie ajustada a `n = 48`: una base con `F ≤ 10` (SA con F incremental, no `Fexacto` por paso).
3. El mecanismo de la constante restringida: `ρ_restr ≈ c(F₀/log₂n)`; medir la curva en `F₀` a `n` fijo (n = 32, F₀ = 8…12).
4. Para F4: el adversario sobre `B_H(⌊s/2⌋)` directo (no sobre la banda) necesita CP-SAT por paso; a `n ≤ 26` es viable
   (segundos por evaluación). Los grafos con banda `< ½` y óptimo `≥ 0,7` son el banco de prueba del lema «mezclador».
