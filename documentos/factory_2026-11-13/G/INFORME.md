# Frente G (ola 4) — familias de spread chico, no sustituciones, con F sublineal

> **Gateado el 13/11 por GA** (`../GA/INFORME.md`; un agente). **Todos los números se reprodujeron**
> por fuerza bruta propia, incluidas las instancias de `m = 40` que acá figuran sin certificado CP-SAT,
> que quedaron exactas. **Grave:** la lectura de §3 está mal. Con `c ≈ 0,7` (McKay–Wormald), el primer
> momento muerde desde `m ≈ 20`, no en `m ≈ 30–60`, y predice los `F` de `G(m,½)`. La conclusión
> «no se separa de la referencia» sale reforzada. G1 hereda el grave de rango de (LOC) que
> GA marca en P. Menores: la pendiente de `ds2` por instancia es 0,81 (no decide), y `rm1` sólo
> queda definida por el código. El texto de abajo se conserva sin cambios.
>
> **Corregido el 10/12** (INFORME A §5.4 del objetivo del 13/11, después del gate G de un agente):
> G1 ya no es condicional a (LOC). Ver el recuadro de §3.

**Procedencia:** frente G de la ola 4 de la factory de #82, Claude Code (claude-opus-5-5), 13/11/2026.
**Etiquetas: Medido (sin gate) y Condicional.** Nada de esto es prueba de una cota superior de `F`
para todo `m`. #82, TC-2 y Q siguen abiertos. Criterio fijado antes de medir: `CRITERIO.md`.
Código, logs y datos: `codigo/factory_2026-11-13/G/`. Todo el cómputo corrió en la VM `erdos3`; en la PC
local sólo se editó texto (más una cuenta de pendientes de segundos sobre la tabla). Acceso a la VM: ver
`../S/INFORME.md`.

## 0. Resultado

1. Cinco familias definidas sin ambigüedad (§1). Las cuatro de spread ≤ 2 son **primas en todas las
   instancias**, así que no son sustituciones (N1).
2. **`F` certificado por CP-SAT en modo decisión hasta `m = 40`**, a cuatro órdenes (16, 24, 32, 40), 4
   instancias por orden; a `m = 48` hay certificados parciales (§2).
3. **Por el criterio prefijado, `ds1` (grados en {d, d+1}, spread 1) es candidata a «F sublineal»
   (Medido):** `F/m` = 0,59 → 0,56 → 0,50 → 0,45 y pendiente log-log 0,70 en `m = 16..40`. Lo mismo `rm1`
   (0,71) y `ds2` (spread 2, 0,77).
4. **Pero no se separa de la referencia.** `G(m,½)` da pendiente 0,76 y `F/m` **menor** en cada orden
   (0,50 → 0,40). A `m = 48` la familia de spread 1 tiene `F ≥ 20` (`ds1`) y `F ≥ 21` (`rm1`) por testigo,
   contra `F = 18` certificado en una instancia de `G(m,½)`. Las curvas todavía están en la zona donde el
   primer momento recién empieza a morder (§3): **la ley sublineal no se puede leer a estos órdenes**.
5. Asintóticamente: **Condicional** a la hipótesis (LOC) del frente P, `F ≤ m^{4/5+o(1)}` (o
   `m^{2/3+o(1)}` en la forma fuerte). No es teorema.
6. `pal1` (Paley menos un matching) **se descarta**: `F ≈ (q+1)/2`, lineal.
7. Segundo hito, sobre `ds2`: `h₁/m` = 0,81 / 0,75 / 0,80 / 0,70 / 0,67 a `m` = 16 / 24 / 32 / 40 / 48, y
   `(2h₁/m − 1)·F/ln m` = 2,0 / 1,9 / 2,7 / 2,0 (`m ≤ 40`).

## 1. Familias (definición sin ambigüedad)

Todas en `G_familias.jl`. La semilla del RNG propio de D2 (`XS`) es `100003·m + 17·s + hash(familia) mod 1000`,
con `s` = número de muestra.

