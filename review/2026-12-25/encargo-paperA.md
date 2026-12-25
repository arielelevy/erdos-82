# Encargo · reescribir el paper A alrededor del resultado negativo · 25/12/2026

Objetivo de Lienzo `17442acd12fdf9d28e3755f5`. Coordinadora y revisora: sesión `d83dbfff-e643-42bd-bc9d-6734cc5e6575`.
Decisión de Ariel (Bandeja, 25/12): opción **A** de `review/2026-12-25/PROPUESTA_cambio_paperA.md`.

## Qué leer, en este orden

1. `review/2026-12-25/PROPUESTA_cambio_paperA.md`: el alcance exacto. Sus cinco cambios son la lista de trabajo.
2. `review/2026-12-25/REVISION_paperA_hipotesis_i.md`: las pruebas y las líneas afectadas (§3.2).
3. `review/enjambre/72*` y `86*`: origen de los dos testigos.
4. `paper/retencion/main.tex` y `paper/unificado/main.tex`, enteros, tal como están hoy en disco.

## Qué entregar

1. **Antes de escribir**, buscar si el resultado negativo ya está publicado: no hay un paso de contracción uniforme en
   spread, o existe un grafo de spread acotado cuyo subgrafo inducido casi regular más grande retiene a lo sumo la mitad.
   Dejar en el informe las búsquedas hechas y sus fuentes. «No lo encontré» no se escribe como «es nuevo».
2. `paper/retencion/main.tex` reescrito: título y resumen, teorema negativo (primero `H_r(K_1)`, elemental; después el
   testigo aleatorio), `thm:reduction` como observación, sin `cor:weak`, `thm:ceiling` ni su tabla, §5.1 corregida, y lo
   positivo (banda de tipos y `F ≥ m^{2/5−o(1)}` condicional) con su alcance.
3. `paper/unificado/main.tex`: sólo lo que toca a este resultado, en las líneas que lista la revisión.
4. `review/2026-12-25/INFORME_paperA.md`: tabla de cambios (línea, qué decía, qué dice), búsqueda de antecedentes,
   referencias huérfanas controladas (`\ref`, `\cite`, `\label`) y lo que quedó sin verificar.

## Reglas

- Cada enunciado lleva su estado: probado, condicional o medido. Nada sube de etiqueta respecto de la revisión.
- **El testigo aleatorio** depende de un teorema de enumeración. Citá sólo lo leído: McKay 2011, Thm 3, cuyo PDF está en
  `paper/publicados/mckay2011_subgraphs_dense_1002.3018.pdf` (copia local). McKay–Wormald 1990 no se cita como leído
  salvo que abras el original.
- **Ninguna cita, número o constante de memoria.** Lo que no puedas abrir va al informe como pendiente.
- El `.tex` se edita con la herramienta de edición, **nunca por bash**: los escapes se rompen y compila igual.
- **No hay LaTeX en esta PC.** No instales nada. Declará «sin compilar»; no digas que compila. Los `main.pdf` actuales
  quedan viejos: no los toques, los resuelve la coordinadora.
- Sin cómputo en esta PC, salvo chequeos de segundos. No prender ninguna VM.
- Dueño de archivos: `paper/retencion/main.tex`, `paper/unificado/main.tex` y tu informe. Nada más. En paralelo, la
  coordinadora limpia el árbol para publicar el repo (correos, PDF ajenos, datos de Azure).
- No corras `git add`, `commit`, `checkout`, `stash` ni `pull`. No envíes ni publiques nada.
- Sin subagentes. Dudas y bloqueos, a la coordinadora; nunca a Ariel.

## Cierre

Entregá con `entregar_informe` cuando estén los cuatro puntos. Después, sin tarea siguiente: la sesión se cierra.
