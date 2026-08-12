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
  > ⚠ **Desactualizado (escrito el 11 a la tarde).** Las dos mitades se pagaron esa misma
  > noche: (a) cerró **mejor** de lo esperado —`c*_k < c_k` derivado, `k/log₂3` refutado,
  > falsificador C2 sin activar (`kswaps_B1_clausura`)— pero (b) quedó **REFUTADA**: A2 da
  > `O(1)` contra `Θ(log m)` del boost, hueco de `log m` (`kswaps_B2_A1A2`). Y sobre el
  > `c*_k` de la primera línea: ver **§7octies** — el medido en esta nota no es ese objeto.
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

### 7ter.2 Lo negativo — ⚠ REFUTADO por §7quater, se deja por trazabilidad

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

⟹ Etiqueta que se puso acá: *"divergencia SIN respaldo, con evidencia de saturación"*.
**⚠ Esa lectura quedó REFUTADA por el barrido fino — ver §7quater.** El error fue
extrapolar una serie geométrica sobre 4 puntos con grilla de `y` de paso 2.

## 7quater. ★★ Barrido FINO `k = 1…8`: la saturación era artefacto de la grilla

**Diseño, y por qué no hay muestreo.** A `k=5,6` el espacio de movimientos explota
(`m=64, y=16, k=6` son `~10¹¹` por paso) y muestrear reintroduciría el sesgo que todo este
bloque eliminó. La salida la dio un dato del barrido grueso que había pasado inadvertido:
**`c*` resultó estable en `m`** (`k=2` dio 1,920 / 1,930 / 1,933 en `m=32/48/64`, tres
decimales). Si `c*` no depende de `m` en este rango, **no hace falta `m` grande: hace falta
el mismo `m` a través de `k`** — y a `m=32` el espacio se estrecha por los dos lados, así
que `k=8` vuelve a ser exhaustivo (`C(16,8)² = 1,66·10⁸`).

`modo_k3fine`: `m=32`, `k = 1…8`, **grilla de `y` de paso 1**, 24 ensayos, exhaustivo, tope
declarado de `2·10⁸` movimientos/paso, celdas sobre el tope **impresas como SALTEADAS**
(nunca truncadas en silencio). Cruce por interpolación al 50 %, calculado por el código.

| `k` | `c_k` | **`c*_k`** | `c*_k / c_k` | incremento |
|---|---|---|---|---|
| 1 | 1,000 | 1,371 | 1,371 | — |
| 2 | 1,413 | 1,920 | 1,358 | +0,549 |
| 3 | 1,788 | 2,167 | 1,212 | +0,247 |
| 4 | 2,138 | 2,286 | 1,069 | +0,119 |
| 5 | 2,472 | 2,512 | 1,016 | +0,227 |
| 6 | 2,793 | 2,667 | 0,955 | +0,154 |
| 7 | 3,104 | 2,738 | 0,882 | +0,072 |
| 8 | 3,407 | **2,815** | 0,826 | +0,077 |

### 7quater.1 La saturación en 2,73 queda refutada

`c*` **pasa 2,73 en `k=6` (2,667 → 2,738 → 2,815) y sigue subiendo en `k=8`, sin
plateau**. Los incrementos no son geométricos: +0,55, +0,25, +0,12, **+0,23**, +0,15,
+0,07, +0,08 — el salto en `k=5` rompe la monotonía sobre la que se apoyaba la
extrapolación de §7ter.2. Lección registrada: **extrapolar una geométrica sobre 4 puntos de
una grilla gruesa no es una medición** (novena vez en el proyecto que una lectura sobre
grilla insuficiente da un falso negativo).

### 7quater.2 Pero la tesis fuerte tampoco queda respaldada — y ahora se ve por qué

**`c*_k / c_k` cruza 1 en `k ≈ 5` y sigue cayendo** (1,371 → 0,826). O sea `c*_k` crece,
pero **cada vez más lento que `c_k`**. Y eso da vuelta la observación de §7ter.1: el
"el greedy llega más allá del umbral de conteo" **se invierte a partir de `k=6`**, donde el
greedy ya **no** alcanza la disponibilidad.

