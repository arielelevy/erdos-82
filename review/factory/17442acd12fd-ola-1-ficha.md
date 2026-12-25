# Ola 1: Veredicto sobre exp₄ y gates pendientes

Objetivo: Erdős 82: tasa cuantitativa y gates pendientes

Ficha escrita por Factory desde el registro de progreso de la ola (propuesta sin Markdown).

## Alcance

Junta lo que ya está escrito y falta verificar (líneas 1 y 2). Al terminar, Ariel puede leer qué es teorema y qué no, y eso ordena dónde atacar después. Se da por cumplida cuando: la tabla tiene las 249 filas con cota, archivo y línea, leídas por separado por los dos modelos; las discrepancias están resueltas o marcadas como sin decidir; el informe dice si algún umbral supera exp₄; los informes 04, 06, 07 y el resto de 05 tienen gate de un no autor; y las etiquetas, MAPA.md y AGENTS.md reflejan el resultado.

## Logros

- Ariel sabe si algún umbral supera exp₄ y la tasa con log₄ es teorema
- Los informes 04 y 05 quedan con gate
- Los informes 06 y 07 quedan con gate
- El estado aceptado de las líneas 1 y 2 se lee en un solo lugar

## Feature: Ariel sabe si algún umbral supera exp₄ y la tasa con log₄ es teorema

- Armar la tabla de los 249 «∀ᶠ», con cota, archivo y línea por fila; cada modelo la lee por separado, sin ver la lectura del otro
- Conciliar las dos lecturas y marcar las filas que quedan sin decidir
- Escribir el informe en review/ con veredicto y cuantificadores explícitos, y pasarlo por el gate de un agente que no haya participado

## Feature: Los informes 04 y 05 quedan con gate

- Revisar el informe 04 y dejar el dictamen en un archivo propio de review/
- Revisar el resto pendiente del informe 05 y dejar el dictamen en un archivo propio

## Feature: Los informes 06 y 07 quedan con gate

- Revisar el informe 06 y dejar el dictamen en un archivo propio de review/
- Revisar el informe 07 y dejar el dictamen en un archivo propio

## Feature: El estado aceptado de las líneas 1 y 2 se lee en un solo lugar

- Prender erdos4 y levantar el enjambre con el login existente, controlando el tope diario; desasignar la VM cuando no haya trabajo
- Al cierre, actualizar la tabla de etiquetas aceptadas, MAPA.md y AGENTS.md: sin gate queda PARCIAL
- Hacer commits locales
