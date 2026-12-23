# Erdős #82 · propuesta del 12/12/2026

Arrancaría por los grupos de filas parecidas. Dan una restricción para cualquier contraejemplo a #82. Después probaría cuánto hay que cambiar el cruce para transferir Q₀ y dejaría los circulantes para el final. Las cuentas nuevas son candidatas de esta sesión, sin revisión independiente. La novedad se refiere a los dos objetivos consultados en Lienzo, `ab6c5cbf` y `0708e800`.

## Estado en diez líneas

1. Sigue abierto si el mínimo del mayor orden regular inducido F entre grafos de orden n crece más rápido que log n. [Mapa](../../MAPA.md)
2. Basta tratar grafos primos para la descomposición modular por la reducción F2 con revisión cruzada. [Mapa, tanda 2](../../MAPA.md)
3. La pareja fija con ventaja escalada no acotada equivale a #82 por la barrera de Hᵣ y sus extensiones. [Cierre §1](../../documentos/factory_2026-11-11/CIERRE.md)
4. Sigue siendo suficiente el descenso variable con control de spread y el caso final Q. [Cierre §1, teorema U](../../documentos/factory_2026-11-11/CIERRE.md)
5. Se retiró TC-2 como caso mínimo porque la cota de media población para h₁ carece de prueba general. [Objetivo §2](../../documentos/objetivo_2026-11-13/OBJETIVO.md)
6. Para el uniforme con grados prescritos no constantes de spread ≤ 2 y densidad alejada de los extremos, F < m^(2/3+δ) con alta probabilidad para δ fijo positivo. [A](../../documentos/objetivo_2026-11-13/A/INFORME.md)
7. Q₀ pide F(R−v) superlogarítmico para todo regular R y todo v. La vuelta a #82 depende de una transferencia de colas abierta. [Filtro §2](../../documentos/objetivo_2026-11-13/B/FILTRO_2.md)
8. Las coclases dan raíz del orden en Cayley abelianos de orden compuesto y pierden fuerza en orden primo por falta de subgrupos. [B6–B7](../../documentos/objetivo_2026-11-13/B/INFORME.md)
9. Las trazas sin pares complementarios y con envolvente afín plena refutan la dicotomía de paridad para s=2. Sigue abierta con s creciente. [G-C1](../../documentos/objetivo_2026-11-13/G/INFORME.md)
10. El censo B y los cálculos de C siguen pendientes de control en erdos3. La corrida manual local no certifica ese paso. [Revisión del 10/12](../2026-12-10/code-review-ola-4-gate-g.md)

## Ola 1 · Muchas filas parecidas en grupos disjuntos

**Idea y antecedente.** La [compatibilidad de espectros de sustitución](../../MAPA.md) permite unir módulos con el mismo orden y grado interno. Propongo extraer módulos exactos después de descartar grupos en conflicto. Esto admite grafos primos de partida.

**Cuenta inicial.** Sean q grupos disjuntos de b vértices. Dentro de cada grupo las vecindades exteriores difieren de la de un representante en a lo sumo D posiciones por fila. Marcar desde cada grupo los grupos que contienen alguna discrepancia. Hay a lo sumo qbD marcas. Sin marcas en ningún sentido el cruce es constante por filas y columnas. Queda una selección sin conflictos de al menos q/(1+2bD) grupos. En un orden aleatorio, conservar los anteriores a todos sus vecinos da en esperanza la suma de los inversos de uno más el grado, y Cauchy da la cota.

En cada grupo tomar una clique o conjunto independiente de tamaño t=⌊(log₂ b)/2⌋ por Ramsey diagonal clásico R(t,t)≤4^t. Conservar el tipo mayoritario. En el cociente aplicar la misma cota con el número de grupos restantes. La unión es regular de grado interno común más t por cada grupo vecino elegido. Si q≥n^ε, bD≤q^(1−ε) y b→∞ para ε fijo en (0,1), resulta F=Ω_ε(log b · log n). El tipo externo puede diferir del interno.

**Mejora en papel.** Basta D≤q^(1−ε). Recortar primero cada grupo a b′=min(b,⌊q^(ε/2)⌋) filas incluyendo al representante. Quedan al menos q^(ε/2)/3 grupos sin conflictos. Como b≤n y q≥n^ε, log b′=Ω_ε(log b). La misma conclusión sigue en pie.

**Primer lema por decidir.** Para D≤q y b→∞, ¿se pueden conservar q^δ grupos con al menos b^δ filas cada uno y cruces constantes para algún δ(ε)>0? El recorte anterior pierde la potencia cuando D=q.

**Descarte y riesgo.** Sobre papel, repartir errores como emparejamientos entre grupos y contar cuántos sobreviven al recorte de filas. Intentar escalar la obstrucción con cruces de densidad intermedia. Que falle la extracción sólo derriba ese paso. Los grafos sin grupos numerosos quedan afuera.

**Aceptación.** Autor A entrega la desigualdad finita con redondeos y decide la extracción por prueba o familia infinita. Revisor G1 distinto de A reconstruye la selección y verifica ambos tipos internos y externos. Si sólo queda la cuenta inicial, registrar avance parcial.

## Ola 2 · Distancia necesaria al doble complementario

**Idea y antecedente.** En [FILTRO_2, modelo de dos copias](../../documentos/objetivo_2026-11-13/B/FILTRO_2.md), B tiene los márgenes de B₀=J−I−A. En lugar de estimar todos los rectángulos, buscar uniones de parejas correspondientes que sobreviven a cambios de B.

