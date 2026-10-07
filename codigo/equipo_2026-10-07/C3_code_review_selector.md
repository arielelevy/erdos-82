# C3 — Review del instrumento de selector

Codex C3, misma sesión, 2026-10-07. Sin revisión independiente. Alcance fijado por COORD: C3_selector_modelos.py; lectura estática y contraste matemático. No requiere decidir otro directorio ni una revisión del repo entero.

Revisado: lectura estricta de aristas (etiquetas, duplicados y loops), corpus de nueve archivos únicos con certificado O2 sin undecididos, comprobación de ruta, semilla apareada, probabilidades válidas sin clipping, tratamiento explícito de regulares, aritmética Fraction sin tolerancia de signo, artefacto detallado por muestra y SHA256 por host. Sin red, secretos ni dependencias de terceros; no instala herramientas ni toca archivos O2.

Oráculos: lambda por doble suma de aristas y residuo por distancias Hamming, separados del evaluador principal; identidades de complemento/copias e injerto; X/Y exactos 5/6 y -5/12; regular explícito. La comparación con el requisito exige positividad estricta, no >=0. No se deduce F de estos oráculos ni se llama PASS al cumplimiento de identidades.

Hallazgos corregidos antes de entrega: la fórmula original de probabilidades no define un modelo válido; se declara corrección DM de C1, con puntos medios, como supuesto revisable. El rango n16..26 atribuido al corpus no coincide con el inventario de nueve certificados; se mide n16..23 y dos hosts n20 distintos. El retorno cero del instrumento significa cálculo y aserciones satisfechas, no que la hipótesis del selector haya pasado.

Limitaciones reales: F se atribuye a certificados O2 leídos, no se recertifica. El manifiesto entero no está congelado por el runner de entradas externas; cada archivo se hashea y debe preservarse con la evidencia. Baseline y casos nuevos sin aprobación, mutaciones sin aprobar/ejecutar. Corrida directa inicial: salida0, 8,23s; evidencia selector_modelos.json. Después de añadir anclas X/Y se requiere una corrida nueva; se informará su retorno real. No hallazgos de seguridad ni errores algebraicos pendientes en el alcance leído.
