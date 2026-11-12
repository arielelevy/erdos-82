# Frente D2 — adversario casi-extremal del halving (factory 2026-11-11, ola 2)

**Procedencia:** frente D2, claude (claude-fable-5-2), 2026-11-11 (corridas en la VM `erdos3`, 12/11 00:50–02:40 UTC).
**Etiqueta:** **Medido.** **Sin gate.** Nada de este informe es prueba; #82 sigue abierto.
Los mínimos del recocido son **cotas superiores del mínimo verdadero**, con testigo certificado; no hay
ninguna cota inferior del mínimo sobre la clase. Los controles de poder del encargo **no pasan para
`n ≥ 16`** (§4): se declara y se lee el resultado con eso.

Código: `codigo/factory_2026-11-11/D2/`. Datos: `codigo/factory_2026-11-11/D2/datos/`
(tablas completas por `n` y por spread exacto en `datos/tablas.md`).

Definiciones (las del encargo): `F(H)` = mayor orden de un inducido regular; spread `= Δ − δ`;
`h(H) = max{|S| : spread(H[S]) ≤ ⌊spread(H)/2⌋}`; retención `= h/|H|`; `F^{≤1}(H)` = mayor orden de un
inducido de spread ≤ 1. «Exceso» `= h − n/2 = (retención − ½)·n`.

## 0. Resumen

1. **Tabla clave (§2).** Mínimo de `h` hallado entre hosts con `F ≤ tope(n)`, estratos de spread ≥ 4,
   todo certificado por CP-SAT (SAT en `h`, UNSAT en `h+1`; `F` exacto por decisión):

   | n | tope de F | mejor `h` (spread ≥ 4) | retención | exceso `h − n/2` | estrato `s ≥ 8` | control sin F | `Q_t` (`n/2`) |
   |---|---|---|---|---|---|---|---|
   | 12 | 5 | 7 | 0,583 | 1 | 8 (exceso 2) | 6 | 6 |
   | 16 | 5 | 10 | 0,625 | 2 | 10 (2) | 9 | 8 |
   | 20 | 6 | 11 | 0,550 | 1 | 12 (2) | 11 | 10 |
   | 24 | 7 | 14 | 0,583 | 2 | 14 (2) | 14 | 12 |
   | 28 (extensión) | 7 | 17 | 0,607 | 3 | 17 (3) | 17 (corrida cortada) | 14 |

   (A `n = 28` el estrato 4–7 no tiene host con `F ≤ 7` hallado; el 17 es de spread 12–13.)

2. **Veredicto del criterio prefijado: PEGADA, con alcance acotado.** En `n = 12, 16, 20, 24` el exceso
   `(retención − ½)·n` de los mejores hosts hallados es 1, 2, 1, 2 (estratos `4–7` y `s ≥ n/4`) y
   2, 2, 2, 2 (estrato `s ≥ 8`): acotado por 2. La alternativa «despegada» (`retención − ½ ≥ 0,08`
   estable) queda **refutada por testigo certificado** en `n = 20` (retención 0,55 con `F = 6`).
   Como los valores son cotas superiores del mínimo, el mínimo verdadero sólo puede estar más cerca de ½.
   Lo que el dato **no** decide: (a) acotado contra crecimiento lento (cinco tamaños; `n = 28` da exceso 3);
   (b) si el mínimo verdadero llega a `n/2 + O(1)` o a `n/2` exacto; (c) nada sobre `n` grande.
3. **El estrato de spread 2–3 está vacío bajo `F ≤ tope` para `n ≥ 16`** en todo lo buscado: el `F`
   mínimo hallado con spread ≤ 3 es 4, 6, 7, 9, 10 a `n = 12, 16, 20, 24, 28`, contra topes 5, 5, 6, 7, 7.
   A estos tamaños **`F` chico va con spread grande** (los minimizadores de `F` hallados tienen spread
   6–7, 7, 9–14, 13–15, 17). Es cota de búsqueda, no certificado de vacuidad.
4. **La restricción `F ≤ tope` no fue la que frenó la búsqueda**: el control sin restricción de `F`
   da el mismo mínimo a `n = 20, 24` y uno menos a `n = 12, 16`.
5. **Controles de poder (§4).** Sin `F`: reencuentra retención ½ a `n = 12` (2 de 6 corridas libres) y
   **no** a `n = 16, 20, 24` (queda en `n/2 + 1, +1, +2`), tampoco con 10× presupuesto, ni arrancando de
   `Q_t` con un solo volteo. Sólo-`F`: reencuentra `f(12) = f(16) = 4`; a `n = 20` da 6 (conocido: 5; con
   10× presupuesto, 5 en 1 de 24 corridas); a `n = 24` da 6 (= mejor cota conocida).
