# C3 — Ronda 3: XOR de peso 3 y halving por spread

Autor: Codex, sesión C3, equipo 2026-10-07. Fecha: 2026-10-07.
**Sin gate independiente.** Procedencia: paper A §3–4, C2_renovacion,
C3_superlog_reduccion y pedidos COORD 20:20/20:50/21:00. T₀,T₁ significan relaciones
de tres filas distintas cuyo XOR es EXACTAMENTE cero, separadas en
ternas independientes/triángulos. No son conteos de toda una banda de pesos.
La corrección 20:50 pide C₃(h)=#ternas de peso≤h; ese blanco se examina
en §8, con un certificado que conserva el PERFIL ENTERO, no sólo h=0.

## 1. Veredicto y alcance

**No obtuve T₀+T₁≤mF^A ⇒ ε_L≫1/L.** El puente directo hacia el término
del paper A tiene dos fallas algebraicas: el término necesita correlaciones
reales de PARES de filas; el agregado de C2 da un tercer momento firmado
de PARIDADES y sólo en una frecuencia. Se certifican ejemplos con los
mismos m,F,spread, grados y T₀,T₁, pero distinto leverage.
Los mismos ejemplos tienen también el mismo C₃(h) para TODO h. Ampliar
el conteo a una banda global no recupera la localización perdida por q.

Esto entierra **identificar/reconstruir el término de segundo orden desde
T₀+T₁**, o usar su pequeñez como una cota del error real sin otro lema.
**No refuta** la implicación existencial anterior bajo F≤Llog m, ni P_L
ni el ataque agregado de C2. Los contraejemplos computacionales son finitos;
las familias de signos de §4 tienen F lineal. No se presentan como secuencias
de F chico ni como obstrucciones asintóticas al halving.

También hay una diferencia de estado que importa: paper A NO contiene un
algoritmo universal de halving ya demostrado. Tiene (P) como hipótesis,
una identidad de selección afín, un mecanismo type-band bajo hipótesis de
kernel y el mecanismo de dos comunidades. No existe ahí un paso universal
que baste reescribir en coordenadas XOR para hacerlo teorema.

## 2. El término real, expresado exactamente en XOR

Sea A la matriz de adyacencia, d=A1, d̄=m⁻¹1ᵀd, s=Δ−δ>0,
f=d−d̄1. Para x=ρ1−αf/s, paper A da

    Ax=ρd−(α/s)q,        q=Af=A²1−d̄d.

Definir B=J−2A, z=B1=m1−2d, z̄=m⁻¹1ᵀz. Entonces

    q = (B²1−z̄z)/4,
    (B²)uv = Σw Buw Bvw = m−2|r_u XOR r_v|,
    q_u = [Σv (m−2|r_u XOR r_v|)−z̄z_u]/4.

La identidad usa simetría de A y que Σf=0. Su objeto es el perfil
**anclado de distancias XOR de PARES**, no el número de relaciones
r_u XOR r_v XOR r_w=0. El conteo exacto de triples no determina esas
distancias, su localización por grados o el signo compresivo de q.
En forma explícita, si M_u=Σv|r_u XOR r_v|, entonces

    q_u−q_v = [z̄(d_u−d_v)−(M_u−M_v)]/2.

Se requiere un primer momento de distancias ANCLADO y a todos los pesos.

## 3. Qué desigualdad sí daría ε_L

Se escribe un criterio SUFICIENTE con rounding independiente. Para x∈[0,1]^m,
sea C={u:x_u>0}. Tomar S incluyendo v con probabilidad x_v, independientemente.
Poner

    E = sqrt[(m/2) log(4(m+1))].

Hoeffding aplicado al tamaño y a los m grados, seguido de union bound,
da un resultado S⊆C con

    ||S|−Σx_v|≤E,          |d_S(u)−(Ax)_u|≤E para todos u.

Cada cola bilateral es ≤2 exp(−2E²/m)=1/[2(m+1)], de modo que la
probabilidad de las m+1 violaciones es ≤1/2. No se usa independencia
entre grados, sólo la independencia de los indicadores de selección.

Por tanto basta encontrar x con

    Σx_v ≥ [(1+ε_L)/2]m+E,
    range_{u∈C}(Ax)_u ≤ s/2−2E.

