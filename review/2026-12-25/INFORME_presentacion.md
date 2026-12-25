# Informe · README, figuras e índices para lectores de afuera · 25/12/2026

Encargo: `review/2026-12-25/encargo-presentacion.md`. Objetivo de Lienzo `17442acd12fdf9d28e3755f5`.

**Los cinco puntos están entregados. Hay un tema que frena la publicación del repo (§1).** No commiteé ni publiqué nada.

## 1. Antes de hacer público el repo

**El historial de `main` todavía tiene la correspondencia privada.** El repo hoy es privado (`gh repo view`: `PRIVATE`).
La limpieza de hoy sacó los archivos del árbol, no de los commits viejos: al abrir el repo, cualquiera los lee.

| Archivo borrado del árbol | Commits en `main` que lo tocan |
|---|---|
| `documentos/correspondencia_DM_2026-08.md` | 6 |
| `memoria/resumen/charroin-correspondencia.md` | 2 |
| `memoria/decision/dyson-mckay.md` | 2 |
| `review/factory/53b93a1e3d57-ola-1-borrador-charroin.md` | 2 |
| `documentos/factory_2026-11-13/P/aks_0710.2106v2.pdf`, `paper/publicados/mckay2011_subgraphs_dense_1002.3018.pdf`, `codigo/equipo_2026-10-07/O1_lit/` | 2 cada uno |

Hay dos salidas: publicar un repo nuevo con el árbol actual y sin historial, o reescribir el historial y forzar el push.
Recomiendo la primera: no toca este repo y no deja commits viejos accesibles. Lo decide Ariel. `LICENSES.md` avisa de los
artículos ajenos en commits viejos, pero no de la correspondencia.

En el historial busqué claves privadas en `.md`, `.py`, `.sh`, `.txt` y `.pem`: cero. No busqué otros tipos de secreto.

## 2. Qué cambió

| Archivo | Qué es |
|---|---|
| `README.md` | nuevo, en inglés. Primero: el problema, que lo resolvieron otros, qué aporta el repo y qué sigue abierto |
| `README.es.md` | el mismo contenido en español; cada uno enlaza al otro en la primera línea |
| `docs/img/problema.svg` | nueva: un grafo de 8 vértices y su mayor inducido regular |
| `docs/img/caminos.svg` | rehecha: cinco caminos sobre un eje de tiempo y cómo terminó cada resultado |
| `docs/img/prueba_howe.svg` | rehecha: la prueba en cuatro bloques y lo hecho acá al lado de cada uno |
| `docs/img/*.en.svg` | las tres en inglés |
| `docs/img/figuras.py` | genera las seis (biblioteca estándar) y verifica el ejemplo antes de escribir |
| `paper/README.md`, `review/README.md`, `documentos/README.md` | índices en inglés, con una línea en español |
| `historia/readme_archivo_2026-12-25b.md` | el README anterior entero; sólo cambian las rutas de los enlaces y una nota arriba |

- **Salió del README, y queda en el archivo:** la tabla «Qué tan cerca pasamos», «Qué se puede publicar», la lista
  completa de lo que queda en pie, el método y el árbol de carpetas.
- **No está en los README nuevos** que Charroin avisó de la prueba el 19/12, porque sale de un correo. El archivo de
  `historia/` conserva esa frase, igual que el README que ya estaba versionado. Decidí si también se saca de ahí.
- **Ninguna etiqueta subió.** La tasa con `log₄` figura como lectura en el README, las figuras y los índices. El gate 170
  se commiteó mientras trabajaba («pasa como lectura, no como teorema») y no obliga a cambiar nada.

## 3. Figuras

- **Ejemplo:** 8 vértices y 11 aristas. La búsqueda recorre todos los subconjuntos: el máximo es 5, y el único que lo
  alcanza es el ciclo de 5. Si deja de cumplirse, `figuras.py` corta sin escribir.
- **Render:** Google Chrome instalado en la PC, sin ventana (`--headless=new`), un proceso por vez, cargadas con `<img>`
  como en GitHub. Anchos: **760 px** (el natural) y **400 px**, en tema claro y oscuro. Miré las seis en claro a 400 px y
  en oscuro a 760 px; antes del último ajuste, también en claro a 760 y en oscuro a 400.
- **Medición:** un script midió cada texto dentro de Chrome. En las seis: 0 salidos del marco o de su caja y 0 encimados.
- **Legibilidad:** la letra más chica queda en unos 11,6 px a 400 px de ancho. Tienen fondo propio, `title` y `desc`, y el
  estado se distingue por la forma además del color.
