# Encargo 01 · Tasa: la ventana de inclinación (`CBS.tilt_window`)

**Pregunta.** ¿Se pueden cambiar las escalas de `CBS.tilt_window` para que la tolerancia de grados gane una potencia
de `L` y no sólo de `log L`? Hoy ese paso cuesta dos exponenciales de la torre `exp₇`.

**Leer.** `review/2026-12-23/L_tasa_umbrales.md` (fila 6 de la cadena y «Dónde se puede recortar», punto 1),
`L_contraste.md` y `GATE_L.md`. En el Lean: `Part008` cerca de la línea 1032 (`CBS.tilt_window`) y `Part003:619–622`
(tolerancia `AL/log⁸⁰(AL)` y emisores `L/log²⁴L`).

**Decidir.**
1. El enunciado exacto de lo que exige `tilt_window` y de dónde sale `(log L)^56 ≥ 6A/η`.
2. Qué lemas fijan la tolerancia y la cantidad de emisores, y cuál es el margen real de cada uno.
3. Si existe una elección con cociente `L^{−a}`, `a > 0`, compatible con el error `(log log n)^{−B}` de los bloques.
   Si existe, listá los lemas que cambian y qué umbral queda (`exp₆` o menos). Si no, da la obstrucción precisa.

**Criterio.** PROBADO si la elección nueva está escrita con todos los lemas afectados revisados; REFUTADO si hay una
obstrucción demostrada dentro de esta arquitectura; PARCIAL en otro caso, con el primer lema que no cierra.

**No es tu tarea** la tabla completa de umbrales (`m_listado.txt`) ni los otros dos recortes (encargos 02 y 03).

**Salida.** `review/enjambre/01_tasa_tilt_window.md`.