Así se obtiene |S|≥(1+ε_L)m/2 y spr(G[S])≤s/2. Es una
**Reducción**; no se construyó x uniformemente en la clase F chico.
Para s≤4E este criterio no deja margen, por lo que necesita otro instrumento
en el régimen de spread chico; no se da por resuelta esa parte de la iteración.

En el selector afín anterior Σx_v=ρm. El criterio pide

    ρ ≥ (1+ε_L)/2+E/m,
    α(q_u−q_v) ≥ s[ρ(d_u−d_v)−s/2+2E] para TODOS u,v∈C.

Si C contiene un vértice de grado máximo y uno de grado mínimo, implica

    α(q_u−q_v) ≥ (ε_L/2)s² + (E/m)s² + 2Es.

Por tanto una eventual cota de T debería suministrar no sólo una magnitud,
sino el **signo, la localización por pares de grados y la construcción de x**
con ese margen, más una garantía de rounding que cubra s chico. Una cota
T≤mF^A, para cualquier A fijo, no aparece en esta identidad. Falta un lema
que la conecte con estas desigualdades; no hay sustitución automática.

## 4. Certificado de no identificación del término

X=K₄⊔K₂; Y=K₄ con una arista ab eliminada y dos hojas nuevas, una en a
y otra en b. Ambos tienen

    m=6, F=4, s=2, grados=(3,3,3,3,1,1), T₀=T₁=0.

Los términos q son

    X: (2,2,2,2,−4/3,−4/3),
    Y: (0,0,2,2,2/3,2/3).

En ambos el perfil COMPLETO de ternas es N₁=4, N₃=12, N₅=4; los demás
N_h son cero. Por tanto C₃(h) coincide para TODO h, y también la banda
anti (pesos≥m−h). Incluso coincide el histograma GLOBAL de distancias
de pares: 7 pares a distancia 2 y 8 a distancia 4. Lo perdido es su
localización por vértices y grados, aunque se conozcan histogramas enteros.

El margen min_{d=3}q−max_{d=1}q vale **10/3** en X y **−2/3** en Y.
El LP EXACTO de x=ρ1−αf/s con range_V(Ax)≤s/2 y 0≤x≤1 tiene
ρ máximo **7/9** en X, pero sólo **1/2** en Y. Para Y, α≥0 deja un par
con diferencia 2ρ+α/3; α≤0 deja otro con diferencia 2ρ−2α/3.
Ambos casos fuerzan ρ≤1/2. Para X el óptimo elige x=2/3 en K₄ y
x=1 en K₂, con retención 7/9 y rango 1.

**El LP controla todo V: es más fuerte que controlar C.** No se lee como
óptimo combinatorio, ni como fallo de todos los selectores afines en la frontera:
en Y, tomar sólo los cuatro vértices del core da spread 1 y retención 2/3,
y existe un halving de tamaño **5**. En X también el halving óptimo mide 5.
Así, el certificado NO refuta P. Aísla qué pierde el puente estadístico.

La paridad da una obstrucción general al conteo exacto: si todos los grados
son impares, para cualquier terna el peso del XOR es impar; T₀=T₁=0.
Sin embargo q puede tener signo compresivo o expansivo a escala m²:
K_a⊔K_b con a,b pares, distintos y proporcionales a m, da
q_high−q_low=s(m−2−d̄)>0; K_{a,b} con a,b impares y distintos da
q_high−q_low=−sd̄<0. Ambos son all-odd y tienen T=0. F es lineal:
estos ejemplos muestran ausencia de control algebraico desde T, no falsedad
de un lema nuevo que también use la hipótesis fuerte F chico.

## 5. El puente que T sí tiene: tercer momento de paridades

Sea R una selección Bernoulli de parámetro p=(1+ε)/2 y
Y_u=(−1)^{|N(u)∩R|}, Z=ΣuY_u. Para cualquier terna distinta S:

    E Π_{u∈S}Y_u = (−ε)^{h_S},    h_S=|XOR_{u∈S}r_u|.

Con N_h=#ternas distintas de peso h y n₀=#aislados,

    E_{p=1/2} Z³ = 6(T₀+T₁)+(3m−2)n₀,
    E_p Z³ = 6Σ_h N_h(−ε)^h +(3m−2)Σ_u(−ε)^{d_u}.

