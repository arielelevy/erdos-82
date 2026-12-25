# Objetivo `17442acd`, ola 1, encargo A · contraste de la ficha y gate del veredicto

25/12/2026. Frente A (Claude Sonnet 5.6). Sólo lectura, por orden de la coordinadora. **No prendí `erdos4`, no compilé,
no lancé ningún enjambre ni subagente y no escribí git.** No participé en las tandas 3 a 8.

## Resultado

- **Gate del veredicto de la línea 1: pasa como lectura** (`review/enjambre/170_gate_veredicto_linea_1.md`). Con los
  recortes 02 y 03 no encontré ninguna altura sobre `exp₄`. La tasa con `log₄` **no es teorema**.
- **Las 249 filas están en las dos lecturas.** Los 14 informes 20 a 33 cubren, por lector, 249 de 249 líneas con `∀ᶠ`.
- **04, 05 (resto), 06 y 07 tienen gate de otro modelo** (34, 37, 35, 36). 04 y 05 siguen PARCIAL.
- Las frases viejas de `MAPA.md`, `LEEME.md` y `AGENTS.md` ya las corrigió la coordinadora.
- **Falta anotar el gate 170** en `TANDAS_3_A_8.md` («Línea 1»). No lo edité.

## Qué hizo el gate 170

- Cotejó los 38 sha256 del Lean: 0 fallas.
- Rehízo las alturas de las 19 filas `exp₄`: coincide en las 19.
- Las cinco filas del camino original: propias `exp₄` (1931 es una hipótesis), como dice 102. Con 03 están fuera
  del camino.
- `local_splits`: ≤ `exp₃`. Es una cota; no leí cada lema auxiliar de `Part028`–`Part033`.
- Muestra de 28 filas, con regla escrita antes: ninguna altura subestimada.
- `∀ᶠ` de `Flat03.lean` (tres, ≤ `exp₃`) y de `Sparse02.lean` (ninguno): no superan `exp₄`.
- **No fue ciego:** ya había leído 45, 116, `M_umbrales.md` y el §2.5 de 102.

## Cómo se contó

Copia local del Lean: `.temp/A/p82/P82/` (sin rastrear). Con un script propio,
`review/factory/17442acd12fd-ola-1-a-cuenta.py` (no el de 45), casé cada fila de cada tabla con una línea real: 36, 39,
37, 36, 39, 28 y 34 por rango, iguales en los dos lectores.

## Qué queda sin decidir

| Qué | Dónde | Situación |
|---|---|---|
| Tres `.exists` sin cota en el término compilado | Part035:1733–1734, 1753, 1846–1847 | 47. La altura usa el testigo mínimo: es convención |
| `log d_q ≍ q³ log C` y el borrado exacto | informe 04, §1 y §5 | el gate 34 no los decide |
| Suficiencia en D1 | informe 05 | abierta según 37 |
| Valor exacto de la altura de `local_splits` | Part014:1147–1154 | cota ≤ `exp₃` (170) |
| `1/ξ` polinomial: 40 contra 65 | informes 40 y 65 | sin cotejar |

## Ceguera y cruce

- **Lectores 20 a 33:** `a` es Fable 5.2 y `b` Opus 5.6 (`enjambre.sh`). Ninguno declara haber abierto la tabla del
  otro. No todos declaran lo contrario. No son ciegos al informe 16.
- **Conciliaciones:** todas sin gate. 99, 101, 103 y 105 declaran no haber sido ciegas. 102 sabía de 45.
- **Gate 48:** no ciego, declarado por él.
- **Gates 34 a 37:** de un modelo distinto del autor, no ciegos. 37 es del mismo modelo que el gate 17.
- **Gate 170:** modelo distinto de los dos lectores, no ciego.

## Contra la ficha

| Logro o criterio | Estado |
|---|---|
| 249 filas con cota, archivo y línea, dos modelos por separado | hecho |
| Discrepancias resueltas o marcadas | hecho (45, 99 a 105; las cinco, revisadas en 170) |
| Informe dice si algún umbral supera `exp₄` | hecho: ninguno, como lectura |
| Gate del veredicto por quien no participó | hecho: 170, pasa como lectura |
| 04 y 05 con gate | hecho: 34 y 37 |
| 06 y 07 con gate | hecho: 35 y 36 |
| Estado en un solo lugar, `MAPA.md` y `AGENTS.md` al día | hecho salvo anotar 170 |
| VM, enjambre, commits | VM y enjambre ya hechos el 24 y 25/12; el commit es de la coordinadora |

El logro 1 se cumple en este sentido: se sabe que ningún umbral leído supera `exp₄`, y que la tasa con `log₄` **no**
es teorema.

## Ideas

- Riesgo: el plan de Factory salió del 24/12 y pidió trabajo ya hecho; conviene contrastarlo con `LEEME.md` al armar la ola.

PRUEBA: python review/factory/17442acd12fd-ola-1-a-cuenta.py
OK: lectores a y b 249 de 249, gates 34 a 37 y 170 presentes, sin frases viejas, salida 0
FALLA: review/factory/17442acd12fd-ola-1-a-cuenta.py | una tabla de 20 a 33 o M_umbrales.md pierde una fila o una altura, falta un gate, o vuelve una frase vieja a MAPA.md o AGENTS.md
LOGRO: 1 | python review/factory/17442acd12fd-ola-1-a-cuenta.py
LOGRO: 2 | python review/factory/17442acd12fd-ola-1-a-cuenta.py
LOGRO: 3 | python review/factory/17442acd12fd-ola-1-a-cuenta.py
LOGRO: 4 | python review/factory/17442acd12fd-ola-1-a-cuenta.py
ARCHIVO: review/factory/17442acd12fd-ola-1-a.md
ARCHIVO: review/factory/17442acd12fd-ola-1-a-cuenta.py
ARCHIVO: review/enjambre/170_gate_veredicto_linea_1.md
RESUMEN: gate 170 del veredicto de la línea 1: pasa como lectura, ninguna altura sobre exp₄ (no es teorema); 249/249 filas en las dos lecturas; gates 34 a 37 hechos; falta anotar 170 en TANDAS_3_A_8.md.

ESTADO: gate 170 hecho y contraste de la ficha listo para integrar
