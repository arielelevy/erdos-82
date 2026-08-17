# Pase 1 — El caso, reconstruido y verificado

> Objetivo de esta pasada: **describir el caso sin evaluarlo**, y verificar cada hecho técnico
> contra documentación oficial antes de opinar. Etiquetas: **[V]** verificado en docs,
> **[P]** propio de este setup (verificable en el repo), **[?]** sin verificar.

---

## 1. El caso, como lo enunció el usuario

> «Usar Claude Code remoto desde el celular como chat sobre temática predefinida.
> Ventajas sobre Claude chat normal: mi sandbox de código es una VM dedicada de 80 cores,
> y todo lo que hago es persistente, no se desecha nada.
> Desventaja: tengo que tener temática predefinida y sesión predefinida, que puedo reusar
> con `/clear`.»

Cuatro afirmaciones separables:

| # | Afirmación | A verificar |
|---|---|---|
| A1 | Se puede manejar Claude Code desde el celular | ¿qué producto, con qué límites? |
| A2 | El sandbox es una VM dedicada de 80 cores | ¿es la VM la que corre Claude Code? |
| A3 | Todo es persistente, no se desecha nada | ¿qué persiste exactamente y qué no? |
| A4 | La desventaja es el tema/sesión predefinidos, y `/clear` los recicla | ¿qué hace `/clear`? |

---

## 2. A1 — Hay **dos** productos distintos, no uno

Esto es lo primero que hay que separar, porque tienen propiedades **opuestas** justo en los
dos ejes que al usuario le importan (cómputo y persistencia).

### (a) Remote Control  **[V]**
- La sesión **corre en tu máquina**. `claude.ai/code` y la app de iOS/Android son
  *una ventana* a ese proceso local.
- Filesystem local, MCP servers locales, herramientas y configuración del proyecto:
  **todo sigue disponible** desde el teléfono. `@` autocompleta rutas del proyecto local.
- Estado: *research preview*, disponible en Pro, Max, Team y Enterprise.
  **API keys no sirven** — hace falta login de claude.ai (`/login`).
- Modos de arranque: `claude remote-control` (modo servidor, con QR),
  `claude --remote-control` / `--rc` (sesión interactiva con RC prendido),
  `/remote-control` / `/rc` (desde una sesión ya en curso, arrastra la historia).
- Conexión: sólo **HTTPS saliente**, nunca abre puertos entrantes. Registra contra la API
  de Anthropic y hace polling.
- Auto-connect para todas las sesiones: `/config` → *Enable Remote Control for all sessions*,
  o `remoteControlAtStartup: true` en `~/.claude/settings.json`.

### (b) Claude Code on the web  **[V]**
- Corre en **infraestructura cloud de Anthropic**: VM fresca (Ubuntu 24.04) que clona un
  repo conectado por GitHub. Entorno limpio, sin tus toolchains.
- Sandbox con restricciones de red y filesystem; git por un proxy seguro que sólo alcanza
  repos autorizados.
- Pensado para *bugfixes y tareas acotadas y bien definidas*, y para correr **varias en
  paralelo**. La experiencia móvil se declara *early preview*.
- Comparte rate limits con el resto del uso de Claude Code.

### Consecuencia para este caso
El caso descripto —VM dedicada, todo persistente, temática predefinida— **es Remote
Control, no Code on the web**. Y la confusión no es inocua: *Code on the web* es
literalmente lo contrario en los dos ejes de la propuesta (entorno efímero, sin tus
herramientas). Toda la presentación tiene que apoyarse en esta distinción o queda mal
fundada.

---

## 3. A2 — La VM no es el sandbox de Claude Code (hoy)

**Lo que dice el repo [P]** (`CLAUDE.md`, §Infraestructura):
- La VM vigente al 2026-08-14 es **`erdos`, 16 cores / 31 GB**, en `ERDOSGROUP`.
- La de **80 cores era `erdos2`**, en `ERDOS_WUS2`, y figura como **histórica**.
- Claude Code corre **en la máquina Windows** (`D:\Apps\Teorema`), y el cómputo se
  despacha a la VM por `ssh` / `az vm run-command` / blob.

O sea, la topología real es de **dos niveles**:

```
teléfono ──HTTPS──► API Anthropic ──► proceso `claude` en Windows ──ssh──► VM erdos
                                              │                              │
                                       repo + git + MCP              cómputo pesado
                                       CLAUDE.md + skills            (Julia, CP-SAT)
                                                                             │
                                                                     blob arieliastorage
```

Remote Control te entrega **la máquina Windows**, no la VM. Los cores de la VM llegan
*indirectos*, a través de ssh y del blob. Eso funciona, pero mueve la superficie de falla:
**el eslabón frágil es teléfono → Windows**, y exige que el Windows esté despierto y con el
proceso `claude` vivo.

Corrección para la presentación: no decir «mi sandbox es una VM de 80 cores». Decir
**«mi sandbox es mi máquina, con una VM dedicada colgada atrás para el cómputo pesado»**.
Es más débil como slogan y más fuerte como argumento, porque es lo que se puede sostener.

---

## 4. A3 — Qué persiste y qué se descarta, en detalle

### Persiste, y es real  **[P]**
- El **repo en disco** y su git: código, `documentos/`, `historia/`, `paper/`.
- El **contexto compilado**: `CLAUDE.md` (se relee en **cada** request), `MAPA.md`,
  `documentos/estado_*.md`, `PARA_EL_QUE_SIGA.md`.
