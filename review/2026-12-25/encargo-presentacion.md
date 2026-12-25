# Encargo · README, figuras y orden del repo para lectores de afuera · 25/12/2026

Objetivo de Lienzo `17442acd12fdf9d28e3755f5`. Coordinadora y revisora: sesión `d83dbfff-e643-42bd-bc9d-6734cc5e6575`.
Orden de Ariel (25/12, celular): el repo se hace público. «Lo más importante [es] que quede todo ordenado, porque lo
van a leer, y los svgs que te pedí», «un readme muy bueno», «los papers ordenados».

**Quién lo va a leer:** matemáticos que no saben español (Brendan McKay, Paul Dyson, François Charroin, los autores de la
prueba de #82) y gente curiosa. Llegan por un correo, tienen cinco minutos y quieren saber qué se probó, qué no, qué se
intentó y dónde está cada cosa.

## Qué entregar

Pedido anterior de Ariel, del mismo tema: un SVG con los caminos hechos y un README con todo lo que se hizo.

1. **`README.md` en inglés**, para esos lectores, y **`README.es.md`** en español con el mismo contenido. Cada uno
   enlaza al otro en la primera línea. Partí del README actual: el contenido está revisado, lo que falta es orden y
   jerarquía. Lo primero que se ve: qué es el problema, que lo resolvieron otros, qué aporta este repo y qué sigue
   abierto. El detalle de etapas va después o se enlaza. Lo que salga del README no se pierde: el actual ya está en git,
   y conviene dejarlo en `historia/readme_archivo_2026-12-25b.md`.
2. **Figuras SVG**, en inglés y en español, legibles en GitHub en tema claro y oscuro y en el celular:
   - `docs/img/caminos.svg`: los caminos recorridos y cómo terminó cada uno.
   - `docs/img/prueba_howe.svg`: la prueba de Howe y otros por bloques, y qué se hizo acá sobre ella.
   - Una nueva, simple, que explique el problema a alguien que no lo conoce: un grafo chico y su mayor subgrafo
     inducido regular. **El ejemplo se verifica por fuerza bruta** antes de dibujarlo.
   Antes de dibujar leé el skill `anatomy` o el que corresponda para diagramas. Mirá cada figura **renderizada** a
   imagen, a ancho completo y a 400 px: sin textos cortados, encimados ni ilegibles. Con `title` y `desc`.
3. **`paper/README.md`** (en inglés, con una línea en español): un índice de papers. Para cada carpeta, qué es, estado,
   qué archivo leer, y si está enviado, en borrador, suspendido o reemplazado. Que se distinga de un vistazo lo publicado
   de lo que no.
4. **Índice de `review/` y `documentos/`** para quien llega de afuera: una página corta por carpeta, sin reescribir los
   informes.
5. **`review/2026-12-25/INFORME_presentacion.md`**: qué cambió, enlaces rotos (comprobá con un script todos los enlaces
   relativos de los archivos que tocaste y de `AGENTS.md` y `MAPA.md`), y una lista de lo que conviene sacar de la raíz o
   del control de versiones (`.aux`, `.log`, `feedback/`, `cerebro.json`, etc.), sin sacarlo.

## Reglas

- **Ninguna afirmación matemática sube de etiqueta** al traducir o resumir. «Draft», «reading, not a theorem» y
  «single-agent AI review» van donde hoy dicen eso. La tasa con `log₄` no es teorema. Nada se presenta como prueba
  propia de #82.
- Se le reconoce a François Charroin la prioridad del orden `√n` en el modelo por tipos.
- **No muevas ni renombres archivos existentes**: cientos de notas se citan por ruta. Se ordena con índices. Los
  enlaces a artículos de otros autores van a arXiv o al DOI: esos PDF ya no se versionan.
- No cites correos privados. Sin nombres de clientes, IPs ni datos de Azure.
- En inglés, frases cortas y directas, sin adjetivos de venta. En español, rioplatense.
- La licencia ya está escrita: `LICENSES.md`. Dejá una sección «License» que apunte ahí.
- En curso ahora: el paper A (`paper/retencion/`, `paper/unificado/`) y la v3 (`paper/v3/`), de otros dos frentes. No
  toques esos archivos. Redactá sus filas con el estado de hoy y avisá en el informe cuáles hay que actualizar.
- Sos dueño de `README.md`, `README.es.md`, `docs/img/`, `paper/README.md`, `review/README.md`, `documentos/README.md`,
  `historia/readme_archivo_2026-12-25b.md` y tu informe. No corras `git add`, `commit`, `checkout`, `stash` ni `pull`.
- Sin subagentes, sin VM, sin instalar nada. No publiques nada.
- Dudas y bloqueos, a la coordinadora. Entregá con `entregar_informe`.
