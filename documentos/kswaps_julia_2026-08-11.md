# K3′ desbloqueada por presupuesto: port a Julia, validación exacta y mínimos locales certificados

**Fecha**: 2026-08-11. **Estado global**: no lo declara esta nota — ver
`documentos/estado_2026-08-09.md` (regla adoptada el 2026-08-09).

**Qué cambia acá**: nada de la arquitectura de (RAM). Lo que cambia es que **K3′ dejó de
estar limitada por presupuesto de muestreo**, y con eso la escalera de `k` pasa de
"medida parcial y confundida por cobertura" a **medida exhaustiva con mínimos locales
certificados**. Es infraestructura que compra un enunciado, no una idea nueva.

---

## 1. El diagnóstico: K3′ no medía lo que decía medir

`tecnicas_exportables_2026-08-09.md` registró K3′ como **parcial**, con esta autopsia:
`k=2` daba 60 % vs `k=1` 0 % en la escala dura, pero `k≥3` quedaba "confundido por
cobertura 0.8 % / 0.06 % — mide buscabilidad, no disponibilidad".

Ese 0.8 % / 0.06 % es exactamente aritmética de `medir_kswaps.py`. El greedy muestrea
`muestras=4000` movimientos por paso de un total de `C(y,k)·C(m−y,k)`:

| `m` | `y` | `k` | movimientos/paso | cobertura de 4000 |
|---|---|---|---|---|
| 40 | 10 | 1 | 300 | 1333 % (sobrado) |
| 40 | 10 | 2 | 19.575 | 20 % |
| 40 | 10 | 3 | **487.200** | **0,82 %** |
| 40 | 10 | 4 | **5.755.050** | **0,07 %** |

A esa cobertura, "atascado" no es un enunciado sobre el grafo: es un enunciado sobre el
muestreador. **El flujo sólo necesita existencia**, así que la métrica correcta era
disponibilidad, y no se estaba midiendo.

El conteo K1, en cambio, **ya era exhaustivo en 42 de 45 puntos** (`C(m−y,k) ≤ 20000` en
todos salvo `G(64,½)` con `k=3`). Ahí el problema no era cobertura sino `R=5` muestras
de `S`.

## 2. Port a Julia y validación exacta (no "el criterio pasa")

`codigo/medir_kswaps.jl`, sólo `Base` + `Random` (`count_ones` sobre `UInt64`, vale para
`m ≤ 64`). Sin paquetes externos.

Para que la validación fuera número contra número y no "el criterio se cumple",
`codigo/exportar_hosts_kswaps.py` replica el consumo del RNG de `medir_kswaps.main()`
paso a paso (mismo `random.Random(82)`, mismo orden de llamadas) y vuelca **los 5 hosts
y las 225 muestras de `S`** que Python usó. Julia corre sobre entradas idénticas.

```
validacion del port: 5 hosts, 225 filas
  phi_sumas vs phi_directo (200k casos):        0 fallas
  conteo exhaustivo, filas exactas: 210,  MISMATCH: 0
  filas donde Python submuestreo:    15,  peor desvio relativo 1.9 % (Julia es exacto)
```

**0 mismatch en 210 filas exactas.** Julia no es más preciso: es la **misma aritmética**
(enteros y popcount). La identidad algebraica que usa el camino rápido
(`Σ(d−r)² = Σd² − 2rΣd + y·r²`) se verificó aparte contra el cálculo directo, 200k casos,
0 fallas.

## 3. Benchmark (`bench` en el `.jl`, más `codigo/bench_kswaps_py.py`)

Métrica: pares `(T_out, T_in)` evaluados por segundo, mismo host, misma `S`, ambos
exhaustivos, un solo hilo.

| bench | Python | Julia | factor |
|---|---|---|---|
| conteo de `k`-swaps | 1,60 M pares/s | **218 M pares/s** | **136×** |
| dinámica, `k=1` | 84 k cand/s | 13,3 M cand/s | 157× |
| dinámica, `k=3` | 75 k cand/s | 55,2 M cand/s | **731×** |
| dinámica, `k=4` | 78 k cand/s | 51,8 M cand/s | 662× |

El ratio crece con `k` porque Julia amortiza el precómputo por `T_out`
(`crest`, `crin` sobre `mask & ~mask_out`) mientras Python rearma listas por candidato.

