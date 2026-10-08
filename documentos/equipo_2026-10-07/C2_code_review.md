# Code review C2 — 2026-10-07, rondas 1–2

Autor: Codex C2, misma sesión que escribe los instrumentos. Revisión de código; no revisión matemática adversarial. Archivo propio conforme COORD 20:05, sin tocar el informe raíz compartido.

## Alcance

C2_renovacion.py, C2_certificados.py (aporte C1), C2_xor_independiente.py, C2_gate_injerto.py, C2_T0_quotient.py, C2_banda_xor.py, C2_anclado_grados.py y C2_pruebas.json. Stdlib, un hilo, sin red ni solver para estas ejecuciones.

## Hallazgos corregidos

- **Instrumento T0, alta:** una pareja de clases podía contener el ancla y contar vértices repetidos. Reproducción inicial: AssertionError en x not in members. Corregido excluyendo x de ambas clases antes del producto de multiplicidades. Reejecución exacta n<=6, quotient reconstructivo y conteo literal coinciden.
- **Supports simplécticos, alta:** la primera implementación contaba relaciones del ambient en lugar de XOR de filas restringidas al inducido. Corregido: para cada terna, contar sólo supports que eviten todo bit del residual y contengan sus tres vértices. Se contrastan seis supports por reconstrucción literal. La corrección cambia la razón máxima total 0,2667 a 0,4286; no cambia la ausencia de contraejemplo en ese corpus. Se informó sólo la versión corregida en pizarra.
- Imports no usados removidos de gate y banda. Ningún comando usa python -O.

## Revisión final y límites

El gate C1 no importa código del autor; verifica perfiles exactos y jerarquía recursiva, y sólo aplica bound mixto cuando la propiedad rala de R realmente se cumple. Las interfaces se enumeran como matrices binarias, no se reusa la fórmula como oráculo del propio conteo.

En banda, el matching es maximal greedy: se valida que sus puntas cubran todas las aristas; no se lo presenta como máximo. El grafo de conflictos es simétrico y cada subgrafo residual se chequea para degeneración <=2h. Se verifica independencia de la clase de color, todos los grados del ensamblaje y el bound de F calculado por DP exacta. El error de una pareja hacia sus propias puntas se conserva, sin exigir falsamente que sea cero para P3.

La cuádrica tiene F exacto porque el grafo entero es regular de orden 27. Alpha=3 se certifica por testigo y ausencia de TODOS los independientes de orden 4; omega=6 análogo con cliques de orden 6/7. No requiere UNSAT externo ni se infiere F pequeño de un timeout.

Extensión sparse_quotient: adyacencias de las cuatro puntas entre parejas se contrastan literalmente, F del quotient se calcula exacto y se valida 2F(Q)<=F(host). El signo b de arista propia no entra en el quotient simple; se conserva en el levantamiento de grado 2d+b. Reejecución del instrumento ampliado, salida 0.

Anclas de grado: script reconstruye P3 y K2+aislado por pares vecinos/no vecinos; verifica q por dos cálculos distintos con denominador n y guarda fracciones exactas. El JSON de C3 es fuente de filas y contraste de q; no se importa su código ni se presume su F para verificar la identidad. Se controlan 33.867 grafos, salida 0. La lectura externa local depende de que C3 preserve el archivo: no se presenta como inventario congelado del runner.

Pendientes:

- Helpers de banda importan C2_T0_quotient.py: este control pertenece al autor, no gate independiente. C1 debe escribir instrumento propio para gatear (BAND+).
- colors del instrumento inicial sólo soporta rank<=10; no extender sus conclusiones a otros rangos.
- Oráculos assert se desactivan bajo python -O. Los comandos registrados corrieron sin -O; no se afirma soporte de ese modo.
- Config inicial carece de baseline y no incluye casos nuevos como aprobados. Directos autorizados ejecutados; propuestas no aprobadas, no PASS de aceptación.
- Evidencia del plugin pertenece al estado previo. No se presenta actual.json viejo como certificación de los archivos nuevos. No se hizo mutación sobre árbol compartido.
- C2_certificados.py mantiene cabecera autor C2, pero PIZARRA y nota atribuyen su creación a C1 durante el error de asignación; no se modificó código ajeno para esconder la procedencia.

No se detectaron fallas restantes de código dentro del dominio ensayado. No hay revisión de dependencias externas: estos scripts sólo usan stdlib. La matemática polinómica completa C3(h) y el puente (ii) quedan abiertos.

## Ronda 5: filtro de extremos

## Ronda 6: SUST (cierre)

C2_sustitucion.py: espectros enumeran todos los subconjuntos y conservan un testigo por (t,e); testigos equivalentes en ese perfil son suficientes porque el exterior de cada módulo es uniforme. Máscaras desplazadas de módulos no se solapan. No se impone grado sobre módulos vacíos. Se contrasta SUST-w contra grados literales de cada configuración y contra todos los tamaños regulares posibles del host. La versión común comprueba grado e+r*t vértice por vértice. C5 y K5/I5 refutan los supuestos de recorte/intersección que no se implementan como atajos. Sin dependencias externas ni procesos pendientes. Salida0 real; no hallazgos de código pendientes en corpus. Sin baseline/PASS ni gate independiente; no inferir reducción a primos.

C2_filtro_extremos.py revisado: complemento limpia diagonal; unión desplaza bits sin colisiones; join agrega sólo aristas entre copias. Profiles calcula q directamente con Fraction. Límites A_pos/A_neg distinguen las dos restricciones x>=0,x<=1 y las dos orientaciones; s=0 se separa. EXT maximiza sólo el peor producto de pares de grados extremos, sin venderlo como todos los pares. Se valida q de las cuatro operaciones contra fórmulas, core reconstruido por máscara, f/q en join, bound universal g_min>=s_H²/9 y factibilidad de alpha=9/20. Fuente X/Y externa sólo provee filas, sin importar código C3. Review sin hallazgos pendientes de código; F de transformados no medido y no inferido de estos resultados. Ruido E=0 está explícito.

## Ronda 4: K2 por ancla y signo

Revisión estática de C2_k2_signo.py: excluye x y sus vecinos antes de enumerar pares; cuenta cada arista una vez y multiplica por 2 para suma de grados. La bola usa todas las filas del host actual. Complemento limpia diagonal con XOR del bit propio. q y envolventes usan Fraction, sin tolerancia flotante; cubre también s=0, sin dividir por s. No se usa alpha de independencia como parámetro firmado del selector. Imports son helpers propios, no gate independiente. Sin hallazgos de código pendientes en el dominio n<=6. Ejecución sin -O, salida0, 1.408.366 controles. No baseline ni PASS de aceptación. No prueba de disponibilidad de margen ni cota global n*poly.