Ese hueco que se abre entre disponibilidad (`c_k`, conteo, K1 45/45 ✓) y constructibilidad
(`c*_k`, este descenso) **es exactamente donde vive la clausura para `k`-testigos**, que
sigue abierta (precio (a) de `tecnicas_exportables`). El barrido no lo cierra: lo
**localiza y lo cuantifica** por primera vez.

**Divergencia vs saturación sigue ABIERTA.** Desde `k=7` los incrementos se estabilizan
en ≈ 0,075 y eso se lee para los dos lados: lineal lento en `k` (divergente) o cola
geométrica de razón ≈ 0,9 (convergente a ≈ 3,5). Con 8 puntos no se decide.

### 7quater.3 Lo que sí queda firme

**`c*_3 = 2,167 > 2`**, medido con enumeración exhaustiva y grilla de paso 1. El techo de
**toda** ruta Ramsey es `2log₂n`, y `k=3` ya lo pasa. Con `c*_8 = 2,815` el margen sobre
ese techo es del **41 %**. Sigue siendo alcance de un descenso sobre `G(m,½)`, no un
teorema — pero es el número que hay que superar o explicar.

## 7quinquies. ★★ Hosts duros y segunda semilla: el punto 2 cerrado, §7quater recalibrada

**Diseño.** `modo_k3hosts` corre el barrido fino de §7quater sobre **hosts importados**, no
sólo `G(m,½)`: los dos minimizadores **certificados** que vienen de Python en
`kswaps_inputs.txt`, más `G(32,½)` y `G(40,½)` con **semilla nueva** (`Xoshiro(1000s+m)`,
distinta de la `82+m` de §7quater). `k = 1…8`, 24 ensayos, exhaustivo, tope 2·10⁸,
**102 celdas declaradas SALTEADAS** (ninguna truncada en silencio). ⚠ Las semillas de
ensayo son `hash((nombre,m,y,k,t))` ⟹ la comparación entre hosts **no es apareada**.

| host | `m` | `k=1` | `k=2` | `k=3` | `k=4` | `k=5` | `k=6` | `k=7` | `k=8` |
|---|---|---|---|---|---|---|---|---|---|
| **cert** `m=32` | 32 | 1,380 | 1,900 | 2,133 | 2,371 | 2,543 | **2,683** | **2,782** | **2,829** |
| **cert** `m=40` | 40 | 1,281 | 1,848 | 2,192 | 2,523 | 2,648 | >rango | >rango | >rango |
| `G(32,½)` sem. 1032 | 32 | 1,371 | 1,729 | 2,073 | 2,200 | 2,415 | 2,467 | 2,496 | **2,480** |
| `G(40,½)` sem. 1040 | 40 | 1,409 | 1,837 | 2,255 | 2,385 | 2,688 | >rango | >rango | >rango |

Los `>rango` de `m=40` son la **pinza del tope**, no falta de señal: a `m=40` el costo por
celda pasa 2·10⁸ exactamente donde vive el cruce (§8 punto 1).

### 7quinquies.1 El punto 2 de §8 queda cerrado, y a favor

**`c*_k` NO se cae en los hosts duros.** El minimizador certificado `m=32` es el **más
alto** de los tres hosts a `m=32` en todo `k ≥ 6`, y `cert m=40` le gana a su `G` en `k=4`
(2,523 vs 2,385). Y sobre todo: **`c*_3 > 2` en los cuatro hosts** (2,073 / 2,133 / 2,192 /
2,255) ⟹ la afirmación de §7quater.3 —`k=3` ya pasa el techo `2log₂n` de toda ruta
Ramsey— sobrevive **sobre los minimizadores certificados**, que era exactamente la
debilidad registrada en §7ter.3 punto 3.

### 7quinquies.2 ⚠ Pero la lectura "sin plateau" de §7quater no resiste el ruido de host

Los tres hosts a `m = 32`, y sus incrementos:

| host | `c*_8` | incrementos `k=2…8` |
|---|---|---|
| cert `m=32` | 2,829 | +0,520 +0,233 +0,238 +0,172 +0,140 +0,099 **+0,047** |
| `G(32,½)` sem. 114 (§7quater) | 2,815 | +0,549 +0,247 +0,119 +0,226 +0,155 +0,071 **+0,077** |
| `G(32,½)` sem. 1032 | **2,480** | +0,358 +0,344 +0,127 +0,215 +0,052 +0,029 **−0,016** |