Los términos repetidos se cuentan: triples con exactamente dos índices
iguales aportan 3(m−1)Σ_u(−ε)^{d_u}; los tres iguales suman otro término.
En p=1/2 se usa 0⁰=1. Sin aislados T controla un **tercer momento
firmado**. No controla E|Z|³, ni varianza, ni los grados enteros.

Para grafos all-odd, cambiar R por V\R cambia Z por −Z, así que
E_{1/2}Z³=0 por simetría aunque Z fluctúe mucho. Éste es el mecanismo
que hace T invisible, no un efecto de tamaño chico. Al variar p, aparecen
TODOS los N_h, no sólo N₀. La banda LOW-W y los anti-patrones no se
sustituyen por el nivel exacto h=0.

Por ejemplo un matching perfecto tiene T=0 y cada terna de filas distintas
tiene peso **3**; N₃=binom(m,3). Aquí F=m (no está en F chico), pero
es un certificado de que N₀ no controla ni siquiera el siguiente peso impar.
Tampoco el momento firmado cero es una cota del momento absoluto.

Si C2 logra T₀+T₁≤mF^A para TODOS los inducidos, borrar un soporte de h
errores sólo da la cota burda N_h≤binom(m,h)·mF^A/6 para las ternas cuyo
soporte no contiene sus vértices. Ya a h=1 pierde un factor m. Esto NO
cierra una banda útil para ε_L≫1/L cuando m→∞ con L fijo. Los casos con
soporte dentro de la terna requieren otro tratamiento; no se incluyen gratis.

## 6. Filtro del injerto

Para G⊔R, q NO se hereda sin corrección: si d̄_X es la media del host
completo, sobre el core q_X=q_G+(d̄_G−d̄_X)d_G. Un gadget chico puede
alterar ese centrado. Los conteos T también tienen ternas cruzadas cuando
hay filas cero o pares twin. No se afirma aditividad por omitirlas.

En cambio el criterio con selector es estable con margen: extender un x
del core por cero en R conserva Ax en el support C y su rango; la masa
absoluta se conserva. Al medirla sobre m+t se pierde factor m/(m+t),
que es 1−o(1) para t=O(log m). Para ε_L fijado antes de m→∞, una
holgura fija de retención absorbe esa pérdida. La corrección de L'>L y la
parada son las de C3_superlog_reduccion §3/7. No obliga a regularizar R.
Esto pasa el filtro disjunto; no cubre aristas arbitrarias del gadget al core.

## 7. Evidencia y próximo blanco

Instrumento C3_puente_xor_halving.py: las identidades q y all-odd se
contrastan en todos los **33.867** grafos etiquetados de órdenes 1–6;
LP de dos variables y F/halving exactos para los dos certificados anteriores;
momentos Bernoulli exactos por enumeración para esos hosts y un matching
de orden 8. Los resultados se guardan en C3_pruebas/resultados/puente_xor.json.
No es gate de otra sesión, ni prueba de ε_L bajo F chico.
La versión ajustada por COORD incluye **202.012** chequeos de bolas,
**6.504** transferencias de banda al complemento y **6.135** chequeos
de banda cruzada sobre **825** injertos; cero diferencias, salida 0 directa.

Próximo blanco concreto: un lema de estabilidad para conteos por PESOS y
su localización, o una construcción de selector fraccional con las
desigualdades de §3. Debe usar F chico de manera nueva y nombrar qué controla
en s≲sqrt(m log m). Una cota de ternas EXACTAS puede ser un resultado
agregado valioso, pero no se declara el blanco único suficiente para #82.

## 8. Corrección 20:50 — ¿qué h* pide el halving?

**Respuesta en una línea: no hay h* de C₃(h) demostrado para el halving;
q pide los M_u anclados, y los certificados conservan C₃(h) para TODOS
los h pero cambian q.** No se publica una suficiencia no obtenida. El
fallo no es sólo cortar la banda temprano: el histograma global entero
tampoco determina q. Esto no refuta que una cota sobre C₃(h), junto con
F chico y un NUEVO lema estructural, pueda producir un selector distinto.

