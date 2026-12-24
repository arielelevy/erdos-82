# Encargo 17 · Gate: la barrera `O(log² n)` del método (frente 05)

**Plazo: 60 minutos.** Creá el informe a los 10 minutos y actualizalo. Segunda tanda del enjambre, 24/12.

**Tarea.** Revisión adversaria de `review/enjambre/05_potencia_barrera_del_metodo.md` (de otro agente y de otro
modelo). Afirma, como PROBADO, que la arquitectura de la prueba de Howe y otros (muestra, emisores y banco de trazas
exactas) no certifica más de `O(log² n)` vértices. Si es cierto, cierra la vía de «mejorar la prueba hasta `n^c`».

**Leer.** El informe 05 entero. En `~/howe82/Conjectures/Erdos/P82/`: `Part000:420–445` y `598–660`,
`Part001:385–410`, y la prueba de `Moment.choose` (el informe dice que no la leyó).

**Decidir.**
1. El enunciado exacto de la barrera: qué se supone de «el método» y qué se concluye. ¿Es un teorema sobre una clase
   de argumentos bien definida, o una observación sobre esta prueba?
2. Si cada una de las barreras del informe se sigue de las líneas de Lean que cita. Leelas vos.
3. Si `|X| ≤ |Y|²` en `Moment.choose` es indispensable o un artefacto de esa prueba. Si es un artefacto, la barrera
   cuadrática cae: decí qué quedaría.
4. Un contraejemplo, si lo hay: una variante de la misma arquitectura que certifique más de `log² n` vértices.
5. Si la etiqueta PROBADO se sostiene o hay que bajarla, y a qué.

**Criterio.** `ESTADO: PROBADO` sólo si el enunciado del punto 1 queda preciso y los puntos 2 y 3 pasan;
`ESTADO: REFUTADO` con el paso que falla; `ESTADO: PARCIAL` en otro caso.

**Salida.** `review/enjambre/17_gate_barrera_cuadratica.md`.