**Dispersión host-a-host en `c*_8` = 0,349. Incremento típico en `k ≥ 5` = 0,076. Ratio
4,6×.** O sea: la cantidad que §7quater midió para decidir "sube sin plateau" es **cuatro
veces y media más chica que la variación entre hosts del mismo `m`**. Y en la semilla 1032
el incremento a `k=8` es **negativo** (2,496 → 2,480): ese host **sí** se lee saturado
en ≈ 2,5.

⟹ Etiqueta correcta, en dos partes: **§7quater refutó bien a §7ter** (la grilla de paso 2
era insuficiente, eso queda), pero **su propia conclusión "`c*` pasa 2,73 y sigue subiendo"
es una lectura de UNA semilla**. Dos de los tres hosts a `m=32` pasan 2,73 en `k=7`; el
tercero se queda en 2,50. Lección registrada (décima vez en el proyecto, y la primera
aplicada a `c*` y no a `F`): **la regla de "mínimo sobre hosts, nunca una muestra
favorable" vale también para los parámetros de la dinámica.**

### 7quinquies.3 Lo que sobrevive a las dos pasadas

1. **`c*_3 > 2`** — cuatro hosts, incluidos los dos certificados. Es el resultado firme, y
   es el que importa: `k=3` pasa el techo de toda ruta Ramsey.
2. **Monotonía `k = 1 → 6`**: los incrementos son positivos en los cuatro hosts sin
   excepción. Lo que está en duda es la **cola** (`k ≥ 7`), no la subida.
3. **`c*_k / c_k` decreciente, cruzando 1 en `k = 5–6` en los cuatro hosts**
   (1,371 → 0,728 / 1,380 → 0,830 / 1,409 → 1,088). El hueco entre disponibilidad (`c_k`,
   conteo, K1 45/45 ✓) y constructibilidad (`c*_k`) de §7quater.2 **es robusto a host y a
   semilla** — y sigue siendo donde vive la clausura para `k`-testigos.

## 7sexies. Criterio PREFIJADO para el barrido de semillas (escrito antes de correr)

Diseño único de §8.1–8.3, con la barra puesta **antes** de ver el resultado. `modo_k3sem`:
`m = 32`, **guard relajado a `m − y ≥ k`**, `k = 1…14`, grilla de `y` de paso 1, 24 ensayos,
exhaustivo, tope 2·10⁸, **`S = 6` semillas** de `G(32,½)` más el minimizador certificado.

Notación: `μ_k` = media de `c*_k` sobre las 6 semillas; `disp` = media sobre `k = 8…14` del
rango (`máx − mín`) entre semillas — la barra de error medida **en esta misma corrida**, no
importada.

- **DIVERGENCIA** si `μ₁₄ − μ₈ > disp` **y** los tres incrementos medios finales
  (`k = 12, 13, 14`) son todos `> 0`.
- **SATURACIÓN** si `μ₁₄ − μ₈ < 0,5·disp` **o** algún incremento medio en `k = 12…14` es `< 0`.
- **INDECISO** en cualquier otro caso — y en ese caso la lectura publicable es
  §7quinquies.3 (lo que sobrevive), nada más.

**Control de espacio ralo** (lo que el guard `2k` compraba, ahora explícito): la tabla de
cruce reporta `|movs|` **en el cruce** para cada `k`, y marca con `†` los `k` donde el
extremo alto de la ventana lo fija el guard (`y ≤ m − k`) y no `0,60m`. A `m = 32` eso
ocurre **sólo en `k = 14`** (`m − k = 18 < 19`): `k ≤ 13` corre con la ventana idéntica a
la de §7quater, así que el guard **no interviene** en el rango que decide.

## 7septies. ★★★ `F` exacto: **`c*_k` estaba midiendo el techo del host, no la granularidad**

**Por qué se midió.** El barrido de semillas (§7sexies) dio **SATURACIÓN**, con `y*`
saturando en ≈ 13,5. Antes de escribir nada sobre `k` había que descartar la lectura
alternativa: que el greedy estuviera contra la **pared del host** y no contra el límite del
movimiento. Criterio prefijado, en vértices: `brecha = media(F) − y*_pico` (13,51);
**TECHO** si `≤ 1`, **HUECO** si `≥ 3`.