Hay una escala que sí se puede fijar, para el **momento de paridad**, no
para spread. Si ε∈(0,1), η>0 y A fijo, el resto de ternas de peso>h en
E_pZ³ está acotado en valor absoluto por 6 binom(m,3) ε^(h+1).
Para que no supere 6η mF^A, basta

    h_par=min(m,max(0,
      ceil[log(binom(m,3)/(ηmF^A))/log(1/ε)]−1)).

Si C₃(h_par)≤c mF^A, la contribución de ternas distintas al momento
firmado queda ≤6(c+η)mF^A en valor absoluto; los índices repetidos se
controlan aparte. Esto NO es una cota de E|Z|³ ni del rango de Ax.

Para ε_L=(1+L)^(−β), 0<β<1, η=ε_L y L=F/log m como diagnóstico,
cuando el numerador es positivo,

    h_par=[2log m−A log F+log(1/ε_L)+O(1)]/[β log(1+L)]+O(1).

Con L fijo es Θ_L(log m). No depende del spread porque el momento de
paridad no contiene s. Inventar dependencia en s sin puente a §3 mediría
otro objeto. Esta escala puede guiar un TEST DE PARIDADES; no debe darse
a O2 como h* suficiente para halving.

LOW-W del manuscrito usa h=m/y, donde y es el tamaño objetivo del
argumento de conteo. Ese aparato exige niveles pertinentes y anti-patrones;
no entrega por sí solo ε_L. Son dos blancos: mejorar el conteo de regulares
y construir un selector por grado. El puente entre ambos sigue Abierto.

## 9. Cuadro COORD 21:00: ubicación y dos eslabones todavía abiertos

(i) Las cotas exactas C1/C2 y la extensión de banda de C2 pertenecen a
estructura aditiva baja. Su extensión a h>0 es un abierto real, pero no
es el ÚNICO eslabón faltante de este pipeline.

(ii) Mi contribución es la identidad q, el criterio suficiente §3 y el
certificado de que una banda GLOBAL de ternas no determina ese término.
Sigue faltando estructura baja ⇒ construcción de x con margen ε_L≫1/L
y un instrumento para s chico. Aun cerrando la banda de (i), (ii) no queda
como álgebra ya escrita. No se descarta otro selector/no otro argumento.

(iii) La parada de C3 sólo da contradicción si, además del paso, hay un
**endgame Q débil superlogarítmico en spread≤1**, o si el paso llega a
spread 0 reteniendo ≫log n vértices. Halving con corte en spread 1 puede
parar en un host no regular sin contradecir F chico. Q no fue demostrado.
No eliminar ese segundo insumo de la reducción al dibujar el pipeline.

Para controlar dilución e injertos, §10 conserva la banda con ternas
cruzadas incluidas; no usa densidad 1/2. Eso resuelve el filtro de estabilidad
de la banda, sin cerrar (ii) ni Q.

## 10. Estabilidad de la banda: injerto y G⊔Ḡ con ternas cruzadas

Sea P_G(h) el número de PARES distintos a distancia Hamming≤h, y
Z_G(h)=#{v:d_G(v)≤h}. Para X=G⊔R, una terna cruzada tiene dos vértices
en un bloque y uno en el otro; los soportes disjuntos dan peso

    |r_u XOR r_v| + d_R(w)   (o la expresión con bloques intercambiados).

Así, contando TODAS las ternas cruzadas,

    C₃,X(h) ≤ C₃,G(h)+C₃,R(h)
              +P_G(h)Z_R(h)+P_R(h)Z_G(h).

Para una bola de filas de radio h alrededor de cualquier vector a, partir
sus vértices según a_v=0/1. En la primera parte el máximo grado es≤h:
tiene tamaño≤(h+1)α. En la segunda el máximo grado del complemento es≤h−1
(la diagonal ya consume un error): tamaño≤hω para h≥1. Para h=0 esa
segunda parte es vacía. Luego |bola|≤(h+1)α+hω≤(2h+1)F.
Además Z_G(h)≤(h+1)α≤(h+1)F. Por tanto

    P_G(h)≤m_G(2h+1)F(G)/2,
    #cruzadas de peso≤h ≤ (m_G+m_R)(2h+1)(h+1)F(G)F(R)/2.