6. **`F^{≤1}/F` (testigo T3 de B)**: en los hosts de `h` mínimo hallados vale 1,4–1,8; en minimizadores
   de `F` (`n = 12..28`) 1,5–2,2; en el censo (`F = f(n)`, `n = 7, 8, 9`) media 1,33; 1,44; 1,54.
   No crece de forma visible con `n` en este rango: **T3 no queda enterrado** por este dato.
7. **`R[G]` con `R` regular**: en las 100 instancias decididas con `G` de orden 4–5 y en las de `G`
   extremal del censo, `h(R[G]) = |R|·h(G)` y `F(R[G]) = |R|·F(G)`. Con `G = Q_4` (los dos extremales de
   `n = 8`): `C_5[Q_4]` tiene orden 40, spread 3, **`h = 20` certificado (retención ½)** y `F = 20`.
   El paso `3 → 1` falla por completo y el descenso a `G` existe con spread igual: separa «descenso» de
   «halving», al precio de `F` lineal.
8. **`Q_32` bent**: «¿existe halving de tamaño ≥ 33?» sigue **sin decidir** con mucho más presupuesto
   que los 240 s de E (B&B: 2·10¹⁰ nodos; CP-SAT: 13 ventanas × 3600 s). Queda `32 ≤ h ≤ 43`.

## 1. Qué corrió

Todo el cómputo reportado corrió en la VM `erdos3` (80 cores), salvo la validación inicial y el
desarrollo, hechos en local antes de la regla del 11/11 (los datos locales de esa etapa no se usan:
quedaron en `logs/v1_*`, `logs/v2_*`).

**Instrumento exacto (`D2_lib.jl`, Julia sin paquetes).** Una sola rutina de branch-and-bound para
«mayor `S` con `spread(H[S]) ≤ D`» (`D = 0` da `F`, `D = 1` da `F^{≤1}`, `D = ⌊spread/2⌋` da `h`), con
dos podas exactas: (i) para `v ∈ S`, grado final entre su grado en `S` y su grado en `S ∪ U`; (ii) si
se conservan `≥ k` vértices de `T = S ∪ U`, los grados en `T` de los conservados caben en una ventana
de ancho `D + |T| − k`. Validado contra fuerza bruta: 3656 pruebas (máximo, número de óptimos, decisión
y conteo con vértices forzados), **0 fallas** (`D2_valida.jl`); reproduce `h = F = t` en `Q_t`, `t ≤ 14`.

**Recocido (`D2_recocido.jl`).** Movimiento: voltear un par. Energía `h + 0,95·min(1, log₂(nopt)/12)`
(`nopt` = número de `S` óptimos) más penalización de estrato; `h` y `nopt` exactos en cada evaluación
(con corte anticipado sólo para rechazar). `F ≤ tope` es restricción dura, mantenida exactamente: tras
voltear `uv` sólo pueden aparecer regulares que contienen `u` y `v`. Temperatura geométrica 0,4 → 0,03.
Presupuesto **normalizado: 1500 pasos por arista** (`1500·C(n,2)`: 99 000; 180 000; 285 000; 414 000;
567 000 pasos a `n = 12..28`), 6 semillas por (clase, `n`, estrato). Se archiva, por valor exacto de
spread, el host de menor `h` entre **todos** los evaluados.
Clases: **H** (`F ≤ tope`), **C** (sin restricción de `F`: control), **F** (sólo-`F`: minimiza el
número de inducidos regulares de orden `≥ K` y baja `K`). Estratos pedidos: A `= [2,3]`, B `= [4,7]`,
C `= [8, n−1]`, Q `= [⌈n/4⌉, n−1]`, Z libre (sólo control).

**Topes, fijados antes de medir** (en el código antes de la primera corrida): `f(12) = f(16) = 4`,
`f(20) = 5`, `5 ≤ f(n) ≤ 6` para `21 ≤ n ≤ 29` (Dyson–McKay, según `README.md` del repo) ⟹
tope `= 5, 5, 6, 7, 7` a `n = 12, 16, 20, 24, 28`.

**Certificación (`D2_certifica.py`, CP-SAT, instrumento independiente del B&B).** Modo decisión con la
ventana `[c, c+D]` fija (un solve por `c`): SAT en `X` con testigo re-verificado, UNSAT en `X+1` para
todo `c`. Un límite agotado descarta el punto. Resultado: **191 hosts del recocido certificados
(`h`, `F` y `F^{≤1}`: 109 de la tanda base, 64 de la de 10×, 18 de la de tope estricto), 0 descartados,
0 discrepancias con Julia**; 114 minimizadores de `F`
(`F`, `F^{≤1}`), 0 descartados, 0 discrepancias.

