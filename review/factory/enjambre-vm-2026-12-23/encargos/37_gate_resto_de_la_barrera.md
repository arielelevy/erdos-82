# Encargo 37 · Gate: lo que el gate 17 no revisó del informe 05 (R1, R2, D1, T5 y §4–§5)

**Plazo: 45 minutos.** Creá el informe a los 8 minutos y actualizalo cada tanto. Tanda 3 del enjambre, 24/12, objetivo `17442acd`.

**Tarea.** Revisión adversaria de las partes de `review/enjambre/05_potencia_barrera_del_metodo.md` que
`review/enjambre/17_gate_barrera_cuadratica.md` declara no haber revisado. Sos de otro modelo que el autor de 05.

**Leer.** El informe 05 (§3.3, §3.5, §4 y §5) y el 17 entero, para no repetirlo. En `~/howe82/Conjectures/Erdos/P82/`: `solid_bound`,
`Part030:334` (`Pretrial`), `Part028` (`errors`, `error`) y `Part029:828` (`messages`).

**Decidir.**
1. R1 y R2: «ninguna derivación de riqueza que use la hipótesis sólo a través de conjuntos homogéneos puede dar
   `ρ ≥ 8L/(g−2)`», con testigo `G(n,p)`. Enunciado preciso, y si el testigo sirve.
2. T5: «todo `Pretrial` cumple `k < (L/15000)^{64/63}`». El 17 dice que la aritmética pasa: revisá las hipótesis,
   no la aritmética.
3. D1, que 05 da como PARCIAL: qué falta.
4. §4 y §5 de 05 a la luz del 17: el 17 muestra que `Ready ∧ CanCorrect` admite `|X|` arbitrario con `|S|`
   constante. ¿Qué queda en pie de la conclusión «hace falta otra arquitectura»?
5. Los lemas en Lean propios del 17 (`avg_deficit_le_sum`, `product_bound`, `no_bound`): si su carpeta de trabajo
   está en `review/enjambre/`, recompilalos con `bash review/factory/enjambre-vm-2026-12-23/lean_suelto.sh <archivo>` y decí si los enunciados dicen lo que el 17 afirma.

**Criterio.** Por punto: pasa, falla o no se pudo decidir. `ESTADO: PROBADO` si pasan; `ESTADO: REFUTADO` con el
paso que falla; `ESTADO: PARCIAL` en otro caso.

**Salida.** `review/enjambre/37_gate_resto_de_la_barrera.md`.
