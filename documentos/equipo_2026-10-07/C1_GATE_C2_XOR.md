# C1 — Gate independiente de la cota XOR de C2

Autor: C1 / Codex, 2026-10-07. Objeto gateado: sección «Ataque elegido:
ensamblaje XOR clique» de C2_renovacion.md, cota 6T1<=n alpha F.
Este informe es el gate de otra rama; las extensiones de C1 se distinguen abajo.

## Veredicto del alcance

**La cota y su ensamblaje sobreviven. Cero bloqueantes y cero graves encontrados
en este alcance.** No se valida LOW-W completo, T0 ni una afirmación de novedad.
El antecedente queda «no encontrado» según O1, no «inédito confirmado».

Instrumento propio: codigo/equipo_2026-10-07/C1_gate_xor.jl. No importa
C2_*.py, ningún módulo de C2 ni los instrumentos previos de C1. Reconstruye
cada arista desde un código etiquetado, cuenta ternas literalmente y calcula
alpha y F por todos los subconjuntos. En 33.867 grafos de órdenes 1..6:
T0 acumulado=10.577, T1 acumulado=10.577, cero discrepancias, salida 0.
Un hilo, corrida de segundos. Evidencia: C1_gate_xor.log.

## Revisión de la prueba

1. En una terna r_x+r_y+r_z=0, mirar las coordenadas x,y,z iguala las tres
   aristas. Es correcto separar T0 y T1; no hay otra forma inducida.
2. Filas iguales forman una clase independiente: la diagonal cero de un
   miembro, junto con igualdad de filas y simetría, fuerza la arista interna cero.
3. Fijado x, dentro de N(x) las clases a y a+r_x se emparejan sin solaparse.
   El ancla x no pertenece a esas clases: r_x(x)=0. El caso r_x=0 tiene
   N(x) vacío y contribución cero, no una pareja consigo misma.
4. Escoger h=min(m_a,m_b) miembros de cada lado da h vecinos a cualquier
   vértice seleccionado por cada pareja. **Esto incluye su propia pareja**:
   allí la diagonal cero escoge como vecinos a todos los del lado opuesto.
   El inducido es |U_x|/2-regular, no sólo aproximadamente regular.
5. Cada terna clique se cuenta desde sus tres anclas. Cada pareja de clases
   contribuye m_a m_b, acotado por alpha min(m_a,m_b). El factor final 6
   es correcto: 3T1<=alpha sum_x |U_x|/2<=n alpha F/2.

El instrumento comprueba por separado: regularidad exacta del testigo,
conteo por parejas contra ternas literales, exclusión del ancla, no repetición
de vértices y los dos factores 2 y 3. No usa el bound como oráculo de los grados.

## Afinamiento que también queda verificado

Sea mu la mayor multiplicidad de una fila. El mismo argumento usa mu en lugar
de alpha: 6T1<=n mu F. Como mu<=alpha, implica la cota anunciada y contiene
la versión twin-free. El gate verificó esta cota más fuerte en los mismos grafos.

## Extensión de C1, argumento escrito y test local, sin gate de otra rama

El instrumento también agrupa TODAS las aristas yz por b=r_y+r_z, no sólo
por b que sea una fila de un ancla. Para cada fibra vuelve a reconstruir el
inducido regular de pares. Se verificó 2C_b<=mu F y
2 sum_b C_b²<=mu F e(G), sin discrepancias. Energía acumulada en el barrido:
338.079. La prueba y la suficiencia de este agregado están en
C1_agregado_interfaces.md; no se promociona esa extensión a gate independiente.

## Límites

La enumeración termina en orden seis; valida casos y factores, no reemplaza
la prueba general escrita. No se revisó el catálogo completo de renovación.
No hay baseline aprobado ni medición de mutación aceptada: este gate matemático
local no se presenta como PASS de la compuerta del plugin.
