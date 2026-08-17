# Pase 5 — Síntesis, etiquetado de claims y guion de la presentación

> Objetivo: (a) dejar cada afirmación con su etiqueta antes de que salga a un slide —
> misma disciplina que el repo aplica a los teoremas—, (b) fijar el mensaje central,
> (c) escribir el guion slide por slide para que el armado sea mecánico.
> Regla que gobierna esta pasada: **nada sale con etiqueta superior a su estado interno.**

---

## 1. Tabla de claims — nada entra a un slide sin etiqueta

**V** = verificado en docs oficiales · **P** = propio del setup, verificable en el repo ·
**D** = derivado (aritmética sobre V/P) · **O** = opinión / criterio de diseño

| # | Claim | Etiqueta |
|---|---|---|
| 1 | Remote Control corre la sesión en tu máquina; web/móvil son una ventana | **V** |
| 2 | Filesystem, MCP, tools y config del proyecto siguen disponibles desde el teléfono | **V** |
| 3 | Necesita Pro/Max/Team/Enterprise; **API keys no sirven** | **V** |
| 4 | Sólo HTTPS saliente; nunca abre puertos entrantes | **V** |
| 5 | El transcript se guarda en servidores de Anthropic mientras RC está conectado | **V** |
| 6 | ZDR ⟹ no se puede habilitar Remote Control | **V** |
| 7 | `/clear` resetea la conversación **también en los devices conectados** | **V** |
| 8 | `/resume` no le pasa la historia previa al device conectado | **V** |
| 9 | Modo servidor: `--capacity` default **32**, `--spawn same-dir\|worktree\|session` | **V** |
| 10 | Recuperar sesiones tras Ctrl+C: ventana de **~4 h** | **V** |
| 11 | Modo servidor sin red: el proceso sale a los **~10 min** | **V** |
| 12 | Heartbeats fallando **~30 min** ⟹ desconecta | **V** |
| 13 | Diálogos reenviados (no permisos / no `AskUserQuestion`) expiran a los **5 min** (`dialogExpiry`) | **V** |
| 14 | `/plugin` y `/resume` son local-only; `/model`, `/effort`, `/config` andan con argumento | **V** |
| 15 | Para sobrevivir al cierre del SSH: `tmux` / `screen` | **V** |
| 16 | `DISABLE_TELEMETRY`, `DO_NOT_TRACK`, `CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC`, `DISABLE_GROWTHBOOK` **desactivan RC** | **V** |
| 17 | Code on the web = VM cloud fresca (Ubuntu 24.04), repo de GitHub, git por proxy | **V** |
| 18 | Las sesiones cloud comparten rate limits con el resto de Claude Code | **V** |
| 19 | La VM vigente es `erdos`, **16 cores / 31 GB**; la de 80 (`erdos2`) es histórica | **P** |
| 20 | Claude Code corre en Windows; la VM cuelga atrás por ssh / `az` / blob | **P** |
| 21 | Auto-shutdown DevTest Labs a las **19:00**; costó **7 corridas `bestia` de 4–7 h** el 16/08 | **P** |
| 22 | `sigma_celda.jl`: `lg=12 → 11,9 s`, `lg=14 → 9 min 04`, **×46 por cada +2 en `lg`** | **P** |
| 23 | `ORTools_jll` instala y carga en Linux (VM), roto en Windows | **P** |
| 24 | El aparato de persistencia (CLAUDE.md, MAPA, estado, historia) **lo escribió el usuario** | **P** |
| 25 | Un bloqueo destrabado a tiempo recupera ~3 h de VM ≈ ~19 celdas `lg=14` | **D** (de 21+22) |
| 26 | VM 24/7 cuesta **3×** VM 8 h/día | **D** |
| 27 | El teléfono es un botón de decisión, no una terminal chica | **O** — el reencuadre central |
| 28 | La «temática predefinida» es el mecanismo, no la desventaja | **O**, apoyada en 2+24 |
| 29 | El riesgo #1 es aprobar a ciegas; se mitiga con allowlist **antes** de salir | **O**, apoyada en 2+7 |
| 30 | Arquitectura recomendada: **D** (host chico siempre prendido + VM grande on-demand) | **O**, apoyada en 15+21+26 |

**Prohibido en los slides**: «es más barato» (es más caro: 3+18+26), «es más privado» (es al
revés: 5), «no hay que mantener nada» (10+11+12), «el celular te da 80 cores» (19+20),
«es más cómodo» (tipear en el teléfono es peor).

---

## 2. Mensaje central — una sola frase

> **El teléfono no te da una terminal chica: te da un botón de decisión sobre un proyecto que
> ya tiene estado, herramientas y reglas propias. Lo que hay que diseñar no es el teléfono —
> es dónde vive el host y qué está permitido aprobar sin mirar.**

Tres corolarios que la presentación tiene que dejar clavados:

1. La «temática predefinida» **no es el precio**: es el producto.
2. «No se desecha nada» es falso — persiste **el proyecto**, no la conversación, y eso está bien.
3. El trabajo de ingeniería está en **elegir el host**, no en el celular.