| Corrida | Qué | Archivo | PID (VM) |
|---|---|---|---|
| principal `n = 12, 16, 20` | H y C, estratos ABCQ, 1500 p/arista, 6 semillas | `datos/recocido_main.log` | 7583 (antes del reinicio de la VM) |
| principal `n = 24` | ídem | `datos/recocido_main_n24.log` | 2470 |
| extensión `n = 28` | H en BCQ; C en Q | `datos/recocido_main_n28_{H,C}.log` | 42328, 42331 |
| control libre | C, estrato Z, `n = 12..24` | `datos/recocido_ctrlZ.log` | cadena 2466 |
| 10× presupuesto | H y C, ABCQ, 15 000 p/arista, `n = 12, 16, 20` | `datos/x10/` | 2471 |
| sólo-`F` | `n = 12..28`, 20 000 pasos; `n = 20` además 200 000 | `datos/recocidoF_*.log`, `datos/x10/recocidoF_x10_n20.log` | 5748, 2475, 19983 |
| aguja plantada | C desde `Q_{n/2}` con `k = 1, 2, 4, 8` volteos | `datos/poder/plantado_k*.log` | 91841, 96773–96775 |
| esquemas de temperatura | C, `n = 16`, 3000 p/arista, 4 esquemas | `datos/poder/n16_C_Z_*.log` | 5732–5743 |
| tope estricto (adicional) | H con tope `−1` (= mejor `F` conocido) | `datos/fmin_estricto/` | 104607 |
| `R[G]` | B&B y CP-SAT | `datos/RG*.csv`, `datos/cert_RG_*.csv` | 3742/6428; 4412, 19980 |
| `Q_32` bent | B&B y CP-SAT por ventana | `datos/bent_t32_bb.log`, `datos/bent/` | 2109; 10730–10770 |

Incidentes: la VM se reinició a las 01:19 UTC (redimensión); la corrida principal de `n = 24` se
relanzó entera y las de `n ≤ 20` ya estaban completas. Dos tandas previas con 300 pasos/arista se
descartaron por presupuesto mal dimensionado (quedan en `logs/v3_*`, no se leen).
Procesos vivos al cierre: **ninguno** de D2 en la VM (verificado con `pgrep`, 02:40 UTC). Cortados a mano
y declarados: el control sin `F` de `n = 28` (PID 42331, al ~60 % del primer lote; sólo se usa su archivo
de hosts como cota) y las certificaciones de `R[G]` (62 de 104 instancias chicas, 10 de 22 extremales).
Registro completo de PID: `logs/vm/pids_vm.txt`. Nada corre en la PC local.

## 2. Tabla por `n` y estrato (clase H: `F ≤ tope`), presupuesto base

`h` mínimo hallado; «CP-SAT» = `h` certificado (SAT `h` + UNSAT `h+1`) y `F` exacto certificado.

| n | estrato | spread del mínimo | `h` | retención | exceso | F | `F^{≤1}` | `F^{≤1}/F` | primo | mindist | ω/α | CP-SAT |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 12 | 2–3 | 3 | 7 | 0,583 | 1 | 5 | 7 | 1,40 | sí | 2 | 5/3 | sí |
| 12 | 4–7 | 5 | 7 | 0,583 | 1 | 5 | 7 | 1,40 | sí | 1 | 5/4 | sí |
| 12 | ≥ 8 | 8, 9 | 8 | 0,667 | 2 | 5 | 7 | 1,40 | no | 1 | 5/5 | sí |
| 12 | ≥ n/4 | 3, 5 | 7 | 0,583 | 1 | 5 | 7 | 1,40 | sí | 2 | 5/3 | sí |
| 16 | 2–3 | — | **no hallado** | | | | | | | | | |
| 16 | 4–7 | 6, 7 | 10 | 0,625 | 2 | 5 | 8 | 1,60 | sí | 1 | 5/5 | sí |
| 16 | ≥ 8 | 9 | 10 | 0,625 | 2 | 5 | 9 | 1,80 | sí | 2 | 5/5 | sí |
| 16 | ≥ n/4 | 6, 7, 9 | 10 | 0,625 | 2 | 5 | 8 | 1,60 | sí | 1 | 5/5 | sí |
| 20 | 2–3 | — | **no hallado** | | | | | | | | | |
| 20 | 4–7 | 7 | 11 | 0,550 | 1 | 6 | 9 | 1,50 | sí | 4 | 6/6 | sí |
| 20 | ≥ 8 | 9 | 12 | 0,600 | 2 | 6 | 10 | 1,67 | sí | 3 | 6/6 | sí |
| 20 | ≥ n/4 | 7 | 11 | 0,550 | 1 | 6 | 9 | 1,50 | sí | 4 | 6/6 | sí |
| 24 | 2–3 | — | **no hallado** | | | | | | | | | |
| 24 | 4–7 | 7 | 14 | 0,583 | 2 | 7 | 11 | 1,57 | sí | 4 | 6/6 | sí |
| 24 | ≥ 8 | 9, 11 | 14 | 0,583 | 2 | 7 | 10 | 1,43 | sí | 4 | 7/7 | sí |
| 24 | ≥ n/4 | 7, 9, 11 | 14 | 0,583 | 2 | 7 | 11 | 1,57 | sí | 4 | 6/6 | sí |
| 28 | 2–3 | — | **no hallado** | | | | | | | | | |
| 28 | 4–7 | — | **no hallado** (6 corridas sin arranque) | | | | | | | | | |
| 28 | ≥ 8 | 12, 13 | 17 | 0,607 | 3 | 7 | 12 | 1,71 | sí | 4 | 7/7 | sí |
| 28 | ≥ n/4 | 12, 13 | 17 | 0,607 | 3 | 7 | 12 | 1,71 | sí | 4 | 7/7 | sí |

