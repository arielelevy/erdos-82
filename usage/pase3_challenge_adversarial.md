# Pase 3 — Challenge adversarial

> Objetivo: atacar el caso de uso como si tuviera que refutarlo. Cada ataque lleva
> **veredicto** (¿sobrevive?) y **remedio** si sobrevive parcialmente.
> Criterio prefijado antes de atacar: un ataque cuenta si puede **costar trabajo real**
> (horas perdidas, una decisión mal tomada, un dato afuera) — no si es sólo incómodo.

---

## Ataque 1 — «No se desecha nada» es falso, y ya costó siete corridas

**El ataque.** La afirmación central de la propuesta es la persistencia. El propio repo
tiene el contraejemplo: el 2026-08-16 se perdieron **siete corridas `bestia` de 4–7 horas**
porque la VM `erdos` tiene **auto-shutdown de DevTest Labs a las 19:00** y `sigma_celda.jl`
**escribe sólo al terminar la celda**. Nada de eso lo salva el celular; al contrario,
manejar desde el teléfono **aumenta** la chance de lanzar largo sin chequear el reloj de
apagado, porque desde el teléfono no ves el `az resource show` del schedule.

Y hay pérdidas propias del producto, no del setup:
- **`/clear` borra la conversación en todos los devices conectados** — un `/clear` desde el
  teléfono con el escritorio abierto te borra la sesión del escritorio.
- **`/resume` no le manda la historia al device conectado**: desde el teléfono ves la
  conversación nueva sin su pasado.
- Reconectar después de una compactación **archiva** la sesión de servidor.
- La ventana para recuperar sesiones tras matar el servidor es de **~4 horas**.

**Veredicto: el ataque entra.** La afirmación hay que reescribirla.

**Reescritura defendible**: *«el estado del proyecto persiste — el repo, las notas, la
memoria y los resultados en el blob. La conversación no, y no debería: por diseño es
descartable.»*

**Remedios** (todos accionables hoy):
1. **Guardado incremental obligatorio** en todo script largo. No es opcional: es la
   diferencia entre 7 h perdidas y 7 h recuperables.
2. **Antes de lanzar largo**, posponer u omitir la instancia del schedule de apagado.
3. **Todo resultado al blob**, no al disco de la VM (regla ya adoptada: con la VM apagada el
   disco no se lee, el blob sí).
4. **No usar `/clear` desde el teléfono** si hay una sesión abierta en el escritorio.

---

## Ataque 2 — La desventaja está mal identificada, y el remedio no hace lo que se cree

**El ataque.** El usuario declara como desventaja «tener temática y sesión predefinidas».
Eso no es una desventaja: **es el mecanismo que produce todas las ventajas**. El «tema
predefinido» es exactamente `directorio + CLAUDE.md + skills + MCP + permisos`. Sacale eso y
no queda contexto versionado, ni herramientas, ni permisos preacordados — queda un chat.

Pedir «Claude Code sin tema predefinido» es pedir Claude chat.

Y el remedio propuesto está mal: **`/clear` no recicla la sesión para otro tema.** `/clear`
tira la conversación y **conserva** el directorio, `CLAUDE.md`, las skills y los permisos.
O sea, conserva *precisamente el tema*. Es la herramienta para **cortar un sub-tema** dentro
del mismo proyecto, no para saltar de proyecto.

**Veredicto: el ataque entra completo.** Es el punto que más valor agrega corregir, porque
cambia la expectativa operativa.

**La desventaja real, bien enunciada**: **una sesión = un working directory**. Cambiar de
tema exige otro proceso en otro directorio. El modo servidor sirve **hasta 32 sesiones
concurrentes** (`--capacity`, default 32) con `--spawn worktree` o `same-dir`, pero **todas
en el mismo repo**. Para N temas independientes: N procesos en N directorios, y la lista de
sesiones en `claude.ai/code` como conmutador.

**Costo real de eso**: bajo en el escritorio, **medio-alto desde el teléfono**, porque no
podés arrancar un proceso nuevo desde el teléfono — el teléfono sólo se conecta a lo que ya
está corriendo. ⟹ **hay que dejar prendido, antes de irte, todo lo que quieras poder
tocar después.** Ésa es la restricción operativa que hay que poner en un slide.

---

## Ataque 3 — La fragilidad no está en el teléfono: está en el host

**El ataque.** Todo el diseño depende de un proceso local vivo en una máquina despierta.
Modos de falla verificados en la doc:

