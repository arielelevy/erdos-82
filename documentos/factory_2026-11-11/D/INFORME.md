# Frente D — censo exacto del halving (factory 2026-11-11)

**Procedencia:** frente D, claude (claude-fable-5-2), 2026-11-11.
**Etiqueta:** **Medido** (cómputo exhaustivo exacto). **Sin gate.** Nada de este informe es prueba;
#82 sigue abierto. Los enunciados sobre `Q_t` para todo `t` son extrapolación de `t = 4..12`.

Código y datos: `codigo/factory_2026-11-11/D/`. Tablas completas por `n` (distribución, estratos por
spread, sólo primos, retención contra `F`, listas de extremales): `codigo/factory_2026-11-11/D/datos/analisis_n4_10.md`.

## 0. Resumen en ocho líneas

1. Censo exacto de **todas** las clases de isomorfismo de orden 4..10 (12.293.427 grafos; `n = 10` entró
   en un minuto, así que se hizo además de `n = 9`). Conteos validados contra A000088 en cada orden.
2. Controles del encargo: **todos coinciden** (3/4, 4/5, 2/3 a `n = 4, 5, 6`; máximos 10, 16, 14 del lema `H_r`).
3. Retención mínima exacta por orden: **3/4, 4/5, 4/6, 4/7, 4/8, 5/9, 6/10**.
4. **Criterio de corte de FACTORY §2: el censo NO separa por estructura.** En cada `n ≥ 5` la retención
   mínima entre hosts primos es igual a la mínima global, y hay extremales primos sin casi-gemelos
   (distancia mínima entre filas ≥ 2) a `n = 6, 8, 9, 10`. La fracción con módulo entre los extremales
   queda por debajo del control a `n = 6, 7, 8` y por encima a `n = 9, 10`: sin signo estable.
5. **Los dos extremales de `n = 8` (retención exacta 1/2) son `Q_4` con sus dos cruces 2-regulares**:
   bloques (`= H_2(K_1)`, con gemelos) y ciclo `C_8` (**primo, sin casi-gemelos**).
6. **`Q_t` con cruce cíclico es primo, sin casi-gemelos, y tiene retención exacta 1/2 y `F = t = |H|/2`**
   para `t = 4, 6, 8, 10, 12` (órdenes 8..24, fuerza bruta). La obstrucción al halving no necesita
   sustitución; lo que sí trae es `F` lineal.
7. Forma inversa de EST: **en este rango el signo es el contrario**. Dentro de cada `n`, `h` y `F` tienen
   correlación positiva (0,21 a 0,39; se mantiene dentro de estratos de spread y entre primos), y los
   extremales tienen el `F` más bajo. Hay un componente mecánico (`h ≥ F` siempre).
8. Perturbaciones: **la retención no sube «al romper el módulo»**. Sube con el número de aristas
   cambiadas, y sube igual en los perturbados que quedaron primos y en los que no.

## 1. Qué corrió y con qué alcance

Definiciones usadas (las del encargo): `spread(H) = Δ − δ`; `F(H)` = mayor orden de un inducido regular;
`h(H) = max{|S| : spread(H[S]) ≤ ⌊spread(H)/2⌋}`; retención `= h/|H|`, sólo para hosts con spread > 1.

| Corrida | Script | Alcance exacto | Tiempo | PID |
|---|---|---|---|---|
| Censo `n ≤ 9` | `censo.jl 9` | todas las clases, `n = 4..9`; fila por grafo en `datos/censo_n{n}.csv` | 2,5 s | primer plano |
| Censo `n = 10` | `censo.jl 10` (snapshot en scratchpad, `Start-Process`) | 12.005.168 clases; tabla de contingencia + extremales | 12 s generación + 43 s estadísticas | 20168 |
| Controles | `controles.jl` | punto 4 del encargo | 2 s | primer plano |
| Familias | `familias.jl` (snapshot, `Start-Process`) | 37 bases de orden 8..24; perturbaciones (ver §6) | pocos minutos | 28568 |
| Extras | `extras.jl` | `Q_t` desnudo, `t = 4..12`; identificación de los extremales de `n = 8` | < 1 min | primer plano |

Todo con 4 hilos de Julia 1.12.6, sin paquetes. Los `.err` de las corridas desacopladas quedaron vacíos.

