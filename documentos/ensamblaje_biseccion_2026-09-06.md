# Ensamblaje: costo de interfaces y cobertura por bisecciones

**Autor: Codex, continuación de la nota pendiente del 05/09. Estado al cierre:
Cuenta y argumentos escritos, verificados localmente; sin gate independiente.
Las tablas son Medido exacto. Disponibilidad bajo F chico: Abierto.
No se sube a Probado gateado. RAM permanece congelada.**

## Protocolo fijado antes de correr

Se conserva el protocolo y el log del 05/09. Se agrega UN control de cobertura:
si un regular admite partirse en dos inducidos regulares de igual tamaño y grado.
La interfaz queda entonces regular automáticamente. Se permite cualquier grado
de interfaz, incluyendo cero y el grado completo: es más amplio que la familia
central del conteo anterior.

1. El generador por grados se contrasta con los 32.768 grafos etiquetados de
   orden seis, separados por grado. Cualquier discrepancia corta la lectura.
2. En TODOS los regulares etiquetados de orden ocho, contar bisecciones desde
   dos predicados: grados internos constantes e iguales, y vector propio
   balanceado con entradas en {-1,+1}. Cualquier discrepancia corta la lectura.
3. Contar por separado hosts conexos, ausencia de la primera bisección y
   pertenencia a la jerarquía recursiva completa. No confundir estas propiedades.
4. Control construido: `C3 disjoint_union C_(n-3)`, n=8,16, y sus complementos.
   Medir el máximo inducido jerárquico, no sólo la falla de una partición elegida.

**Criterio de corte:** un solo regular sin primera bisección descarta que la
jerarquía cubra todos los regulares. Eso NO descarta encontrar un inducido
jerárquico menor ni el ensamblaje bajo F chico. Una frecuencia finita positiva
no se interpreta como un resultado asintótico.

Instrumento autocontenido: `codigo/ensamblaje_biseccion.jl`; no importa el DP
de interfaces ni el enumerador del turno anterior. No es un gate de otro agente.

## 1. Qué significa ensamblar

Si A y B son disjuntos, ambos de tamaño s e internamente d-regulares, y la
interfaz G[A,B] es r-regular en ambos lados, su unión es (d+r)-regular.
Para tamaños iguales, exigir el mismo grado interno es necesario: si los grados
internos fueran d_A,d_B y los cruzados r_A,r_B, el doble conteo de las aristas
cruzadas da r_A=r_B, y el grado total común exige d_A=d_B.

Definir la familia jerárquica H: un singleton pertenece a H; un grafo regular
de orden 2s pertenece si admite una partición en dos miembros de H de orden s
y del mismo grado interno. No se fija r. Todos sus órdenes son potencias de dos.
Sea F_H(G) el mayor tamaño de un inducido de G perteneciente a H.
Entonces F_H<=F. La familia es cerrada por complemento, por inducción sobre
la partición; por tanto F_H(G)=F_H(complement(G)).

La familia central usada para contar el 05/09 es más estrecha: comienza con
pares sin arista y en cada unión posterior fija r=s/2. Para k=2^h, su grado
final es k/2-1. Su complemento tiene grado k/2.

## 2. El costo de la interfaz sí baja

Sea B(s,r) el número de matrices binarias s por s con filas y columnas de
suma r. En un producto Bernoulli(1/2), la probabilidad de esa interfaz es
B(s,r)/2^(s^2). Una interfaz anticompleta específica cuesta s^2 bits.

### 2.1 Cota elemental, sin importar una asintótica

Entre las matrices con cada fila de suma r, el vector de sumas de columna
constante maximiza el conteo. Para verlo, fijar todas las columnas salvo i,j.
En las dos restantes, cada fila exige 0, 1 o 2 unos. Si t filas exigen dos y u
exigen uno, las completaciones con sumas c_i,c_j son `binom(u,c_i-t)`, donde
`c_i+c_j=2t+u`. Si c_i>=c_j+2, pasar a c_i-1,c_j+1 acerca ese coeficiente
binomial al centro y no lo disminuye. Sumar sobre las columnas fijadas y
repetir equilibra el vector, cuyo promedio es r.

Hay `binom(s,r)^s` matrices con filas prescritas y a lo sumo `(s+1)^(s-1)`
vectores de columnas, pues la última suma queda determinada. Luego

```
B(s,r) >= binom(s,r)^s / (s+1)^(s-1).
```

