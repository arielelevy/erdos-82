# Encargo 41 · Hacia `F(n) ≥ n^c` desde adentro: ¿qué certifica el banco exacto?

**Plazo: 45 minutos.** Creá el informe a los 8 minutos y actualizalo cada tanto. Tanda 3 del enjambre, 24/12, objetivo `17442acd`.

**Tarea.** El gate `review/enjambre/17_gate_barrera_cuadratica.md` mostró que la barrera `O(log² n)` del informe 05
vale sólo para la interfaz `HasSample`: con el mismo banco de trazas exactas, `Ready ∧ CanCorrect` admite `|X|`
arbitrario con `|S|` constante (`no_bound`). O sea que la arquitectura de Howe y otros **no tiene probado un techo**.
Tu trabajo es proponer una ruta concreta para que certifique un regular inducido de orden `(log n)^{1+c}` primero,
y `n^c` después, o encontrar el techo de verdad.

**Leer.** Los informes 05 y 17; `review/2026-12-23/` (la explicación de la prueba, informes A a L); y `MAPA.md`,
`historia/PARA_EL_QUE_SIGA_archivo_2026-10-08.md` y `review/enjambre/06_…` para no repetir un camino enterrado.

**Entregar.**
1. Un enunciado preciso de **un** lema nuevo que, sumado a la prueba formal, daría `F(n) ≥ (log n)^{1+c}` para algún
   `c > 0` explícito. Con todos los cuantificadores.
2. La prueba, o el primer paso que no sabés hacer, escrito como sublema.
3. Qué haría falta para `n^c` por el mismo camino, y dónde se rompe.
4. Un control: un caso chico o una cuenta de primer momento que el lema tendría que cumplir, hecha.
Otro agente va a intentar refutar tu informe apenas lo entregues: dejá cada afirmación en forma refutable.

**Criterio.** `ESTADO: PROBADO` sólo si el lema del punto 1 queda probado; `ESTADO: PARCIAL` con el sublema que
falta; `ESTADO: CORTADO` si encontrás el techo, con su prueba.

**Salida.** `review/enjambre/41_potencia_dentro_de_la_arquitectura.md`.