| Falla | Qué pasa | Remedio |
|---|---|---|
| Cerrás la terminal / VS Code / matás `claude` | la sesión **se cae de la lista** hasta que la revivas | `claude remote-control` / `--continue` / `--session-id`, **ventana ~4 h** |
| El laptop duerme | reconecta solo al volver; los updates de subagentes quedan **en cola** | aceptable; no dormir si hay algo corriendo |
| Sin red, **modo servidor** | a los **~10 min el proceso sale** | relanzar; preferir sesión interactiva para trabajo largo |
| Sin red, **sesión interactiva** | reintenta lo que dure el corte y reconecta sola | ninguno |
| Heartbeats de presencia fallando | desconecta a los **~30 min** con mensaje explícito | `/remote-control` para reconectar |
| Sesión tomada desde otro device | te la saca; el motivo lo dice | leer el motivo **antes** de reconectar |
| Diálogos reenviados que no son permisos ni `AskUserQuestion` (p. ej. la elección de modelo tras un rechazo de seguridad) | esperan **5 min** y siguen con el default de no-acción | ajustar/desactivar con `dialogExpiry` |
| Corrés `claude` en la VM por SSH y cerrás el SSH | muere el proceso | **`tmux` / `screen`** (lo dice la doc) |

Más los requisitos que pueden bloquear el arranque **sin que sea obvio por qué**:
`ANTHROPIC_API_KEY` seteada, token de `setup-token` (sólo hace requests de modelo, **no**
establece RC), `ANTHROPIC_BASE_URL` apuntando a un gateway, y —esto es el que sorprende—
`DISABLE_TELEMETRY`, `DO_NOT_TRACK`, `CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC` o
`DISABLE_GROWTHBOOK`, **cada una de las cuales desactiva la evaluación de feature flags de
la que depende que RC esté disponible**. Y hay que haber aceptado el workspace trust
corriendo `claude` en el directorio del proyecto al menos una vez (el trust del home
**nunca** se guarda).

**Veredicto: el ataque entra, y es el más caro de ignorar.** No refuta el caso: reordena la
prioridad. **El trabajo de ingeniería no está en el teléfono, está en elegir bien el host.**
Eso se resuelve en el pase 4.

---

## Ataque 4 — El teléfono introduce un riesgo nuevo: aprobar a ciegas

**El ataque.** La función estrella del teléfono es **aprobar permisos**. El producto mismo
te empuja: después de varios permisos seguidos te muestra
*«Approve tool calls from your phone»*. Pero aprobar desde el teléfono es la peor condición
posible para decidir:

- pantalla chica ⟹ el comando se ve truncado;
- **falta el contexto** de qué venía haciendo (llegaste por una notificación, no leíste el turno);
- **incentivo perverso**: querés destrabar, no evaluar — y el sesgo va hacia «Sí»;
- **la ejecución es local y real**: no es un sandbox. Un `rm -rf` mal aprobado toca tu disco.
  En este proyecto el blast radius incluye `D:\Apps\Teorema`, credenciales en `secretos/`,
  `az` autenticado contra la suscripción, y la VM.

**Veredicto: el ataque entra, y es el riesgo #1 del caso de uso.**

**Remedio, y es contraintuitivo**: la forma de bajar el riesgo **no es aprobar mejor desde
el teléfono, es no tener que aprobar**. Mover las decisiones al **allowlist antes de irte de
la máquina**:
- `.claude/settings.json` con permisos explícitos para lo repetitivo y de sólo lectura
  (existe la skill `fewer-permission-prompts` justo para generarlo desde los transcripts);
- todo lo destructivo **fuera** del allowlist, y con la regla ya adoptada de mirar el target
  antes de borrar o sobreescribir;
- si igual llega un permiso al teléfono que no entendés en 5 segundos: **rechazar**.
  Rechazar es recuperable; aprobar no siempre.
- opcional y fuerte: `--sandbox` en el modo servidor (off por default) para aislar
  filesystem y red.

---

## Ataque 5 — Superficie de datos y compliance

**El ataque.** Mientras Remote Control está conectado, **el transcript se guarda en
servidores de Anthropic** — tus mensajes, las respuestas y la **actividad de herramientas**.
La ejecución y el filesystem quedan locales, pero el transcript no. Para una consultora que
trabaja sobre datos de clientes (Power BI, Fabric, warehouses), «actividad de herramientas»
puede incluir nombres de tablas, columnas y muestras de filas que aparecieron en la salida
de una query.

Y hay un corte duro: **una organización con Zero Data Retention no puede habilitar Remote
Control.** Existe `disableRemoteControl` para apagarlo del todo, y en Team/Enterprise está
**off por default** hasta que un Owner lo prenda.