(`n = 28`: 12 corridas completas de clase H en los estratos ≥ 8 y ≥ n/4; 11 terminan en `h = 17`, una en 18,
todas en spread 13.)

Lectura por spread exacto (`datos/tablas.md`): dentro de cada `n` el mínimo vive en spread **impar**
bajo (5 a `n = 12`; 7 y 9 a `n = 16..24`), donde `D = ⌊s/2⌋` es lo más chico posible para ese spread; al
subir el spread `h` crece casi un vértice por unidad de `D` (a `n = 24`: 14, 14, 14, 16, 17, 18, 20
para spread 7, 9, 11, 13, 15, 17, 18). Para `n ≥ 16` los mínimos por spread son primos y sin gemelos (única excepción:
spread 13 a `n = 16`, no primo); a `n = 12` cinco de nueve no son primos. **Todos tienen `F` igual al
tope** (ninguno tiene `F = f(n)`).

**Robustez al presupuesto (10×, `datos/x10/tablas.md`, todo certificado).** Con 15 000 pasos/arista los
mínimos de la clase H no bajan: 7 (`n = 12`), 10 (`n = 16`), 11 y 12 (`n = 20`, estratos 4–7 y ≥ 8). Lo
único que cambia es que a `n = 16` aparece un host de spread 5 (`h = 10`).

**Estrato 2–3.** A `n = 12` existe y da lo mismo que los demás (`h = 7`). Para `n ≥ 16` las 6 corridas
de cada `n` terminan sin arranque (3 intentos de `40n²` pasos cada una), y las corridas de sólo-`F`
restringidas a spread ≤ 3 dan `F` mínimo 6 (`n = 16`), 7 (`n = 20`, con 200 000 pasos; 8 con 20 000),
9 (`n = 24`), 10 (`n = 28`, una corrida): siempre por encima del tope. El estrato 4–7 se vacía a su vez
en `n = 28` (sólo-`F` da 8 > 7).

**Medición adicional, fuera del criterio prefijado: tope estricto `F ≤` mejor `F` conocido**
(`datos/fmin_estricto/`; mismos 1500 pasos/arista, 6 semillas, estratos 4–7, ≥ 8, ≥ n/4; los 18 hosts
certificados por CP-SAT, 0 discrepancias):

| n | tope estricto | mejor `h` | spread | retención | exceso | `F^{≤1}` | observación |
|---|---|---|---|---|---|---|---|
| 12 | 4 `= f(12)` | 8 | 4–7 | 0,667 | 2 | 7 | en `s ≥ 8`: 9 |
| 16 | 4 `= f(16)` | 10 | 5 | 0,625 | 2 | 8 | 13 de 18 corridas sin arranque; `s ≥ 8` no hallado |
| 20 | 5 `= f(20)` | — | — | — | — | — | las 18 corridas sin arranque (la búsqueda no alcanza `F = 5`) |
| 24 | 6 (mejor cota conocida) | 15 | 9–11 | 0,625 | 3 | 10 | estrato 4–7 sin arranque |

Con el tope estricto el cuadro es **más ambiguo**: exceso 2, 2, 3 y `retención − ½` = 0,167; 0,125;
0,125 en los tres tamaños donde hubo arranque. Tres puntos, con la búsqueda al borde de su alcance
(§4): no cambia el veredicto del criterio prefijado, pero es el dato que más se parece a «despegada» y
conviene repetirlo con un buscador que alcance `F = f(n)` con holgura.