| id | definición | spread | sustitución |
|---|---|---|---|
| `ds1` | uniforme (aprox.) entre los grafos con secuencia de grados `d` en una mitad al azar y `d+1` en la otra, `d = ⌊m/2⌋ − 1`; realización por Havel–Hakimi y `50·m²` 2-swaps | 1 | no (todas primas) |
| `rm1` | `d`-regular (`d = m/2`) por Havel–Hakimi + `50·m²` 2-swaps, menos un matching sobre una mitad al azar | 1 | no (todas primas) |
| `ds2` | como `ds1` con grados `d` y `d+2` (la forma de los minimizadores de T §5.1) | 2 | no (todas primas) |
| `pal1` | Paley(`q`), `q` primo ≡ 1 (mod 4), menos el matching `{2k, 2k+1}`, `k = 0..(q−1)/4 − 1` (determinística) | 1 | no (todas primas) |
| `gnp` | `G(m, ½)`: **referencia**, spread libre | `≈ √m` | no |

«Uniforme (aprox.)»: la cadena de 2-swaps conserva grados y es la usual para muestrear grafos con
secuencia dada; no se probó que `50·m²` pasos mezclen. Es una familia aleatoria bien definida (la
distribución de salida del procedimiento con esa semilla), y cada grafo medido está en
`codigo/factory_2026-11-13/G/datos/inst_*.txt`, en filas hexadecimales.

Cada instancia medida es **prima** (la clausura modular de todo par es V, chequeo `is_prime` de D2).

## 2. Tablas (lo certificado)

**Instrumentos.** (i) B&B exacto de D2 (`D2_lib.jl`, `win_max` con `D = 0` para `F` y `D = 1` para `h₁`).
(ii) CP-SAT en modo decisión (`T_certifica.py`, independiente del B&B: SAT en `k` con el testigo
reverificado y UNSAT en `k+1` para todo grado base; un UNKNOWN **descarta** el punto). Para `m ≥ 48` el B&B
superó el tope de nodos (descartado) y se usó CP-SAT solo, subiendo desde `0,35·m`.

### 2.1 `F` por familia y orden (4 instancias por orden; certificado = CP-SAT coincide con B&B)

| familia | m = 16 | m = 24 | m = 32 | m = 40 | m = 48 (parcial) |
|---|---|---|---|---|---|
| `ds1` | 9, 9, 13, 10 | 12, 13, 14, 14 | 16, 14, 16, 16 | 18, 18, 18*, 18 | s1: **F ≥ 20** (SAT 20; 21 cortado) |
| `rm1` | 9, 10, 9, 10 | 13, 13, 13, 14 | 16, 16, 16, 17 | 18†, 17†, 18, 18† | s1: **F ≥ 21** (SAT 21; 22 cortado) |
| `ds2` | 9, 8, 9, 9 | 12, 12, 13, 12 | 15, 15, 17, 16 | 17, 18, 20, 18 | s1: **F ≥ 20** (SAT 20; 21 cortado) |
| `gnp` | 6, 8, 8, 8 | 12, 11, 12, 11 | 14, 14, 14, 13 | 16, 16, 17, 16 | s1: **F = 18** (SAT 18 + UNSAT 19, 66 min); s2: **F ≥ 20** |

\* `ds1_m40_s3`: B&B = 18; CP-SAT **descartado** (SAT 18, UNSAT 19 sin decidir en 600 s). No entra en la
mediana certificada, que es 18 igual.
† `rm1_m40_s1`, `s2` y `s4`: B&B exacto (18, 17 y 18); el certificado CP-SAT quedó cortado por cierre de ola.
`rm1_m40_s3` certificado (18). El resto de `m ≤ 40`: certificado, coincide con el B&B en todas.

`pal1` (B&B exacto, sin certificado CP-SAT; Paley con `q = 53, 61` cortado):

| q | 13 | 17 | 29 | 37 | 41 |
|---|---|---|---|---|---|
| F | 7 | 11 | 14 | 19 | 20 |
| F/q | 0,54 | 0,65 | 0,48 | 0,51 | 0,49 |

### 2.2 Leyes de escalado (medianas, `m = 16..40`; mínimos cuadrados en log-log)