**Instrumento.**
- Generación: aumento por un vértice de grado máximo (todo grafo tiene uno; basta extender cada grafo de
  orden `n−1` por vecindades `N` con `|N| ≥ deg(u) + [u ∈ N]`), más forma canónica exacta: refinamiento de
  colores y mínimo lexicográfico del triángulo superior sobre las permutaciones compatibles, con poda.
- Por grafo, barrido de los `2^n` subconjuntos: spread de cada inducido, `F` de cada inducido por DP
  sobre subconjuntos, `h`, número de `S` óptimos; módulos por chequeo directo de cada subconjunto con
  `2 ≤ |M| ≤ n−1`; clases de gemelos verdaderos/falsos; distancia de Hamming mínima entre filas de
  vecindad excluyendo el par («mindist»; 0 = gemelos); descenso `dhalf = min F(G)` sobre inducidos con
  `|G| ≥ n/2` y `dquart` con `|G| ≥ n/4`.
- Familias (orden hasta 24): segundo instrumento, barrido directo con poda (`familias_lib.jl`), y
  primalidad por clausura de pares. En `extras.jl` los dos instrumentos se cruzan sobre `Q_t`, `t ≤ 8`: coinciden.

**Validaciones.**

| n | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|
| clases generadas | 11 | 34 | 156 | 1044 | 12346 | 274668 | 12005168 |
| A000088 | 11 | 34 | 156 | 1044 | 12346 | 274668 | 12005168 |
| grafos primos (medido) | 1 | 4 | 26 | 260 | 4670 | 145870 | 8110356 |

Los conteos de primos para `n ≤ 9` coinciden con lo que recuerdo de A079473 (1, 4, 26, 260, 4670, 145870);
no pude consultarla en línea y el valor de `n = 10` queda sin contraste.

**Controles del punto 4 (todos coinciden).**

| Control | Esperado | Medido |
|---|---|---|
| retención mínima `n = 4, 5, 6` (C3 §5) | 3/4, 4/5, 2/3 | 3/4, 4/5, 4/6 |
| `max_G h(H_r(G))`, `(r,n) = (2,2)` | 10 (cota 12) | 10 |
| `(r,n) = (2,3)` | 16 (cota 20) | 16 |
| `(r,n) = (3,2)` | 14 (cota 16) | 14 |
| `spread(H_r(G)) = 2N − n + s_G` | identidad | se cumple en las 12 instancias |

## 2. Resumen por n

Extremales = hosts con `h` mínimo; control = hosts con `h` igual a la mediana de su orden.

| n | clases | hosts spread>1 | retención mínima | #extremales | retención mediana | mínima entre primos | #primos extremales | F medio ext. | F medio control | Pearson(h,F) | ídem dentro de spread |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 4 | 11 | 4 | 3/4 = 0,750 | 4 | 0,750 | — | 0 | 3,00 | 3,00 | — | — |
| 5 | 34 | 21 | 4/5 = 0,800 | 21 | 0,800 | 4/5 | 1 | 3,48 | 3,48 | — | — |
| 6 | 156 | 126 | 4/6 = 0,667 | 28 | 0,833 | 4/6 | 6 | 3,71 | 4,10 | 0,386 | 0,398 |
| 7 | 1044 | 972 | 4/7 = 0,571 | 8 | 0,857 | 4/7 | 4 | 4,00 | 4,42 | 0,223 | 0,174 |
| 8 | 12346 | 12064 | 4/8 = 0,500 | 2 | 0,750 | 4/8 | 1 | 4,00 | 4,50 | 0,270 | 0,257 |
| 9 | 274668 | 273022 | 5/9 = 0,556 | 16 | 0,778 | 5/9 | 6 | 4,25 | 5,00 | 0,230 | 0,278 |
| 10 | 12005168 | 11985714 | 6/10 = 0,600 | 11100 | 0,800 | 6/10 | 5936 | 5,00 | 5,51 | 0,211 | 0,265 |

A `n = 4, 5` todos los hosts tienen el mismo `h`: extremales y control son el mismo grupo y esos dos
órdenes no informan.

### Distribución de la retención (hosts con spread > 1)

| n | h : hosts |
|---|---|
| 6 | 4: 28 · 5: 98 |
| 7 | 4: 8 · 5: 386 · 6: 578 |
| 8 | 4: 2 · 5: 248 · 6: 6806 · 7: 5008 |
| 9 | 5: 16 · 6: 19642 · 7: 175511 · 8: 77853 |
| 10 | 6: 11100 · 7: 1702928 · 8: 7956694 · 9: 2314992 |

