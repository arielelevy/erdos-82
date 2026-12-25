# Encargo · gate de los dos manuscritos nuevos · 25/12/2026

Objetivo de Lienzo `17442acd12fdf9d28e3755f5`. Revisa: un agente de Claude Fable 5.2, solo, sin subagentes.
Los dos textos los escribió Opus 5.6. Es un gate de lectura: **no se corrige nada, se informa**.

## Qué se entrega

1. `review/2026-12-25/GATE_manuscrito_v3.md`, sobre `paper/v3/main.tex` (22 páginas). Va primero.
2. `review/2026-12-25/GATE_paperA.md`, sobre `paper/retencion/main.tex` (13 páginas), y la comprobación de que la §2 de
   `paper/unificado/main.tex` dice lo mismo.

Entregá el 1 apenas esté, con `entregar_informe` a la coordinadora, y seguí con el 2 sin esperar respuesta.

## Cómo se lee

- **Primero a ciegas.** Leé el `.tex` y rehacé cada prueba con tus cuentas. Escribí tus veredictos en el informe **antes** de abrir
  `INFORME_v3.md`, `INFORME_paperA.md`, `REVISION_paperA_hipotesis_i.md` o cualquier `GATE*`. Después cotejá y anotá las
  diferencias. Decí en la cabecera qué habías visto antes: `AGENTS.md` se carga solo y ya cuenta que hubo gates que pasan.
- **Buscá el paso que falla.** Por cada enunciado: cuantificadores, orden de elección de constantes, uniformidad, rangos en los
  bordes, si es asintótico y si el texto lo dice.
- **Citas usadas en una prueba:** contra el texto de la fuente (enunciado y número). Si no la conseguís, queda «sin cotejar»;
  no la des por buena de memoria.
- Que resumen, introducción y conclusiones no afirmen más que lo que prueban los teoremas.

### En la v3, mirar en especial
- Prop. 4.1 (Barvinok–Hartigan, Teor. 1.4 y 7.1), Prop. A.1 (Isaev–McKay, Teor. 4.4), Lemas A.2–A.4, Prop. 4.3 y Teor. 1.4.
- Que la 4.3 salga con `K₀` y no con `1+o(1)`, y que el texto lo diga donde corresponde.
- La atribución a Charroin de las ventanas disjuntas y del orden `c√n`.

### En el paper A
- `thm:explicit`, `lem:degseq`, `thm:nostep` y `cor:retention`, con McKay 2011, Thm 3, cotejado.
- Que `thm:types` siga declarado condicional y que ninguna etiqueta haya subido.

## Forma del informe

Veredicto por enunciado: PASA, PASA CON ARREGLO, NO PASA o SIN DECIDIR, con el motivo. Hallazgos numerados, con gravedad
(bloqueante, grave, menor), archivo y línea, y el arreglo propuesto. Al final, qué no se verificó.
Es el gate de **un agente**: decilo así. No sube etiquetas ni reemplaza el gate de varios agentes.

## Límites

- Escribís sólo esos dos archivos. No toques los `.tex`, `AGENTS.md` ni `MAPA.md`.
- Sin `git add`, `commit`, `checkout`, `stash`, `pull` ni `push`.
- Sin cómputo pesado en esta PC y sin prender VM (`erdos3` está prohibida hasta el 31/12). Cuentas de segundos con `python`, sí.
- Artículos ajenos que bajes: a `.temp/`, nunca al repo versionado. Nada sale hacia terceros.
- Dudas, a la coordinadora; nunca a Ariel.