**Cuenta inicial.** Sea h el número de entradas distintas entre B y B₀. Quitar el índice de v y conservar la clase mayoritaria de la diagonal de B, de tamaño N≥(n−1)/2. Unir índices si cambió alguna de las dos entradas cruzadas. Por la misma selección aleatoria quedan al menos N²/(N+2h) índices independientes. Sus parejas inducen un regular de grado k−1+d para k índices y diagonal común d. Cada otra pareja aporta exactamente un vecino a cada vértice. Así F(R−v)≤K ln n obliga a h=Ω_K(n²/ln n) para K fijo. El argumento admite B asimétrica.

**Primer lema por decidir.** ¿Se puede elevar la distancia necesaria a Ω_K(n²)? Atacar la versión suficiente sin suponer F chico en la base. Para todo cruce admisible con h=o(n²), buscar I propio que evite el índice dado, de tamaño ω(log n), tal que (B−B₀)[I,I] tenga todas las sumas de filas y columnas iguales a una misma constante. Esa condición caracteriza exactamente la regularidad de las parejas completas por suma de grados.

**Descarte y riesgo.** Encadenar intercambios de submatrices de dos por dos con diagonales opuestas, conservando márgenes. En papel probar primero ciclos dirigidos de cambios con signos alternados. Buscar una familia con h del orden n²/√ln n y todo I admisible de tamaño O(log n). Un ejemplo aislado no refuta el límite. Pueden sobrevivir rectángulos desalineados incluso si se destruyen todas las parejas.

**Aceptación.** Autor B demuestra o refuta la versión suficiente con cuantificadores asintóticos. G2, ajeno a B, recalcula los dos grados por pareja y verifica márgenes, signos y exclusión de v. Distinguir el descarte de una familia de cruces de una decisión de la transferencia.

## Ola 3 · Circulantes primos con pocos cambios de color

**Idea y antecedente.** Donde [B6–B7](../../documentos/objetivo_2026-11-13/B/INFORME.md) pierde las coclases, ordenar las diferencias por múltiplos de un generador. Para p primo impar, colorear j=1,…,M=(p−1)/2 según si j veces el generador es conexión. Sea r la cantidad de tramos constantes maximales. La simetría de las conexiones cubre los signos negativos.

**Cuenta inicial.** Si un tramo [a,b] cumple b≥La, los puntos 0,a,…,La en esas coordenadas forman un homogéneo trasladable fuera de v. Para extremos sucesivos bᵢ y b₀=0, el producto de (bᵢ+1)/(bᵢ₋₁+1) es M+1. Algún tramo da orden al menos (M+1)^(1/r)−1 por redondeo. Ya alcanza para r=o(log p/log log p).

**Mejora en papel.** Si los pasos positivos xᵢ tienen [xᵢ−S,xᵢ+S] dentro de un tramo de un mismo color, con S suma de pasos anteriores, las sumas de subconjuntos son distintas y toda diferencia toma el color del mayor paso discrepante.

Para r≤C log₂ p con C fijo positivo, tomar J=⌊log₂(M+1)⌋ bandas enteras [2^j,2^(j+1)−1], desde j=0. Para p grande, log₂ p≤2J. Al menos J/2 bandas tienen a lo sumo K=⌈4C⌉ cortes internos. Cada una ofrece un intervalo monocromo de longitud ≥2^j/(K+1). Elegir sus centros enteros, retener el color mayoritario y luego la clase mayoritaria de j módulo L=⌈log₂(16(K+1))⌉. La suma anterior es menor que 2^(j+1)/(2^L−1). Si hay un paso previo, j≥L y el radio entero disponible es al menos 2^j/(2(K+1))−1, suficiente. Para el primero S=0. Resultan al menos 2^(J/(4L)) puntos, todos en [0,M] por la condición del último paso. Esto da una potencia de p.

**Primer lema por decidir.** Si r≤2^(√log₂ p), ¿hay siempre un homogéneo de orden p^δ con δ absoluto positivo? El argumento anterior con C variable sólo garantiza exponente del orden de 1/√log p en ese extremo.

**Descarte y riesgo.** Probar en papel la partición alternada por potencias de dos y después concentrar los cortes cerca de cada paso elegido. Buscar si toda selección de intervalos con ese margen tiene longitud o(log p). Eso descartaría la construcción binaria, sin excluir regulares no homogéneos. El parámetro puede ser grande para todos los generadores.

**Aceptación.** Autor C entrega exponente explícito o contraejemplo asintótico al lema. G3 distinto de C verifica extremos enteros, ausencia de vuelta modular y traslado fuera de v. Un fallo sólo del método queda como parcial.

## Condiciones para Factory

Objetivo propuesto, sin crear ni lanzar. Una ola por sección, en ese orden y sin dependencia lógica. Cada revisión requiere un agente independiente del autor, informe propio y dictamen sobre el alcance exacto. Mantener la aceptación automática apagada hasta incorporar esa revisión. Contrastar cada encargo con su criterio al preparar la ola. Sólo papel en esta propuesta. Cualquier búsqueda futura va a erdos3 y requiere registrar instancia, rango y evidencia. Ninguna ola necesita repetir el censo ni medir F o h₁ a órdenes chicos.