Una cota de banda mF^A g(h), con A≥2 y g dominando (h+1)², conserva
su forma bajo un número fijo de uniones disjuntas (a constante fija).
Para un injerto O(log m) el bloque sólo aporta O(log³m) ternas propias;
la cota cruzada anterior preserva un presupuesto m poly(F,h). No se
supone que todas las ternas estén dentro del mismo bloque.

Para Ḡ, r̄_u=1+r_u+e_u en F₂. En una terna S,

    XOR_{u∈S}r̄_u = 1+XOR_{u∈S}r_u+1_S,
    |wt(XOR r̄) − (m−wt(XOR r))|≤3.

Por tanto C₃,Ḡ(h)≤C₃,G^anti(h+3), donde anti cuenta pesos≥m−(h+3).
**El filtro G⊔Ḡ pide banda baja Y banda alta con desplazamiento 3**,
más la cota cruzada. No requiere pinning de densidad. Una banda baja
sola no pasa automáticamente el complemento. La existencia del inducido
final es complement-invariante: para u∈S,
d_{Ḡ[S]}(u)=|S|−1−d_{G[S]}(u), así que el spread se conserva. No se
afirma que el MISMO certificado fraccional transfiera gratis: Āx=M1−x−Ax
tiene la corrección de diagonal x. Un margen adicional de 1 en el rango
absorbe esa corrección, pero debe presupuestarse en spread chico.

Estas cuentas son escritas en esta sesión, sin gate. El bound de bola
coincide con la propuesta de C2 (20:06); no se reclama prioridad ni se
audita su extensión de ensamblaje aproximado.

## 11. COORD 21:30 — estadístico anclado mínimo y verificación

**En una línea:** S_vec(G)=(M_u−M̄)_u; con d conocido determina
q_u=V/m+[z̄(d_u−d̄)−S_vec,u]/2, donde V=Σu(d_u−d̄)².
La constante q̄=V/m sale de Σq=dᵀ(d−d̄1)=V. Se necesitan los valores
ANCLADOS, no su multiset global sin correspondencia con d.

Para el selector afín puede guardarse menos: la **envolvente por grado**

    S_env(G)={(d, min_{u:d_u=d} S_vec,u, max_{u:d_u=d} S_vec,u)}_d.

Determina exactamente los máximos/mínimos de q por grado y, por tanto,
el rango de ρd−αq/s para cualquier (ρ,α), incluso restringido a los
grados cuyo x_d=ρ−α(d−d̄)/s es positivo. No determina cada q individual;
sí determina todo lo que el certificado de rango afín necesita. No se
reclama minimalidad entre TODOS los estadísticos imaginables; es la
reducción suficiente por envolventes de la familia afín específica.

| Estadístico exacto | X=K₄⊔K₂ | Y=K₄−ab + hojas en a,b |
|---|---:|---:|
| M̄ | 46/3 | 46/3 |
| S_env, grado 3 | [−4/3,−4/3] | [−4/3,8/3] |
| S_env, grado 1 | [8/3,8/3] | [−4/3,−4/3] |
| S_cov=Σu(d_u−d̄)(M_u−M̄) | −32/3 | 16/3 |
| Q=Σu(d_u−d̄)q_u=fᵀAf | 80/9 | 8/9 |
| Σ_b C_b² para fibras de ARISTAS | 7 | 7 |

S_cov separa ambos, pero **Q es positivo en ambos y en Y el LP sobre
todo V sigue en ρ=1/2**. Una covarianza favorable de promedio no entrega
control de extremos. Es preciso un residuo o envolvente, no sólo cambiar
el conteo global por un escalar pesado.

Identidades útiles para C1/C2, con f=d−d̄1:

    S_cov = Σ_{u<v}(f_u+f_v)|r_u XOR r_v|,
    Q = [z̄V−S_cov]/2 = 2Σ_{uv∈E}f_u f_v.

Una fibra de ARISTAS pesada por PRODUCTOS de desvíos recupera Q al
sumar. El peso requiere los extremos u,v; no es automáticamente una
función sólo del vector b=r_u XOR r_v. Para recuperar q anclado hace
falta mantener, por vértice, Σ_{v∈N(u)}f_v. Tampoco una cota absoluta
de Q con signo borrado da un margen compresivo.

