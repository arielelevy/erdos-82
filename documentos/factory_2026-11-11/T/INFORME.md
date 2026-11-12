# Frente T — caso mínimo de spread 2 (TC-2), cómputo

**Procedencia:** frente T, claude (claude-fable-5-2), 2026-11-11. **Etiqueta: Medido. Sin gate.**
Nada de este informe es prueba; TC-2 y #82 siguen abiertos. Todo el cómputo corrió en la VM `erdos3`
(tope de 8 hilos por pedido de la coordinadora); en local sólo se editó texto.
Código, datos y logs: `codigo/factory_2026-11-11/T/` (tabla completa: `datos/tabla_T.md`).
**Nada quedó vivo en la VM** (verificado por `ps` al cierre).

Definiciones: spread = Δ − δ; `F(H)` = mayor inducido regular; `h₁(H)` = mayor inducido de spread ≤ 1;
retención = `h₁/n`, sólo para hosts de spread **exactamente** 2.

## 0. Resultado en ocho líneas

1. **Exhaustivo exacto hasta n = 11** (17.367.155 clases de isomorfismo de spread 2; n = 11 completo, no
   restringido). Mínimo de `h₁`: 6, 6, 6, 7 a n = 8, 9, 10, 11; es decir `h₁ − n/2` = 2, 1,5, 1, 1,5.
2. **Recocido n = 12, 16, 20, 24** (testigos certificados por CP-SAT en modo decisión): `h₁` = 7, 10, 12, 15;
   `h₁ − n/2` = 1, 2, 2, 3; `h₁/n − ½` = 0,083, 0,125, 0,100, 0,125.
3. **El tope de F no cambia nada**: con `F ≤ tope(n) = Fmin + 1` el mínimo hallado es **el mismo** que sin
   restricción en n = 12, 16, 20, 24 (y en el exhaustivo difiere a lo sumo en 1 vértice, sólo a n = 10).
4. **Veredicto del criterio prefijado: no decide.** A la letra (ii) da «despegado» (`h₁/n − ½ ≥ 0,05` en todo
   n ≤ 24), pero **el control de poder (i) no se acerca a ½**: da los mismos valores sin restricción de F.
   El despegue medido no es atribuible a F chico. Tampoco hay «pegado»: `h₁ − n/2` crece (1, 2, 2, 3).
5. **La relación que importa:** en los minimizadores `(h₁/n − ½)·F` vale 0,50–1,25 y **no crece al apretar F**;
   en unidades de TC-2, `(2h₁/n − 1)·F/ln n` = 0,40–0,79. TC-2 predice crecimiento hacia F chico: no se ve.
   Pero **no es un gadget**: en spread 2 el F mínimo hallado es lineal en este rango (≈ 0,4 n), no logarítmico.
6. **Dato lateral fuerte: spread 2 fuerza F grande a estos órdenes.** Mínimo de F entre grafos de spread 2:
   4, 5 (exacto, n = 10, 11) y 5, 6, 8, 9, 11 (búsqueda, n = 12..28), contra `f(n)` general 4, 4, 5, ≤ 6.
7. **Partición tipo Lovász: medida sin excepción.** Los 17.367.155 grafos de spread 2 con n ≤ 11 admiten
   `V = S₁ ⊔ S₂` con las dos partes de spread ≤ 1. Mínimo exacto de `h₁`: `⌊n/2⌋ + 1` o más en todo n ≤ 11.
8. **Minimizadores:** dos clases de grado dominantes `d` y `d+2` de tamaños casi iguales, clase `d+1` vacía o de
   2 vértices, densidad ≈ ½; a n = 20 y 24 todos primos y sin casi-gemelos (a n = 16, cuatro de cinco: el de
   F = 6 tiene un par de gemelos). No son sustituciones ni casi-bipartitos.

## 1. Tabla clave

`Fmin` = mínimo F entre grafos de spread 2 (exacto para n ≤ 11; para n ≥ 12, mejor valor de la búsqueda
sólo-F, que es **cota superior** del mínimo verdadero). `tope = Fmin + 1`, fijado antes de las corridas de `h₁`.

