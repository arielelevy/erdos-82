# Encargo 34 · Gate: el informe 04 (tamaños, `Tiny`, Part028–030 y el factorial)

**Plazo: 45 minutos.** Creá el informe a los 8 minutos y actualizalo cada tanto. Tanda 3 del enjambre, 24/12, objetivo `17442acd`.

**Tarea.** Revisión adversaria de `review/enjambre/04_tasa_piso_del_metodo.md`, de otro agente y de otro modelo. Se
etiqueta PROBADO en cuatro puntos que nadie revisó; hoy valen como PARCIAL. El informe 16 ya refutó la última fila
de su tabla (l. 103): eso no lo repitas.

**Leer.** El informe 04 entero y, en `~/howe82/Conjectures/Erdos/P82/`, las líneas que cita: `Part034:481`, `Part035:1775` y `1786`,
`Part028:1507` a `2137`, `Part029:430` a `890`, `Part030:61` a `660`.

**Decidir, punto por punto, rehaciendo la cuenta desde el Lean.**
1. `divisor = exp₂(Θ(C³log⁴C))` y `b ≥ exp(Θ(C³log⁴C))` (su §1).
2. El umbral de las condiciones `Tiny`: `L ≥ H^{2048}` salvo factores, o sea `n ≥ exp₃(Θ(C³log⁴C))` (su §2). Revisá
   cada exponente de `H` de su tabla contra la línea que cita.
3. Que Part028 a Part030 no tienen umbrales mayores que `exp₃` «para los `∀ᶠ` listados» (su §3): ¿la lista está
   completa? Contá con `grep`.
4. «El factorial no es necesario» (su §5), probado en papel: leé la prueba paso por paso y decí si cierra.

**Criterio.** Por punto: pasa, falla o no se pudo decidir. `ESTADO: PROBADO` si los cuatro pasan; `ESTADO: REFUTADO`
con el paso que falla; `ESTADO: PARCIAL` en otro caso.

**Salida.** `review/enjambre/34_gate_piso_del_metodo.md`.
