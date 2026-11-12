# Code review — 2026-10-08

Alcance indicado por el usuario: instrumento independiente A_gate, no código del autor.
Archivo revisado: auditar_certificados.py, 200 líneas, biblioteca estándar.
Informe matemático separado en documentos/ronda3/A_gate/INFORME.md.

Cero hallazgos críticos o altos pendientes en este alcance.
Se verificaron manualmente índices de los dos cruces, diagonal 1/2,
restricciones con extremos dentro del soporte formal, signos de multiplicadores,
reconstrucción de costes y coeficientes, primales y cobertura de órbitas.
Fraction conserva exactitud. No se importan scripts del autor ni solvers.
Los errores de parseo abortan visiblemente; los errores de certificado quedan
en findings, producen código 1 y no se silencian.
No hay eval, red, secretos, subprocess ni escrituras fuera de resultados propios.
No hay instalación/dependencias externas que auditar.
Función más larga: verify, 33 líneas; dentro del máximo 50 del skill.
Permutaciones 24×24 y máscaras 255: costo acotado, sin búsqueda de vértices LP.

Dos controles negativos ejecutados: multiplicadores alterados y representante
faltante. El 14/3 aparece para elegir una fila a corromper, no como assert
del máximo global; éste se calcula desde los certificados válidos.
Se conserva la distinción entre cierre del soporte formal y soporte activo.
No se interpreta la corrida directa como PASS ni se modifica el baseline.

Limitaciones: parser específico del formato impreso v3 congelado, no parser general
de LP. Comprueba suficientes cotas duales y primales; no sintetiza certificados.
La seguridad relevante es integridad del cálculo y de la cobertura, no una
arquitectura web o servicios que este instrumento no tiene.
Mutación de archivos no ejecutada; los controles negativos fueron en memoria.