El número operativo: a `k=3` Python tarda 0,053 s por paso para cubrir 0,82 %; Julia
enumera los 487.200 movimientos en 0,0088 s. **Julia hace el 100 % en 1/6 del tiempo que
Python tarda en hacer el 0,8 %.**

## 4. K1 re-medida con `R=50`: la ley estaba más clavada de lo que parecía

**45/45 CUMPLE** (criterio prefijado `obs/pred ∈ [0.4, 2.5]`), pero el rango de ratios
baja de **0,65–1,38** (`R=5`) a **0,88–1,07** (`R=50`). El spread viejo era **ruido de 5
muestras de `S`**, no desviación de la ley de conteo. Los tres puntos que Python estimaba
por Monte Carlo (`G(64,½)`, `k=3`) ahora son exactos.

## 5. K3′ exhaustiva — el resultado nuevo

`greedy_k_exhaustivo`: steepest descent sobre **todos** los `C(y,k)·C(m−y,k)`
movimientos por paso. 200 ensayos, `y = 10`, semillas deterministas por ensayo.

```
host          k   c_k   movs/paso  cob_py   exito  locmin_certificado
cert m=32     1  1.00         220   1818%    8.5%      183 / 200
cert m=32     2  1.41      10.395     38%   41.0%      118 / 200
cert m=32     3  1.79     184.800    2.2%   91.5%       17 / 200
cert m=32     4  2.14   1.536.150    0.3%  100.0%        0 / 200
cert m=40     1  1.00         300   1333%    8.0%      184 / 200
cert m=40     2  1.41      19.575     20%   57.5%       85 / 200
cert m=40     3  1.79     487.200    0.8%   99.5%        1 / 200
cert m=40     4  2.14   5.755.050    0.07%  100.0%       0 / 200
G(32,1/2)     1  1.00         220   1818%    6.5%      187 / 200
G(32,1/2)     2  1.41      10.395     38%   33.0%      134 / 200
G(32,1/2)     3  1.79     184.800    2.2%   88.0%       24 / 200
G(32,1/2)     4  2.14   1.536.150    0.3%  100.0%        0 / 200
G(40,1/2)     1  1.00         300   1333%   11.5%      177 / 200
G(40,1/2)     2  1.41      19.575     20%   51.0%       98 / 200
G(40,1/2)     3  1.79     487.200    0.8%  100.0%        0 / 200
G(40,1/2)     4  2.14   5.755.050    0.07%  100.0%       0 / 200
```

### 5.1 Medido — escalera monótona en `k`, sin excepción

8,5 → 41 → 91,5 → 100 % en `m=32`; 8,0 → 57,5 → 99,5 → 100 % en `m=40`. Los **cuatro**
hosts (dos certificados, dos `G(m,½)`) la dan monótona.

### 5.2 El enunciado que Python no podía hacer: mínimo local **certificado**

`locmin` cuenta ensayos que terminan con **todos** los `k`-movimientos enumerados y
ninguno bajando `φ`. Es un mínimo local certificado, no un muestreador agotado.

- `k=1`: **177–187 de 200**. La barrera de los 1-swaps es real y se certifica.
- `k=4`: **0 de 200, en los cuatro hosts.** Ni un solo mínimo local.

A 0,8 % de cobertura esto no era enunciable en ninguna dirección. Y hay una consistencia
interna que vale la pena: a `k=1` el espacio de movimientos son 220–300, o sea que los
4000 muestreos de Python **ya lo cubrían**; el fracaso de `k=1` nunca fue artefacto, y
sigue siendo fracaso. La cobertura sólo mentía en `k ≥ 3`.

### 5.3 Dos reservas, con el criterio prefijado a la vista

El criterio K3 fijado el 2026-08-09 pedía: *éxito ≥ 50 % para el primer `k` con
`c_k > c`, y control `k=1 ≤ 10 %`*.

1. **El control roza en un host.** `k=1` da 8,5 / 8,0 / 6,5 % — y **11,5 % en
   `G(40,½)`**, pasado el listón del 10 %. La separación `k=1 → k=4` es 8× igual, pero
   el criterio como está escrito no lo cumple ese host. No se ajusta la barra
   retroactivamente: queda registrado así. (Octava vez que una barra prefijada contra un
   régimen chico da lectura discutible.)