`F` exacto por CP-SAT sobre **los mismos siete hosts**, con el conjunto reverificado a mano
(`codigo/F_exacto_k3sem.py`; los hosts se vuelcan desde Julia con `exportar_sem`, mismas
semillas exactas). **7/7 certificados** — no hay timeouts colados como si fueran óptimos.

| host | `F` | `d` | `c_F = F/log₂m` | `y*(k=8)` | `y* − F` |
|---|---|---|---|---|---|
| sem1 | 14 | 7 | 2,800 | 12,92 | −1,08 |
| sem2 | 13 | 6 | 2,600 | 13,00 | 0,00 |
| sem3 | 12 | 6 | 2,400 | 12,50 | +0,50 |
| sem4 | 13 | 6 | 2,600 | 13,45 | +0,45 |
| sem5 | 14 | 7 | 2,800 | 14,08 | +0,08 |
| sem6 | 14 | 6 | 2,800 | 14,48 | +0,48 |
| **cert** `m=32` | 14 | 6 | 2,800 | 14,14 | +0,14 |

**VEREDICTO (prefijado): TECHO.** `media(F) = 13,43` contra `y*_pico = 13,51`:
**brecha `−0,08` vértices**. El greedy no está cerca del óptimo — **está en el óptimo**.

### 7septies.1 Las tres coincidencias que lo cierran

1. **`media(c_F) = 2,686` vs `μ₈ = 2,681`** — el techo del host y el pico del greedy
   coinciden en **tres decimales**.
2. **La "dispersión de host" de §7quinquies era el techo de cada host.** `F` varía 2
   vértices entre semillas ⟹ rango en `c` de **0,400**; el rango medido de `c*_8` fue
   **0,396**. No era ruido: era `F`.
3. **`y* ≈ F` punto a punto** (desviación absoluta media 0,39 vértices, correlación 0,74).
   Y explica el `c*_8 = 2,829 > c_F = 2,800` del certificado, que parecía imposible: `y*`
   es un cruce **interpolado** entre `y = F` (éxito ≥ 50 %) e `y = F+1` (éxito 0), así que
   cae en `(F, F+1]` por construcción una vez que el greedy es exacto.

### 7septies.2 Qué le hace esto a las secciones anteriores

- **§7sexies (SATURACIÓN): no habla de `k`.** A `m = 32` con `F ≤ 14`, `c*` **no podía**
  pasar de ≈ 2,8 ni con `k = 100`. La escalera queda **SIN MEDIR, no refutada** — que es
  distinto, y menos malo.
- **§7quater ("pasa 2,73 y sigue subiendo"): era el greedy acercándose al techo**, no una
  escalera divergiendo. Su refutación de §7ter sigue valiendo (la grilla de paso 2 era
  insuficiente); su conclusión propia, no.
- **§7quinquies.2 (ruido de semilla): la causa ya no es desconocida** — es `F` por host.
  El diagnóstico "falta muestra" era correcto pero incompleto: faltaba **`m`**.
- **§7quinquies.1 (hosts duros) se refuerza**: el certificado tiene `F = 14`, el máximo de
  los siete, y `c*` acompaña. Que el certificado diera los `c*` más altos no era anomalía.
- **Lo que NO toca: el umbral de conteo `c_k`.** K1 (45/45 ✓) se mide **contando
  `k`-swaps disponibles**, no por éxito del greedy. Esa rama queda intacta.

### 7septies.3 Lo que sobrevive, y la pared real

**Sobrevive `c*_3 = 2,135`** con techo 2,686: en `k = 3` el greedy está **lejos** de la
pared, así que esa medición es limpia. Pero hay que decir qué significa de verdad a este
tamaño: `F/log₂m = 2,686 > 2` es un hecho de **`m = 32`**, con `log₂m = 5` y `F ≈ 13`.
Son números chicos donde los efectos de tamaño finito dominan; **no es un enunciado
asintótico** y no debe presentarse como "supera el techo de toda ruta Ramsey" sin ese
calificador.

**Y aparece un resultado colateral útil**: el greedy con `k`-swaps **encuentra `F` exacto**
a `m = 32` (0,39 vértices de desviación media, en milisegundos contra 12–43 s de CP-SAT).
Como oráculo de **cota inferior** con testigo —nunca de optimalidad— es material para el
pipeline de la grilla.

