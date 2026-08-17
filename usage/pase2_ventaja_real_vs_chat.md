# Pase 2 — La ventaja sobre el chat, desarmada en mecanismos

> Objetivo: dejar de decir «es mejor» y decir **qué mecanismo** produce la diferencia, con
> el contraejemplo del chat al lado. Regla de esta pasada: si una ventaja no se puede
> apoyar en un mecanismo nombrable, se cae.

---

## 0. La comparación bien planteada

Comparar «Claude Code desde el celular» con «Claude chat» **no es comparar dos interfaces**.
Es comparar dos cosas distintas:

- **Chat** = una conversación con un modelo, con herramientas genéricas y un sandbox
  efímero. El estado vive en la conversación.
- **Claude Code (con RC)** = un **agente residente en un proyecto**, con el estado en el
  filesystem y en git. La conversación es descartable; el proyecto no.

El teléfono no cambia nada de eso: es la **ventana**. Por eso la pregunta útil no es
«¿el celular sirve?» sino **«¿qué gano por tener el estado afuera de la conversación?»**.

---

## 1. Ventaja 1 — Ejecución con tus toolchains

**Mecanismo**: el proceso corre en tu máquina, con tu PATH, tus licencias y tus datos.

| Concreto en este proyecto | En el chat |
|---|---|
| Julia 1.12.6 con `lgamma` propio (no hay `SpecialFunctions`) | no está |
| CP-SAT / OR-Tools validado 10/10, Gurobi para `computeIIS` | no está |
| `az` autenticado contra la suscripción, VM `erdos`, blob `arieliastorage` | no está |
| MCP `powerbi-modeling` (20 tools), `microsoft-docs` | no está |
| el repo entero con 40+ notas técnicas y `paper/validaciones/` | hay que pegarlo |

El sandbox de análisis del chat es real pero es **efímero y ajeno**: no tiene tu Julia, no
tiene tu VM, no tiene tus 106 certificados, y cuando la conversación termina se va.

**Etiqueta: ventaja estructural, no de grado.** No es «más rápido»; es que la tarea
directamente no existe en el chat.

---

## 2. Ventaja 2 — El contexto es un artefacto versionado, no un recuerdo

**Mecanismo**: `CLAUDE.md` **se relee en cada request**. Es un archivo, entonces:

- se **diffea** (`git log CLAUDE.md` cuenta la evolución del entendimiento del problema);
- se **revierte** si una corrección estaba mal;
- se **cita** («ninguna nota declara el estado global, sólo el suyo, y apunta acá»);
- se **audita** — hay una regla del propio proyecto que exige que las correcciones lleguen
  primero a `CLAUDE.md` y `MAPA.md`, y que se cierren con un `grep` sobre el repo vivo.

En el chat el equivalente es la memoria del producto: **no es un artefacto que puedas
diffear, revertir ni citar**, y no tiene autoridad declarada. En un proyecto de 46 años de
antigüedad matemática y ~9 meses de trabajo propio, donde el 2026-08-09 se declararon
**tres estados globales incompatibles el mismo día**, la diferencia entre «recuerdo» y
«archivo con autoridad» es la diferencia entre poder seguir y no poder.

**Ésta es la ventaja más fuerte y la peor comunicada.** El usuario la llamó «persistencia»,
que suena a comodidad. Es más que eso: es **gobernanza del contexto**.

---

## 3. Ventaja 3 — Trabajo largo asíncrono, y el teléfono como superficie de *decisión*

**Mecanismo**: procesos en background + notificaciones push + aprobación de permisos remota.

El patrón real del proyecto: una celda de `sigma_celda.jl` tarda de 12 s (lg=12) a
**9 min 04 (lg=14)**, con un factor **×46 por cada +2 en `lg`**; las corridas `bestia`
son de **4–7 horas**. Ese régimen tiene un cuello que no es de cómputo: es
**la latencia entre «Claude necesita una decisión» y «el humano contesta»**.

Sin teléfono, esa latencia es *hasta que vuelvas al escritorio*. Con teléfono:
- `Push when actions required` ⟹ llega el prompt de permiso o el `AskUserQuestion`;
- `Push when Claude decides` ⟹ llega el aviso de que terminó;
- se puede pedir en el prompt: «avisame cuando terminen los tests».
- Claude Code **no** manda push mientras estás tipeando en la terminal conectada (y con
  `CLAUDE_CLIENT_PRESENCE_FILE` se puede extender a «mientras estés en la máquina»).

Además hay dos recordatorios propios del producto que apuntan justo a este uso: cuando un
turno se pasa de largo aparece **«Still working — Check in from your phone»**, y después de
varios permisos seguidos aparece **«Approve tool calls from your phone»**.

En el chat no hay nada equivalente **porque no hay trabajo de horas que desbloquear**.

**Asimetría de ancho de banda, y es el corazón del caso:**

