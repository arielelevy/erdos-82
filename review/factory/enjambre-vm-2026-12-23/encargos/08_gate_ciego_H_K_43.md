# Encargo 08 · Gate a ciegas: hipótesis 4.1, LLT de una copia e hipótesis 4.3

**Tarea.** Revisión adversaria de tres notas. Es el mismo trabajo que los encargos 1 y 2 de
`review/factory/nube-encargos-2026-12-23.md`: leé sus secciones «Reglas comunes», «Encargo 1» y «Encargo 2» y seguí
sus listas «Leer» y «Decidir» al pie de la letra.

**Lectura ciega, más estricta que la de aquel archivo.** No abras `review/nube/`, ningún `GATE*.md`, ningún
`gate_*.py` ni la sección de gates de ningún informe. `AGENTS.md`, `MAPA.md` y varias cabeceras dicen «pasa» o
«PROBADO»: es lo que vas a poner a prueba. De `AGENTS.md` leé sólo las reglas de trabajo, no la cabecera. Si viste
algún veredicto antes de terminar, declaralo.

**Qué cambia respecto de aquel archivo.**
- Un solo informe para los dos encargos, con una sección por cada uno.
- No hay rama ni git: la entrega es el archivo de abajo.
- Buscá en especial: uniformidad de las constantes en `I`, `p` y `d`; el rango de las probabilidades tras cada
  inclinación; el sentido de la concavidad en el cociente de determinantes; y si el enunciado final de 4.3 cubre lo
  que la v2 del paper pide o algo más débil.

**Criterio.** Por paso: pasa, falla o no se pudo decidir, con el motivo. Última línea: `ESTADO: PROBADO` si todo pasa,
`ESTADO: REFUTADO` con el primer paso que falla, o `ESTADO: PARCIAL` si algo no se pudo decidir.

**Salida.** `review/enjambre/08_gate_ciego_H_K_43.md`.