| n | origen | grafos | Fmin | tope | (i) min h₁ sin tope [F] | (ii) min h₁ con F ≤ tope [F] | h₁/n − ½ en (ii) | h₁ − n/2 | (h₁/n − ½)·F | (2h₁/n − 1)·F/ln n |
|---|---|---|---|---|---|---|---|---|---|---|
| 8 | exhaustivo | 1.868 | 4 | 5 | 6 | 6 [4] | 0,250 | 2 | 1,00 | 0,96 |
| 9 | exhaustivo | 20.978 | 4 | 5 | 6 | 6 [4] | 0,167 | 1,5 | 0,67 | 0,61 |
| 10 | exhaustivo | 440.376 | 4 | 5 | 6 [6] | 7 [4] | 0,200 | 2 (1 sin tope) | 0,80 | 0,69 |
| 11 | exhaustivo | 16.903.598 | 5 | 6 | 7 | 7 [5] | 0,136 | 1,5 | 0,68 | 0,57 |
| 12 | recocido | — | 5 | 6 | 7 [6] | 7 [6] | 0,083 | 1 | 0,50 | 0,40 |
| 16 | recocido | — | 6 | 7 | 10 [6] | 10 [6] | 0,125 | 2 | 0,75 | 0,54 |
| 20 | recocido | — | 8 | 9 | 12 [8] | 12 [8] | 0,100 | 2 | 0,80 | 0,53 |
| 24 | recocido | — | 9 | 10 | 15 [10] | 15 [10] | 0,125 | 3 | 1,25 | 0,79 |

Para n ≤ 7 los valores exactos son `h₁` = 3, 4, 4, 5 (n = 4..7), `Fmin` = 3, 3, 3, 4.

**Qué está certificado y qué es cota de búsqueda.**
- n ≤ 11: todo exacto (barrido de los `2^n` subconjuntos sobre todas las clases de isomorfismo).
- n ≥ 12: cada entrada es un **testigo**: un grafo concreto de spread 2 con `h₁` y `F` exactos por B&B
  (`D2_lib.jl`) y **certificados por CP-SAT en modo decisión** (SAT en k, UNSAT en k+1 para todo grado base;
  `datos/cert.csv`: 7/7 instancias coinciden con el B&B, ninguna descartada). Lo que **no** está certificado es
  la minimalidad sobre grafos: el mínimo verdadero es ≤ la entrada. Lo mismo para `Fmin` a n ≥ 12.
- La dirección es la correcta para lo que se afirma (un testigo alcanza para acotar un mínimo por arriba),
  pero **«despegado» necesitaría cotas inferiores**, que a n ≥ 12 no hay.

### Curva (iii): mínimo de h₁ como función de la cota de F

Exhaustivo (exacto, acumulado `F ≤ c`):

| n | c = 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|
| 8 | 6 | 6 | 6 | 6 | | | |
| 9 | 6 | 6 | 6 | 6 | 6 | | |
| 10 | 7 | 7 | 6 | 6 | 6 | 6 | |
| 11 | — | 7 | 7 | 7 | 7 | 7 | 7 |

Recocido (testigos, acumulado; entre paréntesis `(h₁/n − ½)·c`):

- n = 12: `F ≤ 5`: 8 (0,83); `F ≤ 6`: 7 (0,50); `F ≤ 7`: 7.
- n = 16: `F ≤ 6`: 10 (0,75); `F ≤ 7`: 10; `F ≤ 8`: 10.
- n = 20: `F ≤ 8`: 12 (0,80); `F ≤ 9`: 12; `F ≤ 10`: 12; `F ≤ 11`: 12.
- n = 24: `F ≤ 9`: 19 (**cota de búsqueda floja**, ver §4); `F ≤ 10`: 15 (1,25); `F ≤ 11`, `12`, `13`: 15.

**La curva es plana**: bajar la cota de F desde «libre» hasta `Fmin + 1` no sube `h₁`; hasta `Fmin` lo sube a
lo sumo 1 vértice donde la búsqueda funciona (n = 10 exacto, n = 12). A n = 16 y 20 ni eso.

## 2. Veredicto del criterio (fijado antes de medir)

- **(ii) «despegado» = `h₁/n − ½ ≥ 0,05` estable en n.** A la letra se cumple: 0,083–0,25 en todo n = 8..24.
- **Pero el control de poder (i) falla en el mismo sentido**: sin restricción de F el mínimo también queda en
  0,083–0,125 y no se acerca a ½. El instrumento no logra, a n ≤ 24, exhibir un host de spread 2 con retención
  cerca de ½ **ni siquiera con F libre**. Por lo tanto el despegue de (ii) **no separa** F chico de F libre y
  no es evidencia a favor de TC-2.