## 3. Test del criterio de FACTORY §2

| n | #ext | con módulo: ext | control | todos | con gemelos: ext | control | mindist≤1: ext | control | módulo o mindist≤1: ext | control |
|---|---|---|---|---|---|---|---|---|---|---|
| 6 | 28 | 78,6% | 87,8% | 85,7% | 71,4% | 79,6% | 92,9% | 98,0% | 92,9% | 100,0% |
| 7 | 8 | 50,0% | 75,1% | 75,9% | 50,0% | 66,8% | 100,0% | 96,2% | 100,0% | 97,6% |
| 8 | 2 | 50,0% | 64,4% | 62,4% | 50,0% | 60,2% | 50,0% | 96,4% | 50,0% | 96,5% |
| 9 | 16 | 62,5% | 47,5% | 46,9% | 62,5% | 43,9% | 75,0% | 91,0% | 75,0% | 91,2% |
| 10 | 11100 | 46,5% | 32,1% | 32,4% | 46,5% | 29,6% | 80,7% | 80,6% | 80,7% | 80,9% |

Extremales primos y sin casi-gemelos (primo y mindist ≥ 2):

| n | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|
| cantidad / #extremales | 2 / 28 | 0 / 8 | 1 / 2 | 4 / 16 | 2142 / 11100 (19,3%) |
| misma fracción en el control | 0,0% | 2,4% | 3,5% | 8,8% | 19,1% |

**Veredicto.** El censo **no separa por estructura**:
- la condición «módulo no trivial o casi-gemelos» no distingue extremales de control (a `n = 10`,
  80,7% contra 80,9%; a `n = 8, 9` los extremales la cumplen **menos** que el control);
- la fracción con módulo propiamente dicha cambia de lado según `n` (menor que el control a
  `n = 6, 7, 8`; mayor a `n = 9, 10`, +15 puntos);
- la retención mínima entre primos iguala a la global en todos los órdenes `5..10`;
- hay extremales primos sin casi-gemelos a `n = 6, 8, 9, 10`.

La cláusula del criterio («si los extremales son primos sin casi-gemelos ya a `n ≤ 9`, EST pierde su
motivación y se declara») **se dispara en su forma existencial**: los hay a `n = 8` (uno de dos) y a
`n = 9` (cuatro de dieciséis). No se dispara en la forma «todos»: a `n = 9, 10` la mitad de los
extremales tiene gemelos. Lo que cae es la **motivación** («toda obstrucción chica es una sustitución»),
no EST como enunciado asintótico: el censo no refuta EST ni puede hacerlo (ver §7).

### Estratos por spread (control apareado)

El mínimo global vive casi entero en el estrato `D = ⌊spread/2⌋ = 1`: los extremales tienen spread 3
a `n = 7, 8, 9` (todos), spread 2 o 3 a `n = 6`, y a `n = 10` spread 3 (9320), 5 (1752), 4 (22), 2 (6).

