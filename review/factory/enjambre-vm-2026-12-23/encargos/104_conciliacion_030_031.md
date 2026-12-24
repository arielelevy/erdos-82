# Encargo 104 · Conciliar las dos tablas de umbrales de Part030 y Part031

**Plazo: 30 minutos; el proceso se corta solo a las 13:34 UTC.** Creá el informe a los 5 minutos y actualizalo cada tanto. Tandas 5 a 8 del enjambre, 24/12, objetivo `17442acd`. En `review/enjambre/` de tu carpeta están los informes que otros frentes ya habían entregado cuando arrancaste; puede faltar alguno.

**Tarea.** En `review/enjambre/` están las dos tablas de ese rango: `30_umbrales_030_031_a.md` y
`31_umbrales_030_031_b.md`, de dos modelos que no se vieron. Si falta una, decilo y trabajá con la otra.
1. Cuántas filas trae cada una y si coinciden con `grep -c "∀ᶠ"` en `~/howe82/Conjectures/Erdos/P82/`.
2. Fila por fila, las discrepancias de altura. Para cada una, leé el Lean y decidí, con la cuenta escrita.
3. Las filas SIN DECIDIR de cualquiera de las dos: decidilas leyendo la prueba.
4. La tabla única del rango: archivo, línea, lema, altura acordada, y quién decidió (los dos, o vos).
Primero la lista de filas `> exp₄` y de las que sigan SIN DECIDIR.

**Criterio.** `ESTADO: REFUTADO` si alguna fila en el camino a `target` supera `exp₄`; `ESTADO: PROBADO` si todas las filas del rango tienen altura acordada por dos lectores o decidida por vos con la cuenta, y ninguna supera `exp₄`; `ESTADO: PARCIAL` si quedan filas sin decidir.

**Salida.** `review/enjambre/104_conciliacion_030_031.md`.