⚠ **La pared real del programa de medición, y no se corre con más `k`:** para decir algo
de la escalera hace falta un régimen donde el greedy **no** esté en el óptimo, es decir `m`
grande. Y a `m` grande la enumeración exhaustiva de `k`-swaps explota (§8.2: a `m = 40` el
costo ya pasa el tope justo en el cruce). Las dos condiciones son incompatibles con el
método actual. **Ése es el problema a resolver, y es de diseño de medición, no de `k`.**

## 7octies. ⚠⚠ Los dos `c*_k` son **objetos distintos con el mismo nombre**

Esto ordena todo lo anterior y hay que dejarlo escrito antes que nada.

| | **`c*_k` teórico** (`kswaps_B1_clausura` §1, §3) | **`c*_k` medido** (esta nota) |
|---|---|---|
| qué es | umbral de **clausura**: hasta qué `c` el argumento de flujo/testigos cierra | cruce al 50 % del **éxito del greedy** |
| de dónde sale | break-even `m^k(1−x)^y > 1` ⟹ `x*_k = 1−2^{−k/c*_k}`, más Lemas P/E | `y*` interpolado en el barrido, `/log₂m` |
| naturaleza | **condición suficiente para una técnica de prueba** | **alcance de una heurística** |
| valor en `k=1` | `0,63093` (`= 1/log₂3`, probado) | `1,371` (medido) |
| cota derivada | `c*_k < c_k` (Bloque 1 §3) ⟹ `→ ∞` | `≤ F/log₂m` (§7septies) ⟹ **acotado por el host** |

**Consecuencia dura: ninguna medición de esta nota tocó nunca al `c*_k` teórico.** Y en
particular el "`0,63·c_k` refutado" de §7ter.2 **no era una medición mala: era un error de
categoría.** Comparaba `1,371` (lo que alcanza el greedy) contra `0,63` (lo que una técnica
de prueba puede certificar). Que una heurística supere lo que la prueba certifica es
**esperable**, no una contradicción — y no refuta la conjetura `c*_k ≈ 0,63·c_k`, que sigue
donde la dejó el Bloque 1: **forma correcta, constante sin origen** (venía del Lema P, que
no transfiere a `k ≥ 2`).

Además §7septies acota **desde cuándo** la medición ni siquiera mide al greedy:

| `k` | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|
| holgura `F − y*(k)` | 6,60 | 4,00 | 2,75 | 1,45 | 0,81 | 0,34 | 0,07 | −0,08 |
| ¿mide el greedy? | ✓ | ✓ | ✓ | ✓ | borde | ✗ | ✗ | ✗ |

⟹ **`c*_1…c*_4` medidos son legítimos** (el greedy está lejos del techo); **`c*_6` en
adelante es `F/log₂m`**. Las cuatro secciones §7ter–§7sexies discutieron la cola `k ≥ 6`,
que es justamente la parte sin contenido.

**Lo que esta nota sí puede aportar a la línea**, y es nuevo: la **holgura** `F − y*(k)` y
su umbral **`k*(m)`** = el `k` más chico con holgura ≈ 0 (medido: `k*(32) ≈ 7`). Si `k*(m)`
crece con `m`, hace falta granularidad creciente — la historia `k = ω(1)`; si está acotado,
`k`-swaps de tamaño fijo alcanzan. Es el observable correcto y es **barato**: no necesita la
curva de `y`, sólo el greedy en `y = F` con `F` ya conocido exacto.

⚠ **Nada de hoy toca el estado de la línea `k`-swaps**, que lo fijan los Bloques 1/1b/2 del
2026-08-11: clausura acotada por disponibilidad (`c*_k < c_k → ∞`, falsificador C2 **sin
activar**), y prioridad **baja** por el hueco de `log m` en la rama estructural
(`kswaps_B2_A1A2` §3). Estado global: `documentos/estado_2026-08-09.md`.

## 8. Lo que sigue

§7ter, §7quater, §7quinquies y §7sexies quedaron **hechos**, y §7septies mostró que los
cuatro medían la misma cosa: `F` del host. Lo que abre:

