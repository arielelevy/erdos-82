# Pase 2 — La ventaja, medida: amortización y capacidad

> Dos mecanismos distintos, que hay que no mezclar:
> **(a) amortización** — chat *puede* hacerlo, pero lo paga entero cada vez;
> **(b) capacidad** — chat *no puede* hacerlo, a ningún volumen.
> Confundirlos es lo que produce argumentos malos en las dos direcciones.

---

## 1. El modelo de costo, explícito

Sea el costo de producir **un** entregable:

```
Claude chat        C_chat            constante, sin setup previo
Claude Code        S + c             la primera vez  (S = montar el entorno)
                   c'                de ahí en adelante,  c' < C_chat
```

**Punto de cruce**: `N* = S / (C_chat − c')`.

Tres lecturas, y las tres importan:

- Si **N = 1**, Claude Code **pierde**: pagás `S` y no lo amortizás nunca. Y no es un
  empate: es una derrota clara.
- Si `c'` es apenas menor que `C_chat` (la tarea no reusa casi nada), `N*` explota y
  tampoco conviene, aunque haya repetición.
- Claude Code conviene cuando **hay repetición Y el reuso es grande** — o cuando entra el
  mecanismo (b), donde el costo ni siquiera es la variable.

⟹ La pregunta operativa no es «¿cuál es mejor?» sino **«¿cuánto vale `c'`, y va a haber un
N+1?»**.

## 2. Caso medido: esta sesión, produciendo esta presentación  **[M]**

Lo que pasó de verdad, y sirve de referencia numérica:

| Qué | Valor | Recurso |
|---|---|---|
| Librería de generación de `.pptx` | **no estaba instalada** → se instaló una vez | R1 |
| Script generador escrito | **777 líneas**, de las cuales **221 son motor reusable** (paleta, cabecera, viñetas con negrita inline, tablas con estilo) y **556 son el contenido de este deck** | R2 |
| Ciclos de build | **3** (`generar → renderizar → mirar → corregir`) | — |
| Verificación visual | las **19 slides exportadas a PNG 1600×900** automatizando la app de presentaciones instalada en la máquina | **R3** |
| Defectos encontrados **mirando**, no leyendo el código | **4**: dos títulos que envolvían a dos líneas y pisaban el subtítulo; dos tablas que se solapaban con su nota al pie | R3 |
| Fuente tipográfica | del sistema; nada que embeber ni sustituir | R1 |
| Hechos del contenido | verificados contra documentación oficial antes de escribir el slide | — |
| Salida | ruta real en una carpeta del repo, junto al generador y al análisis | R6 |

### Las dos conclusiones que salen de acá

**(i) `c'` es chico, y se sabe por qué.** El deck N+2 reusa: la librería ya instalada, las
**221 líneas de motor**, la paleta ya validada en claro y oscuro, la fuente, y el bucle de
verificación ya cableado. Lo único que se escribe de nuevo es el contenido. **Eso es el
reuso, nombrado.**

**(ii) El bucle de verificación es capacidad, no costo.** Los cuatro defectos **no eran
detectables leyendo el código**: eran solapamientos que sólo aparecen al renderizar. Para
verlos hace falta **la aplicación instalada en la máquina** más un agente que pueda
ejecutarla y **mirar la imagen resultante**. Un sandbox efímero no tiene esa app.

⟹ La diferencia fuerte no es *generar* el archivo —chat también genera archivos— es
**verificarlo y corregirlo**. Un deck generado a ciegas se ve bien en el código y mal en la
pantalla.

## 3. Mecanismo (b): lo que chat no puede a ningún N

Esto no es amortización. Es que la operación no existe del otro lado.

1. **Automatizar aplicaciones instaladas.** Renderizar el entregable con el programa real
   que lo va a abrir (y así ver exactamente lo que verá el destinatario), convertir a PDF,
   abrir la plantilla corporativa, usar fuentes con licencia instaladas en la máquina.
2. **Usar tu identidad ya autenticada.** Si los números del deck salen de un sistema propio
   —un modelo semántico, un warehouse, una API interna, una suscripción cloud— el entorno
   propio ya está logueado. Chat tiene conectores, pero no *tu* CLI con *tus* permisos.
3. **Escribir en un destino real.** Una ruta versionada, un share del equipo. No una
   descarga que caduca y que nadie encuentra dentro de tres semanas.
4. **Durar.** Procesos largos, con aviso al terminar. Una PPT no lo necesita; un render, un
   batch de 200 documentos o una extracción sí.
5. **Convenciones que se aplican solas.** Un archivo de instrucciones que se relee en cada
   request: marca, tono, estructura, «esto no se hace así». No hace falta reexplicarlo, y
   se puede versionar y revisar como cualquier otro código.

## 4. Y lo que chat hace mejor, a cualquier N

Decirlo no es concesión: es lo que vuelve utilizable la recomendación.

1. **Arranque cero.** Nada que instalar, ningún proceso que mantener vivo, ninguna máquina
   que tenga que estar despierta.
2. **El entregable de una sola vez.** Sin marca, sin datos propios, sin segunda versión:
   chat lo hace, produce el archivo, y no te deja infraestructura para mantener.
3. **Riesgo nulo sobre tus archivos.** Nada de lo que pase ahí puede tocar tu disco.
4. **Compliance.** Con Zero Data Retention, Remote Control **no se puede habilitar**; chat
   sí. [V]
5. **Amplitud.** Para lo que no vive en ningún proyecto tuyo, no hay debate.

## 5. El teléfono, en una tarea de entregable

Acá el teléfono tiene un rol más chico y más nítido que en trabajo de cómputo largo:

| Desde el teléfono | Calidad | Por qué |
|---|---|---|
| Escribir el contenido del deck | **mala** | teclado chico, y el contenido es lo único que no se reusa |
| **Mirar los slides renderizados** | **muy buena** | son imágenes; el teléfono es una buena pantalla para juzgar densidad y jerarquía |
| Decir «el slide 7 está cargado, partilo» | **muy buena** | corrección de una frase sobre un artefacto visible |
| Aprobar/rechazar una acción | **buena, y riesgosa** | pase 3 |
| Lanzar un rebuild ya escrito | **buena** | un comando corto sobre trabajo ya preparado |

⟹ El patrón útil: **se prepara y se genera en el escritorio, se revisa desde el teléfono.**
Es reveladamente parecido a cómo se revisa un documento en papel: no lo escribís en el
colectivo, lo leés.

Y el límite duro: **desde el teléfono no se arranca una sesión**, sólo se conecta a una que
ya está corriendo. Lo que no dejaste prendido, no existe hasta que vuelvas. [V]

## 6. Salida del pase 2

- **A1 (amortización) se sostiene, con número**: `c'` es chico porque hay 221 líneas de
  motor + una librería + una paleta + un bucle de verificación que se reusan enteros.
- **A2 (capacidad) se sostiene, y es más fuerte que A1**: el bucle *renderizar y mirar*
  encontró 4 defectos invisibles en el código, y depende de una app instalada.
- **A3 (el teléfono) se sostiene sólo en modo revisión**, no en modo redacción.
- Y queda una advertencia contra el propio caso: **si N = 1, chat gana**, sin matices.
