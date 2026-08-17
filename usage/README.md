# `usage/` — Claude Code remoto vs Claude chat

**La pregunta:** para producir un entregable (el caso de test: **armar una presentación**),
¿reusar recursos compensa tener un entorno propio? Análisis en **cinco pasadas**, y la
presentación que sale de ahí.

Deliberadamente **agnóstico**: no hay ejemplos atados a ningún proyecto en particular. El
único caso concreto es **esta misma presentación**, porque es reproducible por quien lea.

## Los archivos

| Archivo | Qué hace |
|---|---|
| `pase1_el_caso_reconstruido.md` | Plantea bien la pregunta, saca el error de encuadre (*potente ≠ persistente*) y define **los siete recursos reusables** (R1–R7). |
| `pase2_ventaja_real_vs_chat.md` | Separa **amortización** de **capacidad**, da el modelo de costo con punto de cruce, y mide el caso: esta sesión. |
| `pase3_challenge_adversarial.md` | **Siete ataques.** Todos entran, uno parcialmente. Cada uno con veredicto y remedio. |
| `pase4_rediseno_arquitectura.md` | El **test de cuatro preguntas**, dónde vive el host, montaje mínimo en cinco pasos, y qué medir en el #2. |
| `pase5_sintesis_y_guion.md` | Los 28 claims etiquetados (**[V]/[M]/[D]/[O]**), el mensaje central y el guion de los 17 slides. |
| `build_ppt.py` | Generador. **221 líneas de motor reusable + contenido de este deck**, separados a propósito. |
| `claude_code_vs_chat.pptx` | **La presentación.** 17 slides, 16:9. |

## La tesis, en corto

**Lo que se reusa no es potencia: son dependencias, código, aplicaciones instaladas,
credenciales y convenciones.** De ahí salen las cuatro conclusiones:

1. **El cómputo es el recurso menos relevante** para esta clase de tarea — y es el primero
   que viene a la cabeza. Generar el archivo tarda menos de un segundo; ningún core mejora
   un slide. Si el argumento se apoya en los cores, es un argumento débil.
2. **Gana en el segundo entregable, no en el primero.** El primero es *más lento*: hay que
   instalar, escribir el generador, cablear la verificación. **Si N = 1, el chat gana**,
   sin matices.
3. **Y gana por poder verificar, no por poder producir.** Chat también genera el archivo. Lo
   que no puede es renderizarlo con la aplicación real y **mirarlo** — que es exactamente lo
   que encontró los 4 defectos de layout de este deck, todos invisibles en el código.
4. **El teléfono es superficie de juicio, no de redacción.** Se produce en el escritorio, se
   revisa desde el teléfono. Y desde el teléfono **no se arranca** una sesión: sólo se
   conecta a una que ya corre.

## El test de decisión

Cuatro preguntas, antes de empezar: **¿va a haber un segundo?** · **¿tiene marca o
plantilla?** · **¿los datos salen de un sistema tuyo?** · **¿alguien lo tiene que encontrar
en un mes?** — ningún sí ⟹ chat; dos o más ⟹ Claude Code; un sí en la tercera ⟹ Claude
Code por capacidad, y la decisión ya está tomada.

## Regenerar

```
C:\Users\ArielLevy\AppData\Local\Microsoft\WindowsApps\python3.13.exe usage\build_ppt.py
```

Revisión visual sin abrir PowerPoint a mano: exportar por COM
(`$app = New-Object -ComObject PowerPoint.Application` → `$pres.Export($dir,"PNG",1600,900)`)
y mirar las imágenes. Ese bucle es el que encuentra lo que el código esconde.
