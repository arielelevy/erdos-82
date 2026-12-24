# Encargo 52 · Lean: umbral explícito para `choose_depth` (`Part008:417`) y `choose_budget`

**Plazo: 30 minutos; el proceso se corta solo a las 13:34 UTC.** Creá el informe a los 5 minutos y actualizalo cada tanto. Tandas 5 a 8 del enjambre, 24/12, objetivo `17442acd`. En `review/enjambre/` de tu carpeta están los informes que otros frentes ya habían entregado cuando arrancaste; puede faltar alguno.

**Para qué.** Ese lema está enunciado con `∀ᶠ`: dice «para todo `n` grande» sin decir desde dónde. La altura de su
umbral (ver `review/enjambre/16_umbral_con_los_dos_recortes.md`) es lectura. Hay que volverla teorema.

**Tarea.** En `review/enjambre/_gate52/Umbral.lean`, importando `Conjectures.Erdos.P82.Part036`, enunciá y probá la
versión con umbral explícito de `choose_depth` (`Part008:417`) y `choose_budget`: `∃ N₀, (N₀ ≤ <expresión cerrada en los parámetros>) ∧ ∀ n ≥ N₀, …`, con
la misma conclusión que el original. Si el lema junta varios `∀ᶠ`, empezá por el dominante y decí cuáles quedan.
No edites `~/howe82/Conjectures/Erdos/P82/`. Compilá con `bash review/factory/enjambre-vm-2026-12-23/lean_suelto.sh <archivo>`. Terminá con `#print axioms`.
En el informe: el enunciado, la expresión de `N₀`, su altura en `C`, y lo que no llegó a compilar.

**Criterio.** `ESTADO: PROBADO` si el archivo compila con los tres axiomas habituales y el enunciado dice lo pedido; `ESTADO: REFUTADO` si el enunciado es falso, con el motivo; `ESTADO: PARCIAL` en otro caso, con el error de Lean o el paso que falta.

**Salida.** `review/enjambre/52_lean_umbral_choose_depth.md`.
