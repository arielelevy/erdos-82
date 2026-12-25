# Encargo · apartado «Qué tan cerca quedamos, y por qué no llegamos» con figura SVG · 25/12/2026

Objetivo de Lienzo `17442acd12fdf9d28e3755f5`. Autor: un frente Claude Sonnet 5.6. Revisa contra las fuentes la
coordinadora (Opus 5.6), antes de commitear. Pedido de Ariel, textual, transmitido por la supervisora: «en los teorormas agrega uan parte como
psamos crca d ela prueba de erdos y prque no lo logramos// un apartado con u svg».

## Qué entregar

1. **Un apartado nuevo en `README.md` (inglés) y `README.es.md` (español), con el mismo contenido**, justo después de la
   tabla de resultados («What is here» / «Qué hay acá»). Título: «Qué tan cerca quedamos de probar el problema 82, y por
   qué no llegamos». Una pantalla de texto, no más. Lo lee alguien que no siguió el proyecto.
2. **Una figura**, `docs/img/cercania.svg` y `docs/img/cercania.en.svg`, generada desde `docs/img/figuras.py` con las
   mismas funciones, colores y estilo que las otras cuatro. Con `title`, `desc` y `alt`.
3. **`review/2026-12-25/INFORME_cercania.md`**: una tabla con **cada afirmación del apartado y de la figura, y la fuente
   (archivo y sección o línea)** de donde sale. Con esa tabla se revisa.

## Qué tiene que contestar

- **La meta.** #82 pide `F(n)/log n → ∞`. Una meta más fuerte, que no es parte de #82, es `F(n) ≥ n^c`. Entre las dos está
  una tasa explícita. La primera la probaron Howe, Huffman, Kohlmeyer y Kruer; acá se recompiló un port público. Las otras
  dos siguen abiertas. Nosotros no probamos ninguna de las tres: decilo sin rodeos.
- **Hasta dónde llegó cada camino propio, qué lo frenó y qué haría falta.** Los caminos ya están contados en «Los caminos
  recorridos»: no los repitas, contá sólo el punto donde se cortó cada uno y el obstáculo concreto. Como mínimo:
  - Ramsey como piso: por qué no podía alcanzar aunque saliera todo bien.
  - Ramsey como hipótesis: el teorema de límite local para un grafo fijo.
  - Reducciones: varios enunciados resultaron equivalentes al propio #82, así que no acercaban.
  - Qué tenía la prueba de los otros que a nosotros nos faltó (el teorema inverso; construir uno en vez de contar).
  - La tasa: candidata con `log₄`, lectura y no teorema. Qué tres lemas sostienen la altura (`pattern_uniform`,
    `prior_density`, `tilt_window`), con lo que dice hoy la fuente sobre cada uno, incluido el recorte 40 y su límite.
  - Las 17 rutas hacia `n^c`: 0 probadas, 2 refutadas, 3 cortadas, 12 parciales. El resumen es del informe 174, de un solo
    agente y **sin gate**: decilo.
- **Qué haría falta** para cada meta abierta, sólo lo que las fuentes ya dicen.

## La figura

Muestra tres cosas: lo probado (y por quién), dónde se cortó cada camino y lo que falta. Idea, no obligación: las metas como
escalones, y cada camino propio llegando hasta donde llegó, con su obstáculo escrito.
- **Nada que se lea como porcentaje o distancia medida.** Una frase al pie dice que las posiciones no están a escala.
- Se distingue lo probado, lo candidato y lo abierto por forma o texto, no sólo por color.
- No repite `caminos.svg` ni `rutas.svg`: si una marca ya está ahí, acá va sólo el obstáculo.
- Mirala **renderizada**, en tema claro y oscuro, a 640 px y a 360 px: sin textos cortados ni encimados y legible.
  Los renders van a tu carpeta temporal, no al repo.

## Fuentes, en este orden

Cabecera de `AGENTS.md` y de `MAPA.md`; `review/enjambre/APLICADO.md`; `review/enjambre/TANDAS_3_A_8.md`;
`review/enjambre/174_cierre_lineas_3_y_4.md`; `review/enjambre/16*`, `39*`, `40*`; `review/2026-12-23/GATE_L.md`;
`documentos/factory_2026-11-11/CIERRE.md`; `paper/v3/main.tex` y `paper/retencion/main.tex`, sólo para leer. Este encargo no es fuente: si algo de
acá no coincide con ellas, mandan ellas y lo anotás en el informe.

## Reglas

- Sin matemática nueva y sin subir ninguna etiqueta. No exagerar la cercanía, ni poner porcentajes de avance.
- No nombres correos privados, clientes, IPs ni hash de commits. El repo es público.
- Frases cortas. En español, rioplatense. En inglés, directo. Nada de «honesto» ni «honestidad».
- Escribís sólo `README.md`, `README.es.md`, `docs/img/figuras.py`, los dos SVG nuevos y tu informe. Las figuras existentes
  tienen que salir idénticas al volver a correr `figuras.py`; si alguna cambia, frená y avisá.
- **No toques los manuscritos**: otra sesión los está revisando. Si creés que el apartado también va ahí, proponelo en el informe.
- Archivos con Write o Edit, nunca heredoc. Sin `git add`, `commit`, `checkout`, `stash`, `pull` ni `push`. Sin subagentes, sin VM, sin
  instalar nada.
- Comprobación: `python review/factory/53b93a1e3d57-ola-2-enlaces.py .` tiene que dar 0 problemas, salvo los archivos nuevos
  todavía sin versionar, que anotás.
- Dudas, a la coordinadora. Entregá con `entregar_informe`; la última línea es `ESTADO: listo para revisar` o el bloqueo.