| familia | F/m a 16 / 24 / 32 / 40 | pendiente | criterio (CRITERIO.md) |
|---|---|---|---|
| `ds1` | 0,59 / 0,56 / 0,50 / 0,45 | **0,70** | candidata (≤ 0,80, `F/m` decreciente, 4 órdenes) |
| `rm1` | 0,59 / 0,54 / 0,50 / 0,45 | **0,71** | candidata (m = 40: 1 de 4 certificado por CP-SAT, 4 de 4 exactos por B&B) |
| `ds2` | 0,56 / 0,50 / 0,48 / 0,45 | **0,77** | candidata |
| `gnp` (referencia) | 0,50 / 0,48 / 0,44 / 0,40 | **0,76** | — |
| `pal1` | 0,54 / 0,65 / 0,48 / 0,51 / 0,49 | 0,85 | **rechazada** (`F/q` no decrece) |

Punto 4 del criterio (comparación con la referencia): **las tres candidatas quedan por encima de `G(m,½)`
en `F/m` en cada orden**, con pendiente parecida. A `m = 48` la diferencia se mantiene: `ds1 ≥ 0,42` y
`rm1 ≥ 0,44` contra `gnp = 0,375` (s1). Lo que se mide es la misma curva de `G(m,½)` corrida hacia arriba,
y nada que separe «spread 1» de «spread libre».

### 2.3 Segundo hito: `h₁` sobre `ds2` (spread 2)

| m | h₁ (4 instancias) | h₁/m (mediana) | (2h₁/m − 1)·F/ln m |
|---|---|---|---|
| 16 | 12, 13, 13, 13 | 0,81 | 2,03 |
| 24 | 18, 18, 18, 17 | 0,75 | 1,89 |
| 32 | 27, 25, 26, 24 | 0,80 | 2,66 |
| 40 | 28, 29, 28, 28 | 0,70 | 1,95 |
| 48 | 32 (s1, SAT 32 + UNSAT 33) | 0,67 | — (F de s1 sin cerrar) |

Todos los `h₁` están certificados por CP-SAT. Una familia aleatoria de spread 2 retiene 0,67–0,81: bastante
por encima de los minimizadores de búsqueda (S: 0,61–0,63) y en descenso lento. Es coherente con P9
(`h₁` sublineal sólo para `m` grande, condicional a (LOC)), sin decidir nada.

## 3. Lo que se puede afirmar y con qué etiqueta

> **G1 (corregido 10/12, Camino A; probado módulo gate de un agente).** En el modelo uniforme, `ds1` y
> `ds2` tienen `F ≤ m^{2/3+o(1)}` w.h.p. (Teorema A de `documentos/objetivo_2026-11-13/A/INFORME.md`,
> gate G del 10/12). `rm1` está cubierta sólo en el modelo emparejado (Corolario A-rm). `rm1` tal como se
> generó (`M` elegido dentro de `R`, tamaño no fijado, GA M6) no está cubierta (INFORME A §4). Las
> instancias medidas son aproximaciones por swaps del modelo uniforme: el teorema no habla de ellas a
> `m ≤ 48`. El G1 de abajo es el original.

**G1 (Condicional a (LOC) de P §5).** Con probabilidad `1 − o(1)`, `ds1` (y `ds2`, `rm1`) tiene
`F ≤ m^{4/5+o(1)}`; con la forma fuerte de (LOC), `F ≤ m^{2/3+o(1)}`. Prueba: es P10 del frente P (primer
momento sobre conjuntos de tamaño `k` con `spr ≤ 0`, que es más restrictivo que `spr ≤ 1`). (LOC) está
fuera del rango de McKay 2011 Thm 7 (`k = O(n^{1/2+ε})`). **No se usa como teorema.** Si vale, `ds1` es la
familia infinita de spread 1, no sustitución, con `F` sublineal que pide la ficha.

