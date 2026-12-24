# Encargo 85 · Refutador de la ruta: Grafos primos lejos de toda estructura modular

**Plazo: 30 minutos; el proceso se corta solo a las 13:34 UTC.** Creá el informe a los 5 minutos y actualizalo cada tanto. Tandas 5 a 8 del enjambre, 24/12, objetivo `17442acd`. En `review/enjambre/` de tu carpeta están los informes que otros frentes ya habían entregado cuando arrancaste; puede faltar alguno.

**Núcleo a matar.** Todo grafo primo (sin módulos no triviales) de `n` vértices que está a distancia `δn²` de todo grafo con un módulo de tamaño entre `n^ε` y `n − n^ε` tiene `F ≥ n^c`, con `c = c(δ, ε) > 0`.

**Tarea.** Sos el refutador asignado desde el arranque. Otro agente, de otro modelo, intenta probarlo al mismo
tiempo en `review/enjambre/71_ruta_primos_lejos_de_modulos.md` (si ya está en tu carpeta, leelo al final, no al principio).
1. Escribí el núcleo con cuantificadores y decí si es vacuo, trivial o falso tal como está.
2. Buscá un contraejemplo: `G(n,½)`, `G ⊔ Ḡ`, sustituciones `Q_t[G]`, Paley, circulantes primos, grafos de
   incidencia, el host «código-ventana». Controles chicos en segundos, con el script pegado.
3. Buscá el entierro: `MAPA.md` e `historia/PARA_EL_QUE_SIGA_archivo_2026-10-08.md` (16 herramientas y 4
   obstrucciones descartadas con prueba). Citá archivo y sección.
4. Si sobrevive, decí cuál es la forma más débil del núcleo que todavía daría `n^c` y si ésa también sobrevive.

**Criterio.** `ESTADO: REFUTADO` con el contraejemplo o el entierro que mata el núcleo; `ESTADO: PROBADO` si el núcleo sobrevive a todos tus ataques, diciendo cuáles; `ESTADO: PARCIAL` si no pudiste decidir.

**Salida.** `review/enjambre/85_refutador_primos_lejos_de_modulos.md`.
