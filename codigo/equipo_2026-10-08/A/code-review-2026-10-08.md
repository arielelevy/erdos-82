# Code review — A, 2026-10-08

Alcance fijado por el encargo: código propio del gate independiente, en A.
Archivos revisados completos: `gate_integral.py`, `preparar_evidencia.py` (2).
Revisión estática en esta sesión, no un segundo agente.

Sin hallazgos críticos ni altos en el código entregado. Stdlib, sin red, secretos,
eval, comandos construidos ni imports de F1. Fallas numéricas se exponen mediante
assert/ValueError; no excepciones absorbidas. Escritura acotada a la carpeta del script.
La escritura de propuestas deja vacíos `casos` y `mutaciones` aprobados.

Corrección previa a la ejecución: el coeficiente de cola es p, no p/2;
el código y la prueba entregados usan p. Revisión de cada término de `parameters`
contra §3 de INFORME: low=L−(p−1)y₀, high=ln p+max endpoints, suma en log-domain.

Límites: `math.ceil(sqrt(1/t))` es flotante, por lo que los 297 puntos son controles
numéricos, no certificados de todos los redondeos racionales. El informe lo declara.
`assert` requiere ejecución normal sin `-O`; el comando autorizado fue `python gate_integral.py`.
No se afirma exactitud flotante de `log_H`; la prueba simbólica controla el régimen asintótico.
No se auditaron los runners externos del plugin ni dependencias fuera de stdlib.

Hallazgo medio operativo: el recorrido no cuenta con casos/baselines aprobados;
la compuerta salió con código 2, no PASS. La trazabilidad señala ausencia de casos
positivos, negativos y vínculo al estado (3 señales). No se ocultan ni se aprueban
propuestas para eliminar esas señales. La ejecución directa es evidencia de controles,
no aceptación certificada de una suite.

## Cierre del registro tras la corrección de COORD

Se corrigió en INFORME §3 el término constante faltante −ln 4 en ln E(t₀).
Contraste con el código leído: `y0=2*(ell−ln ell−ln 8)` y
`log_envelope(y)=ln 2+exp(y/2)*(1+ln 2+y/2)` ya incluyen ese término.
No se modificaron los dos scripts ni se repitieron controles. La corrección conserva
el término principal (1/8+o(1))L y la etiqueta sin gate externo de la reparación.

Logs efectivamente releídos: delta-real, certificar-real, trazabilidad-real y
compuerta-real; evidencia releída: controles.json y roles.json. Los códigos reales
son 1, 1, 1 y 2. No hay PASS de aceptación, baseline aprobado ni mutaciones medidas.
Los tiempos de las primeras entradas de roles corresponden a escritura posterior
de artefactos; no certifican la duración del razonamiento. Esta limitación se conserva.