| Desde el teléfono | Calidad |
|---|---|
| escribir un prompt largo y preciso | mala |
| leer qué está haciendo | buena |
| decidir entre dos opciones | muy buena |
| aprobar/rechazar una herramienta | muy buena, **y riesgosa** (pase 3) |
| redirigir con una frase corta | muy buena |

⟹ El teléfono **no es una terminal chica: es un botón de decisión**. La presentación tiene
que decir esto, porque cambia cómo se usa: se prepara el trabajo en el escritorio y se
*destraba* desde el teléfono.

---

## 4. Ventaja 4 — Continuidad multi-superficie

**Mecanismo**: la conversación y el progreso de subagentes y workflows quedan **en sync en
todos los devices conectados**, y se puede mandar mensajes desde terminal, browser y
teléfono **indistintamente**. Al conectarte, el device te muestra los subagentes y workflows
que ya estaban corriendo.

Es una sola sesión con tres ventanas, no tres sesiones. En el chat, cambiar de dispositivo
te da la misma conversación pero **no hay proceso al que volver**: no hay nada corriendo.

---

## 5. Ventaja 5 — Trazabilidad y reproducibilidad

**Mecanismo**: git + documentos.

`git log` de este repo es un registro de **por qué** se llegó a cada conclusión:
«Sexta refutación propia: la estabilidad NO sale de formas cuadráticas sobre F_2»,
«Advertencia: (P-3) está cerrada en su versión EXACTA, que no es la que la prueba
necesita». En el chat, el registro es un scroll: no se puede bisectar, no se puede citar
en un paper, y no se puede pasar a otra persona (`PARA_EL_QUE_SIGA.md` existe precisamente
para eso).

Corolario que ya pagó el proyecto: **«commitear los JSON que respaldan un paper»** — el
dataset de 106 certificados se perdió por no estar en git, con el paper ya enviado. La
trazabilidad no es automática, pero **el lugar para ejercerla existe**, y en el chat no.

---

## 6. Ventaja 6 — Reglas y automatización propias

**Mecanismo**: skills, hooks, subagentes, workflows, allowlist de permisos, cron.

Este proyecto tiene ~14 skills propias, MCP servers, reglas de trabajo codificadas
(«una decisión a la vez», «todo criterio nuevo se corre PRIMERO sobre el caso exacto»,
«fijar el criterio de corte ANTES de medir»). Eso es **método ejecutable**, no preferencia.
Desde el teléfono, todo eso sigue vigente: no hay que reexplicarlo.

En el chat se pueden dar instrucciones, pero se vuelven a dar, y no hay hooks que las hagan
cumplir.

---

## 7. Ventajas que hay que **descartar** porque no se sostienen

- ❌ **«Es más barato»** — Remote Control necesita Pro/Max/Team/Enterprise, y las sesiones
  cloud **comparten rate limits** con el resto del uso. Sumale la VM. Es *más caro*.
- ❌ **«Es más cómodo»** — tipear en el teléfono es peor. La comodidad no es el argumento.
- ❌ **«Es más privado»** — es al revés: con RC conectado el transcript **se guarda en
  servidores de Anthropic**. La ejecución es local, el transcript no.
- ❌ **«El celular te da los 80 cores»** — te da la máquina que corre `claude`; los cores
  llegan por ssh, y hoy la VM vigente tiene 16.
- ❌ **«No hay que mantener nada»** — hay que mantener un proceso vivo y una máquina
  despierta. Es lo contrario del chat.

Sacar estas cinco de la presentación es lo que la hace defendible.

---

## 8. Dónde gana el chat normal (obligatorio decirlo)

1. **Arranque cero**: no hay proceso que mantener, ni máquina despierta, ni workspace trust,
   ni versión mínima de CLI.
2. **Temas efímeros y sin herramientas**: redactar, traducir, leer un PDF, pensar en voz
   alta. Montar un proyecto para eso es sobreingeniería.
3. **Riesgo cero sobre tus archivos**: en el chat nada puede tocar tu disco. Desde el
   teléfono, aprobar un permiso a ciegas sí puede.
4. **Compliance**: si la organización exige **Zero Data Retention**, Remote Control
   **no se puede habilitar**. El chat sí.
5. **Sin dependencia de red del host**: en modo servidor, ~10 min sin red y el proceso
   `claude remote-control` **sale**.
6. **Amplitud**: para una pregunta que no vive en ningún repo, el chat es la herramienta
   correcta y no hay debate.

**Regla de decisión candidata**: si la tarea **no toca tu filesystem y no dura horas**,
el chat gana. Si toca tu filesystem **o** dura horas, gana Claude Code — y el teléfono es
lo que hace que «dura horas» deje de costarte el día.

---

## 9. Salida del pase 2

Sobreviven seis ventajas, todas con mecanismo nombrable: ejecución con toolchains propias,
contexto versionado, asincronía con push, continuidad multi-superficie, trazabilidad, y
método ejecutable. Se descartan cinco. Y el reencuadre central es:
**el teléfono es un botón de decisión, no una terminal chica.**

**Siguiente**: pase 3 — atacar todo esto de frente.
