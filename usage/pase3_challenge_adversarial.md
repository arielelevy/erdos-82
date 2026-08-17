# Pase 3 — Challenge adversarial

> Criterio prefijado antes de atacar: un ataque cuenta si puede **cambiar la decisión** o
> **costar trabajo real**. No si es sólo incómodo.

---

## Ataque 1 — «El sandbox potente» no es el argumento, y apoyarse ahí hunde el caso

**El ataque.** La justificación intuitiva es *«mi entorno es una VM grande / tengo cloud
detrás»*. Para producir una presentación eso es irrelevante:

- generar el archivo tarda **menos de un segundo**;
- ninguna cantidad de cores mejora un slide;
- si el argumento es el cómputo, cualquiera puede responder «entonces usá el sandbox del
  chat, que también corre código», y tiene razón.

**Veredicto: entra, y es el ataque más importante.** No refuta el caso: **le cambia el
fundamento**. Lo que se reusa no es potencia, es **dependencias, código, apps locales,
credenciales y convenciones**. El recurso menos relevante para esta tarea es el que primero
viene a la cabeza.

**Consecuencia**: en la presentación, la palabra «cores» no puede aparecer como ventaja.

---

## Ataque 2 — Si es una sola vez, chat gana. Y muchas veces es una sola vez

**El ataque.** El modelo de amortización se puede dar vuelta: el **primer** entregable en un
entorno propio es **más lento**, no más rápido. Hay que instalar la librería, escribir el
generador, cablear la verificación, iterar. En chat pedís el deck y sale.

Y la tentación es sobreestimar la repetición: mucha gente cree que va a hacer «una serie» de
algo y hace uno.

**Veredicto: entra, sin atenuantes.** Es la condición de aplicabilidad de todo el caso.

**Remedio**: no es técnico, es de decisión. **Preguntarse antes: ¿va a haber un segundo?**
Si la respuesta no es un sí claro, usar chat y no montar nada. La regla honesta es que el
caso de uso **se justifica en el segundo entregable, no en el primero**.

---

## Ataque 3 — El generador es un activo *y* un pasivo

**El ataque, y es el que casi nadie hace.** «Código propio reusable» suena a puro beneficio.
No lo es:

- **hay que mantenerlo**: 777 líneas que se rompen cuando cambia una dependencia;
- **acopla el diseño al código**: cambiar la paleta o el layout es editar Python, no mover
  una caja;
- **la alternativa existe y a veces es mejor**: una **plantilla nativa** de la herramienta de
  presentaciones (con sus estilos, patrones y esquemas de color) le da a cualquiera del
  equipo la posibilidad de editar sin tocar código;
- **el generador no sabe de estética**: sabe de posiciones. La estética la aportó el bucle
  de verificación, no el script.

**Veredicto: entra parcialmente.** No mata el caso, lo acota.

**Dónde el generador gana**: cuando hay **volumen** (N decks, o un deck con 40 slides
derivados de datos), cuando la salida tiene que ser **reproducible** (regenerar con números
nuevos), o cuando el contenido **viene de un sistema**. Dónde pierde: un deck único que
alguien va a seguir editando a mano.

**Regla que sale**: **generar cuando el contenido es sistemático; plantilla cuando el
contenido es humano.** Y se pueden combinar: generar sobre una plantilla propia.

---

## Ataque 4 — La fragilidad está en el host, no en el teléfono

**El ataque.** Todo depende de un proceso local vivo en una máquina despierta.

| Falla | Qué pasa | Remedio |
|---|---|---|
| Cerrás la terminal o matás el proceso | la sesión remota se cae de la lista | comandos de recuperación, dentro de una ventana acotada |
| La máquina duerme | reconecta sola al volver; los avisos quedan en cola | no dormir si hay algo corriendo |
| Se corta la red | en modo servidor el proceso termina tras unos minutos; en sesión interactiva reintenta | preferir sesión interactiva para trabajo largo |
| Corrés en un servidor por SSH y cerrás el SSH | muere el proceso | **`tmux` / `screen`** |
| Ciertas variables de entorno de privacidad/telemetría | **desactivan Remote Control sin decir por qué** | revisarlas antes de diagnosticar otra cosa |
| Un token de larga duración o una API key en el entorno | **no habilita Remote Control** | login interactivo de la cuenta |

