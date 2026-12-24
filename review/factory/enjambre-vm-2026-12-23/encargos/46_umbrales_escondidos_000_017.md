# Encargo 46 · Umbrales que no se escriben con `∀ᶠ`: Part000 a Part017

**Plazo: 30 minutos; el proceso se corta solo a las 13:34 UTC.** Creá el informe a los 5 minutos y actualizalo cada tanto. Tandas 5 a 8 del enjambre, 24/12, objetivo `17442acd`. En `review/enjambre/` de tu carpeta están los informes que otros frentes ya habían entregado cuando arrancaste; puede faltar alguno.

**Para qué.** La tabla de umbrales cuenta las 249 líneas con el símbolo `∀ᶠ`. Un umbral asintótico puede estar
escrito de otra forma y quedar afuera de esa cuenta.

**Tarea.** En `~/howe82/Conjectures/Erdos/P82/`, Part000 a Part017: buscá con `grep -n` cada aparición de `Filter.Eventually`, `Eventually`,
`eventually_`, `atTop`, `Tendsto`, `∃ N`, `∃ n₀`, `∀ n ≥`, `IsBigO`, `IsLittleO`, `=o[`, `=O[`, `filter_upwards` que
**no** esté en una línea con `∀ᶠ`. Para cada una: archivo, línea, lema, y si introduce un umbral nuevo en `n` (o en
`L = log n`) o sólo usa uno ya declarado con `∀ᶠ`. Para los que introducen umbral: la condición, de qué
parámetros depende y su altura con la notación de `review/enjambre/16_umbral_con_los_dos_recortes.md` §1.
Primero la lista de los que superan `exp₄` y de los SIN DECIDIR.

**Criterio.** `ESTADO: REFUTADO` si encontrás un umbral en el camino a `target` por encima de `exp₄`; `ESTADO: PARCIAL` en otro caso, con el conteo. Una tabla de lectura no llega a PROBADO.

**Salida.** `review/enjambre/46_umbrales_escondidos_000_017.md`.