- **Skills** del proyecto (~14 propias) y **MCP servers** configurados.
- **Memoria** en `~/.claude/projects/D--Apps-Teorema/memory/` con su `MEMORY.md` índice.
- **Transcripts** de sesión (recuperables con `claude --continue` / `--resume`).
- **Permisos** acordados en `.claude/settings.json`.
- Resultados de cómputo en el **blob** (`arieliastorage` / `erdos-resultados`).

### Se descarta, y también es real  **[V]+[P]**
- La **ventana de contexto**: la compactación descarta detalle por diseño.
- **`/clear` borra la conversación**, y lo hace **también en todos los devices conectados** **[V]**.
- **`/resume`**: el device conectado **no recibe** el título ni la historia previa de la
  conversación a la que cambiás **[V]**.
- Reconectar después de que la compactación reescribió la conversación ⟹ Claude Code
  **archiva** la sesión de servidor **[V]**.
- Procesos en background mueren si se cae el proceso `claude`.
- **La VM se apaga sola a las 19:00** (DevTest Labs, `shutdown-computevm-erdos`) y
  `sigma_celda.jl` **escribe sólo al terminar la celda** ⟹ el 2026-08-16 **se perdieron
  siete corridas `bestia` de 4–7 h** **[P]**.

### Lectura
«No se descarta nada» es **falso tal como está enunciado**, y el contraejemplo es del propio
proyecto y costó siete corridas. Lo que sí es cierto —y es más interesante— es que
**la persistencia no la da Claude Code: la da el aparato documental que el usuario escribió
a mano**. Claude Code aporta el *lugar* (filesystem, git, un archivo que se relee siempre);
la persistencia es una **disciplina**, con reglas explícitas en `CLAUDE.md`
(«ninguna nota declara el estado global», «commitear los JSON que respaldan un paper»,
«una corrección no está hecha hasta que llega a los documentos que se leen primero»).

Esa reformulación es el eje candidato de la presentación: **el contexto deja de ser un
recuerdo y pasa a ser un artefacto versionado** —se puede diffear, revisar, revertir y
citar—. En un chat no hay dónde poner eso.

---

## 5. A4 — Qué hace `/clear` de verdad

**[V]** `/clear` resetea la conversación (y lo propaga a los devices conectados). **No**
toca el working directory, ni `CLAUDE.md`, ni las skills, ni los MCP, ni los permisos.

⟹ `/clear` **no recicla la sesión para otro tema**: mantiene exactamente el tema y tira la
conversación. Sirve para **cortar un sub-tema** dentro del mismo proyecto, no para cambiar
de proyecto. El usuario le atribuye una función que no tiene.

Lo que sí gobierna el «tema» es el **directorio de trabajo**, porque de ahí salen
`CLAUDE.md`, `.claude/`, las skills y los permisos. Cambiar de tema = cambiar de directorio
= **otro proceso**.

Sobre concurrencia **[V]**: el modo servidor sirve **hasta 32 sesiones concurrentes**
(`--capacity`, default 32) desde un solo proceso, con `--spawn same-dir` (todas comparten
cwd, pueden chocar editando los mismos archivos) o `--spawn worktree` (cada sesión
on-demand en su propio git worktree, requiere repo git). Pero todas viven **en el mismo
repo**. Para N temas independientes hacen falta N procesos en N directorios.

---

## 6. Hechos operativos que hay que tener a mano  **[V]**

- **Push notifications**: con RC activo, `/config` → *Push when Claude decides* y/o
  *Push when actions required*. Claude decide cuándo pushear (típico: termina una tarea
  larga, o necesita una decisión). Se puede pedir en el prompt: «avisame cuando terminen
  los tests». No hay configuración por evento.
- **Comandos que NO andan desde el teléfono**: los que sólo existen en la terminal, como
  `/plugin` y `/resume`.
- **Comandos que sí andan**, con argumento: `/model sonnet`, `/effort high`, `/fast`,
  `/rename`, `/config key=value`, `/autocompact 500k`, más los de salida de texto
  (`/compact`, `/clear`, `/context`, `/usage`, `/recap`).
- **Adjuntar desde el teléfono**: fotos (Claude las ve directo) y archivos (Claude Code los
  baja a tu máquina y los pasa como referencias `@`).
- **Sobrevive interrupciones**: si el laptop duerme o se cae la red, reconecta solo y
  entrega en cola los updates de subagentes/workflows.
- **Transcript**: mientras RC está conectado, el transcript (tus mensajes, respuestas y
  actividad de herramientas) **se guarda en servidores de Anthropic** para sincronizar
  entre devices y poder reconectar. La ejecución y el acceso al filesystem siguen locales.
  Organizaciones con **Zero Data Retention no pueden habilitar Remote Control**.
- **Trusted Devices** (beta, Team/Enterprise): exige device enrolado + login de menos de
  18 h, con step-up biométrico. Aplica sólo a RC.
- **Recuperar sesiones**: si matás el servidor con Ctrl+C, `claude remote-control` las
  trae de vuelta; `--continue` trae la que arrancó; `--session-id <id>` una puntual.
  **Ventana de ~4 horas.**
- **Para que sobreviva a que cierres el SSH**: arrancar dentro de **`tmux` o `screen`**.
  Lo dice la doc explícitamente.

---

## 7. Salida del pase 1

El caso existe, es real, y está **mal descripto en tres puntos**: el producto (son dos y
tienen propiedades opuestas), el sandbox (es la máquina local, no la VM, y hoy la VM es de
16 cores), y la persistencia (hay pérdidas documentadas, y el mérito es de la disciplina
documental, no del producto). La «desventaja» y su remedio (`/clear`) están mal
identificados y se corrigen en el pase 3.

**Siguiente**: pase 2 — desarmar las ventajas contra el chat en mecanismos concretos.