**Veredicto: el ataque entra como restricción, no como refutación.** Para el proyecto
Erdős #82 (matemática propia, repo privado) es irrelevante. Para trabajo de cliente es una
decisión que se toma **antes**, no en el momento.

**Remedio**: separar los dos usos por directorio y por host. Erdős en RC sin problema;
trabajo de cliente sólo con RC si la política lo permite, y con Trusted Devices prendido
(device enrolado + login de <18 h + biometría) si es Team/Enterprise.

---

## Ataque 6 — «¿Y por qué no usás simplemente Claude Code on the web?»

**El ataque.** Si lo que querés es manejar desde el teléfono sin infraestructura, hay una
opción que no exige nada prendido: sesiones cloud, repo de GitHub, N tareas en paralelo,
arrancables desde el teléfono.

**Veredicto: el ataque NO entra para este proyecto, y hay que decir por qué.** La VM cloud
es **fresca**: no tiene Julia 1.12.6 con el `lgamma` propio, no tiene CP-SAT validado, no
tiene `az` contra tu suscripción, no tiene el blob, no tiene los MCP locales, y **no es
persistente en el sentido que le importa al usuario**. Es la herramienta correcta para un
bugfix acotado sobre un repo de GitHub; es la incorrecta para una línea de investigación con
cómputo pesado y estado documental.

⟹ No compiten: **cubren extremos opuestos** y conviene tener las dos. Eso va al pase 4.

---

## Ataque 7 — «Chat sobre temática predefinida» puede degradar la calidad del trabajo

**El ataque, y es el más sutil.** Si el teléfono vuelve barato mandar mensajes cortos, el
modo de trabajo deriva a *ping-pong*: muchos turnos chicos, sin criterio prefijado, sin
verificar. Eso choca de frente con las reglas del propio proyecto:

- «**Fijar el criterio de corte ANTES de medir**» — difícil de sostener tipeando en un semáforo.
- «**Todo criterio nuevo se corre PRIMERO sobre el caso exacto/probado**» — requiere leer salida.
- «**Una decisión a la vez**» — el teléfono invita a mandar tres cosas juntas.
- «**Nunca correr un solver en una llamada interactiva**» — el teléfono invita a la impaciencia.
- «**Antes de leer un barrido, verificar que no esté saturado por el techo del host**» —
  el 2026-08-12 cuatro secciones seguidas leyeron `F` creyendo leer `k`. Eso pasa **leyendo
  rápido**, y el teléfono es la superficie de lectura rápida por excelencia.

**Veredicto: el ataque entra, y no tiene remedio técnico — es de protocolo.**

**Remedio**: definir explícitamente qué se hace y qué no se hace desde el teléfono.
- **Sí**: leer avances, decidir entre opciones ya planteadas, aprobar lo que está en el
  allowlist, redirigir con una frase, lanzar algo ya escrito, pedir un resumen.
- **No**: fijar criterios, leer barridos y sacar conclusiones, aceptar un resultado como
  probado, escribir manuscrito, cambiar etiquetas Probado/Reducción/Abierto/Condicional.

Esto encaja con una regla que ya existe: **«nada sale del repo con etiqueta superior a su
estado interno»**. El teléfono es un lugar para *avanzar*, no para *etiquetar*.

---

## Resumen del pase 3

| # | Ataque | Veredicto |
|---|---|---|
| 1 | «No se desecha nada» es falso | **Entra** — reescribir la afirmación + guardado incremental |
| 2 | La desventaja y el rol de `/clear` están mal identificados | **Entra completo** — es la corrección de mayor valor |
| 3 | La fragilidad está en el host | **Entra** — es el trabajo de ingeniería real (pase 4) |
| 4 | Aprobar a ciegas desde el teléfono | **Entra** — riesgo #1; remedio = allowlist, no mejor criterio |
| 5 | Transcript en servidores de Anthropic / ZDR | **Entra como restricción** — decidir antes, por directorio |
| 6 | Usá Code on the web y listo | **No entra** — cubren extremos opuestos; tener las dos |
| 7 | Degradación del método por ping-pong | **Entra** — sin remedio técnico, sí de protocolo |

**El caso de uso sobrevive**, pero no como lo enunció el usuario: sobrevive con la
afirmación de persistencia reescrita, la desventaja re-identificada, el host reelegido y dos
protocolos nuevos (allowlist y qué-no-se-hace-desde-el-teléfono).

**Siguiente**: pase 4 — rediseñar la arquitectura a partir de los ataques que entraron.
