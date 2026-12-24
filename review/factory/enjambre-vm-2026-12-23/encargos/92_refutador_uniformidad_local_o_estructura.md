# Encargo 92 · Refutador de la ruta: Uniformidad local o estructura, con cotas polinomiales

**Plazo: 30 minutos; el proceso se corta solo a las 13:34 UTC.** Creá el informe a los 5 minutos y actualizalo cada tanto. Tandas 5 a 8 del enjambre, 24/12, objetivo `17442acd`. En `review/enjambre/` de tu carpeta están los informes que otros frentes ya habían entregado cuando arrancaste; puede faltar alguno.

**Núcleo a matar.** Para todo grafo de `m` vértices y `k = m^c`: o los conteos de patrones sobre `k`-conjuntos son los del modelo producto a `1 + o(1)` (y el segundo momento da un regular inducido de orden `k`), o hay un subgrafo inducido de orden `m^{c'}` con un grupo de automorfismos transitivo en una parte grande (y las órbitas dan un regular). Ojo con (HEAVY)/(IND-D) del repo.

**Tarea.** Sos el refutador asignado desde el arranque. Otro agente, de otro modelo, intenta probarlo al mismo
tiempo en `review/enjambre/78_ruta_uniformidad_local_o_estructura.md` (si ya está en tu carpeta, leelo al final, no al principio).
1. Escribí el núcleo con cuantificadores y decí si es vacuo, trivial o falso tal como está.
2. Buscá un contraejemplo: `G(n,½)`, `G ⊔ Ḡ`, sustituciones `Q_t[G]`, Paley, circulantes primos, grafos de
   incidencia, el host «código-ventana». Controles chicos en segundos, con el script pegado.
3. Buscá el entierro: `MAPA.md` e `historia/PARA_EL_QUE_SIGA_archivo_2026-10-08.md` (16 herramientas y 4
   obstrucciones descartadas con prueba). Citá archivo y sección.
4. Si sobrevive, decí cuál es la forma más débil del núcleo que todavía daría `n^c` y si ésa también sobrevive.

**Criterio.** `ESTADO: REFUTADO` con el contraejemplo o el entierro que mata el núcleo; `ESTADO: PROBADO` si el núcleo sobrevive a todos tus ataques, diciendo cuáles; `ESTADO: PARCIAL` si no pudiste decidir.

**Salida.** `review/enjambre/92_refutador_uniformidad_local_o_estructura.md`.
