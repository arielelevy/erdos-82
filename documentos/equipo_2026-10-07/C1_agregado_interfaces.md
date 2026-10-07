# C1 — Dos agregados que sobreviven al injerto

Autor: C1 / Codex, ronda 2, 2026-10-07. **Sin gate de otra rama** para los
resultados nuevos de esta nota. El gate de la cota original de C2 está separado
en C1_GATE_C2_XOR.md. Etiquetas: argumento escrito / Medido / Condicional / Abierto.

## 1. Del ancla a TODAS las fibras de diferencias en aristas

Sea C_b(G) el número de aristas no ordenadas yz tales que r_y+r_z=b sobre F2,
con filas completas de adyacencia. Sea mu(G) la mayor multiplicidad de una fila.
Definir

    E(G)=sum_b C_b(G)^2,       Gamma(G)=E(G)/e(G),

con Gamma=0 si no hay aristas. E cuenta pares ordenados de aristas con la
misma diferencia de filas, incluyendo pares de una arista consigo misma.
No es el número de ternas XOR; T1 se recupera de 3T1=sum_x C_(r_x).

**Lema (argumento escrito, sin gate externo):**

    2 C_b <= mu F      para todo b,
    2 E <= mu F e(G) <= F² e(G).                      (FIBRA)

**Prueba.** Una arista yz tiene r_y+r_z no nulo: en las coordenadas y,z,
la diferencia vale uno. Dentro de una fibra b, las clases de filas a y a+b
se emparejan. Cada pareja de clases está completamente unida: por igualdad
de filas y simetría, la arista yz determina todas las aristas entre sus clases.
Tomar min(m_a,m_(a+b)) miembros por lado de cada pareja. Para cualquier
v seleccionado, b(v)=1. Por tanto las dos filas de cada pareja son complementarias
en v: recibe exactamente h vecinos de esa pareja, incluida la propia.
La unión U_b es |U_b|/2-regular. Luego

    C_b=sum_pares m_a m_(a+b)
       <=mu sum_pares min(m_a,m_(a+b))=mu |U_b|/2<=mu F/2.

Multiplicar por C_b, sumar b y usar sum_b C_b=e(G) prueba (FIBRA).
Toda clase de filas iguales es independiente, por lo que mu<=alpha<=F.

**Certificados suficientes, no hipótesis gratuitas:** para e>0,

    F >= 2 max_b C_b / mu,
    F >= 2 Gamma / mu,
    F >= sqrt(2 Gamma).                              (SUF-E)

Si se demuestra Gamma/(log n)² que tiende a infinito en una familia, se
obtiene F/log n que tiende a infinito. Si mu=1, basta Gamma/log n que
tienda a infinito. No se probó ninguna de esas cotas inferiores de energía.

## 2. Filtro del injerto, también en el complemento

**Cuenta exacta:** E(G disjoint_union B)=E(G)+E(B). Una diferencia de filas
de una arista es no nula y se soporta en su componente. Fibra de G y fibra
de B no se pueden confundir; no hay aristas cruzadas. Ésta es la línea por
la que el agregado sobrevive al injerto.

En la unión completa J=G join B, los vértices de G tienen la misma vecindad
externa B: las diferencias de aristas internas de G vuelven a tener soporte
en G y conservan sus fibras. Las de B se soportan en B. Las diferencias de
aristas cruzadas tienen una coordenada uno en cada lado (sus propios extremos).
Así

    E(G join B)>=E(G)+E(B),
    e(G join B)=e(G)+e(B)+|G||B|.

Para tener un objeto invariante por complemento, definir

    Delta(G)=Gamma(G)+Gamma(complement(G)).

(FIBRA) en ambos colores entrega Delta<=F², por F(complement(G))=F(G).
La versión más fina es Delta<=F(mu(G)+mu(complement(G)))/2; las clases
de filas iguales en el complemento son cliques en G, de tamaño <=F.
En particular,

    F(G)>=sqrt(Delta(G)).                            (SUF-2)

Si F(G)<=K log n y b=|B|=O(log n), tanto G como su complemento tienen
e>=n(n/F-1)/2=Omega_K(n²/log n). La cota sale de Caro–Wei:
un orden aleatorio da un independiente esperado sum_v 1/(d(v)+1),
y Cauchy–Schwarz da alpha>=n²/(2e+n); usar alpha<=F.

Escribiendo H=G disjoint_union B, las identidades anteriores dan

    Gamma(H)>=Gamma(G) e(G)/(e(G)+e(B)),
    Gamma(complement(H))>=Gamma(complement(G))
                          e(complement(G))/(e(complement(G))+e(complement(B))+nb).

Ambos factores son 1-o(1); por tanto Delta(H)>=(1-o(1))Delta(G).
También Delta(complement(H))=Delta(H). Una cota inferior agregada
Delta>>(log n)² conserva su escala al injertar o complementar.

**Abierto de disponibilidad:** la ausencia de regulares grandes no se ha
convertido en una cota inferior de Delta. Para un host aleatorio las fibras
suelen ser singleton y Gamma cerca de uno: no es una propiedad genérica
del producto. El argumento de C2 controla energía que ya existe; no la crea.
Un lema que cierre esta ruta tendría que decir por qué F chico fuerza
colisiones de diferencias, o conectar el régimen de pocas colisiones con
otra disponibilidad. T0 sigue en la rama C2; (FIBRA) no lo controla.

## 3. Embeddings de jerarquías: disponibilidad por conteo

Para k potencia de dos, fijar el árbol binario completo sobre posiciones
1,...,k. Z_k(G) cuenta inyecciones de esas posiciones a V(G) tales que
cada nodo induce un regular y sus hijos tienen el mismo grado interno.
Un subconjunto con muchas bisecciones contribuye muchas inyecciones.
No se confunde Z_k con el número de subconjuntos ni se suman árboles como
si sus eventos fueran disjuntos. Z_k>0 equivale a F_H>=k.