1. **★★★ El problema es el régimen de medición, no `k`.** Cualquier corrida futura de la
   escalera tiene que satisfacer **las dos** condiciones a la vez, y hoy son incompatibles:
   (a) `m` suficientemente grande para que el greedy **no** esté en el óptimo — o se vuelve
   a medir `F`; (b) enumeración exhaustiva de `k`-swaps **asequible** — y el costo va como
   `C(y,k)·C(m−y,k)`. A `m = 32` falla (a); a `m ≥ 40` falla (b). **Antes de correr nada
   más hay que resolver esto**, y las salidas candidatas son de diseño, no de fuerza bruta:
   - **Test de holgura previo**: medir `F` exacto primero y correr la escalera **sólo** en
     hosts donde el greedy quede `≥ 3` vértices por debajo. Barato, y convierte (a) en un
     filtro en vez de una apuesta.
   - **Muestreo acotado y declarado** arriba de `k = 4`, con la cobertura impresa (que es
     lo que K3′ ya sabe hacer, §7ter.3) — se pierde exhaustividad, pero (b) deja de morder.
   - **Cambiar el observable**: `c*_k` está saturado por `F`; el que no lo está es la
     **holgura** `F − y*(k)`, que a `m = 32` es 0,39 ± y mide directamente lo que interesa
     (cuánto del óptimo alcanza el movimiento). Es el candidato más limpio.
2. **★ Hasta que 1 se resuelva, no correr más escalera.** Está registrado el costo de no
   hacerlo: cuatro secciones (§7ter → §7sexies) leyendo `F` y creyendo leer `k`, con dos
   conclusiones opuestas publicadas la misma jornada.
3. **`m=40` está bloqueado por el tope, no por el guard.** A `m=40` el guard nunca es la
   restricción activa (`y ≤ m−2k` da 28 en `k=6`, pero `ymax = 0,60m = 24` es más chico).
   Los `>rango` de `k=6,7` son puro tope: a `k=6` sólo **4 celdas** caen bajo 2·10⁸
   (`y = 7…10`) y **todas están debajo** del cruce; a `k=8` queda **una**. Con `F(m=40)`
   medido primero, se sabría de antemano si vale la pena subir el tope.
4. **Colateral que sí conviene levantar**: el greedy `k`-swaps como **oráculo de cota
   inferior con testigo** para `F` (§7septies.3) — 0,39 vértices de desviación a `m=32`, en
   milisegundos. Para la grilla sirve en la dirección *encontrar testigo*; para **minimizar**
   `F` no sirve (hace falta infactibilidad certificada), así que no reemplaza a CP-SAT.
5. **Chuffed como backend de la grilla** — 1,47× en UNSAT, pero **3,16× peor en SAT**
   (§7bis). Habría que medir `certified_F` completo, no consultas aisladas, antes de
   cambiar nada. Y los 4 certificados que faltan son `m=48`, arriba de lo medido.

No hacer: perseguir `ORTools.jl` (§7.2). Con Chuffed ganándole a CP-SAT en la dirección
cara, el costo/beneficio de armar `CpModelProto` a mano se cayó.

---

## Archivos

| archivo | qué |
|---|---|
| `codigo/medir_kswaps.jl` | port; modos `validar` / `k1 [R]` / `k3` / `bench` / `k3sweep` / `k3fine` / `k3hosts` |
| `codigo/resultados_funsearch/kswaps_K3_fine.log` | §7quater: barrido fino `k=1…8`, `G(32,½)` sem. 114 |
| `codigo/resultados_funsearch/kswaps_K3_hosts.log` | §7quinquies: 4 hosts (2 certificados + 2 `G` con semilla nueva) |
| `codigo/exportar_hosts_kswaps.py` | vuelca hosts y `S` exactos de Python para validar |
| `codigo/bench_kswaps_py.py` | lado Python del benchmark |
| `codigo/resultados_funsearch/kswaps_inputs.{json,txt}` | las 225 entradas de validación |
| `codigo/resultados_funsearch/bench_kswaps_py.{json,txt}` | tiempos de Python |

Julia 1.12.6 en `C:\Users\ArielLevy\AppData\Local\Programs\Julia-1.12.6\bin\julia.exe`.
`medir_kswaps.jl` no necesita paquetes.