**Veredicto: entra.** Y es el trabajo de ingeniería real: **elegir dónde vive el host** —tu
máquina, o un servidor chico siempre prendido con la sesión dentro de `tmux`—. Ninguna de
esas decisiones tiene que ver con el teléfono.

---

## Ataque 5 — El teléfono introduce un riesgo que el chat no tiene

**El ataque.** La operación estrella del teléfono es **aprobar acciones**, y es la peor
condición posible para decidir: pantalla chica (el comando se ve truncado), falta de
contexto (llegaste por una notificación, no leíste el turno), e incentivo perverso (querés
destrabar, no evaluar). Y **la ejecución es local y real**: toca tu disco, tus credenciales,
tus archivos. En chat, nada de eso puede pasar.

**Veredicto: entra.** Es el riesgo propio de este modo de trabajo.

**Remedio, contraintuitivo**: no *aprobar mejor* desde el teléfono, sino **no tener que
aprobar**. Acordar de antemano una lista de permisos para lo repetitivo y de sólo lectura,
dejar todo lo destructivo afuera a propósito, y aplicar una regla simple:
**si no se entiende en cinco segundos, rechazar** — rechazar es recuperable.

---

## Ataque 6 — Superficie de datos y compliance

**El ataque.** Mientras la sesión remota está conectada, **el transcript se guarda en
servidores del proveedor** —mensajes, respuestas y actividad de herramientas—. La ejecución
y el filesystem siguen locales, el transcript no. Si el deck se arma sobre datos de un
cliente, «actividad de herramientas» puede incluir nombres de tablas, columnas y muestras de
filas. Y hay un corte duro: con **Zero Data Retention no se puede habilitar**.

**Veredicto: entra como restricción, no como refutación.** Define *quién* puede usarlo y
*para qué proyecto*, y se decide **antes**, no en el momento.

---

## Ataque 7 — «Reusar recursos» puede degradar el entregable

**El ataque más sutil.** Si el motor ya existe, la tentación es meter cada deck nuevo en el
molde del anterior. Resultado: presentaciones que se parecen entre sí, con la estructura del
script en vez de la estructura del argumento. El reuso premia lo que el motor ya sabe hacer
y castiga lo que habría que inventar.

**Veredicto: entra, y no tiene remedio técnico.**

**Remedio de protocolo**: el motor reusa **mecánica** (paleta, cabecera, tablas,
verificación); **la estructura del argumento se decide de cero cada vez**, antes de tocar el
generador. Si un deck necesita algo que el motor no hace, se amplía el motor — no se recorta
el argumento.

---

## Resumen

| # | Ataque | Veredicto |
|---|---|---|
| 1 | El «sandbox potente» no es el argumento | **Entra** — cambia el fundamento del caso |
| 2 | Si N = 1, chat gana | **Entra** — es la condición de aplicabilidad |
| 3 | El generador también es un pasivo | **Entra parcial** — genera si el contenido es sistemático |
| 4 | La fragilidad está en el host | **Entra** — es el diseño real a resolver |
| 5 | Aprobar a ciegas desde el teléfono | **Entra** — riesgo propio; se mitiga antes, no en el momento |
| 6 | Transcript y compliance | **Entra como restricción** |
| 7 | El reuso puede uniformar el entregable | **Entra** — remedio de protocolo |

**El caso sobrevive**, con el fundamento cambiado (reuso, no potencia), una condición de
aplicabilidad explícita (tiene que haber un N+1) y dos protocolos nuevos.