2. **La monotonía está; el cruce no.** A `m=40`, `c = 1,88 > c_3 = 1,788` predice `k=3`
   flojo y da 99,5 %. `c_k` es asintótico y `m ≤ 40`, `y = 10` es chico. **Lo que
   sobrevive es la monotonía en `k`, no la ubicación del umbral.**

El primer `k` con `c_k > c` es `k=4` en los dos `m` (`c = 2,0` y `1,88`; `c_4 = 2,138`),
y ahí el éxito es 100 % en los cuatro hosts. La parte del criterio que decide, cumple.

## 6. Qué NO cambia

- El umbral `c_k = k/log₂(1/p_k)` sigue siendo **conjetura medida**, no probado. `c*_k ≈
  0,63·c_k` sigue siendo conjetura.
- El precio identificado en `tecnicas_exportables` sigue entero: (a) re-derivar la
  clausura para `k`-testigos, (b) la rama estructural a escala `ω(log)` debe ir por
  A1/A2, no por books.
- Esta nota no toca (TD), (EB-Ψ), ni la ventana `δ`.

## 7. El otro lado: ¿y el solver? CP-SAT gana, medido

Pregunta separada: ¿sirve Julia para reemplazar CP-SAT en `F` exacto? Se midió con el
**mismo protocolo de `bench_cpsat.py`**, con Julia como retador en vez de Gurobi.

CP-SAT usa la indicadora reificada `x_v = 1 ⟹ Σ_{u∈N(v)} x_u = d`. Un MIP no tiene
reificación; se linealizó con big-M **ajustado** (no `n`, que sería flojo):

```
Σ_{u∈N(v)} x_u ≤ d + (deg(v) − d)(1 − x_v)      [x_v=1 ⟹ ≤ d]
Σ_{u∈N(v)} x_u ≥ d · x_v                         [x_v=1 ⟹ ≥ d]
```

Ambas tight en `x_v=1`, vacuas en `x_v=0`, y el mismo prefiltro trivial que CP-SAT, para
que la comparación sea sobre búsqueda y no sobre preprocesado. Se cronometra sólo
`optimize!` (CP-SAT cronometra sólo `Solve`). Testigos **verificados a mano**;
timeout = `indeciso`, nunca "no existe".

6 instancias con `F` certificado (`m = 20, 24, 28`), 64 consultas: una SAT en el grado del
testigo y UNSAT en **todo** grado para `F+1`.

| backend | UNSAT (dirección cara) | vs CP-SAT | TOTAL | vs CP-SAT | indecisos |
|---|---|---|---|---|---|
| **CP-SAT** (workers=2) | **3,12 s** | 1,00× | **3,32 s** | 1,00× | 0/64 |
| JuMP + HiGHS | 12,55 s | **4,03×** | 14,29 s | 4,30× | 0/64 |
| JuMP + SCIP | 20,26 s | **6,50×** | 28,29 s | 8,52× | 0/64 |

**0 discrepancias de veredicto** — los tres deciden las 64 y coinciden. Eso valida la
linealización: el modelo big-M es equivalente al reificado en estas instancias.

Lectura: **no conviene mover el solver a un MIP.** Y es esperable — la pregunta es
factibilidad combinatoria pura, que se gana por *clause learning*, y ni HiGHS ni SCIP lo
tienen como motor primario.

### 7.1 El panorama real de librerías (consultado, no recordado)

Se consultó el **registro General** con la API de `Pkg` (autoritativo, offline) más
búsqueda web. Lo que hay:

| paquete | qué es | relevancia |
|---|---|---|
| **`ORTools`** v0.1.1 | **CP-SAT (y Glop, PDLP) vía JuMP/MathOptInterface**, por Thibaut Cuvelier | el camino directo — es *el mismo motor* |
| **`Chuffed`** v0.4.1 | solver CP por **lazy clause generation**, wrapper de JuliaConstraints | el único peer conceptual de CP-SAT |
| `MiniZinc` v0.3.15 | capa de modelado a MiniZinc (22 versiones, jump-dev) | ruta alternativa a Chuffed/Gecode |
| `ConstraintSolver` v0.9.2 | CP **puro Julia** | sin LCG; flojo en probar UNSAT |
| `Kissat`, `CryptoMiniSat`, `PicoSAT`, `CDCLsat`, `Z3` | SAT/SMT crudos | sólo si se vuelve a SAT puro |
| `JaCoP`, `SeaPearl`, `LocalSearchSolvers` | CP en JVM / RL / búsqueda local | no aplica |