---

## 3. Guion — 19 slides

| # | Título del slide | Contenido |
|---|---|---|
| 1 | **Claude Code desde el celular** | Portada. Subtítulo: *Un agente residente en tu proyecto, con el teléfono como botón de decisión.* Fecha, autor, «análisis en 5 pasadas — `usage/`» |
| 2 | **El caso, en una línea** | Qué es / qué no es. Las 4 afirmaciones originales, con marca de cuáles se sostienen |
| 3 | **Son dos productos, no uno** | Tabla RC vs Code on the web. La confusión no es inocua: son **opuestos** en los dos ejes que importan |
| 4 | **La arquitectura real, hoy** | Diagrama teléfono → API → Windows → VM/blob. «RC te entrega tu máquina, no la VM» |
| 5 | **Qué es «temática predefinida»** | = directorio + `CLAUDE.md` + skills + MCP + permisos. **Es el mecanismo, no el costo** |
| 6 | **Ventajas con mecanismo (1–3)** | Ejecución con tus toolchains · Contexto versionado, no recuerdo · Asincronía con push |
| 7 | **Ventajas con mecanismo (4–6)** | Continuidad multi-superficie · Trazabilidad (git) · Método ejecutable (skills, hooks, allowlist) |
| 8 | **El reencuadre** | Tabla de ancho de banda del teléfono: escribir mal / leer bien / decidir muy bien / aprobar muy bien **y riesgoso** |
| 9 | **Challenge 1 — «no se desecha nada» es falso** | 7 corridas perdidas el 16/08 · `/clear` y `/resume` · ventana de 4 h. Reescritura defendible |
| 10 | **Challenge 2 — la desventaja está mal puesta** | Pedir CC sin tema = pedir chat. **`/clear` no cambia de tema.** La desventaja real: 1 sesión = 1 directorio; no se **arranca** desde el teléfono |
| 11 | **Challenge 3 — la fragilidad está en el host** | Tabla de 8 modos de falla con remedio + las 4 env vars que apagan RC sin avisar |
| 12 | **Challenge 4 — el riesgo #1** | Aprobar a ciegas. Blast radius real. Remedio contraintuitivo: **no aprobar mejor, aprobar menos** |
| 13 | **Challenge 5 — datos y compliance** | Transcript en servidores de Anthropic · ZDR bloquea RC · Trusted Devices · separar por directorio |
| 14 | **Lo que NO hay que decir / dónde gana el chat** | Las 5 ventajas descartadas + los 6 casos donde el chat gana. Regla de decisión |
| 15 | **Cuatro arquitecturas** | Tabla A/B/C/D contra los 4 criterios |
| 16 | **La recomendación** | **D** para #82 · **A** para consultoría · **C** para GitHub acotado. Una ventana, tres hosts |
| 17 | **Protocolo — 9 puntos** | 6 antes de salir de la máquina + 3 desde el teléfono |
| 18 | **El ROI: latencia de decisión** | Tabla 15:00→18:00 vs 15:00→15:05. ~3 h de VM, ~19 celdas `lg=14` |
| 19 | **Veredicto y qué probar** | El caso sobrevive **corregido en 4 puntos**. Las 6 pruebas V1–V6 con criterio prefijado; V3 y V6 escritas para poder fallar |

---

## 4. Decisiones de forma

- **Idioma**: español, términos técnicos en inglés (Remote Control, allowlist, push).
- **Formato**: `.pptx` 16:9 real, editable. Generado con `python-pptx` 1.0.2.
- **Paleta**: fondo casi blanco `#FCFCFD`, tinta `#101828`, gris `#667085`,
  acento naranja quemado `#B4531F`, secundario verde petróleo `#0F5C5C`.
  Portada y slide 19 invertidos (fondo `#101828`).
- **Tipografía**: Segoe UI (presente en Windows, no falla al abrir).
- **Densidad**: un titular que afirma algo + 3 a 6 líneas. Las tablas son el contenido, no
  decoración.
- **Marcas de etiqueta**: cada dato duro lleva `[V]` / `[P]` / `[D]` en gris chico. Es lo que
  vuelve la presentación auditable, y es la misma disciplina del repo.

---

## 5. Salida del pase 5 — qué queda dicho

El caso de uso **sobrevive**, y sobrevive más fuerte que como se enunció, con cuatro
correcciones:

1. **Producto**: es Remote Control. *Code on the web* es lo opuesto y también sirve, para otra cosa.
2. **Sandbox**: es tu máquina, con la VM colgada atrás. Hoy 16 cores, no 80.
3. **Persistencia**: persiste el **proyecto**, no la conversación — y el mérito es del
   aparato documental escrito a mano, no del producto.
4. **Desventaja**: no es la temática predefinida (eso es el mecanismo). Es que **una sesión =
   un directorio** y que **desde el teléfono no se arranca nada**, sólo se conecta.

Y agrega dos cosas que no estaban: **el riesgo de aprobar a ciegas** (con su remedio) y
**la elección del host** (con su recomendación).