- **«Pegado» = `(h₁/n − ½)·n` acotado.** No se puede afirmar: `2(h₁ − n/2)` = 4, 3, 2, 3, 2, 4, 4, 6 a
  n = 8, 9, 10, 11, 12, 16, 20, 24. Los tres últimos puntos son compatibles con crecimiento lineal (≈ n/8) y con
  crecimiento lento; el rango no los separa (trampa del `m` chico: los tamaños que deciden son conjuntos de
  2–3 vértices borrados, ver §5.3).
- **Veredicto: NO DECIDE en n ≤ 24.** Lo que sí queda medido: **la restricción de F es inocua** para el mínimo
  de `h₁` en este rango (curva plana), y el producto `(h₁/n − ½)·F` no muestra la divergencia hacia F chico que
  predice TC-2 (0,83 → 0,50 a n = 12 al relajar F; 0,75 → 1,00 a n = 16; 0,80 → 1,10 a n = 20: sube con F, no
  baja). Un producto acotado sería el gadget que refuta **sólo si F fuera `O(ln n)`**, y acá F ≈ 0,4 n.

## 3. Controles de poder

| Control | Esperado | Medido |
|---|---|---|
| Dos generadores del exhaustivo (extensión filtrada vs. filtro de la lista completa, n ≤ 10) | mismo conteo | coincide en todo n; lista completa = A000088 |
| `h₁ ≥ n/2` en spread 2 | siempre | se cumple en los 17.367.155 grafos, n ≤ 11 (mínimo real `⌊n/2⌋+1` o más) |
| Partición en dos partes de spread ≤ 1 (`T_particion.jl`) | — | existe en **todos**, n ≤ 11; mejor balance mínimo 2, 2, 3, 3, 3, 3, 4, 4 |
| Recocido reencuentra el mínimo exhaustivo, n = 10 sin tope (aguja: 6 grafos de 440.376) | 6 | 6 en 8/8 semillas |
| Ídem n = 11 sin tope | 7 | 7 en 8/8 |
| Ídem n = 10 con `F ≤ 4` y `F ≤ 5` | 7, 7 | 7 en 8/8 y 8/8 |
| Ídem n = 11 con `F ≤ 5` (28 grafos) | 7 | 7 en 8/8 |
| Sólo-F reencuentra `Fmin` exacto, n = 10, 11 | 4, 5 | 4 y 5 en 8/8 |
| Sólo-F a otra densidad (p = 0,3; cubre 0,7 por complemento), n = 12, 16, 20 | mismo Fmin | 5, 6, 8 en 8/8 (igual que p = 0,5) |
| B&B contra CP-SAT (instrumento independiente) | coincidir | 7/7 en `h₁` y en `F` |
| Línea de base sin optimizar (ver abajo) | muy por encima del recocido | sí: 0,73–0,85 contra 0,58–0,63 |

**Líneas de base (24 muestras por n, sin optimizar).** `R` = G(n, ½) llevado a spread 2 (tres clases de grado);
`B` = dos clases `d = n/2 − 1` y `d + 2`, mitad y mitad, mezclado por 2-swaps.

| n | 12 | 16 | 20 | 24 | 28 | 32 |
|---|---|---|---|---|---|---|
| `R`: h₁ medio (mín) | 10,2 (9) | 13,3 (12) | 16,0 (14) | 19,3 (18) | 21,5 (20) | — |
| `R`: F medio (mín) | 7,1 (6) | 9,4 (8) | 11,1 (10) | 12,8 (12) | 14,1 (13) | — |
| `B`: h₁ medio (mín) | 9,4 (8) | 12,5 (11) | 15,5 (14) | 18,3 (17) | 21,0 (20) | 23,5 (22) |
| `B`: F medio (mín) | 6,7 (6) | 9,0 (8) | 10,7 (10) | 12,5 (10) | 14,3 (13) | 15,5 (14) |
| recocido: h₁ mín | 7 | 10 | 12 | 15 | — | — |

El host típico de spread 2 retiene ≈ 0,75 y tiene `F ≈ n/2`; el recocido baja 3–4 vértices por debajo del
mejor de 24 muestras. La retención típica de `B` baja despacio con n (0,785 → 0,735).

**Límite del control (i), declarado.** No encontré ninguna familia con retención que se acerque a ½ en el
rango computable. La candidata natural falló (§5.3). El control (i) queda **sin cumplir**: es la razón del
«no decide».

## 4. Qué corrió