⚠ **Corrección**: en esta misma sesión afirmé que "no hay wrapper mantenido de OR-Tools
en Julia". **Es falso.** `ORTools.jl` existe, está registrado, y tuvo charlas en JuliaCon
2025 y 2026 más una publicación de Google Research. La consecuencia práctica es matizada,
no nula: **CP-SAT es alcanzable desde Julia**, así que "todo el pipeline en Julia" es
viable. Lo que sigue en pie es que `ORTools.jl` **envuelve el mismo motor C++**, y la API
Python de OR-Tools también es una capa fina sobre C++ — el tiempo ya está *dentro* del
motor. Convierte el marshalling (protobuf) en el único diferencial, que sobre consultas de
`≥ 0,05 s` es ruido.

No hay benchmarks publicados de `ORTools.jl` vs `ortools` de Python, ni de
`ConstraintSolver.jl` vs CP-SAT — el autor de ConstraintSolver.jl los anunció y no
aparecen publicados. Los números de §7 son propios.

### 7.2 Qué se pudo instalar y qué no (Windows)

- `Chuffed` v0.4.1 + `Chuffed_jll` v0.10.4: **OK**, `fzn-chuffed.exe` corre.
- `MiniZinc` v0.2.1 (bajado de 0.3.15 por compat con MathOptInterface): **instala pero no
  sirve** — no encuentra `libminizinc` y **no hay `minizinc.exe` en ningún artifact**
  (MiniZinc_jll en Windows no trae el compilador). Se esquivó generando **FlatZinc
  directo**.
- `ConstraintSolver` v0.9.2: **conflicto irresoluble** con la versión instalada de
  MathOptInterface (pide MOI 0.9.x). Necesitaría un entorno aparte.
- `ORTools` v0.1.1: **el binario carga; el wrapper no sirve todavía.** Hay **dos**
  proveedores de binarios y no son equivalentes:
  - `ORTools_jll` — trae los **ejecutables** (`fzn-cp-sat.exe`, y según los Products
    también `sat_runner` y los descriptores `proto_sat_cp_model` / `proto_sat_parameters`
    / `proto_sat_lrat`), pero **ninguno arranca**: exit `0xC0000135`
    (`STATUS_DLL_NOT_FOUND`) por `libprotobuf.dll`. La DLL **está** en el artifact;
    ponerla en PATH no arregla, ni tampoco agregar el runtime mingw del `bin` de Julia
    (`libstdc++-6`, `libgcc_s_seh-1`, `libwinpthread-1`). Dependencia transitiva faltante:
    bug de empaquetado del JLL.
  - `ORToolsBinaries` v0.1.0 — **`ortools.dll` carga bien** (`ORTools.jl loaded
    ORToolsBinaries`), pero trae sólo `lib/`, **sin ejecutables**.
  - Mezclar (exe del jll + DLLs de Binaries en PATH) **falla igual**: ABI distinto.
  - Con el binario que sí carga, el bloqueo pasa a ser **el wrapper**:
    `Model(ORTools.CPSATOptimizer)` muere con `copy_to is not supported`, y
    `direct_model(...)` muere con `MethodError: no method matching
    iterate(::MOI.VariableIndex)` — **en un modelo de 3 variables booleanas**. Es v0.1.1.
  - ⟹ **ORTools.jl no es usable vía JuMP todavía.** No es una restricción de plataforma:
    es madurez del wrapper. Queda abierta la ruta de armar `CpModelProto` a mano contra
    `libortools`/`sat_runner`, salteando MOI — pero eso es un proyecto, y §7.3 le quita
    casi toda la motivación.
  - ⟹ **CP-SAT sólo es alcanzable por Python en esta máquina.**

**Plataforma — desmentido con evidencia.** El `Artifacts.toml` local de `ORTools_jll`
v9.15.0 declara **16 plataformas, incluida `x86_64-w64-mingw32-cxx11`** (el artifact
`040ab5b3…` que efectivamente se bajó). La afirmación "ORTools_jll requires Linux" que
circula en la doc de MiniZinc.jl **está desactualizada**. El registro también muestra que
`ORTools`, `ORToolsBinaries` y `ORToolsGenerated` apuntan todos a
`github.com/google/or-tools` — el wrapper Julia vive en el monorepo, así que los issues
van ahí, no a un repo aparte.

