# Pase 5 — Claims etiquetados y guion de la presentación

> Regla que gobierna esta pasada: **nada entra a un slide sin etiqueta.**
> **[V]** verificado en docs oficiales · **[M]** medido en esta sesión · **[D]** derivado ·
> **[O]** criterio de diseño.

---

## 1. Tabla de claims

| # | Claim | Etiqueta |
|---|---|---|
| 1 | Remote Control corre la sesión en tu máquina; web y móvil son una ventana | **V** |
| 2 | Tu filesystem, tus conectores y la configuración del proyecto siguen disponibles | **V** |
| 3 | Necesita suscripción; **las API keys y los tokens de larga duración no sirven** | **V** |
| 4 | Sólo HTTPS saliente; no abre puertos entrantes | **V** |
| 5 | El transcript se guarda en servidores del proveedor mientras está conectado | **V** |
| 6 | Con Zero Data Retention **no se puede habilitar** | **V** |
| 7 | Desde el teléfono **no se arranca** una sesión: sólo se conecta a una que ya corre | **V** |
| 8 | Se pueden adjuntar fotos y archivos desde el teléfono | **V** |
| 9 | Notificaciones push al terminar algo largo o al necesitar una decisión | **V** |
| 10 | El proceso local debe seguir vivo; para sobrevivir a cerrar un SSH, `tmux`/`screen` | **V** |
| 11 | Ciertas variables de privacidad/telemetría **desactivan Remote Control** | **V** |
| 12 | *Code on the web* corre en un sandbox fresco del proveedor, sin tus herramientas | **V** |
| 13 | La librería de generación **no estaba instalada**; se instaló una vez | **M** |
| 14 | Generador: **777 líneas** = **221 de motor reusable** + **556 de contenido** | **M** |
| 15 | **3** ciclos generar→renderizar→mirar→corregir | **M** |
| 16 | **19 slides exportadas a PNG 1600×900** automatizando la app instalada | **M** |
| 17 | **4 defectos** encontrados mirando, invisibles en el código: 2 títulos de dos líneas pisando el subtítulo, 2 tablas solapando su nota | **M** |
| 18 | Generar un `.pptx` de 19 slides tarda **menos de un segundo** | **M** |
| 19 | Punto de cruce `N* = S / (C_chat − c')` | **D** |
| 20 | El reuso baja `c'`: librería + 221 líneas + paleta + bucle de verificación | **D** |
| 21 | **Si N = 1, chat gana** | **D** |
| 22 | «Potente» y «persistente» son propiedades distintas; acá paga la segunda | **O** |
| 23 | Para presentaciones, **el cómputo es el recurso menos relevante** | **O** |
| 24 | La diferencia fuerte no es generar el archivo: es **verificarlo** | **O** |
| 25 | El generador es activo **y** pasivo; generar si el contenido es sistemático, plantilla si es humano | **O** |
| 26 | El escritorio produce, **el teléfono juzga** | **O** |
| 27 | Para documentos, el host correcto es **tu propia máquina** (es la única con las apps) | **O** |
| 28 | El riesgo propio es aprobar a ciegas; se mitiga **antes**, con permisos acordados | **O** |

**Prohibido en los slides**: «tengo un sandbox de N cores» como ventaja (18+23), «es más
barato» (pide suscripción y el chat también está incluido), «es más privado» (al revés: 5),
«no hay que mantener nada» (10), «es más cómodo» (escribir en el teléfono es peor).

---

## 2. Mensaje central

> **Lo que se reusa no es potencia: son dependencias, código, aplicaciones instaladas,
> credenciales y convenciones. Por eso Claude Code gana en el segundo entregable, no en el
> primero — y gana por poder *verificar* lo que produjo, no por poder producirlo.**

Tres corolarios:

1. **El primer entregable en un entorno propio es más lento.** El caso se justifica en el N+1.
2. **Lo que chat no puede a ningún N** (usar tus apps, tu identidad, tu destino) es un
   argumento más fuerte que el ahorro de tiempo.
3. **El teléfono es una superficie de juicio, no de redacción.**

---

## 3. Guion — 17 slides

| # | Título | Contenido |
|---|---|---|
| 1 | **Claude Code remoto vs Claude chat** | Portada. Sub: *Para producir un entregable, ¿reusar recursos compensa tener un entorno propio?* |
| 2 | **La pregunta bien planteada** | No es «cuál es mejor». Es: qué recurso se reusa, y si va a haber un N+1. Las tres afirmaciones a probar (A1 amortización, A2 capacidad, A3 teléfono) |
| 3 | **Potente ≠ persistente** | El error de encuadre. Generar el archivo tarda <1 s; ningún core mejora un slide. Lo que paga es la persistencia |
| 4 | **Los siete recursos reusables** | Tabla R1–R7 con «¿lo tiene chat?». Marcar los cuatro que mueven la aguja acá, y que R7 casi nunca |
| 5 | **Dos productos remotos, y sólo uno reusa lo tuyo** | Remote Control vs sandbox del proveedor. El segundo, en este eje, se parece más a chat que a Claude Code |
| 6 | **El modelo de costo** | `S + c` la primera vez, `c'` después. `N* = S/(C_chat − c')`. Las tres lecturas, incluida «si N=1, chat gana» |
| 7 | **Caso medido: esta presentación** | Tabla de lo que pasó: librería instalada una vez, 221+556 líneas, 3 ciclos, 19 renders |
| 8 | **Lo que decide no es generar: es verificar** | Los 4 defectos invisibles en el código. Requiere la app instalada. **Capacidad, no costo** |
| 9 | **Cinco cosas que chat no puede a ningún N** | Apps locales · tu identidad · destino real · durar horas · convenciones que se aplican solas |
| 10 | **Dónde gana el chat, siempre** | Arranque cero · el entregable único · riesgo nulo sobre tus archivos · compliance · amplitud |
| 11 | **El escritorio produce, el teléfono juzga** | Tabla de ancho de banda + el ciclo de trabajo. Y el límite: desde el teléfono no se arranca nada |
| 12 | **Challenge 1 y 2** | El «sandbox potente» no es el argumento (cambia el fundamento) · si N=1, chat gana, sin atenuantes |
| 13 | **Challenge 3: el generador también es un pasivo** | Mantenimiento · acopla diseño a código · la plantilla nativa como alternativa. Regla: generar si el contenido es sistemático |
| 14 | **Challenge 4, 5 y 6** | Fragilidad del host (tabla corta) · aprobar a ciegas y su remedio contraintuitivo · transcript y ZDR |
| 15 | **El test de cuatro preguntas** | P1 repetición · P2 marca/plantilla · P3 datos de un sistema tuyo · P4 alguien lo tiene que encontrar. Lectura del resultado |
| 16 | **Dónde vive el host, y montaje mínimo** | Tabla A/B/C → para documentos gana **tu máquina**. Los cinco pasos de montaje |
| 17 | **Veredicto y qué medir en el #2** | Lo que sobrevive y con qué condición. M1–M5, con M2 y M5 escritas para poder fallar |

---

## 4. Forma

- Español, términos técnicos en inglés. `.pptx` 16:9 editable, fuente del sistema.
- Paleta: fondo casi blanco, tinta azul-negra, acento naranja quemado, secundario verde
  petróleo. Portada y cierre invertidos.
- Cada dato duro con su etiqueta `[V]/[M]/[D]/[O]` en gris chico.
- **Ningún ejemplo atado a un proyecto en particular.** El único caso concreto es *esta
  presentación*, porque es reproducible por quien lea.
