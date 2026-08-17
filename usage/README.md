# `usage/` — Claude Code desde el celular

Análisis del caso de uso «Claude Code remoto desde el celular como chat sobre temática
predefinida», en **cinco pasadas**, y la presentación que sale de ahí.

## Los archivos

| Archivo | Qué hace |
|---|---|
| `pase1_el_caso_reconstruido.md` | Describe el caso sin evaluarlo y **verifica cada hecho** contra docs oficiales. Encuentra tres errores de descripción. |
| `pase2_ventaja_real_vs_chat.md` | Desarma las ventajas en **mecanismos nombrables**. Sobreviven seis, se caen cinco. Y dice dónde gana el chat. |
| `pase3_challenge_adversarial.md` | Ataca el caso de frente. **Siete ataques, seis entran.** Cada uno con veredicto y remedio. |
| `pase4_rediseno_arquitectura.md` | Convierte los ataques en diseño: cuatro arquitecturas, una recomendación, protocolo de nueve puntos, ROI, y seis pruebas con criterio prefijado. |
| `pase5_sintesis_y_guion.md` | Etiqueta los 30 claims (**[V] / [P] / [D] / [O]**), fija el mensaje central y escribe el guion de los 19 slides. |
| `build_ppt.py` | Generador del `.pptx` (python-pptx 1.0.2). Editable y re-ejecutable. |
| `claude_code_celular.pptx` | **La presentación.** 19 slides, 16:9. |

## Lo que dice, en corto

El caso **sobrevive**, corregido en cuatro puntos:

1. **Producto** — es *Remote Control* (sesión en tu máquina, teléfono como ventana), no
   *Claude Code on the web* (sandbox cloud efímero). Son opuestos en los dos ejes que
   importan, y los dos sirven, para cosas distintas.
2. **Sandbox** — es **tu máquina**, con la VM colgada atrás por ssh. Hoy `erdos` tiene
   **16 cores**, no 80 (la de 80 era `erdos2`, histórica).
3. **Persistencia** — persiste **el proyecto**, no la conversación. «No se desecha nada» es
   falso: el 2026-08-16 se perdieron siete corridas de 4–7 h. Y el mérito de lo que sí
   persiste es del **aparato documental escrito a mano**, no del producto.
4. **Desventaja** — la temática predefinida **es el mecanismo**, no el costo. Y `/clear`
   **no cambia de tema**. La desventaja real: *una sesión = un working directory*, y desde
   el teléfono **no se arranca** nada, sólo se conecta.

Y agrega dos cosas que no estaban: **el riesgo de aprobar a ciegas** (con su remedio: el
allowlist se hace *antes* de salir de la máquina) y **la elección del host** —que es donde
está el trabajo de ingeniería real, no en el celular—.

## Regenerar la presentación

```
C:\Users\ArielLevy\AppData\Local\Microsoft\WindowsApps\python3.13.exe usage\build_ppt.py
```

Para revisarla visualmente sin abrir PowerPoint a mano: export a PNG por COM
(`$app = New-Object -ComObject PowerPoint.Application` → `$pres.Export($dir,"PNG",1600,900)`).
Las 19 se revisaron así antes de entregar; se corrigieron cuatro solapamientos de layout
(títulos de dos líneas que pisaban el subtítulo, y dos tablas que pisaban su nota).
