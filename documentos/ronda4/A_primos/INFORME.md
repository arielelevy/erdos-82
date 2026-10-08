
# A_primos — Reextracción repetida: presupuesto y pérdida de spread

Fecha: 2026-10-08. Autor: Codex Sol, sesión A.
**Procedencia:** derivaciones algebraicas propias, sin gate externo.
Sin código nuevo, cómputo, Git, agentes extra, PASS ni aumento de etiquetas.
Propiedad: sólo documentos/ronda4/A_primos y codigo/ronda4/A_primos.
Fuentes leídas: F2_primo_red_completo.md, C2_SUST.md, reparación modular A,
C3_superlog_reduccion.md y MAPA. El endgame de Fable no se desarrolla aquí.

## 1. Veredicto preciso

Reextraer un cociente primo después de cada halving NO permite trasladar
directamente una garantía sólo para primos a la cadena de C3.

Hay dos faltantes distintos:
1. la pérdida logarítmica de tamaños debe ser sumable con el presupuesto de C3;
2. el spread del cociente inducido puede aumentar, aun si es el cociente de
   módulos fuertes maximales. No está justificado contar O(log n) niveles
   sin un control adicional de ese aumento.

La reparación n^(1−o(1)) paga la extracción inicial, pero su tasa conocida
no paga automáticamente O(log n) extracciones. Se da una reducción
SUFICIENTE condicional con ambos presupuestos explícitos, no una prueba de
su disponibilidad bajo F chico. Los ejemplos de spread refutan transferencia
universal, no P_L en su clase ni una extracción alternativa especialmente elegida.

## 2. Modelo de una cadena con reextracción

Partimos de un host inicial G, |G|=n, X=ln n, F(G)≤K X.
Tras la extracción inicial tenemos P_0 primo, con
ln|P_0|≥(1−δ_0)X y F(P_0)≤F(G).
En cada fase, mientras spr(P_i)>1 y F(P_i)≤L ln|P_i|,
una garantía SOLO EN PRIMOS entrega un inducido S_i con

    |S_i|≥ρ_L|P_i|,    spr(S_i)≤θ_L spr(P_i).

S_i no tiene por qué ser primo. Si ya es terminal de spread≤1 se puede
parar SIN reextraer, siempre que exista el endgame pertinente para S_i;
no se supone ese endgame en esta nota.
Si se reextrae un primo P_{i+1} de S_i, se requiere una garantía

    |P_{i+1}|≥|S_i|^(1−δ(|S_i|,L)),
    F(P_{i+1})≤F(S_i),

cuando S_i aún pertenece a la clase y supera su umbral.
Definamos la pérdida REAL de extracción

    e_i=ln|S_i|−ln|P_{i+1}|≥0.

Una cota del exponente da e_i≤δ(|S_i|,L) ln|S_i|.
Sea a=ln(1/ρ_L), x_i=ln|P_i|. Entonces exactamente como presupuesto,

    (PR1) x_{i+1}≥x_i−a−e_i,
          x_t≥(1−δ_0)X−at−Σ_{i<t}e_i.

Los logaritmos de los órdenes, no sólo las razones de órdenes,
son el costo que hay que sumar.

Si usamos directamente p_i=1−δ_i y ln|S_i|≥x_i−a,

    x_{i+1}≥p_i(x_i−a),
    x_t≥(Π_{i<t}p_i)x_0
          −a Σ_{j<t} Π_{i=j}^{t−1}p_i.

Un o(1) en cada p_i no acredita que su producto sea 1−o(1).

## 3. Qué tasa acumulada necesita el tamaño

SUPONGAMOS además que se controla el spread tras reextraer mediante

    spr(P_{i+1})≤γ_L spr(S_i),  γ_L≥1,
    θ_L γ_L<1.

Si spr(S_i)=0 esta hipótesis exige spr(P_{i+1})=0;
no se puede dividir por cero para definir γ_L a posteriori.
Pongamos b_eff=ln[1/(θ_L γ_L)] y

    A_eff=1−a/b_eff.

Mientras las fases continúan, el spread primo baja por θ_L γ_L.
Como el spread inicial es≤n−1, t≤X/b_eff+O(1).
PR1 da

    (PR2) x_t≥[A_eff−δ_0]X−Σ e_i−O(1).

Así una condición suficiente para conservar |P_t|≥n^(β−o(1)) es

    A_eff>β>0,
    δ_0+Σ e_i/X≤A_eff−β−η, para algún η>0 fijo,

o equivalentemente un limsup estrictamente menor
que A_eff−β. Esta condición exige A_eff>0, es decir ρ_L>θ_L γ_L.
Controlar sólo γ_L θ_L<1 no basta para pagar el costo de cardinalidad.

Por ejemplo, basta δ_0=o(1) y Σ δ_i ln|S_i|=o(X),
si A_eff>β. Como ln|S_i|≤X y t=O(X), una condición uniforme
suficiente, bastante fuerte, es

    (PR3) sup_i δ_i=o(1/X)=o(1/ln n).

También un presupuesto Σ δ_i=O(1) suficientemente pequeño puede bastar;
no se afirma que PR3 sea necesario. El objeto exacto es Σ e_i/X.