- **Skill `anatomy`:** lo leí y no lo usé. Hace máquinas isométricas casi sin texto, y estas figuras tienen que decir texto.
- **Sin probar:** la vista en GitHub mismo y en un celular real. El ancho de la letra puede variar con otra fuente.

## 4. Enlaces

Script sobre los archivos de §2, este informe, `AGENTS.md`, `MAPA.md` y `LICENSES.md`: **175 enlaces relativos, 0 rotos**,
anclas incluidas. Las rutas escritas como código en `AGENTS.md` y `MAPA.md` también existen todas. Los enlaces externos no
se comprobaron. Los archivos nuevos tienen que entrar en el mismo commit que `README.md`, o sus enlaces quedan rotos.

## 5. Filas para actualizar cuando terminen los otros frentes

- `paper/README.md`: `retencion/` y `unificado/` (dice «sin compilar» y «`main.pdf` es la versión vieja») y `v3/`.
- `README.md` y `README.es.md`, tabla «What is here» / «Qué hay acá»: las filas de las dos hipótesis, de `c√n` y del paso
  uniforme.
- La figura de la prueba dice que la altura con el recorte 40 está sin decidir. Los informes 171 y 172, de hoy, descartan la
  objeción de 65 y dejan esa altura como lectura. En `APLICADO.md` la tensión 40/65 todavía figura abierta.
- Si cambia el estado de una línea, los textos de `docs/img/figuras.py`, y correrlo.

## 6. Qué conviene sacar (no saqué nada)

| Qué | Por qué |
|---|---|
| `feedback/ariel-levy/*.jsonl` | registro automático de uso de una herramienta, con nombre de usuario |
| `cerebro.json` | configuración local, con rutas de esta PC |
| `memoria/` | memoria de los agentes; incluye notas sobre personas (`charroin-revision.md`) |
| `PLAN_2026-08-22.md` (raíz) | plan superado; `AGENTS.md` lo cita, así que moverlo pide cambiar esa línea |
| `paper/publicados/regular_induced_typebased.{aux,log,out}`; `paper/retencion/main.{aux,log,out}` y `pass1.log`, `pass2.log` | sobras de compilación |
| `paper/retencion/main.pdf`, `paper/unificado/main.pdf` | son de la versión con la hipótesis falsa; reemplazarlos al compilar, o sacarlos antes de abrir el repo |
| `codigo/factory_2026-11-11/G2/vm_datos.tgz`, `codigo/resultados_R1/res_R1_17ago.tgz`, `review/enjambre/_gate_lean/lean_frente03.tgz` | paquetes cerrados; nadie de afuera puede ver qué traen sin bajarlos |
| `codigo/factory_2026-11-11/D/datos/censo_n9.csv` (14 MB) | es más de un quinto del peso del árbol (64 MB); mejor como adjunto de un release |
| `documentos/borrador_comentario_foro_mckay.md` | borrador sin publicar dirigido a una persona, con un resumen interno |
| `docs/cerebro-dory-plan.md`, `review/2026-12-14/dory*`, `review/2026-12-12/encargo-*.md` | sin versionar; son internos y conviene que no entren |

**Datos de infraestructura:** 63 archivos versionados nombran grupos de Azure, el usuario de la VM o la organización de la
suscripción. De ellos, 18 son `.md`, `AGENTS.md` incluido; el resto son scripts y registros. No vi IPs en los `.md`.

**Texto desactualizado fuera de mi alcance:** `codigo/README.md` todavía dice que la conjetura está abierta.

## 7. Sin verificar

- La traducción al inglés no la leyó nadie más.
- Los estados salen de `APLICADO.md`, `LEEME.md`, los informes citados y el README anterior. No rehíce ninguna prueba.

PRUEBA: python docs/img/figuras.py

ARCHIVO: README.md
ARCHIVO: README.es.md
ARCHIVO: docs/img/figuras.py
ARCHIVO: docs/img/problema.svg
ARCHIVO: docs/img/problema.en.svg
ARCHIVO: docs/img/caminos.svg
ARCHIVO: docs/img/caminos.en.svg
ARCHIVO: docs/img/prueba_howe.svg
ARCHIVO: docs/img/prueba_howe.en.svg
ARCHIVO: paper/README.md
ARCHIVO: review/README.md
ARCHIVO: documentos/README.md
ARCHIVO: historia/readme_archivo_2026-12-25b.md
ARCHIVO: review/2026-12-25/INFORME_presentacion.md
RESUMEN: README en inglés y español, tres figuras nuevas en los dos idiomas e índices de papers, informes y notas; 0 enlaces rotos. Antes de abrir el repo hay que resolver que la correspondencia privada sigue en el historial de main.
ESTADO: COMPLETO