| n | spread | D | hosts | h mín | #h mín | con módulo (h mín) | h mediano | con módulo (h mediano) | F medio (h mín) | F medio (h mediano) |
|---|---|---|---|---|---|---|---|---|---|---|
| 8 | 2 | 1 | 1868 | 6 | 474 | 51,9% | 7 | 49,6% | 4,77 | 5,37 |
| 8 | 3 | 1 | 4243 | 4 | 2 | 50,0% | 6 | 54,6% | 4,00 | 4,58 |
| 8 | 4 | 2 | 4034 | 6 | 1828 | 71,2% | 7 | 61,3% | 4,34 | 4,54 |
| 8 | 5 | 2 | 1607 | 5 | 12 | 100,0% | 6 | 84,3% | 5,00 | 4,40 |
| 8 | 6 | 3 | 312 | 6 | 88 | 100,0% | 7 | 100,0% | 4,68 | 4,68 |
| 9 | 2 | 1 | 20978 | 6 | 100 | 53,0% | 8 | 35,8% | 5,12 | 5,85 |
| 9 | 3 | 1 | 74936 | 5 | 16 | 62,5% | 7 | 36,2% | 4,25 | 5,44 |
| 9 | 4 | 2 | 99560 | 6 | 578 | 54,5% | 7 | 46,6% | 4,66 | 4,78 |
| 9 | 5 | 2 | 58948 | 6 | 5866 | 69,7% | 7 | 56,1% | 4,74 | 4,70 |
| 9 | 6 | 3 | 16512 | 6 | 24 | 100,0% | 7 | 81,3% | 5,50 | 4,77 |
| 9 | 7 | 3 | 2088 | 6 | 8 | 100,0% | 7 | 100,0% | 5,50 | 4,87 |
| 10 | 2 | 1 | 440376 | 6 | 6 | 100,0% | 9 | 24,6% | 6,00 | 6,38 |
| 10 | 3 | 1 | 2286616 | 6 | 9320 | 45,6% | 8 | 23,2% | 4,98 | 5,97 |
| 10 | 4 | 2 | 4202092 | 6 | 22 | 54,5% | 8 | 28,5% | 5,27 | 5,52 |
| 10 | 5 | 2 | 3395436 | 6 | 1752 | 51,3% | 8 | 32,1% | 5,09 | 5,38 |
| 10 | 6 | 3 | 1361188 | 7 | 30196 | 72,5% | 8 | 49,5% | 5,25 | 5,10 |
| 10 | 7 | 3 | 275314 | 7 | 21374 | 81,2% | 8 | 72,6% | 5,25 | 5,13 |
| 10 | 8 | 4 | 24692 | 7 | 22 | 100,0% | 8 | 100,0% | 5,91 | 5,18 |

Lectura estratificada, que matiza el veredicto global:
- **Apareando por spread, a `n = 9` y `n = 10` los hosts de `h` mínimo tienen módulo más seguido que los
  de `h` mediano en todos los estratos, con empate a 100% en el de spread más alto** (a `n = 10`: +22 puntos en spread 3, +26 en 4, +19 en 5,
  +23 en 6, +9 en 7). A `n = 8` la diferencia es chica o nula en `D = 1` y positiva en `D = 2`.
  Hay enriquecimiento modular, pero es parcial: en los estratos `D ≤ 2`, que contienen el mínimo
  global, entre 45% y 70% de los mínimos tiene módulo (salvo spread 2 a `n = 10`, seis hosts).
- En los estratos de spread más alto (`D ≥ 3`) los mínimos son 100% modulares, pero ahí el control
  también lo es o casi (spread cercano a `n−2` fuerza vértices casi dominantes o casi aislados): no discrimina.
- En esos mismos estratos altos aparece la única señal a favor de la forma inversa: `F` medio de los
  mínimos **mayor** que el del control (spread 5 a `n = 8`: 5,00 contra 4,40; spread 6–7 a `n = 9`:
  5,50 contra 4,8; spread 8 a `n = 10`: 5,91 contra 5,18). En `D = 1` el signo es el opuesto.

## 4. Retención contra λ = F/log₂ n (forma inversa de EST)

Dentro de cada `n` (λ es función monótona de `F`):

| n | F (λ) : hosts, retención media, h mínimo |
|---|---|
| 8 | 4 (1,33): 6017, 0,786, 4 · 5 (1,67): 4277, 0,800, 5 · 6 (2,00): 1706, 0,841, 6 · 7 (2,33): 64, 0,875, 7 |
| 9 | 4 (1,26): 66308, 0,786, 5 · 5 (1,58): 122006, 0,796, 5 · 6 (1,89): 79502, 0,819, 6 · 7 (2,21): 4758, 0,859, 7 · 8 (2,52): 448, 0,889, 8 |
| 10 | 4 (1,20): 818276, 0,783, 6 · 5 (1,51): 4498218, 0,796, 6 · 6 (1,81): 6033368, 0,811, 6 · 7 (2,11): 541548, 0,833, 7 · 8 (2,41): 92882, 0,878, 8 · 9 (2,71): 1422, 0,900, 9 |

- La retención media **crece** con `F` en todos los órdenes; Pearson(h, F) entre 0,21 y 0,39, del mismo
  signo dentro de estratos de spread (0,17 a 0,40) y entre primos (0,22 a 0,32 a `n = 8..10`).
- Los extremales están en el piso de `F`: `F = 4` a `n = 7, 8` (mínimo posible entre hosts), `F` medio
  4,25 a `n = 9`, 5,00 a `n = 10` (2244 de los 11100 tienen `F = 4`, el mínimo de `n = 10`).