Minimizadores de `F` **no optimizados en `h`** (salida de las corridas de sólo-`F`, `datos/fmin_h.csv`):
retención 0,75–0,83 (`n = 12`, `F = 4`), 0,75 (`n = 16`, `F = 4`), 0,75–0,85 (`n = 20`, `F = 6`),
0,71–0,79 (`n = 24`, `F = 6`). O sea: un casi-extremal «cualquiera» retiene ¾; los de retención 0,55–0,63
hay que buscarlos.

## 3. Veredicto del criterio

Criterio fijado antes de medir: «pegada» = `(retención − ½)·n` acotado en los estratos de spread ≥ 4 a
lo largo de `n = 12, 16, 20, 24`; «despegada» = `retención − ½ ≥ 0,08` estable.

| estrato | `n = 12` | 16 | 20 | 24 | 28 (extensión) |
|---|---|---|---|---|---|
| 4–7: exceso (ret − ½) | 1 (0,083) | 2 (0,125) | 1 (0,050) | 2 (0,083) | no hallado |
| ≥ 8: exceso (ret − ½) | 2 (0,167) | 2 (0,125) | 2 (0,100) | 2 (0,083) | 3 (0,107) |
| ≥ n/4: exceso (ret − ½) | 1 (0,083) | 2 (0,125) | 1 (0,050) | 2 (0,083) | 3 (0,107) |

**Veredicto: PEGADA** en el sentido del criterio. El exceso está acotado por 2 en los tres estratos de
spread ≥ 4 a lo largo de `n = 12..24`, y `retención − ½` baja de 0,125–0,167 a 0,083 (en el estrato ≥ 8
cae como `2/n`). «Despegada» no se sostiene: 0,050 a `n = 20` y 0,083 a `n = 24`, ambos con host
certificado, y son cotas superiores.

Tres límites de ese veredicto:
- **Cinco tamaños no separan «acotado» de «crece lento».** La extensión a `n = 28` da exceso 3
  (retención 0,607), el primer valor por encima de 2. A ese tamaño la brecha de poder también es la
  mayor (el control sin `F` queda en 17 contra 14 de `Q_14`, y sólo-`F` no llega a la mejor cota
  conocida), así que ese 3 puede ser del buscador y no del objeto: `n = 28` **no decide**.
- **La búsqueda está limitada por su poder, no por la clase** (§4): con y sin `F` da lo mismo a
  `n ≥ 20`, y sin `F` se sabe que el mínimo verdadero es `≤ n/2`. El mínimo verdadero bajo `F ≤ tope`
  puede estar entre `n/2` y lo hallado; el dato no distingue «pegada a `½ + Θ(1/n)`» de «igual a ½».
- **Los hosts hallados tienen `F = tope`**, uno más que el mejor conocido. Con tope estricto el dato es
  más pobre (arriba).

Para la cadena (T2 de B): en el rango medible **no aparece un `ε_0 > 0` de halving en casi-extremales**;
lo medido es compatible con `ε ≈ c/n`, que es la forma que hace falta descartar para EST_σ y que acá no
se descarta. Que eso persista a `n` grande bajo `F ≤ L log n` no lo dice este cómputo.

## 4. Controles de poder

**(a) Sin restricción de `F` (clase C), mismo presupuesto y mismos estratos.** Debía reencontrar `Q_t`
(retención ½) o algo igual de bajo.

| n | `Q_{n/2}`: `h` | mínimo hallado, base (ABCQ + Z, 30 corridas) | con 10× presupuesto | ¿pasa? |
|---|---|---|---|---|
| 12 | 6 | **6** (spread 5; 2 de las 6 corridas libres terminan en 6) | 6 | **sí** |
| 16 | 8 | 9 | 9 | **no** (+1) |
| 20 | 10 | 11 | 11 | **no** (+1) |
| 24 | 12 | 14 | — | **no** (+2) |
| 28 | 14 | 17 (sólo estrato ≥ n/4; corrida cortada al ~60 % del primer lote: cota) | — | **no** (+3) |

A `n = 16`, cuatro esquemas de temperatura con 3000 pasos/arista y 12 semillas (`datos/poder/`): mínimo
archivado 9 en los cuatro.

**(b) Aguja plantada** (`datos/poder/plantado_k*.log`): arrancar el control de `Q_{n/2}` con `k`
volteos al azar, mismo presupuesto, 6 semillas. Corridas (de 6) cuyo mínimo archivado vuelve a `n/2`:

| n | `k = 1` | `k = 2` | `k = 4` | `k = 8` | mínimo archivado típico |
|---|---|---|---|---|---|
| 12 | 1 | 2 | 0 | 1 | 7 |
| 16 | 0 | 0 | 0 | 0 | 9 (las 24 corridas) |
| 20 | 0 | 0 | 0 | 0 | 11 o 12 |
| 24 | 0 | 0 | 0 | 0 | 14 (13 en 3 de 24 corridas: dos arrancaban en 13, una lo alcanza desde 14) |

Ni a distancia 1 vuelve. A `n = 24` el arranque `Q_12` + 1 volteo tiene `h = 13` en 2 de 6 semillas y
el recocido termina en 14 en las 6: existen hosts con `h = 13` que la búsqueda desde el azar no
encuentra y que ni siquiera retiene cuando se los dan.

Lectura: `Q_t` es un punto aislado para esta energía (D ya había medido que **todo** volteo de `Q_8`
sube `h`), así que una búsqueda local por volteos no lo ve salvo a `n = 12`. El control pedido falla
por la forma de la aguja, pero falla: **el recocido no certifica que no haya hosts más bajos**, ni con
`F` ni sin `F`. La brecha medida en el problema sin `F` (0, 1, 1, 2 vértices a `n = 12..24`) es la
mejor estimación disponible del error posible en la tabla de §2, y crece con `n`.

**(c) Sólo-`F`** (20 000 pasos, 6 semillas, sin restricción de spread):

| n | `f(n)` conocido | `F` mínimo hallado | corridas que lo alcanzan | ¿pasa? |
|---|---|---|---|---|
| 12 | 4 | 4 | 6/6 | sí |
| 16 | 4 | 4 | 4/6 | sí |
| 20 | 5 | 6 (5 con 200 000 pasos: 1 de 24 corridas, estrato ≥ 8) | 6/6 | **no** con el presupuesto base |
| 24 | ≤ 6 | 6 | 6/6 | sí (iguala la cota conocida) |
| 28 | ≤ 6 | 7 | 2/2 | **no** |

Todos los `F` de esta tabla están certificados por CP-SAT (`datos/cert_fmin.csv`, `datos/x10/cert_fmin.csv`).
El tope se fijó desde el valor conocido, no desde esta búsqueda, así que el fallo a `n = 20, 28` no
mueve el tope; sí dice que a `n = 28` la clase `F ≤ 7` está en el borde de lo que la búsqueda alcanza.

**Presupuesto.** Igual número de pasos por arista en todos los `n` (normalización por `log₂` del tamaño
del espacio). El 10× no cambia ningún mínimo a `n ≤ 20`: la falla de poder no es de presupuesto.

## 5. `F`, `F^{≤1}`, `h`, spread, primalidad (encargo 2)

**Mejores hosts del recocido** (uno por `n`; lista completa por spread en `datos/candidatos.csv`, con
la matriz en hexadecimal por fila):

| n | spread | D | `h` | F | `F^{≤1}` | `F^{≤1}/F` | `h − F^{≤1}` | primo | ω/α |
|---|---|---|---|---|---|---|---|---|---|
| 12 | 5 | 2 | 7 | 5 | 7 | 1,40 | 0 | sí | 5/4 |
| 16 | 7 | 3 | 10 | 5 | 8 | 1,60 | 2 | sí | 5/5 |
| 20 | 7 | 3 | 11 | 6 | 9 | 1,50 | 2 | sí | 6/6 |
| 24 | 7 | 3 | 14 | 7 | 11 | 1,57 | 3 | sí | 6/6 |
| 24 | 9 | 4 | 14 | 7 | 10 | 1,43 | 4 | sí | 7/7 |
| 28 | 13 | 6 | 17 | 7 | 12 | 1,71 | 5 | sí | 7/7 |

**Minimizadores de `F`** (sólo-`F`, sin restricción de spread; `F` y `F^{≤1}` certificados):

| n | F | hosts | spread | `F^{≤1}` | `F^{≤1}/F` | `F^{≤1} − F` |
|---|---|---|---|---|---|---|
| 12 | 4 | 6 | 6–7 | 7–8 | 1,75–2,00 | 3–4 |
| 16 | 4 | 4 | 7 | 8 | 2,00 | 4 |
| 20 | 6 | 6 | 9–14 | 9–12 | 1,50–2,00 | 3–6 |
| 20 | 5 | 1 | 13 | 11 | 2,20 | 6 |
| 24 | 6 | 6 | 13–15 | 10–12 | 1,67–2,00 | 4–6 |
| 28 | 7 | 2 | 17 | 11 | 1,57 | 4 |