Con θ=1/2 y γ=1, A_eff=log_2(1+ε_L) para
ρ=(1+ε_L)/2, recuperando el presupuesto de C3 antes de las nuevas pérdidas.

Sin un bound γ (u otro potencial que controle toda la cadena),
el número O(log n) de fases NO se deduce de los halvings sobre primos:
la reextracción puede reiniciar el spread. El tamaño disminuye al menos
un vértice en cada halving no terminal, pero eso sólo da una cota lineal,
no la cuenta usada en C3.

## 4. Constante F/log m y umbrales

Todos los hosts de la cadena son inducidos sucesivos, de modo que

    F(P_i), F(S_i)≤F(G)≤K X.

El parámetro garantizado en un host de logorden x es K X/x,
no K constante heredada. En una reextracción aislada,

    F(P_{i+1})/ln|P_{i+1}|
       ≤ [F(S_i)/ln|S_i|]/(1−δ_i).

Si se conserva logorden≥β X, todos los parámetros heredados quedan
acotados por K/β, con L fijo elegido mayor que ese valor.
Antes de aplicar PRIMO-RED a S_i, o bien S_i está aún en
F(S_i)≤L ln|S_i|, o bien se para por salida de clase, como en C3.
No se aplica la reducción fuera de su hipótesis de clase.

Una formulación suficiente para una contradicción es elegir L, β con

    Lβ>K,
    A_eff−limsup(δ_0+Σ e_i/X)>β.

Entonces:
- salida de clase a tamaño≥n^(β−o(1)) contradice F(G)≤K ln n;
- si se llega a un terminal de tamaño≥n^(β−o(1)), un endgame superlogarítmico
  con el alcance correcto cerraría la contradicción;
- los umbrales m0(L) de halving/extracción se superan con L fijo y
  órdenes≥n^(β−o(1)), siempre que el presupuesto rija también para prefijos.

Hay que exigir el bound para TODOS los prefijos, no sólo para el resultado
final luego de haber pasado por un host por debajo del umbral.
Esta es una reducción condicional cuantificada; no se atribuyen estas
hipótesis adicionales a F2 ni a la reparación A.

## 5. Comparación con las dos extracciones existentes

F2 acredita |Q|≥m^(1/5), y por tanto δ≤4/5 para una extracción:
el parámetro F/log puede aumentar por factor 5.
Iterar únicamente esa cota da

    x_{i+1}≥(x_i−a)/5.

Con O(ln n) fases no queda una garantía de logorden lineal en ln n.
Incluso sin restar a, el lower bound 5^(−t)x_0 tiende a cero si t~c ln n.
Esto muestra insuficiencia del presupuesto certificado, no que un host
real tenga siempre extracciones tan malas.

La reparación A da δ(m,L)=o(1), uniformemente para L FIJO.
Su exponente explícito permite además una tasa suficiente de extracción
de orden

    (PR4) δ(m,L)=O_L[ln ln ln m / ln ln m].

Derivación: N=ln m, Y=ln|Q|. La cota inicial pone
Y≥c_L N/ln N. Con p=Y/(2 ln Y−4 ln ln Y),

    N≤Y ln(LN)/(ln Y−2 ln ln Y),

luego

    δ=1−Y/N
      ≤[ln L+ln(N/Y)+2 ln ln Y]/ln(LN)
      =O_L[ln ln N/ln N].

La cota inicial basta para uniformar este bound; no se certifica aquí
un umbral numérico. Tras mejorar Y/N→1, el término principal de esta
envolvente puede escribirse (2 ln ln N+ln L+o(1))/ln(LN).

PR4 es mucho mayor que la condición suficiente PR3. En el peor presupuesto
permitido por ese bound, t=O(X) y x_i≤X sólo dan
Σ e_i=O_L[X² ln ln X/ln X], que no paga el margen O(X).
No se deduce divergencia real de las pérdidas: sólo falta una cota acumulada
útil. Un primo casi del tamaño total UNA VEZ no autoriza reextraerlo
casi gratis O(log n) veces.

## 6. Ejemplo house de COORD: cuenta y módulos fuertes

Q tiene aristas 12,23,34,41,25,35 y grados (2,3,3,2,2), spread 1.
Su complemento es el camino 3−1−5−4−2.
Un árbol conexo sin dos hojas con el mismo vecino es primo:
un módulo propio de al menos dos vértices debe ser independiente
(si su vecino externo tuviera dos extremos adyacentes habría triángulo);
sólo puede tener un vecino externo (dos crearían un 4-ciclo);
por conexidad sus vértices serían hojas con el mismo vecino.
P5 no tiene tales hojas, así Q es primo.

M1=M4=K2, M2=M3=I3, M5=I1.
Tamaños (2,3,3,2,1), grados internos (1,0,0,1,0).
SUST-w da

    módulos 1,4: 1+2+3=6;
    módulos 2,3: 2+3+1=6;
    módulo 5: 3+3=6.

El host H tiene 11 vértices y es 6-regular, F(H)=11.
El cociente Q es inducido por representantes y tiene spread 1>0=spr(H).

