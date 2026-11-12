# Code review B — 2026-10-08

Alcance del encargo: `selector_mixto.py` y `registrar_pruebas.py` propios.
Dos archivos leídos completos en la misma sesión; no revisión por otro agente.

Sin hallazgos críticos ni altos pendientes en el código propio.
Se corrigió el registrador largo separando funciones por rol y acotando sus
subprocesos a 30 segundos. Verificación real: los cuatro validadores vuelven
a dar 1,1,1,2; no se declara PASS. AST de ambos scripts parsea correctamente;
máxima función: 30 líneas en selector y 23 en registrador.

Predicado exacto: grados internos por intersección de bitsets; la poda sólo
salta tamaños que no pueden mejorar F ni B, y el testigo se reevalúa.
No importa el instrumento del corpus. Simetría y ausencia de loops se validan.
La enumeración se limita a n≤18; un dato mayor falla, no se acepta silenciosamente.
Cuotas se validan antes de usarlas, y los errores esperados de entradas inválidas
sólo se capturan en el caso negativo del dominio.

La matriz LP usa centro libre y semiancho s/4. Estado no óptimo del solver
se expone como RuntimeError. Los valores exactos del bimodal y del par estrella/
complemento llevan una prueba racional independiente del solver.
El redondeo con τ usa float; sólo es control numérico, sin intervalos certificados.
Los ejemplos con ruido cero tienen grados enteros; el positivo ruidoso tiene
margen superior a 5. No se presenta ese float como prueba del lema para todo host.

Subprocesos del registrador usan argv sin shell y rutas fijas. Sin secretos,
red, aceptación de propuestas ni comandos destructivos. El único caso de
excepción esperado documenta entradas inválidas; no hay catch que oculte fallas.

Dependencias existentes: numpy 2.4.3, scipy 1.18.1, declaradas en requirements.txt.
No se hizo auditoría general de vulnerabilidades o versiones de esos paquetes,
ni revisión del código de runners externos: fuera del alcance del gate propio.
OptimizeWarning de SciPy por threads=1 queda en el log y la opción se pasa a HiGHS.

Pendientes reales: compuerta código 2 sin suite/baseline aprobado; mutaciones no
medidas. Trazabilidad sin hallazgos acredita estructura de propuestas, no aprobación.
La disponibilidad matemática bajo F chico y el gate externo siguen pendientes.


## Extensión K y review final

Alcance adicional: selector_k.py y registrar_k.py completos, misma sesión.
Separación correcta: LP todo V, LP activado con Big-M m y grados condicionados
a inclusión; la prueba y el código usan objetos distintos explícitamente.
El signo de la diagonal nI en ambas desigualdades del LP activado se contrastó
con (K2). El centro es libre. Estado solver no óptimo produce error visible.

Hallazgos corregidos: generación de grafos duplicada y nesting del exhaustivo.
Se extrajo small_graphs; misma cobertura n=1..4 y mismos conteos finales.
El comentario inicial ahora identifica expresamente el bimodal de orden 6.
Verificación de la corrección: controles-k-review.log, código 0;
150 pares LP, 931 perfiles, 2.375 leyes. No se repitió la suite vieja de B.

Mean y soporte de la ley condicional se calculan con Fraction/enteros.
La población singleton pasa a n'=0 con r'=M=0; aporte cero es la
convención matemática de un término determinista, no una excepción oculta.
Las cuotas cero no generan filas seleccionables. El ruido y el clipping
usan floats: los controles numéricos no certifican intervalos para todo host.
La simetría exacta de esos intervalos tiene prueba escrita independiente.

Primal/dual de los ejemplos usan medidas racionales explícitas y una
demostración de optimalidad; no se etiqueta exacto un resultado LP flotante.
El bound de cambio |OPT_K−OPT_A|≤m/(s+1) y la disponibilidad general
se separan de las mediciones finitas. No hay imports del corpus F4/F1.

El registrador usa argv sin shell, timeout 30 segundos, rutas propias y
no pasa flags de aceptación. Ejecutar sí corre y guarda actual.json;
con config vacía no ejecuta controles. Códigos observados: ejecutar 1,
compuerta 2, ausencia de baseline. Registro corregido para distinguir esas
causas de la antigua ausencia de actual.json. No hay PASS de aceptación.
Trazabilidad K reporta falta de caso negativo separado; queda explícito.

Sin hallazgos críticos/altos pendientes en el código propio dentro de este
alcance. Mutaciones sin medir y gate externo de la prueba siguen pendientes.
No se revisaron runners ni dependencias externas en forma general.
