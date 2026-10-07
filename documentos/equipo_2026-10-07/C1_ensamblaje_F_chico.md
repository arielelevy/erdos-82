# C1 — Ensamblaje bajo F chico: el injerto pierde cualquier factor fijo

**Autor:** C1 / Codex gpt-6.1-sol, 2026-10-07.
**Procedencia:** continúa las notas del 05–06/09 y C1_ensamblaje.jl.
**Estado:** Reducción con argumento escrito y controles locales; **sin gate**.
Los datos finitos son **Medido exacto**. No se declara resuelto #82 ni una
disponibilidad positiva. No se modifica el manuscrito ni los documentos primarios.

## 1. Objeto y corte fijado

H es exactamente la familia del 06/09: singleton; unión regular de dos miembros
de H de igual tamaño y grado interno. Sus órdenes son potencias de dos. F_H(G)
es el mayor orden de un inducido en H. No se confunde con admitir una sola
bisección ni con el mayor regular de orden potencia de dos, F_pow2.

El log previo fija 32 semillas por orden n=8,10,...,24, todos los subconjuntos,
un hilo. Las discrepancias entre predicados invalidan la lectura. Una pérdida
finita no refuta una afirmación asintótica bajo F<=K log n. Para la reducción,
el criterio es conservar K constante a lo largo de una secuencia hipotética.

**Pregunta examinada:** para c>=1 fijo, ¿la hipótesis F chico fuerza
F_H>=F/c? La respuesta escrita abajo: pedirlo para **todo K** ya implica #82.
No se construye aquí una secuencia con F chico: ésa sigue siendo desconocida.

## 2. Injerto elemental y bisección de todo máximo

Sea L=F(G), y R un d-regular de orden t cuyo complemento tiene grado Delta.
Si R[S] es e-regular, |S|-1-e<=Delta, luego |S|<=e+Delta+1.
En la unión disjunta, los perfiles exactos por grado suman:

    F_e(G disjoint_union R)=F_e(G)+F_e(R).

Para e>=L no hay contribución de G. Para e<L, el tamaño mixto es a lo sumo
2L+Delta. Tomar R=complement(C3 disjoint_union C_(t-3)), t potencia de dos,
t>2L+2. Entonces Delta=2, d=t-3 y el único regular de orden t es R entero.
Ese regular no admite primera bisección. F de la unión es t y F_H=t/2:
un jerárquico mixto mide <t, por tanto, siendo potencia de dos, mide <=t/2;
el matching del complemento de la nota del 06/09 alcanza t/2.

Esto entierra el atajo «todo máximo regular tiene bisección bajo F chico»
como paso más débil que #82: plantar t=O(L) conserva F chico, cambiando K
por un factor fijo. No excluye por sí solo F_H>=F/c con c>=2.

## 3. Regulares densos sin jerarquías de tamaño lineal

**Lema candidato, sin gate.** Para todo A>0 y epsilon>0 fijos, y para L entero
suficientemente grande, existe un R de orden t potencia de dos con

    A L <= t < 2 A L,        d=t/2,
    F_H(R)<epsilon t,
    |S|>=3L => R[S] no es e-regular para ningún e<L.

Se prueba por el producto G(t,1/2), condicionado a d-regularidad. No se
supone que un evento del producto se transfiera gratuitamente.

### 3.1 El costo de condicionar

La fórmula (1.1) de Liebenau–Wormald, especializada a todos los grados d,
da N(t,d)~sqrt(2) exp(1/4) [mu^mu(1-mu)^(1-mu)]^binom(t,2)
binom(t-1,d)^t, mu=d/(t-1), gamma_2=0. En d=t/2, td es par y las
condiciones centrales se cumplen. El factor entre corchetes es >=1/2,
y binom(t-1,t/2)>=2^(t-1)/t porque es uno de los máximos de esa fila.
Por tanto, para t suficientemente grande,

    P(R es d-regular) >= (1/2)t^(-t).                 (REG)

