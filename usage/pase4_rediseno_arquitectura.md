# Pase 4 — La decisión: cuándo sí, cuándo no, y cómo montarlo

> Los ataques del pase 3 dejaron dos cosas por resolver: **un criterio de decisión** (porque
> «si N = 1 chat gana» es una condición, no un detalle) y **dónde vive el host**.

---

## 1. El test de cuatro preguntas

Se contesta **antes** de empezar, en menos de un minuto:

| | Pregunta | Si es **sí** |
|---|---|---|
| **P1** | ¿Va a haber un **segundo** entregable parecido? | amortización: `c'` se cobra |
| **P2** | ¿Tiene **marca, plantilla o convenciones** que hay que respetar? | R5 + R3 (plantilla y fuentes propias) |
| **P3** | ¿Los **datos** salen de un sistema al que ya estás autenticado? | R4 — chat no puede, a ningún N |
| **P4** | ¿Alguien más lo tiene que **encontrar** dentro de un mes? | R6 — destino real, no descarga |

**Lectura del resultado:**

- **Ningún sí** ⟹ **Claude chat.** Sin discusión y sin culpa: es más rápido, no deja
  infraestructura y no puede tocar tus archivos.
- **Un sí, y es P1** ⟹ frontera. Conviene si el reuso es grande (motor + verificación);
  si el deck es único y editable a mano, chat.
- **P3 en sí** ⟹ **Claude Code**, por capacidad, no por costo. La decisión ya está tomada.
- **Dos o más síes** ⟹ **Claude Code**, y vale montar el entorno bien.

## 2. Dónde vive el host

Tres opciones, contra cuatro criterios (fijados antes de comparar): **sobrevive a que
cierres todo · conserva las apps y credenciales que la tarea necesita · costo · esfuerzo**.

| | **A · tu máquina** | **B · servidor chico siempre prendido** | **C · sandbox del proveedor** |
|---|---|---|---|
| Sobrevive a cerrar todo | ✗ | ✓ (con `tmux`) | ✓ |
| Apps de escritorio instaladas (render, plantillas, fuentes) | **✓** | ✗ | ✗ |
| Tus credenciales / conectores | **✓** | ✓ (si los replicás) | ✗ |
| Se **arranca** desde el teléfono | ✗ | ✗ | **✓** |
| Costo | 0 | bajo | 0 |
| Esfuerzo de montaje | 0 | medio | 0 |

**Recomendación, y depende del entregable:**

- **Para documentos y presentaciones: A, tu máquina.** El recurso decisivo es
  **R3 — las aplicaciones instaladas**, y sólo tu máquina las tiene. La fragilidad (proceso
  vivo, máquina despierta) es tolerable porque estas tareas duran minutos, no horas.
- **B** entra cuando el trabajo dura horas, o cuando querés poder tocarlo con la notebook
  cerrada.
- **C** entra para tareas acotadas sobre un repo, arrancables desde el teléfono sin nada
  prendido — pero **no reusa nada tuyo**, así que no es el caso que estamos evaluando.

⟹ Conclusión que vale subrayar: **para esta clase de tarea, la arquitectura correcta es la
más simple de las tres.** No hace falta montar nada nuevo.

## 3. Montaje mínimo, cinco pasos

1. **Una carpeta por tipo de entregable**, con un archivo de instrucciones del proyecto
   (marca, tono, estructura, «esto no se hace así»). Es R5, y se relee en cada request.
2. **Instalar las dependencias una vez** y anotarlas ahí mismo. Es R1, y no se vuelve a
   pagar.
3. **Separar motor de contenido** en el generador. El motor es el activo; el contenido es
   descartable. En esta sesión: **221 líneas de motor, 556 de contenido**.
4. **Cablear la verificación**: generar → renderizar con la app instalada → **mirar** →
   corregir. Es el paso que la mayoría se saltea, y es el que encontró los cuatro defectos.
5. **Lista de permisos acordada de antemano** para lo repetitivo y de sólo lectura; lo
   destructivo, afuera. Esto es lo que vuelve seguro aprobar desde el teléfono — porque casi
   no hay que aprobar.

Y para el modo remoto: notificaciones push prendidas, y **dejar la sesión corriendo antes de
irte** (desde el teléfono no se arranca nada, sólo se conecta).

## 4. El ciclo de trabajo que sale de todo esto

```
ESCRITORIO                                  TELÉFONO
──────────                                  ────────
definir estructura del argumento
generar  ──► renderizar ──► mirar
   ▲                          │
   └──── corregir ◄───────────┘             ver los renders
                                            «el 7 está cargado, partilo»
                                            aprobar lo que ya está acordado
                                            lanzar un rebuild
```

La asimetría es la clave: **el escritorio produce, el teléfono juzga.** Y juzgar un
entregable visual desde el teléfono funciona bien, porque los renders son imágenes.

## 5. Qué medir en el segundo entregable — criterios fijados ahora

Para no discutir de memoria la próxima vez:

| Medición | Criterio de éxito, fijado antes |
|---|---|
| **M1** — tiempo del deck #2 contra el #1 | si no baja de forma clara, el reuso no era real y hay que revisar qué quedó en el motor |
| **M2** — defectos que encuentra el render | si encuentra **cero**, el bucle de verificación dejó de aportar y se puede aflojar |
| **M3** — cuántas líneas del motor hubo que tocar | si hay que tocar mucho, el motor está acoplado al contenido y hay que separarlo mejor |
| **M4** — permisos que llegaron al teléfono | si son muchos, la lista acordada está incompleta |
| **M5** — ¿hubo un deck #2? | **si no lo hubo, el caso de uso no aplicaba y chat era la respuesta correcta** |

**M2 y M5 están escritas para poder fallar.** M5 en particular: es la que puede declarar
equivocado todo el enfoque, y por eso tiene que estar en la lista.