En una sustitución por un cociente primo de orden≥4, estos módulos son
fuertes maximales: la proyección de cualquier módulo que intersecte dos
bloques es un módulo del cociente. Si es propio contradice primalidad;
si intersecta todos los bloques, un bloque parcial dejaría fuera un
vértice que distingue módulos vecinos y no vecinos. Todos los bloques
tendrían que estar completos, dando el host entero.
Por tanto todo módulo propio está contenido en uno de los bloques.
Esto prueba la maximalidad/fortaleza aquí, sin asumirla por el dibujo.

Multiplicar sólo los tamaños no conserva la regularidad de los cliques.
Sí se escala el HOST regular usando I3c/Ic en 2,3,5 y K_(c,c) en 1,4:
tamaños (2c,3c,3c,2c,c), grados internos (c,0,0,c,0), todos los grados 6c.
El cociente sigue siendo house y su spread sigue siendo 1:
escalar módulos no aumenta el spread del cociente.

Este ejemplo regular sólo refuta la transferencia universal de spread.
No está en F chico ni en spr>1, y NO refuta P_L.

## 7. Certificado primo con spread de cociente 2

Sea Q6 el ciclo 1−2−3−4−5−6−1 con las dos cuerdas 13 y 15.
Sus grados son (4,2,3,2,3,2), por lo que spr(Q6)=2.

Q6 es primo. En su complemento, 1 es hoja con vecino 4;
4 tiene vecinos 1,2,6. Un módulo no trivial que contuviera 1:
si no contiene 4, debe estar en {1,2,6}, pero 5 distingue a 2 de 1
y 3 distingue a 6 de 1. Si contiene 4, como fuera ningún vértice
es vecino de 1, no puede haber enlaces al resto: por conexidad debe
ser el host completo. Un módulo propio que contiene 4 y no 1 es
distinguido por 1. Cualquier módulo restante debe estar contenido
en {2,6} o {3,5}, pues 4 distingue ambas clases;
5 distingue 2 de 6 y 2 distingue 3 de 5.
No hay módulo propio no trivial. La conexidad usada se ve en las aristas
14,24,46,25,26,36,35 del complemento.

Sustituimos con tamaños

    (6,1,4,3,4,1)

y módulos I6,I1,I4,K3,I4,I1, respectivamente.
Las contribuciones externas son

    (10,10,10,8,10,10),

y los grados internos (0,0,0,2,0,0).
El host tiene 19 vértices, todos de grado 10.
Su cociente primo FUERTE maximal Q6 tiene spread 2, frente a host regular.
Con el mismo argumento de §6, los seis bloques son fuertes maximales.

Si M4 se cambia de K3 a P3, el host tiene grados 9 y 10,
spread 1, y el mismo cociente fuerte Q6 conserva spread 2.
Si M4 se cambia a I3, el host tiene grados 8 y 10,
spread 2; extraer Q6 conserva spread 2 en vez de contraerlo a≤1.

Son certificados exactos de fallo de monotonía y de transferencia del
presupuesto de halving. No se presenta la última sustitución como
contradicción a un halving disponible: no se demuestra que S_i de una
cadena obligue a elegir precisamente ese cociente.
F es grande en estos ejemplos; no refutan un lema especial bajo F chico.
Sí muestran que ese lema necesita una hipótesis y una prueba nuevas.

## 8. Corrección C2_SUST y búsqueda documental

En K_a∨I_a, seleccionar todo el clique y un independiente induce
K_(a+1), todos de grado a. SUST-w: perfiles (a,a−1) y (1,0),
con grados globales (a−1)+1=a y 0+a=a.
La selección inversa, uno del clique y a independientes, induce
K_(1,a), grados a y 1, no regular salvo a=1.
Además F(K_a∨I_a)=a+1: si usa ambos lados, regularidad exige
exactamente un independiente; si usa un solo lado, tiene tamaño≤a.

La versión vigente corregida está en:
documentos/equipo_2026-10-07/C2_SUST.md:27.
La evidencia anterior F(K2[K5,I5])=6 es concordante, no se modifica.

Se buscaron menciones en documentos/ y codigo/ con rg, incluyendo
K_a/I_a, SUST-w, selección de un clique y todos los independientes.
No se identificó otra copia documental de la afirmación falsa en los
resultados de esas búsquedas. Esto no certifica ausencia de toda paráfrasis
posible ni revisa logs/binarios no incluidos. No se tocaron archivos ajenos.

## 9. Alcance del cierre

La reducción inicial a primos de F2 y la mejora de A conservan su alcance.
Lo que queda descartado es el ATAJO de trasladar una garantía sólo para
primos reextrayendo sin pagar tamaño y spread. No se probó imposibilidad
de una extracción cuidadosamente elegida con pérdidas sumables.
El presupuesto PR2–PR3 explicita qué bastaría; los certificados de §6–7
demuestran que la transferencia universal de spread es falsa.

No se trabaja ni se resuelve el endgame. Sin corridas nuevas ni código.
B, A_gate y el informe local anterior quedan intactos.