Para s par, r=s/2 y L(s)=s^2-log_2 B(s,s/2), esto da

```
L(s) <= (2s-1) log_2(s+1).
```

También B<=binom(s,s/2)^s. Si s=2t, el producto
`binom(2t,t)/4^t=prod_(j=1)^t (1-1/(2j)) <= (t+1)^(-1/2)` da

```
(s/2) log_2(s/2+1) <= L(s) <= (2s-1) log_2(s+1).
```

Así, el costo es Theta(s log s), sin extrapolar la serie chica.

### 2.2 Antecedente y afinamiento de la cuenta

Este conteo tiene literatura; no se reclama novedad. Se leyó el Theorem 1(b)
de Canfield--McKay (2005), páginas 2--3 del
[artículo original](https://www.combinatorics.org/Volume_12/PDF/v12i1r29.pdf).
Su caso m=n=s, densidad 1/2, satisface las hipótesis (A=1/8 y el miembro
izquierdo de la condición de densidad es cero). Entrega

```
B(s,s/2) = [binom(s,s/2)^(2s) / binom(s^2,s^2/2)]
           * (1-1/s)^(s-1) * exp(1/2+o(1)).
```

Por Stirling, la cuenta especializada es
`L(s)=(s-1)log_2 s + s log_2(pi/2)+O(1)`.
El cociente exacto/asintótico pasa de 0,909796 a s=2 a 0,997538 a s=10;
esto controla la sustitución de parámetros, no demuestra la asintótica.

## 3. Una jerarquía fija cuesta Theta(k log^2 k)

Fijar una partición binaria etiquetada de k=2^h vértices. Los bloques de aristas
de los distintos nodos son disjuntos. En el producto sus restricciones son
independientes, y el costo exacto de la familia central es

```
S(k)=k/2 + sum_(j=2)^h [k/2^j] L(2^(j-1)).
```

El primer término fija los k/2 pares sin arista. La cota elemental anterior
da `S(k)<=k[h(h+1)-1]/2`. La cota inferior da el mismo orden asintótico.
Usando la especialización de Canfield--McKay se afina a

```
S(k) = (k/4)h(h-1) + (k/2)(h-1)log_2(pi/2) + O(k).
```

El O(k) incluye los niveles chicos y la suma convergente de errores por
nodo, ya que `sum_j j/2^j` converge. Ésta es una cuenta sobre una partición
fija: NO se multiplican árboles distintos fingiendo que sus grafos son disjuntos.

| k | S(k), bits exactos por conteo | Cota elemental |
|---:|---:|---:|
| 2 | 1,000000 | 1 |
| 4 | 5,000000 | 10 |
| 8 | 19,508147 | 44 |
| 16 | 66,249023 | 152 |

La familia es mucho más numerosa que fijar todas las aristas. Eso aún no da
su presencia en un host arbitrario: una esperanza producto grande no es un
certificado de existencia para todo G.

## 4. La bisección es una condición espectral exacta

Sea G D-regular de orden 2s, con matriz de adyacencia M. Una partición A,B
en partes de tamaño s, ambas internamente d-regulares, equivale a

```
x in {-1,+1}^(2s),  sum x=0,  Mx=(2d-D)x.                  (BISEC)
```

En un vértice de A, Mx=d-(D-d)=2d-D; en B tiene el signo opuesto.
Recíprocamente, `d=(D+lambda)/2` se recupera de la ecuación; las coordenadas
de Mx aseguran que es un entero factible. No alcanza cualquier vector propio:
se necesitan esas entradas y el balance exacto. Para x balanceado,
`M_complement x=(-1-lambda)x`, de modo que la propiedad es invariante por
complemento. Esto concuerda con el control exigido tras F-DENS.

Es una condición sobre G[U], el regular que se desea partir. El espectro
global de un host distinto NO decide la existencia de tales inducidos.

## 5. Familia explícita que pierde exactamente un factor dos

Para n=2^h, h>=3, tomar `G_n=C3 disjoint_union C_(n-3)`.
Es 2-regular, por tanto F(G_n)=n.

En un ciclo impar, un vector propio con entradas +/-1 sólo puede ser constante:
su valor propio pertenece a {-2,0,2}; -2 exige alternancia, imposible en un
ciclo impar; 0 exige `x_(i+2)=-x_i`, de período cuatro, también imposible;
2 exige que todos los vecinos tengan el mismo signo. Por (BISEC), una bisección
de G_n exigiría signos constantes en ambos ciclos y balance `+/-3 +/- (n-3)=0`,
que es imposible para n>=8. No admite ni la primera bisección.

Por ser potencia de dos, todo miembro propio de H dentro de G_n tiene tamaño
a lo sumo n/2. Ese tamaño sí se alcanza: ambos ciclos contienen en conjunto
`1+floor((n-3)/3)=floor(n/3)>=n/4` aristas de un matching inducido. Elegir
n/4 de ellas da un matching de n/2 vértices, que pertenece a H dividiendo
su conjunto de aristas en mitades hasta llegar a pares. En consecuencia,

```
F(G_n)=n,                  F_H(G_n)=n/2,
F(complement(G_n))=n,      F_H(complement(G_n))=n/2.
```

El complemento es conexo (todos los cruces entre los ciclos son aristas) y
(n-3)-regular. Pedir conectividad o complementar no repara la cobertura total.
La falla ya ocurre en el primer paso, incluso permitiendo CUALQUIER r.

**Alcance:** estos hosts tienen F lineal; no cumplen F<=K log n para K fijo
asintóticamente. Refutan que la jerarquía represente todos los regulares.
No refutan F_H>=cF para algún c<=1/2, ni una ganancia superlogarítmica bajo
la hipótesis fuerte. No se introduce ninguna de esas dos afirmaciones como lema.

## 6. Verificación realizada

El log del 05/09 se reprodujo el 06/09 con el mismo conteo: 1.099 grafos
para `F<=F_conn+2b`, 4.142 comparaciones de equilibrio de columnas, cinco
conteos literales B(s,floor(s/2)) y cinco interfaces centrales; cero fallas.
La desigualdad con b también tiene argumento: repartir las componentes del
regular máximo entre dos bolsas poniendo cada una en la menor. La diferencia
final no supera la mayor componente, que mide a lo sumo F_conn(G); las bolsas
son anticompletas, así que la menor mide al menos (F-F_conn)/2 y a lo sumo b(G).

El instrumento nuevo calibró el generador contra los 32.768 grafos de orden
seis: conteos regulares por grado `[1,15,70,70,15,1]`. En orden ocho recorrió
45.936 regulares etiquetados, comparando (BISEC) contra grados internos.

| D | Regulares | Sin bisección | Conexos sin bisección |
|---:|---:|---:|---:|
| 0 | 1 | 0 | 0 |
| 1 | 105 | 0 | 0 |
| 2 | 3.507 | 672 | 0 |
| 3 | 19.355 | 3.360 | 3.360 |
| 4 | 19.355 | 3.360 | 3.360 |
| 5 | 3.507 | 672 | 672 |
| 6 | 105 | 0 | 0 |
| 7 | 1 | 0 | 0 |

En total, 8.064 sin bisección, de los cuales 7.392 conexos; 37.872 miembros
de H. A orden ocho, tener la primera bisección y pertenecer a H coinciden
en el barrido; no se extrapola a órdenes mayores. Para la familia explícita,
n=8 y 16 verifican F_H=n/2 también en el complemento.

Los dos predicados coincidieron en todos los casos. Los testigos se guardan
como filas de bits en el log. En particular, hay obstrucciones cúbicas conexas,
además de la familia escrita. No se reclama una clasificación isomorfa.

Reproducción:

```
julia --startup-file=no codigo/ensamblaje_interfaces.jl codigo/resultados_funsearch/ensamblaje_interfaces_2026-09-06.log
julia --startup-file=no codigo/ensamblaje_biseccion.jl codigo/resultados_funsearch/ensamblaje_biseccion_2026-09-06.log
```

## 7. Qué queda como próximo paso

El conteo descarta una objeción concreta al ensamblaje: no paga s^2 bits por
interfaz en el producto. La cobertura descarta el atajo inverso: no todo
regular se obtiene por bisecciones iguales, ni siquiera siendo conexo.

El residuo es **disponibilidad en un host con F<=K log n**, usando la ausencia
de grandes ensamblajes de igual grado. Falta una implicación que use esa
ausencia para producir un regular mayor; ni contar matrices posibles ni
testear el espectro del host completo la entrega. Éste es el siguiente filtro
del mismo frente; no se lanza una campaña mayor sobre hosts con F lineal,
y no se presenta F_H como una reducción más fácil de #82.
