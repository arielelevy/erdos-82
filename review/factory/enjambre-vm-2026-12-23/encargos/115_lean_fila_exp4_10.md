# Encargo 115 · Lean: la fila `exp₄` número 10 de las tablas de umbrales

**Plazo: 30 minutos; el proceso se corta solo a las 13:34 UTC.** Creá el informe a los 5 minutos y actualizalo cada tanto. Tandas 5 a 8 del enjambre, 24/12, objetivo `17442acd`. En `review/enjambre/` de tu carpeta están los informes que otros frentes ya habían entregado cuando arrancaste; puede faltar alguno.

**Tarea.** Con las tablas `20_…` a `33_…` de `review/enjambre/` armá la lista de filas cuya altura es `exp₄` (para
cualquiera de los dos lectores), ordenada por archivo y línea, sin repetir. Tomá la número **10** (si hay menos
de 10, tomá la última y decilo). Para esa fila:
1. Leé el lema entero en `~/howe82/Conjectures/Erdos/P82/` y rehacé la cuenta del umbral: ¿es `exp₄`, o menos?
2. En `review/enjambre/_gate115/Fila.lean`, importando `Conjectures.Erdos.P82.Part036`, enunciá y probá la versión
   con `N₀` explícito de ese `∀ᶠ`. Compilá con `bash review/factory/enjambre-vm-2026-12-23/lean_suelto.sh <archivo>` y terminá con `#print axioms`.
3. Decí si el umbral se puede bajar a `exp₃` cambiando una constante o una definición, y cuál.

**Criterio.** `ESTADO: PROBADO` si el archivo compila con los tres axiomas habituales y el enunciado dice lo pedido; `ESTADO: REFUTADO` si el enunciado es falso, con el motivo; `ESTADO: PARCIAL` en otro caso, con el error de Lean o el paso que falta.

**Salida.** `review/enjambre/115_lean_fila_exp4_10.md`.
