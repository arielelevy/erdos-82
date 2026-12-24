# Encargo 39 · Sacar el cuello de `pattern_uniform` (los emisores)

**Plazo: 45 minutos.** Creá el informe a los 8 minutos y actualizalo cada tanto. Tanda 3 del enjambre, 24/12, objetivo `17442acd`.

**Tarea.** Con los recortes de 02 y 03, `pattern_uniform` (`Part008:1339`) es uno de los tres cuellos en `exp₄`
(informe `review/enjambre/16_umbral_con_los_dos_recortes.md`, §3 y §4). Viene de
`senders L = 2⌈L/(2 log²⁴ L)⌉` (`Part003:622`, `Part008:945–958`): pide `senders·(u+1)·log L ≤ δL/200`, mientras
`many_regular` (`Part008:1947`) pide `senders·log²⁷L ≥ c·L·log L`. El informe 16 dice que entre las dos no hay
margen «para cualquier elección de `senders`», y que no estudió cambiar el 27.

**Decidir.**
1. Rehacé esa cuenta: qué ventana queda para `senders` y de dónde sale cada exponente (24, 27, 23).
2. Si se puede cambiar la definición de `senders` (o el 27 de `many_regular`) para que el umbral dependa de
   `(u+1)/δ` sólo por un logaritmo. Seguí qué otros lemas usan `senders` y qué les pasa.
3. Si no se puede: el enunciado exacto de la obstrucción, como lema.
4. Si se puede: escribilo en Lean en `review/enjambre/_gate39/`, importando `Part036`, hasta donde llegues.
   Compilá con `bash review/factory/enjambre-vm-2026-12-23/lean_suelto.sh <archivo>`.

**Criterio.** `ESTADO: PROBADO` si el recorte compila al menos como lema local; `ESTADO: REFUTADO` si hay una
obstrucción probada; `ESTADO: PARCIAL` en otro caso.

**Salida.** `review/enjambre/39_recorte_pattern_uniform.md`.