**Y el fallo de DLL no es un archivo faltante.** Se parsearon las tablas de imports PE:
`libprotobuf.dll` referencia 26 DLLs y `fzn-cp-sat.exe` 18, y **todos los nombres
resuelven** en el artifact, el `bin` de Julia o System32. Los dos únicos que no están en el
artifact son el runtime de mingw (`libgcc_s_seh-1.dll`, `libstdc++-6.dll`) — que el JLL
debería aportar vía `CompilerSupportLibraries_jll` y no declara. Pero **copiar los 104
archivos + el runtime mingw a un solo directorio y correr desde ahí falla igual**
(`0xC0000135`). ⟹ no es search-path ni archivo ausente: es fallo de inicialización / ABI
dentro del build mingw. No se encontró issue upstream para ninguno de los dos síntomas.

**Versiones (importa para la validez del benchmark)**:

| proveedor | or-tools |
|---|---|
| `ORTools_jll` (mingw Windows, no carga) | 9.15.0 |
| `ORToolsBinaries` (carga) | 9.14.6206 |
| `ortools` de Python — **el que produjo los números de §7** | **9.15.6755** |

Chuffed es un solver distinto, así que la comparación de §7.3 no queda contaminada por
diferencia de versiones de or-tools.

### 7.3 Chuffed vs CP-SAT: el resultado que da vuelta la conclusión

Chuffed es **lazy clause generation** — la misma familia que CP-SAT — y soporta
**reificación nativa**, así que recibe el **mismo modelo** que CP-SAT
(`x_v → Σ bool2int(x_u) = d` vía `int_lin_eq_reif` + `bool_le`), sin big-M. Es la
comparación del mismo género, no MIP contra CP.

Mismas 6 instancias, mismas 64 consultas (`codigo/bench_solver_cp.jl`):

| backend | UNSAT (dirección cara) | vs CP-SAT | TOTAL | peor consulta | indecisos | discrepancias |
|---|---|---|---|---|---|---|
| CP-SAT (2 workers) | 3,12 s | 1,00× | 3,32 s | 0,34 s | 0/64 | — |
| HiGHS (MIP, big-M) | 12,55 s | 4,03× | 14,29 s | 2,14 s | 0/64 | 0 |
| SCIP (MIP, big-M) | 20,26 s | 6,50× | 28,29 s | 5,54 s | 0/64 | 0 |
| **Chuffed (LCG)** | **1,84 s** | **0,59×** | **2,03 s** | **0,25 s** | 0/64 | **0** |

**Chuffed es 1,7× más rápido que CP-SAT en probar infactibilidad**, con **0
discrepancias en las 64** y **0 indecisos**. Y gana con desventaja doble:

1. **Un solo hilo** contra los 2 workers de CP-SAT.
2. Su tiempo **incluye el arranque del proceso y el parseo de FlatZinc**; el de CP-SAT
   mide sólo `Solve()`, sin el armado del modelo. El sesgo de medición va **en contra**
   de Chuffed.

⚠ **Corrección**: antes en esta sesión dije que Chuffed estaría "muy por detrás en
performance". **Medido, está adelante en este régimen.** No lo estaba midiendo.

⚠ **Alcance, que es la reserva real**: `m ≤ 28` es fácil — CP-SAT resuelve las 64 en
3,3 s, y muchas consultas caen en 9–50 ms, donde el arranque de proceso y el armado del
modelo son comparables al tiempo de búsqueda. El 1,7× es señal, no veredicto. El régimen
operativo es `m = 48/64`, y ahí la escalación (`m = 32, 36`) es lo que decide si Chuffed
es una opción real o un artefacto de instancias chicas.

⚠ **Alcance de esta medición**: `m ≤ 28` es régimen fácil (3,3 s de CP-SAT en total). El
régimen operativo es `m = 48/64`. La escalación a `m = 32, 36` queda pendiente y es lo
único que podría cambiar la conclusión — aunque cambiaría de "4–8×" a otro número, no de
ganador, salvo sorpresa.

## 7bis. Escalación del solver a `m = 32, 36`: Chuffed aguanta en UNSAT, pierde en SAT

Instancias con `F` certificado (`m=32`, `F=17`, `d*=4`; `m=36`, `F=20`, `d*=5`), 21
consultas, `time_limit = 60 s`. **0 discrepancias y 0 indecisos en los cuatro backends.**