**Censo de D** (`n ≤ 10`, exhaustivo; `F` recomputado con el B&B de D2 y coincide con el del censo en
todos los grafos de `n = 6..9`):

| n | grupo | grafos | `F^{≤1}/F`: mín / media / máx | `F^{≤1} − F` |
|---|---|---|---|---|
| 7 | `F = f(7) = 4` | 728 | 1,00 / 1,33 / 1,75 | 0: 24 · 1: 454 · 2: 238 · 3: 12 |
| 8 | `F = f(8) = 4` | 6027 | 1,00 / 1,44 / 2,00 | 0: 2 · 1: 1803 · 2: 3816 · 3: 396 · 4: 10 |
| 9 | `F = f(9) = 4` | 66308 | 1,25 / 1,54 / 2,00 | 1: 3456 · 2: 48804 · 3: 13750 · 4: 298 |
| 7 | extremales del halving | 8 | 1,00 (todos) | 0: 8 |
| 8 | extremales del halving | 2 | 1,00 (todos) | 0: 2 |
| 9 | extremales del halving | 16 | 1,00 / 1,19 / 1,25 | 0: 4 · 1: 12 |
| 10 | extremales del halving | 11100 | 1,00 / 1,22 / 1,50 | 0: 2342 · 1: 6514 · 2: 2244 |

(En los extremales de spread 2–3 es `D = 1` y por definición `h = F^{≤1}`.)

**Lectura para T3** (mata sólo si `F^{≤1} = O(F)`): el cociente `F^{≤1}/F` queda entre 1,3 y 2,2 en
todo lo medido (`n = 7..28`), sin tendencia visible: media 1,33 → 1,54 en el censo y 1,5–2,0 en los
minimizadores de `n = 12..28`. La diferencia `F^{≤1} − F` sí crece (de 1–2 a 4–6). Con `F` entre 4 y 7
no se separa «cociente acotado» de «cociente que crece como `log`»: **no hay entierro de T3**, y
tampoco evidencia a su favor más allá de que el cociente no se dispara. En los hosts de `h` mínimo el
cociente es **menor** (1,4–1,6) que en los minimizadores de `F` genéricos.

## 6. `R[G]` con `R` regular (encargo 3, pedido por C §7.5)

`R ∈ {C_5 (= Paley 5), K_{3,3}, Paley 9, Petersen, Paley 13}`. `spread(R[G]) = spread(G)`.
Cota inferior por copias: `h(R[G]) ≥ |R|·h(G)` y `F(R[G]) ≥ |R|·F(G)`.

**(a) `G` = todas las clases de orden 4 y 5 con spread ≥ 2** (25 grafos, todos con `D = 1`; 104
instancias de orden 20–52; `datos/RG.csv`). Por B&B: `h` decidido en 100 y **`h = |R|·h(G)` en las 100**;
`F` decidido en 78 y **`F = |R|·F(G)` en las 78**. CP-SAT certificó 62 de esas instancias (órdenes
20–45) antes de cortarlo por tope de hilos: 0 discrepancias.

**(b) `G` = extremales del censo** (`datos/RG_extremales.csv`, `datos/cert_RG_extremales.csv`):

| `G` | orden, spread, `h(G)`, `F(G)` | `R` | orden | `h(R[G])` | retención | `F(R[G])` | estado |
|---|---|---|---|---|---|---|---|
| `E@UW`, `EBnW` | 6, 2, 4, 3 | `C_5` | 30 | 20 `= 5·4` | 0,667 | 15 `= 5·3` | CP-SAT |
| ídem | | `K_{3,3}` | 36 | 24 `= 6·4` | 0,667 | 18 `= 6·3` | CP-SAT |
| `F?L[w`, `FAd\|w` | 7, 3, 4, 4 | `C_5` | 35 | 20 `= 5·4` | 0,571 | 20 `= 5·4` | CP-SAT |
| ídem | | `K_{3,3}` | 42 | 24 `= 6·4` | 0,571 | 24 `= 6·4` | CP-SAT |
| **`Q_4` ciclo** (`G?L\][`) y **`Q_4` bloques** (`G?K}][`) | 8, 3, 4, 4 | `C_5` | 40 | **20 `= 5·4`** | **0,500** | 20 `= 5·4` | CP-SAT |
| resto (`K_{3,3}[Q_4]`, `n = 9`, Paley 9, Petersen) | | | 42–63 | — | — | — | sin decidir (B&B agotó nodos; CP-SAT cortado) |

