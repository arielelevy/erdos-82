# Pase 4 — Rediseño: dónde vive el host, y con qué protocolo

> Objetivo: convertir los ataques que entraron en un diseño. El pase 3 mostró que
> **el problema de ingeniería es la elección del host**, no el teléfono.
> Criterio de elección fijado *antes* de comparar (regla del proyecto):
> **(i)** sobrevive a que cierres todo, **(ii)** conserva las herramientas que la tarea
> necesita, **(iii)** costo sostenible, **(iv)** superficie de datos aceptable.

---

## 1. Las cuatro arquitecturas

### A — Laptop-host (lo que hay hoy)
`claude --rc` (o `/rc`) en Windows, en `D:\Apps\Teorema`. La VM `erdos` cuelga atrás por ssh.

- ✅ Cero cambios. Repo, git, `CLAUDE.md`, skills y **los MCP de Windows**
  (`powerbi-modeling`, `microsoft-docs`) disponibles desde el teléfono.
- ✅ Superficie de datos mínima más allá del transcript.
- ❌ **Falla (i)**: si el Windows duerme o cerrás la terminal, la sesión se cae.
  Ventana de recuperación **~4 h**.
- ❌ Punto único de falla, y es el eslabón más frágil de la cadena.

**Veredicto**: correcta para el día a día (Power BI / Fabric / consultoría), donde las MCP
locales *son* el punto y las tareas duran minutos, no horas.

### B — VM-host: `tmux` + `claude remote-control` **en la VM**
El repo clonado en la VM, Claude Code corriendo ahí adentro, resultados al blob.

- ✅ **Cumple (i)**: la doc lo dice explícito — para que sobreviva a que cierres el SSH,
  arrancarlo dentro de `tmux` o `screen`. Cerrás la notebook y sigue.
- ✅ La máquina que corre el agente **es** la que tiene los cores: se van los saltos por ssh,
  y `ORTools_jll` **sí instala y carga en Linux** (verificado en la VM el 2026-08-14), o sea
  CP-SAT nativo desde Julia es viable ahí.
- ❌ **Choca con el auto-shutdown de las 19:00** (`shutdown-computevm-erdos`, DevTest Labs,
  Enabled). Sin posponer/omitir la instancia, el host muere a las 19:00 — y ahora se lleva
  puesta *también* la sesión, no sólo la corrida.
- ❌ Sin los MCP de Windows.
- ❌ **Choca con (iii)**: prendida 24/7 cuesta **3×** lo que cuesta 8 h/día, y la regla
  adoptada es **deallocar al terminar**.

**Veredicto**: correcta **durante** una campaña de cómputo largo, no como estado permanente.

### C — Claude Code on the web (sandbox cloud)
Sin infraestructura propia: repo de GitHub, VM fresca de Anthropic, N tareas en paralelo,
arrancable **desde el teléfono sin nada prendido**.

- ✅ **Cumple (i) y (iii)** sin esfuerzo. Es lo único de la lista que se **arranca** desde el
  teléfono; las otras tres sólo se **conectan** a algo ya corriendo.
- ❌ **Falla (ii) fuerte**: entorno fresco. No tiene Julia 1.12.6 con el `lgamma` propio, ni
  CP-SAT validado 10/10, ni `az` contra la suscripción, ni el blob, ni los MCP locales.
- ❌ No es persistente en el sentido que le importa a este proyecto.

**Veredicto**: la herramienta correcta para tareas acotadas y bien definidas sobre repos de
GitHub. La incorrecta para Erdős #82.

### D — Host chico siempre prendido + VM grande on-demand ★
Una VM **chica** (2 cores) siempre prendida corre `claude remote-control` en `tmux` y tiene el
repo. El cómputo pesado se despacha a `erdos`, que se **arranca y desalloca por `az`** desde
la propia sesión.

- ✅ **Cumple (i)**: el host nunca se duerme y no tiene auto-shutdown propio.
- ✅ **Cumple (iii)**: pagás 24/7 sólo el host chico; los 16 (u 80) cores se pagan por hora usada.
- ✅ El agente puede **prender la VM grande solo** cuando la necesita y desallocarla al
  terminar — que es justo la regla que hoy se cumple a mano.
- ⚠ Hay que montarlo: clonar repo, venv, `ortools`, `gurobipy`, clave, blob (el setup en
  `~/erdos` ya está resuelto una vez y está documentado).
- ❌ Sin los MCP de Windows (se resuelve dejando A en paralelo para eso).

**Veredicto**: **es la arquitectura correcta para el proyecto largo**, y es la única que
satisface los cuatro criterios a la vez.

---

## 2. Tabla de decisión

| | **A** laptop-host | **B** VM-host | **C** cloud sandbox | **D** host chico + VM on-demand |
|---|---|---|---|---|
| Sobrevive a cerrar todo | ✗ | ✓ (con `tmux`) | ✓ | **✓** |
| Auto-shutdown 19:00 lo mata | — | **✗ sí** | — | **no** |
| Tus toolchains (Julia, CP-SAT, `az`) | ✓ | ✓ | ✗ | **✓** |
| MCP locales de Windows | **✓** | ✗ | ✗ | ✗ |
| Se **arranca** desde el teléfono | ✗ | ✗ | **✓** | ✗ |
| Costo de infra | 0 | alto (24/7) | 0 | **bajo** |
| Esfuerzo de montaje | 0 | bajo | 0 | medio |
| Para qué sirve | día a día, Power BI/Fabric | campaña de cómputo | bugfix acotado en GitHub | **Erdős #82** |