| backend | UNSAT | vs CP-SAT | SAT | vs CP-SAT | TOTAL | vs CP-SAT |
|---|---|---|---|---|---|---|
| CP-SAT (2 workers) | 3,95 s | 1,00× | 0,16 s | 1,00× | 4,11 s | 1,00× |
| **Chuffed (LCG)** | **2,68 s** | **0,68×** | 0,51 s | **3,16×** | **3,19 s** | **0,77×** |
| HiGHS (MIP) | 8,42 s | 2,13× | 4,34 s | 26,9× | 12,76 s | 3,10× |
| SCIP (MIP) | 13,78 s | 3,48× | 8,51 s | 52,9× | 22,29 s | 5,42× |

Tres lecturas:

1. **La ventaja de Chuffed en UNSAT sobrevive**: 0,59× → 0,68× (de 1,7× a 1,47× más
   rápido). Es la dirección cara del proyecto, así que la conclusión de §7.3 se sostiene.
2. **Chuffed es peor buscando testigos**: 0,96× → **3,16×**. No se veía a `m ≤ 28`. En
   `certified_F` el costo está repartido entre las dos direcciones, así que esto es un
   costo real, no cosmético.
3. **La brecha de los MIP se cierra con `m`** (HiGHS 4,03× → 2,13×; SCIP 6,50× → 3,48×).
   Siguen perdiendo, pero la tendencia va en contra de leer los números de `m ≤ 28` como
   definitivos en cualquiera de los dos sentidos.

## 7ter. ★ Barrido de `y`: el cruce localizado, y una mala noticia para la escalera

⚠ **Corrección de diseño**: el plan original ("K3′ a `m=48/64`") estaba mal. A `y` fijo,
subir `m` **baja** `c = y/log₂m`, así que `m=64, y=10` (`c=1,67`) es **más fácil** que
`m=40, y=10` (`c=1,88`). Lo que localiza el umbral es **barrer `y` a cada `m`**.

`modo_k3sweep`: `m ∈ {32,48,64}`, `y ∈ {4,…,14}`, `k ∈ {1,…,4}`, 40 ensayos por celda,
enumeración exhaustiva (hasta **230 M movimientos por paso** en `m=64, y=14, k=4`),
hosts `G(m,½)` con semilla `82+m`. Cruce = interpolación lineal al 50 % de éxito.

| `k` | `c_k` predicho | `0,63·c_k` conjeturado | `c*` en `m=32` | `m=48` | `m=64` | **`c*_k` medio** | **`c*_k / c_k`** |
|---|---|---|---|---|---|---|---|
| 1 | 1,000 | 0,63 | 1,467 | 1,405 | 1,333 | **1,402** | **1,40** |
| 2 | 1,413 | 0,89 | 1,920 | 1,930 | 1,933 | **1,928** | **1,36** |
| 3 | 1,788 | 1,13 | 2,213 | 2,241 | 2,333 | **2,262** | **1,27** |
| 4 | 2,138 | 1,35 | 2,421 | 2,474 | > 2,33 | **2,448** | **1,15** |

### 7ter.1 Lo positivo, y es fuerte

- **`c*_k ≈ 0,63·c_k` queda REFUTADO.** El ratio medido es **1,15–1,40**, no 0,63: la
  conjetura del proyecto era pesimista por más de **2×**.
- **`c*_k > c_k` para los cuatro `k` y los tres `m`.** El greedy llega **más allá** del
  umbral de conteo. No es contradicción: `c_k` es la densidad de movimientos disponibles
  **desde un `S` aleatorio**, y el greedy no está en un punto aleatorio después del primer
  paso — no necesita que los movimientos abunden, sólo que exista un camino.
- **Testigo concreto por encima del techo de Ramsey**: a `m=64, k=4, y=14`, éxito 97,5 %
  con **1/40** mínimos locales certificados. `y=14 > 2·log₂64 = 12`, o sea
  `F(G(64,½)) ≥ 14 = 2,33·log₂m`, con `φ=0` verificado a mano.

### 7ter.2 Lo negativo, y hay que decirlo

**Los incrementos de `c*_k` decaen geométricamente**, factor ≈ 0,6:

```
c*_k :  1,402   1,928   2,262   2,448
        +0,526  +0,334  +0,186         (razón 0,635 ; 0,557)
```