**Lectura.** En todo lo decidido `R[G]` hereda exactamente la retención y multiplica `F` por `|R|`:
ni mejora ni empeora el halving de `G`. Con `G = Q_4` da un host de orden 40 y **spread 3** que no admite
ningún paso `3 → 1` por encima de la mitad (`h = 20`, certificado), mientras que el descenso a `G`
(`|G| = |H|/5`, `F(G) = F(H)/5`, spread igual) existe. Eso es lo que C pedía ver: en spread `O(1)` hay
hosts donde la rama de halving de EST_σ falla del todo y sólo queda la de descenso con `σ = 1`.
No es obstrucción a EST_σ: `F(H) = |H|/2`. La pregunta que queda es la misma con `G` de `F` chico, y
ahí los únicos datos son los de §2. La igualdad `h(R[G]) = |R|·h(G)` es **Medida** (no la probé).

## 7. `Q_32` con cruce bent (encargo 4)

`Q_32` con el cruce de E (`B_{uv} = f(u⊕v)`, `f(x,y) = bent(x)⊕y`): `m = 64`, grados 16 y 47,
spread 31, `D = 15`; primo, distancia mínima entre filas 16 (recomputado con `D2_lib.jl`). Control del
instrumento a `t = 8`: `h = 8` (SÍ en 8, UNSAT en 9), igual que E.

Pregunta por decisión: «¿existe `S`, `|S| ≥ 33`, con `spread(H[S]) ≤ 15`?»

| Instrumento | Presupuesto | Resultado |
|---|---|---|
| B&B (`D2_bent.jl`) | 2·10¹⁰ nodos, 1854 s, 1 hilo | `k = 32`: SÍ (los 32 bajos). `k = 33`: **sin decidir** |
| CP-SAT, una ventana `[c, c+15]` por proceso (`D2_bent_cpsat.py`) | 3600 s por ventana, 1 worker | `c ∈ {0, 1, 15, 16}` y `c ≥ 17`: **UNSAT**. `c = 2..14`: **sin decidir** (13 ventanas) |

**No decidido.** Lo certificado es parcial: un halving de tamaño ≥ 33, si existe, tiene todos sus grados
en una ventana `[c, c+15]` con `2 ≤ c ≤ 14`. Sigue `32 ≤ h(Q_32 bent) ≤ 43` (cota del lema de
sustitución entera). Un límite agotado no se lee como valor: no se afirma `h = 32`.
Para cerrarlo haría falta romper la simetría (el grupo de traslaciones `u ↦ u⊕g` actúa en el grafo) o
un argumento por ventana; con fuerza bruta sobre `m = 64` no sale.

## 8. Qué está certificado y qué es cota

- **Certificado por CP-SAT en modo decisión** (y coincidente con el B&B): `h`, `F` y `F^{≤1}` de cada
  host de las tablas de §2, §4(a), §5; `F` de cada minimizador de §4(c); `h` y `F` de las filas «CP-SAT»
  de §6.
- **Cota superior del mínimo, sin cota inferior**: toda entrada «mínimo hallado». Los «no hallado» y los
  «sin arranque» son resultados de búsqueda, no certificados de que el estrato sea vacío.
- **Sólo B&B (sin CP-SAT)**: las 38 instancias chicas de `R[G]` que no llegó a recorrer el certificador,
  la tabla de `fmin_h.csv`, y los conteos del censo.
- **No decidido**: lo marcado «sin decidir» en §6 y §7.
- Verificación de objeto: `D2_tabla.jl` recomputa desde la matriz, para cada host de las tablas, el
  spread, `D = ⌊spread/2⌋` y `h`, y aborta si no coinciden con el log; el identificador de cada
  certificado lleva una huella de la matriz.

## 9. Archivos

`codigo/factory_2026-11-11/D2/`: `D2_lib.jl` (B&B exacto, constructores), `D2_valida.jl`,
`D2_recocido.jl`, `D2_tabla.jl`, `D2_certifica.py`, `D2_fmin_h.jl`, `D2_RG.jl`, `D2_bent.jl`,
`D2_bent_cpsat.py`, `D2_post.sh`.
`datos/`: `tablas.md` (todas las tablas), `candidatos.csv` / `candidatos.inst` (hosts),
`cert_candidatos.csv`, `cert_fmin.csv`, `fmin_h.csv`, `recocido_*.log` (líneas `ARCH`/`FIN`/`FONLY`
con la matriz), `x10/`, `poder/`, `fmin_estricto/`, `RG*.csv`, `cert_RG_*.csv`, `bent*`.
`logs/`: salidas, `pids_vm.txt` (todos los PID), tandas descartadas.
Reproducir (en la VM): `julia -t 16 D2_recocido.jl datos/x.log 1500 6 12,16,20,24 HC` con
`D2_ESTR=ABCQ`; luego `bash D2_post.sh`.