**Recomendación**: **las tres útiles a la vez, por tipo de trabajo** — **D** para #82,
**A** para consultoría, **C** para lo acotado en GitHub. El teléfono es la misma ventana para
las tres, y la lista de sesiones en `claude.ai/code` es el conmutador.

---

## 3. Protocolo operativo — nueve puntos

**Antes de salir de la máquina** (esto es lo que hace que el teléfono funcione):

1. **Dejar prendido lo que quieras poder tocar.** El teléfono se conecta a sesiones
   existentes; no crea procesos. Lo que no dejaste corriendo, no existe hasta que vuelvas.
2. **Allowlist en `.claude/settings.json`** para todo lo repetitivo y de sólo lectura
   (la skill `fewer-permission-prompts` lo genera desde los transcripts). **Todo lo
   destructivo queda afuera, a propósito.** Éste es el remedio al riesgo #1.
3. **Push prendido**: `/config` → *Push when Claude decides* + *Push when actions required*.
4. **Pedirlo en el prompt** cuando importa: «avisame cuando termine el barrido».
5. **Guardado incremental** en todo script de más de ~20 min. La regla vale sola, pero desde
   el teléfono vale doble porque no ves el reloj de apagado.
6. **Posponer u omitir la instancia del auto-shutdown** si la corrida cruza las 19:00.

**Desde el teléfono**:

7. **Qué sí**: leer avances · decidir entre opciones ya planteadas · aprobar lo que ya está en
   el allowlist · redirigir con una frase · lanzar algo ya escrito · pedir un resumen.
   **Qué no**: fijar criterios de corte · leer un barrido y concluir · aceptar algo como
   probado · cambiar etiquetas *Probado/Reducción/Abierto/Condicional* · escribir manuscrito.
8. **Si un permiso no se entiende en 5 segundos: rechazar.** Rechazar es recuperable.
9. **`/clear` corta un sub-tema, no cambia de tema** — y borra la conversación **también en el
   escritorio conectado**. No usarlo desde el teléfono si hay una sesión abierta allá.

---

## 4. El ROI, en las unidades del proyecto

El valor del teléfono **no es comodidad: es latencia de decisión**. Y en este proyecto la
latencia tiene precio porque la ventana de cómputo está acotada por el apagado de las 19:00.

**Escenario medido con los números del repo** (`sigma_celda.jl`, modo `bestia`):
`lg=14 (k=4) → 9 min 04` por celda.

| | Sin teléfono | Con teléfono + push |
|---|---|---|
| Aparece un bloqueo a las 15:00 | — | — |
| Se contesta | ~18:00 (al volver al escritorio) | ~15:05 |
| VM ociosa | **~3 h** | ~5 min |
| Celdas `lg=14` perdidas | **~19** | ~0 |
| Ventana útil hasta las 19:00 | 1 h de 4 | 3 h 55 de 4 |

⟹ **Un solo bloqueo destrabado a tiempo recupera ~3 h de VM y ~19 celdas.** Eso es el
argumento, y es verificable con los tiempos que ya están medidos.

Contra-argumento a tener en la manga: esto sólo aplica si **de verdad** hay bloqueos que
esperan a un humano. Si el trabajo es autónomo de punta a punta, el teléfono no compra nada.
En este proyecto sí hay bloqueos —la regla «una decisión a la vez» los garantiza— así que
aplica.

---

## 5. Plan de validación, con criterios prefijados *antes* de correrlo

Regla del proyecto: fijar el criterio de corte antes de medir. Entonces:

| Prueba | Criterio de éxito, fijado ahora |
|---|---|
| **V1** — `claude --rc` en Windows, QR, mandar 3 mensajes desde el teléfono | los 3 llegan y la respuesta se ve en terminal y teléfono |
| **V2** — dejar corriendo algo de 15 min y bloquear el laptop | llega el push al terminar; la sesión reconecta sola |
| **V3** — aprobar un permiso desde el teléfono | el permiso se muestra **completo y legible**; si aparece truncado, **V3 falla** y el allowlist pasa de recomendable a obligatorio |
| **V4** — `tmux` + `claude remote-control` en la VM, cerrar el SSH | la sesión sigue online en `claude.ai/code` |
| **V5** — matar el servidor y recuperar con `--continue` | vuelve la misma sesión, dentro de la ventana de ~4 h |
| **V6** — `/clear` desde el teléfono con el escritorio abierto | **se espera que borre las dos**; si borra las dos, la regla del punto 9 queda confirmada, no refutada |

V3 y V6 están escritas para poder **fallar**: si V3 pasa, el allowlist sigue siendo buena
práctica pero deja de ser el remedio crítico; si V6 no borra las dos, el punto 9 se cae.

---

## 6. Salida del pase 4

- El host correcto para #82 es **D** (host chico siempre prendido + VM grande on-demand);
  **A** se queda para consultoría y **C** para lo acotado en GitHub.
- El riesgo #1 (aprobar a ciegas) se mitiga **antes** de salir de la máquina, con allowlist.
- El ROI se expresa en **latencia de decisión**, y en este proyecto vale ~3 h de VM por
  bloqueo destrabado.
- Hay seis pruebas con criterio prefijado, dos de ellas escritas para poder fallar.

**Siguiente**: pase 5 — qué claim sobrevive con qué etiqueta, y el guion de la presentación.