- Parte del signo es mecánica: un inducido regular tiene spread 0, así que `h ≥ F` siempre, y el
  mínimo de `h` por valor de `F` es exactamente `F` para `F ≥ 6` a `n = 8..10`.
- **Conclusión:** a `n ≤ 10` «los que resisten el halving tienen `F` grande» es falso; resisten los de `F`
  mínimo. La única familia medida con el signo de la forma inversa es `Q_t` (§5), donde la retención
  es 1/2 y `F = |H|/2`.

## 5. Los extremales más interesantes

### n = 8: los dos extremales son `Q_4`

| graph6 | aristas | m | spread | F | h | #S ópt. | primo | gemelos V/F | mindist |
|---|---|---|---|---|---|---|---|---|---|
| `G?L\][` | 1-7 1-8 2-6 2-8 3-5 3-7 4-5 4-6 5-6 5-7 5-8 6-7 6-8 7-8 | 14 | 3 | 4 | 4 | 30 | **sí** | 0/0 | **2** |
| `G?K}][` | 1-7 1-8 2-7 2-8 3-5 3-6 4-5 4-6 5-6 5-7 5-8 6-7 6-8 7-8 | 14 | 3 | 4 | 4 | 38 | no | 2/2 | 0 |

`extras.jl` los identifica por forma canónica: `G?L\][` es `Q_4` con cruce cíclico (`K_4` sobre
`{5,6,7,8}`, independiente `{1,2,3,4}`, cruce `C_8`) y `G?K}][` es `Q_4` con cruce de dos bloques
`K_{2,2}`, o sea `H_2(K_1) = P4[I_2, K_2, K_2, I_2]`. Son los únicos dos grafos de orden 8 con spread > 1
en los que **ningún** conjunto de 5 vértices induce spread ≤ 1. La misma obstrucción aparece con y sin módulos.

### `Q_t` desnudo, `t = 4..12` (fuerza bruta, orden hasta 24)

| t | orden | spread | h | retención | F | cruce ciclo: primo / mindist | cruce bloques: primo / mindist | dhalf | dquart |
|---|---|---|---|---|---|---|---|---|---|
| 4 | 8 | 3 | 4 | 0,500 | 4 | sí / 2 | no / 0 | 2 | 2 |
| 6 | 12 | 5 | 6 | 0,500 | 6 | sí / 2 | no / 0 | 3 | 2 |
| 8 | 16 | 7 | 8 | 0,500 | 8 | sí / 2 | no / 0 | 4 | 2 |
| 10 | 20 | 9 | 10 | 0,500 | 10 | sí / 2 | no / 0 | — | — |
| 12 | 24 | 11 | 12 | 0,500 | 12 | sí / 2 | no / 0 | — | — |

- Con cualquiera de los dos cruces: retención **exactamente 1/2** y `F = t`.
- Con cruce cíclico el grafo es **primo y sin casi-gemelos**. La frase de FACTORY §2 «todas las
  obstrucciones conocidas son sustituciones» no vale para el cociente `Q_t` mismo.
- EST no queda tocada por esta familia: `F = |H|/2` viola la hipótesis `F ≤ L log|H|`, y el descenso
  existe con `λ₀ = 2` en un inducido de la mitad del orden (`dhalf = t/2`, medido a `t ≤ 8`).
- Es coherente con la forma inversa (M4): resistencia total al halving junto con `F` lineal.
- No encontré en `consulta_halving_entero_2026-10-10.md` la observación de que `Q_t` cíclico es primo;
  no hice un `grep` más amplio en `historia/`.

### n = 9 (16 extremales, retención 5/9, todos spread 3)

