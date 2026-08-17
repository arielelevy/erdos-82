# Pase 1 — La pregunta bien planteada, y qué significa «reusar recursos»

> Reencuadre: la pregunta **no** es «¿Claude Code es mejor que Claude chat?». Es
> **«para producir un entregable (p. ej. una PPT), ¿reusar recursos compensa el costo de
> tener un entorno propio?»**
> Etiquetas: **[V]** verificado en docs oficiales · **[M]** medido en esta sesión ·
> **[D]** derivado · **[O]** criterio de diseño.

---

## 1. La tarea de prueba

«Armar una presentación.» Es un buen caso de test porque:

- **las dos herramientas pueden hacerlo** — no es un caso donde una gane por default;
- **produce un archivo**, no una respuesta, así que se puede inspeccionar el resultado;
- **se repite**: casi nadie hace *una* presentación en su vida. Y la repetición es
  exactamente el eje donde el reuso de recursos decide;
- **tiene una parte estética que hay que ver**, no sólo generar. Eso separa a las dos
  herramientas más de lo que parece (pase 2).

## 2. El error de encuadre que hay que sacar primero

La intuición natural es: *«mi sandbox es potente (una VM, cores, Azure), entonces mi
sandbox es mejor»*. Para una PPT eso es **falso y engañoso**:

- generar un `.pptx` de 19 slides tarda **menos de un segundo** en un core;
- ninguna cantidad de cores mejora una presentación.

⟹ **`potente` y `persistente` son dos propiedades distintas, y la que paga acá es
`persistente`.** El recurso que se reusa no es el cómputo: son las **dependencias
instaladas, el código escrito, las credenciales y las convenciones**.

Corolario, y es contraintuitivo: **para esta clase de tarea, la VM grande es el recurso
menos relevante de todos.** Si el argumento a favor de Claude Code se apoya en los cores,
el argumento es débil. Se apoya en otra cosa.

## 3. Los siete recursos reusables

Ésta es la taxonomía que ordena todo el análisis. Para cada recurso, la pregunta es:
*¿sobrevive de una tarea a la siguiente?*

| | Recurso | Claude chat | Claude Code (entorno propio) |
|---|---|---|---|
| **R1** | **Dependencias instaladas** (librerías, fuentes, renderers) | sandbox fresco cada vez | se instalan **una vez** |
| **R2** | **Código propio** (generadores, plantillas, helpers) | vive dentro de una conversación | archivo en disco, versionado |
| **R3** | **Aplicaciones locales** (PowerPoint/Excel/Word, LibreOffice, editores) | no existen | disponibles, incluso por automatización |
| **R4** | **Tu identidad** (cloud CLI ya logueado, bases, conectores) | conectores del producto, no tu CLI | tus credenciales, tal cual |
| **R5** | **Convenciones** (marca, tono, estructura, reglas) | se reexplican | archivo que se relee en cada request |
| **R6** | **El destino de la salida** | descarga que caduca | ruta real, en git o en un share |
| **R7** | **Cómputo** (cores, GPU, horas) | sandbox acotado | lo que tengas |

**Lectura**: para una PPT, **R1, R2, R3 y R5 son los que mueven la aguja**; R4 aparece
cuando los números del deck vienen de un sistema tuyo; R6 cuando el entregable lo tiene que
encontrar alguien más; **R7 casi nunca**.

## 4. Dos productos remotos, y sólo uno reusa tus recursos  **[V]**

Es la distinción que decide si el reuso existe siquiera.

| | **Remote Control** | **Claude Code on the web** |
|---|---|---|
| Dónde corre | **en tu máquina**; web y móvil son una ventana | en infraestructura cloud del proveedor |
| Entorno | tu filesystem, tus dependencias, tus apps, tus conectores | **VM fresca**, repo clonado de GitHub |
| ¿Reusa R1–R6? | **sí, todo** | **no** — arranca limpio cada vez |
| ¿Se **arranca** desde el teléfono? | no, sólo se conecta a algo ya corriendo | **sí**, sin nada prendido |
| Requisitos | plan de suscripción; **las API keys no sirven** | plan con asiento habilitado |
| Bueno para | seguir trabajo propio desde otro dispositivo | tareas acotadas y bien definidas, en paralelo |

⟹ **Si la hipótesis es «reuso de recursos», el producto es Remote Control.** *Code on the
web* es, en este eje, **más parecido a Claude chat que a Claude Code**: entorno efímero,
sin tus cosas. Es útil, pero para otra pregunta.

Detalles operativos de Remote Control que importan para una tarea de entregable **[V]**:

- Sólo **HTTPS saliente**; no abre puertos entrantes.
- El transcript **se guarda en servidores del proveedor** mientras está conectado
  (la ejecución y el filesystem siguen locales). Organizaciones con **Zero Data Retention
  no pueden habilitarlo**.
- Se puede **adjuntar fotos y archivos desde el teléfono**; las imágenes se ven directo, el
  resto se baja a tu máquina y se pasa como referencia de archivo.
- **Notificaciones push** cuando termina algo largo o cuando hace falta una decisión.
- El **proceso local tiene que seguir vivo**: si cerrás la terminal o la máquina duerme, la
  sesión se cae (hay ventana de recuperación). Para que sobreviva a cerrar un SSH:
  `tmux` / `screen`.

## 5. Lo que hay que probar, entonces

Tres afirmaciones separables, cada una con su forma de fallar:

| # | Afirmación | Cómo falla |
|---|---|---|
| A1 | Reusar R1–R6 baja el costo de producir el entregable N+1 | si nunca hay N+1 |
| A2 | Hay cosas que chat **no puede** hacer a ningún N (no es cuestión de costo) | si el entregable no las necesita |
| A3 | El teléfono agrega valor sobre la terminal | si la tarea no tiene esperas ni decisiones |

El pase 2 mide A1 y A2 con esta sesión como caso. El pase 3 los ataca. El pase 4 decide.