Sólo se necesita esta cota, no el afinamiento de la constante. Fuente
primaria leída: [Liebenau–Wormald, introducción y fórmula (1.1)](https://arxiv.org/html/1702.08373), también documentada en
documentos/vara_8b_cita_2026-08-26.md. No se reclama novedad de enumeración.

### 3.2 Jerarquías: contar TODOS los árboles antes de condicionar

En un nodo con dos partes de tamaño s, la interfaz debe tener todas las
filas y columnas de un mismo grado r. Ignorar las columnas sólo agranda el evento:

    q_s <= sum_(r=0)^s [binom(s,r)/2^s]^s
        <= (s+1)[binom(s,floor(s/2))/2^s]^s.

Para s par, el producto central de la nota del 06/09 da
binom(s,s/2)/2^s <= (s/2+1)^(-1/2). Para s=1, q_1=1.
Los bloques de aristas de distintos nodos son disjuntos: estos eventos de
interfaz sí son independientes en el producto. Se omite además la condición
de igualdad de grados de los hijos: sólo se busca una cota superior.

Para k=2^h, una jerarquía etiquetada fija tiene probabilidad a lo sumo
2^(-ell(k)), donde, usando s=2^j en los niveles j=1,...,h-1,

    ell(k) >= sum_j [k/(2*2^j)] [2^(j-1)(j-1)-(j+1)]
           >= k(h-1)(h-2)/8 - 3k/2.                 (LOSS)

La segunda cota usa sum_(j>=1)(j+1)/2^j=3. Todo árbol de bisecciones
iguales se representa poniendo las etiquetas en las hojas de un árbol
binario completo: a lo sumo k! elecciones. No se declara disjunta esa unión.
Para TODOS los subconjuntos y todos los k>=epsilon t,

    P(F_H>=epsilon t) <=
       sum_(k potencia de dos, epsilon t<=k<=t)
       binom(t,k) k! 2^(-ell(k))
       = exp[-Omega_epsilon(t(log t)^2)].            (HIER)

En efecto, binom(t,k)<=2^t y k!<=t^t pagan O(t log t), mientras (LOSS)
cuesta Omega_epsilon(t(log t)^2). Dividir (HIER) por (REG) sigue dando o(1).
Así se obtiene F_H=o(t) en el ensemble regular denso de estos órdenes, en sentido probabilístico.
Las cotas son asintóticas; no se afirma un cruce accesible al cómputo exacto.

### 3.3 Los regulares mixtos: suprimir grados chicos grandes

Para un S de tamaño s>=3L, si es e-regular con e<L, entonces
e(R[S])<=s(L-1)/2. En el producto la media es mu_s=s(s-1)/4, y
s(L-1)/(2mu_s)=2(L-1)/(s-1)<=2/3.
La cota de Chernoff inferior entrega

    P(e(R[S])<=s(L-1)/2) <= exp(-mu_s/18)
                            <= exp(-s^2/144),

para s>=2. Sumando TODOS los S, la probabilidad mala es <=2^t exp(-L^2/16).
Tras dividir por (REG), queda <=2^(t+1)t^t exp(-L^2/16)=o(1),
porque t<2AL y A es fijo. Ambos eventos malos tienen probabilidad
condicionada o(1); su unión deja un R con las tres propiedades del lema.

## 4. Pérdida arbitraria bajo una secuencia hipotética con F chico

**Reducción candidata, sin gate.** Fijar c>=1. Son equivalentes:

1. #82: f(n)/log n tiende a infinito.
2. Para todo K>0, existe N_K tal que todo G de n>=N_K con F(G)<=K log n
   satisface F_H(G)>=F(G)/c.

(1)=>(2) es vacuidad eventual. Para (2)=>(1), negar (1): hay K y una
secuencia G_i de órdenes n_i que tienden a infinito, con L_i=F(G_i)<=K log n_i.
Ramsey asegura L_i que tiende a infinito. Elegir A>max(4,4c) fijo y
epsilon=1/(2c), y construir R_i por §3 con t_i entre AL_i y 2AL_i.

En H_i=G_i disjoint_union R_i, todo regular mixto tiene grado e<L_i,
pues la porción de G_i tiene tamaño <=L_i. Su porción de R_i mide <3L_i.
Luego todo regular mixto mide <4L_i<t_i. Los puros de G_i miden <=L_i;
R_i entero es regular. Así F(H_i)=t_i. Para cualquier jerárquico inducido:

    puro en R_i: tamaño <epsilon t_i<t_i/c;
    puro en G_i: tamaño <=L_i<t_i/c;
    mixto: tamaño <4L_i<t_i/c.

Por tanto F_H(H_i)<F(H_i)/c. Y
F(H_i)=t_i<2AK log n_i<=2AK log |H_i|, con 2AK **constante**.
Esto contradice (2). El injerto tiene O(log n_i) vértices, así que no
altera la escala asintótica de orden.

La reducción también funciona restringiendo (2) a hosts **conexos**:
complement(H_i) es conexo y F y F_H son invariantes por complemento.
Para un K fijado de antemano, el injerto aumenta K: no se dice equivalencia
con ese mismo K, ni se refuta la disponibilidad en una clase particular.

**Alcance:** no es un contraejemplo incondicional bajo F chico. Es un filtro
de suficiencia que retira F_H>=F/c de la lista de pasos supuestamente más
fáciles que #82. El argumento no prueba que una estrategia de ensamblaje
agregado sea imposible: sí bloquea esta formulación uniforme de cobertura.

## 5. Medición exacta reutilizada y nueva cuenta

Se leyó el log anterior antes de relanzar: 288 muestras, 32 por orden,
todas las semillas presentes. C1_cuentas.py controla esa integridad y separa
la pérdida aritmética por potencia de dos de la pérdida de jerarquía.

| n | muestras | rango F | tamaños F_H (frecuencia) | F_H<F_pow2 |
|---:|---:|---:|---|---:|
| 8 | 32 | 4–5 | 4 (32) | 0 |
| 10 | 32 | 4–7 | 4 (32) | 0 |
| 12 | 32 | 5–7 | 4 (32) | 0 |
| 14 | 32 | 6–8 | 4 (21), 8 (11) | 3 |
| 16 | 32 | 7–9 | 4 (8), 8 (24) | 3 |
| 18 | 32 | 7–10 | 4 (2), 8 (30) | 1 |
| 20 | 32 | 8–11 | 8 (32) | 0 |
| 22 | 32 | 9–12 | 8 (32) | 0 |
| 24 | 32 | 9–12 | 8 (32) | 0 |

Siete muestras pierden más que el redondeo; las siete ya fallan en la
primera bisección de un regular de orden potencia de dos. El máximo F/F_H
de la grilla es 9/4, a n=16. No se lee la estabilización F_H=8 como ley
asintótica: ni esta grilla ni G(n,1/2) son secuencias conocidas con F chico.

Controles heredados: 1.099 grafos n<=5, 32.767 predicados jerárquicos,
99 injertos, cero discrepancias en el log. Nueva cuenta literal de todas las
interfaces s<=4: B(4,r)=[1,24,90,24,1], y las cotas por filas dominan los
conteos exactos. Identidad de (LOSS) verificada racionalmente para h=2,...,64.
Esto verifica la cuenta, no convierte el argumento asintótico en un gate.

Recorrido de pruebas agénticas secuencial registrado en C1_resultados/roles.json.
Runner: C1_controls y C1_cuentas con salida cero; salida global 1 por baseline
ausente. Blueprint y requisitos válidos, ambos sin aprobación. Trazabilidad
registra huecos de diseño (casos positivos/negativos separados y estado de consola
sin vínculo directo), sin alterar los resultados experimentales. Mutaciones sólo
propuestas, no ejecutadas. La compuerta aborta por baseline ausente: no hay PASS.
Revisión local de código: code-review-2026-10-07.md, alcance C1, sin bloqueantes
detectados; los límites reales de la evidencia se conservan en ese informe.

## 6. Relajaciones: disponibilidad y salida exacta son pasos distintos

**Partes desiguales exactas.** En un D-regular, una partición equitativa de
tamaños a,b e internos d_A,d_B exige

    a(D-d_A)=b(D-d_B).

Es sólo doble conteo de la interfaz. Permitir desigualdad de tamaños cambia
la condición de balance, pero no garantiza una partición equitativa. Si se
permiten singleton en todas las hojas y aridades sin restricción, cualquier
grafo se representa: las interfaces singleton vuelven a pagar una arista
por par, Theta(k^2) bits. La disponibilidad trivial pierde el ahorro.

**Interfaces casi regulares.** Una bisección aleatoria de un D-regular
controla cada grado interno en torno a D/2 con fluctuación de orden
sqrt(D log t), por concentración hipergeométrica y unión sobre vértices.
Esa disponibilidad no da regularidad exacta de la unión. Falta un mecanismo
que corrija los errores mediante selección de vértices y conserve tamaño;
corregir aristas cambia el objeto inducido. No se presenta como lema suficiente.

**k bloques.** Equitatividad exige para cada par a_i r_ij=a_j r_ji, y
d_i+sum_j r_ij=D. No hay aquí teorema de existencia de pocos bloques grandes.
Al aumentar hasta t bloques se llega al mismo costo cuadrático.

**Maximalidad.** Si U es d-regular, agregar un único v conservando todos los
vértices de U fuerza vecindad constante a en {0,1} sobre U y d+a=a|U|.
Sólo sirve: d=0 con a=0, o d=|U|-1 con a=1. Para un regular de grado
intermedio, ser maximal excluye automáticamente esa extensión unitaria;
no aporta por sí solo una restricción nueva de patrones externos. Un bloque
externo regular W sí puede extender U si satisface las ecuaciones anteriores,
pero la abundancia de esos bloques es precisamente el abierto de disponibilidad.

## 7. Próximo paso

Gate adversarial del argumento de §3–4, con instrumento propio, antes de
subir etiqueta. Como ruta positiva, exigir una disponibilidad agregada que
tolere componentes plantadas de O(log n), por ejemplo muchas interfaces útiles
en el host restante, junto con un criterio escrito de cómo forzan un regular
mayor. Cobertura universal de F por H, conteo producto sin transporte, y
maximalidad de un solo testigo no dan ese criterio.