Seis primos: `H?`ZPmN`, `HCZTY{~`, `H_Ja{{~`, `HGeNH|^`, `H?`HtLV`, `HC?yrMN`; los cuatro con mindist 2
son `HCZTY{~`, `HGeNH|^`, `H?`HtLV`, `HC?yrMN`. Todos con `F = 4` (el piso). Diez no primos, con
módulo máximo de tamaño 2 o 3 (gemelos), `F` 4 o 5. Lista completa con estructura en
`datos/extremales_n9.csv`.

### n = 6, 7

- `n = 7` (retención 4/7, 8 grafos, todos spread 3 y `F = 4`): cuatro primos (`FAd|w`, `F?Uhw`, `F?]}w`,
  `F?L[w`, todos con mindist 1) y cuatro con un par o dos de gemelos.
- `n = 6` (retención 4/6, 28 grafos): seis primos; dos sin casi-gemelos, `E@UW` (aristas 1-6 2-5 3-4
  4-5 4-6 5-6: el triángulo con un colgante en cada vértice) y `EBnW`.

### n = 10 (11100 extremales, retención 6/10)

5936 primos (53,5%); 2142 primos con mindist ≥ 2. Por (spread, F): spread 3 con `F` = 4 / 5 / 6:
2142 / 5260 / 1918; spread 5: 102 / 1386 / 264; spread 4: 22; spread 2: 6. Archivo:
`datos/extremales_n10.csv` (grupo «todos» y grupo «primos»).

## 6. Familias dirigidas y perturbaciones (punto 5)

Bases (retención y `F` exactos): `datos_familias/familias_resumen.md`. Las relevantes:

| base | orden | spread | h | retención | F | primo |
|---|---|---|---|---|---|---|
| `Q_8` bloques `= H_4(K_1)` | 16 | 7 | 8 | 0,500 | 8 | no |
| `Q_8` ciclo | 16 | 7 | 8 | 0,500 | 8 | sí |
| `H_2(G)`, `|G| = 2` (las dos `G`) | 16 | 6 | 10 | 0,625 | 8 | no |
| `Q_4` ciclo `[G]`, `|G| = 2` | 16 | 6 | 10 | 0,625 | 8 | no |
| `H_3(G)`, `|G| = 2`; `Q_6` ciclo `[G]` | 24 | 10 | 14 | 0,583 | 12 | no |
| `H_2(G)`, `G = I_3` o `K_3`; `Q_4` ciclo `[G]` | 24 | 9 | 14 | 0,583 | 12 | no |
| `H_2(G)`, `G = K_2 ⊔ K_1` o `P_3`; `Q_4` ciclo `[G]` | 24 | 10 | 16 | 0,667 | 8 | no |
| `H_1(G) = Q_2[G]`, `|G| = 4` | 16 | 4–6 | 10–14 | 0,625–0,875 | 4–8 | no |

El cruce (ciclo o bloques) no cambia `h` ni `F` en ninguna base medida.

Perturbaciones: todas las de una arista (toggle); todas las de dos aristas si orden ≤ 16; y 400 muestras
de `k` toggles aleatorios (`k` = 3, 4, 6, 8, 12; semilla fija) si orden ≤ 16.

| base | k | N | frac. primos | ret. media no primos | ret. media primos | ret. mín primos | sube h (no primos) | sube h (primos) |
|---|---|---|---|---|---|---|---|---|
| `Q_8` ciclo (ret. 0,500) | 1 | 120 | 1,000 | — | 0,600 | 0,562 | — | 1,000 |
| | 2 | 7140 | 0,991 | 0,625 | 0,633 | 0,562 | 1,000 | 1,000 |
| | 12 | 400 | 0,958 | 0,724 | 0,729 | 0,625 | 1,000 | 1,000 |
| `Q_8` bloques (ret. 0,500) | 1 | 120 | 0,000 | 0,613 | — | — | 1,000 | — |
| | 2 | 7140 | 0,000 | 0,636 | — | — | 1,000 | — |
| | 12 | 400 | 0,335 | 0,728 | 0,732 | 0,625 | 1,000 | 1,000 |
| `H_2(I_2)` (ret. 0,625) | 1 | 120 | 0,000 | 0,625 | — | — | 0,000 | — |
| | 2 | 7140 | 0,000 | 0,652 | — | — | 0,275 | — |
| | 8 | 400 | 0,087 | 0,727 | 0,720 | 0,625 | 0,962 | 0,943 |
| | 12 | 400 | 0,468 | 0,741 | 0,746 | 0,625 | 0,977 | 0,995 |
| `Q_4` ciclo `[I_2]` (ret. 0,625) | 1 | 120 | 0,000 | 0,625 | — | — | 0,000 | — |
| | 8 | 400 | 0,292 | 0,722 | 0,723 | 0,625 | 0,940 | 0,957 |
| | 12 | 400 | 0,647 | 0,748 | 0,746 | 0,625 | 0,979 | 0,996 |
| `H_3(G)`, `|G| = 2` (orden 24, ret. 0,583) | 1 | 276 | 0,000 | 0,583 | — | — | 0,000 | — |
| `H_2(I_3)` (orden 24, ret. 0,583) | 1 | 276 | 0,000 | 0,630 | — | — | 0,565 | — |

**Respuesta a «¿la retención sube apenas se rompe el módulo?»: no.**
- `Q_8` es el caso limpio: una sola arista sube `h` de 8 a 9 o 10 en las 120 perturbaciones, **igual con
  cruce cíclico (primo antes y después) que con cruce de bloques (con módulos antes y después)**:
  retención media 0,600 contra 0,613 con una arista, 0,633 contra 0,636 con dos.
- En `H_2(G)` y `Q_4[G]` de orden 16, a igual `k` la retención media de los perturbados primos y de los
  no primos coincide a ±0,01; la retención crece con `k`, no con la primalidad.
- Existen perturbados **primos** que conservan la retención de la base: 0,625 en `H_2(G)` y `Q_4[G]` de
  orden 16 con 8–12 toggles. En ellos `F` baja (8 → 6,6–6,9 en media).
- En `H_3(G)`, `|G| = 2` (orden 24) ninguna arista sola mueve `h`: la obstrucción es estable a un toggle.
- Confusor declarado: un toggle puede cambiar el spread y con él el blanco `D`. En `Q_8`, 64 de los 120
  toggles suben el spread de 7 a 8 (`D` de 3 a 4) y dan `h = 10`; los 56 que dejan `D = 3` dan `h = 9`
  (48 con ciclo, 24 con bloques) o `h = 10` (8 y 32). La suba no se debe sólo al cambio de `D`.

## 7. Alcance y límites

- **Régimen.** A `n ≤ 10` el mínimo de retención vive en `D = 1`: ahí `h` es «el mayor inducido con
  spread ≤ 1», una cantidad de tipo endgame, no el régimen `ε ≈ 1/r` con spread grande de las
  obstrucciones `H_r(G)`. Las bases `H_r(G)` de orden 16–24 retienen 0,58–0,67, por encima de `Q_t`
  (0,50) al mismo orden: en estos tamaños el gadget con `G` no trivial no es el extremal. El censo no
  puede ver el régimen de EST; lo que mide es si la estructura modular explica los extremales chicos,
  y la respuesta es que no.
- **El descenso (iii) no informa a esta escala.** `dhalf` vale 2 en el 96% de los hosts de `n = 8` y 3 en más
  del 99,9% de los de `n = 9, 10` (es el piso de Ramsey de un inducido de 4–5 vértices), así que `F/dhalf > 1` siempre
  (mínimo 1,33 a `n = 10`). No es evidencia a favor de la cláusula de descenso de EST.
- La mediana de `h` como control es gruesa (cuatro valores de `h` por orden); por eso se agregó el
  control apareado por spread.
- Perturbaciones aleatorias: 400 muestras por celda, una semilla. Las exhaustivas (1 y 2 aristas) no
  dependen de semilla.
- `n = 11` no se corrió: 1.018.997.864 clases, del orden de horas y más memoria de la disponible para
  el conjunto de claves.
- Sin gate. Un gate debería reescribir `h` y la primalidad desde la definición y recomputar al menos
  `n ≤ 8` y `Q_t`, `t ≤ 8`.

## 8. Archivos

`codigo/factory_2026-11-11/D/`:
- `censo_lib.jl` (canonización, generación, estadísticas exactas), `censo.jl`, `analisis.jl`,
  `controles.jl`, `familias_lib.jl`, `familias.jl`, `extras.jl`.
- `datos/tabla_n{4..10}.csv`: contingencia exacta `(spread, F, h, primo, gemelos, mindist, maxmod, dhalf, dquart, m) → cantidad`.
- `datos/censo_n{4..9}.csv`: una fila por clase (graph6 y todas las columnas; `hmask` es un `S` óptimo).
- `datos/extremales_n{4..10}.csv`: hosts de `h` mínimo, y primos de `h` mínimo entre primos.
- `datos/analisis_n4_10.md`: todas las tablas por `n`.
- `datos_familias/familias_resumen.md`, `datos_familias/familias_perturb.csv`.
- `logs/`: salidas de cada corrida; `censo_n10_pid.txt`, `familias_pid.txt`.

Para reproducir: `julia -t 4 censo.jl 10 datos 9`; `julia analisis.jl datos/analisis_n4_10.md datos datos datos datos datos datos datos`;
`julia -t 4 controles.jl datos`; `julia -t 4 familias.jl datos_familias`; `julia -t 4 extras.jl`.