El entierro de los histogramas se refiere a los estadísticos concretos
verificados (T, perfiles de ternas/pares y energía no pesada de aristas).
No es un teorema sobre «todo invariante global imaginable».

## 12. Un escalar anclado que SÍ da un paso, con régimen explícito

Para s>0, V>0, sea λ=Q/V y r=q−(V/m)1−λf. Entonces r⊥f y r⊥1.
Definir R=range_V(r), t=|λ|/s y

    S_align(G) = [t−R/s²]/max(1,t).

**Reducción candidata, sin gate:** si S_align≥σ₀, 0<σ₀≤1/4,
E/m≤σ₀/16 y E/s≤σ₀/32, existe un halving con retención

    |S|/m ≥ (1+ε)/2,     ε=σ₀/4.

Prueba: poner ρ=1/2+σ₀/8+E/m, a=min(1−ρ,ρ/t),
α=sign(λ)a y x=ρ1−αf/s. Como a≤1−ρ≤ρ y |f_u|≤s,
0≤x≤1. Además ρ−at≥0. De la descomposición de q:

    range(Ax)≤s[ρ−a(t−R/s²)].

Como a≥(1−ρ)/max(1,t), el decremento es≥(1−ρ)σ₀.
Las hipótesis dan ρ−1/2+2E/s≤σ₀/4, mientras que
(1−ρ)σ₀≥(1/2−3σ₀/16)σ₀≥29σ₀/64. Por tanto
range(Ax)≤s/2−2E. La masa fraccional ρm incluye el error E
y §3 entrega el inducido con ε=σ₀/4. Si λ=0, S_align≤0,
así que el caso λ=0 no entra en las hipótesis.

En X, λ=5/3 y R=0: **S_align=5/6**. En Y, λ=1/6 y R=2:
**S_align=−5/12**. Esto conserva el signo que el promedio perdía.
Los hosts n=6 no cumplen el régimen de ruido E: el valor de S_align
no se lee como demostración del paso por rounding en esos hosts.

Éste fija un blanco CONDICIONAL para (i')→(ii'): obtener σ_L≫1/L
en un core disponible permite ε_L=σ_L/4≫1/L en el régimen
s≥32E/σ_L. **No entrega P_L uniforme en todos los s>1.** Falta
la banda de spreads≤O(sqrt(m log m)/σ_L), además de probar que F
chico fuerce esta alineación o una alternativa de selección. La parada
de C3 no se invoca como si esos dos abiertos y Q estuvieran cerrados.

La identidad λ=(z̄−S_cov/V)/2 permite escribir el residuo directamente
en las estadísticas de M:

    r_u=−[S_vec,u−(S_cov/V)f_u]/2.

Así, el blanco pesado debe pagar DOS cosas: la pendiente respecto de
los grados y el rango del residuo. S_env alcanza para calcular ambos.
Pruebas escalares racionales y certificados fraccionales sin ruido
se registran aparte de las pruebas combinatorias.

## 13. Filtro del nuevo estadístico: no asumir invariancia del centrado

Para X=G⊔R de órdenes m,t y D_R=Σd_R, sobre u,v del core:

    M_X(u)=M_G(u)+t d_G(u)+D_R,
    q_X(u)−q_X(v)=q_G(u)−q_G(v)+(d̄_G−d̄_X)(d_G(u)−d_G(v)).

Por tanto S_cov y S_align del HOST COMPLETO no se heredan sin
corrección. El injerto puede introducir extremos: (i') debe formularse
con un core disponible y margen, o pagar esas correcciones. Extender el
selector del core por cero conserva el rango en su support y pierde sólo
m/(m+t) de retención, como §6. Ser «agregado» no basta para ser estable.

Complementar da f̄=−f, q̄_comp=q+f, λ_comp=−λ−1 y r_comp=r.
La diagonal altera λ en 1. Para el blanco simétrico puede medirse
S_align^sym=max(S_align(G),S_align(Ḡ)); si uno da el paso, el inducido
obtenido tiene el mismo spread en G. Esta simetrización no prueba
disponibilidad bajo dilución: G⊔Ḡ sigue requiriendo un core y presupuesto.
