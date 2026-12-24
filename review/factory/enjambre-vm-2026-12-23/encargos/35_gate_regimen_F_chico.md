# Encargo 35 · Gate: el informe 06 (qué sobrevive bajo `F(G) < n^c`)

**Plazo: 45 minutos.** Creá el informe a los 8 minutos y actualizalo cada tanto. Tanda 3 del enjambre, 24/12, objetivo `17442acd`.

**Tarea.** Revisión adversaria de `review/enjambre/06_potencia_estructura_bajo_F_chico.md`, de otro agente y de otro
modelo. Tiene una docena de afirmaciones etiquetadas PROBADO (§1.1 a §1.8, §2.1, §3, §5.2) sin revisar.

**Leer.** El informe 06 entero y lo que cite del repo (`MAPA.md`, las notas de B₂, E₁, (P), R y V en
`review/2026-12-14/caminos/` y `review/2026-12-23/ramas_RV/`). No abras ningún `GATE*.md`.

**Decidir.**
1. Cada afirmación PROBADO: enunciado con cuantificadores, y si la prueba escrita cierra. Rehacé las cuentas de
   §1.2 (densidad por Turán), §1.4 (inducidos sin `P₃`), §1.5 (ancho modular) y §2.1 (B₂ simétrico).
2. §1.6, «lo que `H(c)` no obliga cuando `c > c*`»: ¿los testigos existen y están en la clase?
3. La tabla del resumen: «los corolarios de E₁, (P), R y V son falsos para todo `c > c*`». ¿Falsos, o vacíos?
4. §5.2, «`F(n) ≥ n^c` no se reduce a primos con lo que hay»: ¿es una barrera probada o una observación?
5. Un contraejemplo a cualquiera de ellas, si lo encontrás.

**Criterio.** Una fila por afirmación: pasa, falla o no se pudo decidir. `ESTADO: PROBADO` si todas pasan;
`ESTADO: REFUTADO` con la primera que falla; `ESTADO: PARCIAL` en otro caso.

**Salida.** `review/enjambre/35_gate_regimen_F_chico.md`.