| Corrida | Script | Alcance | Presupuesto |
|---|---|---|---|
| Exhaustivo | `T_exh.jl` | todas las clases de spread 2, n = 4..11 | exacto; n = 11 en 42 s con 8 hilos |
| Partición | `T_particion.jl` | ídem, n ≤ 11 | exacto |
| Sólo-F | `T_sa.jl F` | n = 12, 16, 20, 24 (8 semillas, p = 0,5); n = 12, 16, 20 (p = 0,3) | 300 pasos por arista |
| Sólo-F n = 28 | ídem | 8 semillas | **60 pasos por arista** (menor; declarado) |
| `h₁` sin tope | `T_sa.jl C` | n = 12, 16, 20 (8 semillas), n = 24 (6) | 2000 / 2000 / 2000 / 1200 pasos por arista |
| `h₁` con tope | `T_sa.jl H` | topes `Fmin`, `+1`, `+2`, `+3`, libre; mismas semillas y mismo arranque por semilla | ídem |
| Controles | `T_sa.jl` a n = 10, 11 | ver §3 | 2000 pasos por arista |
| Líneas de base | `T_sa.jl R`, `B` | 24 muestras por n | — |
| Familia unión | `T_union.jl` | t = 6..32 (n = 12..64), 12 muestras (4 en t = 30, 32) | exacto por componente |
| Certificación | `T_certifica.py` (copia de D2) | 7 testigos | 120 s por solve, 8 workers; ninguno agotó el límite |

Recocido: movimientos que conservan «spread = 2» como restricción dura (volteo de un par dentro de la ventana
de grados y 2-swap que conserva grados, mitad y mitad); energía `h₁ + 0,95·min(1, log₂(nopt)/12)`; el tope
de F es restricción dura mantenida incrementalmente; temperatura 0,4 → 0,03. Las variantes de tope se
aparean por semilla y parten del mismo grafo (el de F mínimo de la búsqueda sólo-F).

**Presupuesto.** n = 24 usó 1200 pasos por arista contra 2000 de los demás: no está normalizado. En n = 24
el valor 15 apareció tarde en todas las semillas (pasos 183.000–297.000 de 331.200), señal de que el
presupuesto es justo. A n = 20 el valor 12 salió en 1/8 semillas sin tope y 3/8 con tope 8.

**Cortado por cierre de ola (no es un valor).**
- **n = 24 con presupuesto ×5** (6000 pasos por arista, 4 semillas sin tope y 4 con tope 10): cortado al 30 %
  del recorrido. Mejor parcial 16 (con tope); **no mejora el 15** y no dice nada: a esa altura la temperatura
  todavía era alta. Logs: `logs/C_n24_x5.log`, `logs/H_n24_x5.log`.
- **`F ≤ 9` a n = 24** (tope = Fmin): el recocido queda congelado (casi todo movimiento viola el tope) y
  devuelve 19–20. Es cota de búsqueda floja, no un escalón de la curva.

**No corrido (declarado).**
- **n = 28**: sólo la búsqueda sólo-F (Fmin hallado **11** en 8/8 semillas, certificado en un testigo:
  SAT 11 + UNSAT 12). No hay minimización de `h₁`. El `h₁ = 20` que figura en `datos/tabla_T.md` para n = 28
  es el del grafo de F mínimo, **sin optimizar**: no es una entrada de la tabla clave.
- **n = 32**: nada, salvo la línea de base `B`.
- **Familia bicirculante** (`T_bicirc.jl`, escrito y sin correr): era el segundo intento de control (i).
- **n = 12 exhaustivo**: no entra con este instrumento (la clave canónica pasa de 64 bits y el volumen
  estimado es del orden de 10⁹ grafos de spread 2).

## 5. Estructura de los minimizadores y familias

Detalle por grafo en `datos/estructura_minimizadores.txt` y `datos/estructura_exhaustivo.txt`.

### 5.1 Qué son

| n | testigo | clases de grado (d, d+1, d+2) | grados | primo | mindist | ω, α | F | h₁ |
|---|---|---|---|---|---|---|---|---|
| 10 | exhaustivo, 6 grafos | (6,0,4), (4,0,6), (5,0,5) | 2..7 | no (gemelos) | 0 | — | 6 | 6 |
| 12 | recocido | (6,0,6) | 4..6 | no | 0 | 4, 4 | 6 | 7 |
| 16 | recocido, tope 6 | (5,2,9) | 5..7 | no (un par de gemelos) | 0 | 4, 6 | 6 | 10 |
| 16 | recocido, tope 7 | (6,2,8) | 5..7 | sí | 2 | 4, 5 | 7 | 10 |
| 16 | recocido, sin tope | (8,0,8) | 7..9 | sí | 2 | 5, 4 | 7–8 | 10 |
| 20 | recocido, tope 8 | (9,0,11) | 8..10 | sí | 2 | 5, 5 | 8 | 12 |
| 20 | recocido, sin tope | (10,0,10) | 8..10 | sí | 4 | 4, 5 | 10 | 12 |
| 24 | recocido, tope 10 | (10,2,12) | 10..12 | sí | 6 | 5, 6 | 10 | 15 |
| 24 | recocido, sin tope | (11,2,11) | 10..12 | sí | 4–5 | 5, 5 | 11–12 | 15 |