Para un subconjunto S regular, el número w(S) de ordenaciones válidas cumple

    w({v})=1,
    w(S)=sum_(A disjoint_union B=S, |A|=|B|, d(A)=d(B)) w(A)w(B).

Las partes de la suma son **ordenadas**: no fijar la raíz ni dividir por dos.
El DP C1_agregado.jl usa esta recurrencia y Z_k=sum_(|S|=k) w(S).

### Normalizador producto exacto

Sea N_s(d) el número de grafos sobre un árbol fijo de s posiciones que
cumplen su jerarquía y tienen grado d. Si B(s,r) cuenta interfaces regulares,

    N_1(0)=1,
    N_(2s)(D)=sum_d N_s(d)^2 B(s,D-d),
    p_k=2^(-binom(k,2)) sum_D N_k(D).

Los bloques de aristas son disjuntos; por ello es una identidad de conteo.
Entonces E_producto Z_k=(n)_k p_k, donde (n)_k es factorial descendente.

| k | N_k por grado | p_k |
|---:|---|---:|
| 2 | 1,1 | 1 |
| 4 | 1,3,3,1 | 1/8 |
| 8 | 1,33,315,1051,1051,315,33,1 | 175/16777216 |

### Suficiencia de un transporte agregado

**Condicional:** si para cada K y todo host suficientemente grande con
F<=K log n se demuestra, para algún k potencia de dos con k/log n que
tiende a infinito,

    Z_k(G)>=(n)_k p_k delta_(K,n),     delta_(K,n)>0,  (TRANS-H)

entonces Z_k>0, F>=k y se contradice la hipótesis F chico: se obtiene #82.
Una escala concreta para testear la cota es k entre (log n)² y 4(log n)².
No hay aquí prueba de (TRANS-H). En particular, una esperanza producto
grande no demuestra su validez en un host fijo.

**Filtro del injerto, exacto para cada k fijo:**

    Z_k(G disjoint_union B)>=Z_k(G)+Z_k(B)>=Z_k(G).

Conservar una inyección del host basta; no se necesita que el regular máximo
plantado admita jerarquía. Si z_k=Z_k/[(n)_k p_k], n'=n+b, entonces

    z_k(G disjoint_union B)>=z_k(G) (n)_k/(n+b)_k
                           >=z_k(G)[1-kb/(n-k+1)].

La segunda desigualdad es el producto de k factores 1-b/(n+b-j), acotado
por uno menos su suma. Para k=O((log n)²) y b=O(log n), la pérdida es o(1).
Z_k es invariante por complemento. Esto preserva cotas para los k existentes;
no inventa cotas para un tamaño nuevo si una ventana o un redondeo cambia.

La formulación agregada pasa el filtro que mató F_H>=F/c. Sigue siendo
un abierto fuerte de transporte, no un lema positivo entregado ni una
reformulación presentada como resultado nuevo. El agregado E de §1 da
certificados en la rama de colisiones; falta el puente desde la rama de
pocas colisiones a (TRANS-H). Una cota de orden tres no da automáticamente
ese transporte de todos los niveles.

## 4. Lo medido, con sus límites

Se reutilizaron las 288 filas de grafos de C1_gnp.log, no sus valores de
conteo agregado, que son nuevos. Los Z se calcularon desde las adyacencias.
Z_8>0 coincidió con F_H>=8 en las 288 muestras.

Controles del DP: los 64 grafos etiquetados n=4 contra las 24 permutaciones;
16 grafos n=8 contra todas las 40.320 permutaciones cada uno, incluidos
vacío, completo, matching y complemento como cuatro controles positivos;
C3 union C5 como control negativo. Doce injertos chicos conservaron
Z_k(G)+Z_k(B), k=2,4,8. Cero discrepancias, salida 0.

| n | media Z_4/esperanza | media Z_8/esperanza | muestras Z_8=0 / 32 |
|---:|---:|---:|---:|
| 8 | 0,914286 | 0 | 32 |
| 10 | 0,952381 | 0 | 32 |
| 12 | 1,000000 | 0 | 32 |
| 14 | 0,987762 | 1,254184 | 21 |
| 16 | 0,990110 | 0,744909 | 8 |
| 18 | 1,002859 | 1,040682 | 2 |
| 20 | 0,996027 | 0,949277 | 0 |
| 22 | 0,992379 | 0,979732 | 0 |
| 24 | 0,995059 | 0,987879 | 0 |

La media cerca de uno no es una cota inferior uniforme: hay ceros en muchos
tamaños. No se ajustó un criterio después de verlos. Estos datos controlan
el normalizador y el instrumento; no prueban F chico asintótico ni TRANS-H.

La energía E se calculó desde las aristas y filas de las mismas 288 muestras;
se verificaron 2 max C_b<=mu F y 2E<=mu F e usando los F exactos del log
vigente. El gate propio de §1 además verifica todos los testigos en los
33.867 grafos n<=6. No se interpreta una energía baja como F pequeño:
el régimen G(n,1/2) tiene F grande por otros mecanismos.

## 5. Blanco concreto siguiente

Buscar una dicotomía **agregada**, tolerante al injerto: energía de diferencias
en ambos colores grande (SUF-2), o suficientes embeddings en una escala
superlogarítmica (TRANS-H). Antes de probarla, escribir el puente de poca
energía a disponibilidad de interfaces condicionadas; si requiere sesgo
k-wise no deducido de F chico, el puente permanece Condicional.
No ampliar la grilla de GNP para fingir evidencia del host arbitrario.
