# Encargo 45 · Conciliar las catorce tablas de umbrales y decidir

**Plazo: 45 minutos.** Creá el informe a los 8 minutos y actualizalo cada tanto. Tanda 4 del enjambre, 24/12, objetivo `17442acd`.

**Tarea.** En `review/enjambre/` hay catorce tablas, `20_…` a `33_…`: los 249 `∀ᶠ` de la prueba de Howe y otros,
en siete rangos, cada rango leído por dos agentes de modelos distintos (lectores `a` y `b`). Conciliá.

**Hacer.**
1. Por rango: cuántas filas trae cada lector y si coinciden con `grep -c "∀ᶠ"` en `~/howe82/Conjectures/Erdos/P82/`.
2. Fila por fila, las discrepancias de altura entre los dos lectores. Para cada una, leé el Lean y decidí.
3. La lista final de filas `> exp₄` y de filas SIN DECIDIR por los dos. Decidí las que puedas.
4. El veredicto: ¿algún `∀ᶠ` en el camino a `target` pide `n` por encima de `exp₄`, con los recortes de 02 y 03?
5. La tabla única, de 249 filas, en `review/enjambre/M_umbrales.md`: archivo, línea, lema, altura acordada y quién
   la decidió (los dos lectores, o vos).

**Criterio.** `ESTADO: REFUTADO` si alguna fila en el camino al teorema supera `exp₄`; `ESTADO: PROBADO` si las 249
filas tienen altura acordada por dos lectores o decidida por vos con la cuenta escrita, y ninguna supera `exp₄`;
`ESTADO: PARCIAL` si quedan filas sin decidir, diciendo cuáles.

**Salida.** `review/enjambre/45_conciliacion_de_umbrales.md` y `review/enjambre/M_umbrales.md`.