Respuestas al encargo:
- **Sustituciones:** no. A n = 20 y 24 todos los testigos mirados son primos y sin casi-gemelos (distancia
  mínima entre filas 2 a 6); a n = 16, cuatro de cinco (el de F = 6 tiene un par de gemelos: un módulo de
  tamaño 2, no una sustitución global). A n ≤ 12 aparecen pares de gemelos, pero a n = 11 hay minimizadores primos con mindist 2. Coherente con N1.
- **Casi-bipartitos:** no. Densidad ≈ ½, `ω` y `α` del orden de 4–5, conexos y con complemento conexo.
- **Dos clases de grado dominantes:** **sí, es el rasgo estable.** Clases `d` y `d+2` de tamaños iguales o
  casi, y la clase `d+1` vacía o con 2 vértices. La clase baja `A` es internamente más rala que la alta `B`
  (a n = 20: grados internos ≈ 3,4 en `A` y ≈ 5,5 en `B`, cruce ≈ 4,6 en cada sentido).
- Los `S` óptimos mezclan las dos clases y viven en un nivel de grado intermedio (p. ej. toma (4, 0, 8) con
  grados 6..7 a n = 20). Los regulares máximos también mezclan clases.
- **Dos clases al azar no alcanza:** la línea de base `B` (misma secuencia de grados, al azar) retiene ≈ 0,75.
  El recocido encuentra algo más fino que la secuencia de grados.

### 5.2 Familias explícitas

1. **Regular + 2-factor en la mitad** `H = R ∪ C`: `R` `d`-regular de orden n (`d ≈ n/2`), `C` un 2-factor
   sobre una mitad `B`, disjunto en aristas de `R`. Grados `d` en `A` y `d + 2` en `B`, sin clase intermedia.
   Los perfiles de bloques de los minimizadores de n = 16, 20 coinciden con este modelo (para `R` 8-regular
   al azar a n = 20: internos 3,8 / 5,8 y cruce 4,2, contra 3,4 / 5,5 / 4,6 medidos). **Sin fórmula de `h₁`
   ni de `F`**; es descripción de los testigos, no una familia evaluada.
2. **Bloque `I_t + C_t` con cruce regular** (`A` independiente, `B` un ciclo, cruce `x`-regular): es la
   forma exacta de los extremales de n = 8 (`x = 1, 2`; `h₁ = 6`, `F = 4`). `F ≥ t = n/2` siempre (`A` es
   independiente). Para `x = 1` (ciclo con colgantes) `h₁ ≥ 3n/4` por cuenta directa (todo `A` más un
   independiente del ciclo): la familia sólo puede servir con cruce denso, y ahí no tengo fórmula.
3. **Cúbico + colgantes** (uno de los 6 extremales de n = 10): `B` 3-regular de orden 6, cada vértice de `B`
   con un vecino en `A`, `|A| = 4` de grado 2. `h₁ = F = |B| = n/2 + 1`. Acá `h₁ = F` exacto: el mejor
   inducido de spread ≤ 1 es el propio regular. No escala (requiere `|B| ≈ n/2` y `F ≥ |B|`).

Ninguna de las tres tiene fórmula cerrada de `h₁` y `F` a la vez. La (2) y la (3) tienen `F ≥ n/2`.

### 5.3 Entierro: la unión `R ⊔ R'` no es control de poder a n ≤ 64

`U(t, d) = R ⊔ R'`, `R` `d`-regular y `R'` `(d+2)`-regular al azar de orden `t`, `d ≈ t/2 − 1`. Exacto:
`h₁ = max_c [g_c(R) + g_c(R')]` con `g_c` = mayor inducido con grados en `{c, c+1}`.

| n = 2t | 12–32 | 36 | 40 | 44 | 48 | 52 | 56 | 60 | 64 |
|---|---|---|---|---|---|---|---|---|---|
| min `h₁` (12 muestras; 4 en 60, 64) | n − 2 | 33 | 37 | 41 | 45 | 49 | 47 | 57 | 60 |

