# Encargo 15 · Gate: el testigo logarítmico de `choose_sparse` (frente 02) y su cadena

**Plazo: 60 minutos.** Creá el informe a los 10 minutos y actualizalo. Segunda tanda del enjambre, 24/12.

**Tarea.** Revisión adversaria de `review/enjambre/_gate_lean/Sparse02.lean` (47 líneas, de otro agente y de otro
modelo) y de lo que el informe `review/enjambre/02_tasa_choose_width.md` concluye de él. El 24/12 compiló en esta VM
con los tres axiomas habituales. El lema es corto; lo que hay que decidir es si **sirve para lo que dice**.

**Leer.** El archivo, el informe 02 y, en `~/howe82/Conjectures/Erdos/P82/`, `Part009` desde `choose_sparse` hasta
el final de `choose_width`, más todo lugar donde aparezca el `α` que `choose_sparse` entrega (seguilo con `grep`
hasta `Part008`, `tilt_window`).

**Decidir.**
1. Si `choose_sparse_log` tiene el mismo enunciado que `choose_sparse` salvo el testigo, y qué dice `weight_forced`.
2. Si aguas abajo se usa **sólo** la existencia de `α`, o también su valor o su relación con `d`, `A` o `δ`. Si
   algún lema usa el valor, el recorte no vale tal como está: decí cuál.
3. Si la cantidad que entra en `tilt_window` es `exp(2δ/α)` y si con el `α` nuevo queda `(1+4000A/δ)^{40000}`.
   Rehacé la cuenta y seguí la altura de torre de cada cantidad desde ahí hasta el umbral en `n`.
4. Si el informe 02 cuenta bien el segundo cuello (`prior_density`, `Part013:235`) después del recorte.
5. Intentalo en Lean: en `review/enjambre/_gate15/`, un archivo que importe `Part036`, repita `choose_width` con
   `choose_sparse_log` en lugar de `choose_sparse` y llegue lo más lejos que puedas hacia el teorema final. Compilá
   con `bash review/factory/enjambre-vm-2026-12-23/lean_suelto.sh <archivo>`. Si un lema intermedio no se puede
   reusar porque fija el testigo viejo, ése es el hallazgo.

**Criterio.** Por punto: pasa, falla o no se pudo decidir. `ESTADO: PROBADO` sólo si el recorte llega compilado
hasta el teorema final; `ESTADO: PARCIAL` si llega hasta un lema intermedio (decí cuál); `ESTADO: REFUTADO` si aguas
abajo se usa el valor de `α`.

**Salida.** `review/enjambre/15_gate_lean_choose_sparse.md`.
