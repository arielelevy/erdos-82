# Encargo 42 · Hacia `F(n) ≥ n^c` por afuera: una ruta que el repo no haya intentado

**Plazo: 45 minutos.** Creá el informe a los 8 minutos y actualizalo cada tanto. Tanda 3 del enjambre, 24/12, objetivo `17442acd`.

**Tarea.** Se sabe `F(n)/log n → ∞` (prueba formal ajena) y `F(n) = O(√n)`. Entre medio no hay nada. Proponé **una**
ruta hacia `F(n) ≥ n^c` que no esté enterrada en este repo, con su primer lema probado o refutado.

**Antes de proponer, descartá.** Leé la cabecera de `MAPA.md`, `historia/PARA_EL_QUE_SIGA_archivo_2026-10-08.md`
(16 herramientas y 4 obstrucciones descartadas con prueba) y `review/enjambre/06_potencia_estructura_bajo_F_chico.md`,
`07_…` y `13_…`. Listá en diez líneas qué queda prohibido: densidad, conteos aditivos globales, halving por
bisecciones iguales, enunciados puntuales sensibles a gadgets, reducción a primos, y lo que encuentres.

**Entregar.**
1. La ruta en cinco líneas y por qué no cae en ninguno de los entierros.
2. El enunciado preciso de su primer lema, con cuantificadores, y qué exponente daría.
3. La prueba de ese lema, o su refutación, o el primer paso que falta como sublema.
4. Los testigos que tiene que sobrevivir: `G ⊔ Ḡ`, sustituciones `Q_t[G]`, el host «código-ventana», Paley y los
   circulantes primos. Uno por uno.
Otro agente va a intentar refutar tu informe apenas lo entregues: dejá cada afirmación en forma refutable.

**Criterio.** `ESTADO: PROBADO` si el primer lema queda probado y sobrevive a los testigos; `ESTADO: REFUTADO` si
lo refutás vos; `ESTADO: PARCIAL` con el sublema que falta.

**Salida.** `review/enjambre/42_potencia_ruta_nueva.md`.