Sumar la cola geométrica da **`c*_∞ ≈ 2,73`**. Y el ratio `c*_k/c_k` cae de forma
acelerada (1,40 → 1,36 → 1,27 → 1,15; saltos −0,04, −0,10, −0,12).

⟹ **Lo medido es SATURACIÓN cerca de `c* ≈ 2,7`, no divergencia.** La tesis fuerte de
`tecnicas_exportables` — `k = ω(1)` creciendo arbitrariamente lento ⟹ `f/log n → ∞` = #82
— **necesita `c*_k → ∞`, y el barrido no la respalda**. Con estos números `k=3` ya pasaría
`2log₂n` (lo que sería enorme), pero la escalera parece topar, no subir sin límite.

### 7ter.3 Qué NO refuta esto (los límites de la medición)

1. **Alcance del greedy ≠ disponibilidad.** `c*_k` mide hasta dónde llega *este descenso*;
   `c_k` es un enunciado de conteo (K1, 45/45 ✓). La saturación del greedy no toca la
   disponibilidad — y el hueco entre las dos **es exactamente donde vive la clausura**,
   que sigue abierta.
2. **`m ≤ 64` con `c` en escala log.** `y ≤ 14` y la grilla de `y` tiene paso 2: cada
   `c*` tiene incertidumbre ≈ `2/log₂m` ≈ 0,3. Los ratios de incrementos (0,635 / 0,557)
   están dentro de ese ruido de una extrapolación distinta.
3. **Sólo `G(m,½)`**, un host por `m`. Ni minimizadores ni adversariales, y sin repetición
   sobre hosts.
4. Es una **cota inferior** del alcance: el greedy es steepest descent con `tope_pasos=40`,
   no búsqueda óptima.

⟹ Etiqueta correcta: **la escalera de `k` está medida monótona y por encima de `c_k`, con
la conjetura `0,63` refutada; y la divergencia `c*_k → ∞` queda SIN respaldo medido y con
evidencia de saturación.** Para decidirlo hace falta `k ≥ 5,6` y grilla de `y` fina, que
ahora es barato.

## 8. Lo que sigue

Los dos frentes que estaban acá quedaron **hechos** (§7bis y §7ter). Lo que abren:

1. **★ Decidir saturación vs divergencia: `k = 5, 6` con grilla de `y` de paso 1.** Es la
   pregunta que §7ter.2 dejó abierta y la que decide si la línea `k`-swaps sigue siendo la
   ruta principal a #82 o baja a "mejor constante que Ramsey". Con `c*_5, c*_6` medidos, el
   patrón de incrementos (+0,53 / +0,33 / +0,19) se confirma o se rompe. Costo: la celda
   peor (`m=64, y=16, k=6`) es `C(16,6)·C(48,6) ≈ 1,0·10^11` movimientos por paso —
   **fuera de alcance exhaustivo**, hay que volver a muestreo *acotado y declarado* arriba
   de `k=4`, o bajar `m`. Diseñar antes de correr.
2. **Repetir §7ter sobre hosts duros**, no `G(m,½)`: minimizadores certificados y el
   contraejemplo. Si `c*_k` cae ahí, la lectura cambia.
3. **Chuffed como backend de la grilla** — 1,47× en UNSAT, pero **3,16× peor en SAT**
   (§7bis). Habría que medir `certified_F` completo, no consultas aisladas, antes de
   cambiar nada. Y los 8 certificados que faltan son `m=48`, arriba de lo medido.

No hacer: perseguir `ORTools.jl` (§7.2). Con Chuffed ganándole a CP-SAT en la dirección
cara, el costo/beneficio de armar `CpModelProto` a mano se cayó.

---

## Archivos

| archivo | qué |
|---|---|
| `codigo/medir_kswaps.jl` | port; modos `validar` / `k1 [R]` / `k3 [ensayos]` / `bench` |
| `codigo/exportar_hosts_kswaps.py` | vuelca hosts y `S` exactos de Python para validar |
| `codigo/bench_kswaps_py.py` | lado Python del benchmark |
| `codigo/resultados_funsearch/kswaps_inputs.{json,txt}` | las 225 entradas de validación |
| `codigo/resultados_funsearch/bench_kswaps_py.{json,txt}` | tiempos de Python |

Julia 1.12.6 en `C:\Users\ArielLevy\AppData\Local\Programs\Julia-1.12.6\bin\julia.exe`.
`medir_kswaps.jl` no necesita paquetes.
