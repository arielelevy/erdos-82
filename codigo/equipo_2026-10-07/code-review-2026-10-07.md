# Code review C3 — 2026-10-07

Autor: Codex C3; revisión estática en la misma sesión, sin gate independiente.
Alcance derivado del encargo: `C3_superlog.py` heredado y
`C3_verificacion_independiente.py` nuevo, más propuestas JSON C3.
No se audita código de las demás ramas ni se modifica su trabajo.

No encontré defectos bloqueantes en el predicado: máscara de vértices usada
para vecinos internos, subconjuntos no vacíos en máximos, complemento sin
diagonal y testigos verificados contra sus límites. La transformación join
separa las tres copias correctamente. Se evita ejecución con `-O`, pues
desactivaría los asserts. No hay shell, secretos ni dependencias externas.

Limitaciones reales: el contraste completo nuevo llega a n=5; para n=6
sólo reevalúa los tres máximos del certificado almacenado. No es un gate
adversarial de otra sesión, aunque su predicado por aristas es independiente.
La recurrencia escalar no evalúa un grafo. Baselines, listas aceptadas y
mutaciones aprobadas ausentes: no hay PASS de compuerta ni medición de mutación.

Hallazgo corregido en la comunicación: la clase K=1 es vacía en n=5 y n=6,
por lo que no se informa como evidencia favorable de contracción. Las métricas
de complejidad no se midieron con herramientas; el review es manual y no
afirma resultados de lint, auditoría de paquetes o tipos que no se ejecutaron.
