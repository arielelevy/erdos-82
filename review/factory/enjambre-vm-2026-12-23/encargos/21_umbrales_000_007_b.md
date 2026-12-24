# Encargo 21 · Tabla de umbrales: Part000 a Part007 (lector b)

**Plazo: 45 minutos.** Creá el informe a los 8 minutos y actualizalo cada tanto. Tanda 3 del enjambre, 24/12, objetivo `17442acd`.

**Para qué.** Con los recortes de los informes 02 y 03 (cada uno con gate de un agente), la lectura candidata es
`F(n) ≥ c·log n·(log₄ n)^{1/5}/(log₅ n)^{6/5}`. Para que deje de ser lectura hay que decidir que **ningún** `∀ᶠ` de la
prueba de Howe y otros pide `n` por encima de `exp₄`. Son 249 en todo el proyecto; a vos te toca un rango. Otro agente,
de otro modelo, lee el mismo rango sin ver tu tabla: después se comparan fila por fila.

**Leer primero.** `review/enjambre/16_umbral_con_los_dos_recortes.md`, §1 y su notación: `X := C⁵log⁶C`, «altura `k`»
quiere decir `exp_k(O(X))`, y la altura de cada parámetro (`1/ξ`, `m`, `1/δ`, `g`, `T`, `1/η`, `1/ρ`, `u`, `b`, `d`)
con los dos recortes aplicados. No abras ningún otro informe `2x_…` o `3x_…` de `review/enjambre/`.

**Tu rango.** En `~/howe82/Conjectures/Erdos/P82/`: Part000 a Part007. Cantidad esperada de líneas con `∀ᶠ` por archivo: 6, 4, 3, 18, 4, 0, 0 y 1: 36 en total.
Contalas vos con `grep -c "∀ᶠ"` y decí si coincide.

**Tarea.** Una fila por cada aparición de `∀ᶠ` de tu rango, sin saltear ninguna:
1. Archivo y línea; nombre del lema o definición donde está.
2. Sobre qué variable corre el filtro y qué es en términos de `n` (`n`, `L = log n`, `x = log log n`, un `k`, otra).
3. La condición que el enunciado garantiza «para todo valor grande», escrita en una línea.
4. De qué parámetros depende el umbral y con qué altura (según la tabla del informe 16). Si depende de un parámetro
   que esa tabla no trae, decí cuál y seguilo hasta donde se elige.
5. Si es **primitivo** (sale de una cuenta asintótica con condición explícita) o **derivado** (intersección de
   otros `∀ᶠ`: nombralos).
6. La altura del umbral **en `n`**: `≤ exp₂`, `exp₃`, `exp₄`, `> exp₄`, «no es un umbral en `n`» o SIN DECIDIR, con el
   motivo en una frase. Para decidir un primitivo hay que leer su prueba, no sólo el enunciado.
7. Si está en el camino al teorema final (`target`), cuando se pueda ver con `grep` de quién lo usa.

**Primero lo malo.** Antes de la tabla, la lista de filas `> exp₄` y de filas SIN DECIDIR. Si una fila supera `exp₄`,
mostrá la cuenta completa: es la que refuta la lectura.

**Criterio.** `ESTADO: REFUTADO` si alguna fila en el camino al teorema final supera `exp₄`, con la línea;
`ESTADO: PARCIAL` en otro caso, diciendo cuántas filas hay, cuántas quedaron en `exp₄` y cuántas SIN DECIDIR.
Una tabla de lectura no llega a PROBADO.

**Salida.** `review/enjambre/21_umbrales_000_007_b.md`.