**G2 (Medido).** Las leyes de §2.2, con rango `m = 16..40` y el punto parcial de `m = 48`. Aplica la trampa
del `m` chico (octava vez en el repo): P §5 estima el cruce del primer momento para `h₁` recién en
`m ≈ 512`, y para `F` el cruce con `k = m/2` cae en `m ≈ 30–60` (cuenta de abajo), o sea en el borde
del rango medido.

*Cuenta.* En `G(k,½)` la probabilidad de ser regular es `≈ (c/k)^{k/2}` (AKS Lema 3.2, p. 9, citado en
P). Con `k = m/2`: `C(m, m/2)·(2c/m)^{m/4} ≈ 2^m (2c/m)^{m/4} < 1` sii `m > 32c`. Con `c` de orden 1–2, el
primer momento empieza a prohibir regulares de la mitad del orden alrededor de `m ≈ 30–60`: de ahí que a
`m ≤ 32` todas las familias, `G(m,½)` incluida, tengan `F ≈ m/2`.

**G3 (Medido, descarte).** `pal1` tiene `F ≈ (q+1)/2` en `q = 13..41`: la perturbación por un matching no
rompe los regulares grandes de Paley. Se descarta como candidata.

**Qué no se obtuvo.** La cota superior de `F` está en INFORME A (probada módulo gate de un agente, 10/12). Ninguna ley medida que separe
una familia de spread ≤ 2 de `G(m,½)`. Ninguna familia con `F = O(log m)`: todas tienen `F` polinomial, como
se espera (P10), así que ninguna es adversario de TC-2 ni de Q dentro de una clase `F ≤ L ln m`.

## 4. Falta para la próxima ronda

- **`m = 48`, 56 y 64 sin cerrar.** Los certificados de `m = 48` quedaron cortados por cierre de ola. Hay
  testigos SAT, que dan cotas inferiores: `ds1 ≥ 20`, `rm1 ≥ 21`, `ds2 ≥ 20`, `gnp(s2) ≥ 20`. Hay una UNSAT
  sólo en `gnp(s1)`, con `F = 18`. Una decisión UNSAT a `m = 48` tarda hasta 66 min con 4 workers. `m = 56`
  y 64 no se corrieron. **Son cortes, no valores.**
- Certificar por CP-SAT `rm1_m40_s1`, `s2` y `s4` (B&B exacto ya disponible), `ds1_m40_s3` (con más
  tiempo que 600 s) y Paley a `q ≤ 41`.
- El instrumento limita: el B&B no pasa de `m = 40` en grafos casi regulares densos, y CP-SAT tarda
  horas a `m = 48`. Para ver la ley hacen falta `m ≈ 64–128` con otra estrategia. Por ejemplo, cotas
  superiores de `F` por conteo de primer momento **exacto** sobre la instancia, en vez de resolverla.
- (LOC) es el insumo que convierte G1 en teorema: es el blanco de prueba natural para el frente P.

## 5. Archivos (`codigo/factory_2026-11-13/G/`)

- `G_familias.jl` (generador y B&B), `D2_lib.jl` (copia), `T_certifica.py` (copia de T/D2. Cambios: si no
  hay valor de Julia, el ascenso arranca en `0,35·m`; imprime cada decisión en stderr. El predicado es el
  mismo).
- `G_lanzar1.sh`: tanda 1, B&B de `m = 16..64`; detenida a las 16:28 UTC porque `m ≥ 48` no termina.
  `G_lanzar2.sh`: tanda 2, B&B de `rm1` y `pal1` más CP-SAT de las grandes. `G_certificar.sh`: certificación
  de lo chico. `G_cert_grande.sh`: reinicio de las grandes ordenadas por `m`.
- `logs/`: `ds1.log`, `rm1.log`, `ds2.log`, `gnp.log`, `pal1.log` y `grande_*.log` (líneas `INST` con el
  grafo); `cert_*.log` (cada decisión con su tiempo); `tanda*_pid.txt` (PIDs, detenciones y corte).
- `datos/`: `inst_*.txt` (instancias) y `cert_*.csv` (certificados).
- Procesos en la VM: todos detenidos a las 18:53 UTC del 13/11 y verificados con `ps`. La VM no se
  desalocó: la desaloca la coordinadora.