Retención ≥ 0,84 en todo el rango. El mecanismo: de `R'` alcanza con borrar 2–3 vértices para que todos los
demás pierdan 1 o 2 vecinos. La cuenta de primer momento (a densidad ½, un conjunto borrado de 3 vértices
sirve con probabilidad `(3/4)^{t−3}` y hay `C(t,3)` candidatos) dice que eso deja de pasar recién para
`t ≳ 40–50`: es **la trampa del `m` chico con el cruce derivado**, y está fuera de lo que se puede barrer.
La misma cuenta sugiere que el régimen asintótico de `h₁` en spread 2 denso no es visible a n ≤ 32.

## 6. Lectura para TC-2 y para Q

- **TC-2 no se refuta ni se apoya.** En el rango medible los hosts de spread 2 con F mínimo tienen `F ≈ 0,4 n`
  y `h₁ ≈ 0,6 n`, con o sin restricción de F. La hipótesis «F chico» de TC-2 (`F ≤ L ln m`) no se realiza a
  n ≤ 28: el propio spread 2 lo impide.
- **Lo nuevo y utilizable es el punto 6 del resumen**: `min F` sobre spread 2 es 4, 5, 5, 6, 8, 9, 11 a
  n = 10, 11, 12, 16, 20, 24, 28 (exacto los dos primeros; cota superior de búsqueda el resto, estable entre
  semillas y densidades), muy por encima de `f(n)`. Es el lado medido del endgame Q: los hosts de spread chico
  con F chico, si existen, no están a estos órdenes. ⚠ Para n ≥ 12 es cota superior de un mínimo: un
  buscador mejor sólo puede bajarla.
- **No hay gadget de spread 2 en el censo.** El producto `(h₁/n − ½)·F` de los minimizadores queda entre 0,5 y
  1,25, pero con F lineal; para refutar TC-2 haría falta ese producto acotado con `F = O(ln n)`.

## 7. Alcance y límites

- Rango: exacto hasta n = 11; testigos hasta n = 24. **Nada asintótico.** Trampa del `m` chico explícita en §5.3.
- A n ≥ 12 no hay cotas inferiores del mínimo de `h₁` ni de `F`: «despegado» no se puede certificar.
- El control de poder (i) del encargo (retención cerca de ½ con F libre) **no se cumplió**.
- Presupuesto no normalizado a n = 24 (1200 contra 2000 pasos por arista); la corrida ×5 se cortó.
- n = 28 y n = 32 sin minimización de `h₁`.
- «`h₁ ≥ n/2` siempre en spread 2» figura en el encargo como hecho conocido; en el repo lo probado es T3 de E2
  (con hipótesis sobre δ). Acá queda **medido** sin excepción hasta n = 11, junto con la partición en dos partes.
- No busqué en la literatura la partición en dos partes de spread ≤ 1 ni el mínimo de F en spread acotado.

## 8. Siguiente paso que propongo (uno)

Correr `T_bicirc.jl` y el recocido a n = 28, 32 con el presupuesto normalizado (2000 pasos por arista), para
decidir si `h₁ − n/2` sigue en ≈ n/8 o se estanca. Es lo único que mueve el veredicto de §2; requiere
unas horas de 8 hilos.

## 9. Archivos

- `T_exh.jl`, `T_particion.jl`, `censo_lib.jl` (copia de D): exhaustivo y partición.
- `T_sa.jl`, `D2_lib.jl` (copia de D2), `T_lanzar1.sh`, `T_lanzar2.sh`, `T_lanzar3.sh`, `T_espera3.sh`: recocido.
- `T_union.jl`, `T_bicirc.jl` (sin correr), `T_estructura.jl`, `T_tabla.py`, `T_certifica.py` (copia de D2).
- `datos/`: `exh_tabla_n*.csv` (n, dmin, F, h₁, cuenta), `exh_min_n*.csv` (minimizadores por F, en graph6),
  `tabla_T.md`, `cert_instancias.txt`, `cert.csv`, `estructura_*.txt`, `starts_n*.txt`.
- `logs/`: `C_n*.log`, `H_n*.log`, `F_*.log`, `ctl_*.log`, `base_R.log`, `base_B.log`, `union.log`,
  `particion.log`, `cert.log`. Cada línea `FIN`/`FONLY`/`ARCH` lleva el grafo en filas hexadecimales.
