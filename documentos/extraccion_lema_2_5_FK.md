# Extraccion estructural del Lema 2.5 de Ferber-Krivelevich

> ## Auditoria adversarial — 2026-07-31. Leer antes que el resto.
>
> Cuatro secciones auditadas con codigo independiente. Veredictos:
>
> | seccion | veredicto | evidencia |
> |---|---|---|
> | 5.1 reduccion por core | `CORRECT` | 177.068 instancias, 0 fallas |
> | 5.2 dilucion 21 copias | `CORRECT` | 116 instancias, 0 fallas |
> | 5.7 criterio Fourier | **`CORRECT_BUT_VACUOUS`** | techo de 0.097 vertices |
> | objetivo polylog | **`WRONG`** | ver CLAUDE.md §4 |
>
> **§5.7 es vacia.** El criterio es una desigualdad triangular correcta cuya hipotesis es
> **falsa para todo host todo-par de orden ≥ 7 y todo `z > 0`**. Tasas asintoticas exactas de
> `E` por matriz de transferencia: 1.4551 (ciclos), 1.5945 (`K_n`), 1.6000 (vacio) en `z=1`; y
> `E ≥ 11.10` ya en `n=7`. Aun optimizando `z = z(n)`, la capa `|T|=1` sola da `E ≥ 2xe^{-x}`
> con `x = zn/4`, que supera `1/2` para todo `x ∈ [0.357, 2.153]`, y en la rama sobreviviente
> el criterio **nunca certifica mas de 0.097 vertices**. Un vertice solo ya es 4-modular.
> Para `C_n` es demostrablemente falsa: `Z_3(C_n;z) = 1` exacto, luego `E ≥ 1 − (1+z/4)^{-n}`.
> **`ρ = 0.058616 queda tachado como objetivo.** Y `Z₀` = numero de conjuntos independientes
> en todo host no completo testeado, asi que el excedente exponencial que hacia ver prometedor
> al criterio *era* el conteo de independientes. El **Lema inverso de caracter grande** tiene
> hipotesis que se cumple **siempre**, luego es equivalente al teorema completo: la dicotomia
> de §5.7 tiene una sola rama. Ningun metodo de momentos sobre `Z_r(z)` sirve.
>
> **§5.1 es correcta pero sin contenido mod 4.** La rama que dispara produce `I` = clique en `H`,
> asi que `floor ≤ ω(H)` en 33.333/33.333 casos, y es un factor 2 mas debil que la cota
> incondicional `α(D) ≥ (s−|C|)/(K+1)`, que no necesita corte en casos. Lo unico que compra es
> poder asumir `δ` del core de defectos polilog. Tres arreglos gratis: umbral `θ → 1` reemplaza
> `20m/171` por `(10+ε)m/171`; "baja degeneracion" debe decir **"core `(K+1)` chico"**, que es lo
> que se probo y es mas fuerte; y en la linea de "Tomando K=(log s)^B" es la **segunda**
> alternativa, no la primera.
>
> **§5.2 es correcta, con tres correcciones.** El umbral real es **k ≥ 20, no 21** — lo que
> aprieta es la vacuidad de `L` (configuracion extremal: `u,v` en copias distintas con
> `d_J(v) = n−1`, razon exactamente `n/(kn+1)`), mientras el cap solo pide `k ≥ 18`; 21 es
> holgura deliberada. La union `≥ 20n+3` es **falsa en n=1**: usar `s − max(0, n−2)`.
> Y **las lineas 276-277 estan sobreafirmadas**: `δ(D*) = 0` porque `z` es aislado, asi que la
> Proposicion **no instancia** el Sublema concentrado. Se repara con **9 copias sin `z`** mas la
> reduccion por core en el grafo primal (`M_4(k copias) = k·M_4(J)` exacto, 144 instancias).
> Bonus de dos lineas: `M_4(J ∨ K_1) − M_4(J) ∈ {0,1}` en los 33.864 grafos de orden 3–6, luego
> **"tener vertice universal" es hipotesis gratis**, y por el mismo argumento el analogo mod 4
> del Lema 2.1 de FK anclado en `Δ` tambien es equivalente al teorema general.
>
> **Lo que la dilucion NO mata**: la arquitectura global de FK sigue siendo una reduccion valida
> con perdida constante (masa de nucleos `10n/273`, palomar de residuos `1/4`) — plomeria
> correcta, no fuente de estructura. Y la **rama `|L|` grande esta intacta**: el `H` diluido
> tiene `L = 0` exacto, asi que toda la barrera vive dentro de la rama `|L|` chica.
>
> **El objetivo de este documento quedo obsoleto.** El lema local con perdida polylog no es lo
> que la escalera necesita: la perdida admisible es `2^{(1−ε)√(log₂ n)}`, cuasi-polinomialmente
> mas debil. Y un teorema mod 4, por perfecto que sea, **no restringe `F`**: 98 grafos en n=14 y
> 98 en n=16 con todos los grados `≡ 0 mod 4` tienen `M₂ = M₄ = n` exacto y `F` de 6 a 8,
> indistinguible de `max(ω,α)`; toda la perdida se paga en el nivel del cruce, que mod 4 nunca
> toca. Objetivo vigente en CLAUDE.md §4: el gap del cruce `C*`.

**Fuente primaria:** A. Ferber y M. Krivelevich, *Every graph contains a linearly sized induced
subgraph with all degrees odd*, arXiv:2009.05495v3, Lema 2.5 y su demostracion.

**Objetivo de esta nota:** separar exactamente los bloques `U_i` de sus nucleos `R_i`, registrar
que masa cubren y formular el lema local mod 4 suficiente para la rama `|L|` chica. Las
afirmaciones se etiquetan como **FK** (explicitas en la prueba), **Derivado** (consecuencia directa)
o **Abierto**.

## 1. Parametros y conjuntos

FK fija, antes del Lema 2.5,

```
beta = 1/20,    delta = 1/14,    epsilon = 1/10 = 2 beta.
```

Para un grafo `G=(V,E)` de orden `n` y grado minimo positivo define

```
L = {v in V : existe u~v con
                 |N(u) \ N(v)| >= beta |N(u) union N(v)|}.
```

La hipotesis del lema es `|L| <= delta n`. La direccion en esta definicion importa: si `v` no
pertenece a `L`, entonces para cada vecino `u` de `v`,

```
|N(u) \ N(v)| < beta |N(u) union N(v)|.
```

FK particiona los vertices restantes como

```
V_1 = {v in V \ L : d(v,L) >= epsilon d(v)},
V_2 = V \ (V_1 union L).
```

La primera parte de la prueba obtiene

```
|V_1| <= 12|L|,                    [FK; con igualdad solo relevante si L es vacio]
|V_2| >= (1-delta-12delta)n = n/14.                 [FK]
```

Ademas, todo vertice fuera de `L` tiene grado al menos 10. Para `v` fuera de `L`, FK define

```
R(v) = ({v} union N(v)) \ L.
```

Si `v` pertenece a `V_2`, entonces

```
|R(v)| = 1 + d(v) - d(v,L) > 1 + (1-epsilon)d(v) >= 10.   [FK]
```

## 2. Nucleos `R_i` y bloques `U_i`

FK elige una familia maximal de conjuntos disjuntos

```
R_i = R(v_i),    v_i in V_2,
```

y luego define el bloque asociado

```
U_i = {v outside L : R(v) intersecta R_i}.
```

Estas dos familias no deben identificarse. La estructura exacta es:

| objeto | propiedad | estado |
|---|---|---|
| `R_i` | `R_i` esta contenido en `U_i` | FK |
| `U_i` | los `U_i` son disjuntos dos a dos | FK |
| `U_i` | no hay aristas entre `U_i` y `U_j` para `i != j` | FK |
| cobertura | `V_2` esta contenido en la union de los `U_i` | FK |
| tamano | `|U_i| <= (1+19beta)|R_i| = 39|R_i|/20` | FK |
| masa de bloques | `sum_i |U_i| >= |V_2| >= n/14` | Derivado |
| masa de nucleos | `sum_i |R_i| >= (20/39)(n/14) = 10n/273` | Derivado |

Como `R_i` esta contenido en `U_i`, los nucleos tambien son disjuntos y anticompletos dos a dos.
Sin embargo, los `R_i` no tienen por que cubrir `V_2`; quienes lo cubren son los `U_i`.

El shell `U_i \ R_i` puede tener hasta `19|R_i|/20` vertices. Por eso la cota de tamanos no
permite tratar a todo `U_i` como una perturbacion pequena de `R_i`.

## 3. Lo que la cercania de vecindarios realmente da

### 3.1 Vecindarios globales

Si `u,v` estan fuera de `L` y `uv` es una arista, aplicar la definicion de `L` en ambas
direcciones da

```
|N(u) intersecta N(v)| >= (1-2beta)|N(u) union N(v)|
                         = 0.9 |N(u) union N(v)|.          [FK, ecuacion (1)]
```

En particular, sus grados son comparables:

```
0.9 d(u) <= d(v) <= d(u)/0.9 < (1+3beta)d(u).              [FK, ecuacion (2)]
```

Si `v` pertenece a `V_2` y `R(u)` intersecta `R(v)`, la prueba obtiene la version mas debil

```
|N(u) intersecta N(v)| > (1-6beta)|N(u) union N(v)|
                         = 0.7 |N(u) union N(v)|.          [FK, ecuacion (3)]
```

Estas son afirmaciones sobre vecindarios **globales** en `G`. No acotan el numero de patrones
vecinales distintos y no convierten por si solas a los bloques completos `U_i` en blow-ups.

### 3.2 Estructura interna del nucleo

Sea `s_i=|R_i|` y `d_i=d(v_i)`. Por definicion,

```
s_i = 1 + d_i - d(v_i,L),
0.9d_i + 1 < s_i <= d_i + 1.
```

El centro `v_i` es universal en `G[R_i]`: todos los demas vertices de `R_i` son vecinos de
`v_i` fuera de `L`.

Hay ademas una cota de defectos internos que FK no enuncia, pero que se deriva directamente. Para
`x in R_i \ {v_i}`, como ambos extremos de `xv_i` estan fuera de `L`,

```
|N(v_i) \ N(x)| < beta |N(v_i) union N(x)|,
|N(x) \ N(v_i)| < beta |N(v_i) union N(x)|.
```

La segunda desigualdad implica

```
|N(v_i) union N(x)| < d_i/(1-beta),
```

y por tanto

```
d_complemento(G[R_i])(x)
  <= |N(v_i) \ N(x)| - 1
  < beta d_i/(1-beta)
  = d_i/19
  < (10/171)(s_i-1).
```

El centro tiene grado cero en el complemento. En consecuencia,

```
Delta(complemento(G[R_i])) < (10/171)(|R_i|-1) ~= 0.0585(|R_i|-1).   [Derivado]
```

Una derivacion mas conservadora usando solo la ecuacion (1) da `5(|R_i|-1)/81 ~= 0.0618|R_i|`.
En cualquier caso, `0.15|R_i| = 3beta|R_i|` no es la cota de grado maximo del complemento:
`3beta` aparece en una cota intermedia de diferencia simetrica de vecindarios globales.

### 3.3 Lo que no se obtiene para `U_i`

El centro satisface exactamente

```
N(v_i) intersecta U_i = R_i \ {v_i}.
```

Por lo tanto, todos los vertices del shell `U_i \ R_i` son no vecinos de `v_i`. Como el shell
puede ser casi tan grande como el nucleo, no hay una cota pequena para
`Delta(complemento(G[U_i]))`.

Lo que FK si usa es

```
d_{G[U_i]}(v_i) = |R_i|-1 >= (6/13)|U_i|,
```

donde `|R_i|>=10` y `|U_i|<=39|R_i|/20`. Esto da un vertice de grado lineal, no un
casi-clique. Aplicando su Lema 2.1 a `G[U_i]`, FK extrae un subgrafo inducido todo-impar de orden
al menos

```
(1/2) Delta(G[U_i]) >= (3/13)|U_i|.
```

Como los bloques son anticompletos, la union de estas salidas sigue siendo todo-impar.

## 4. Dependencia en `beta`

La demostracion publicada no permite reemplazar automaticamente `beta=1/20` por una funcion que
tienda a cero. Los numeros `12`, `19`, `epsilon=2beta` y `delta=1/14` estan acoplados.

Por ejemplo, manteniendo esos mismos coeficientes, dos desigualdades necesarias son

```
(24beta-1)/(24beta+1) > beta,
(1+19beta)(1-8beta) > 1+3beta.
```

La primera exige `beta > (23-sqrt(433))/48 ~= 0.04565` y la segunda exige `beta < 1/19 ~=
0.05263`. El valor `1/20` cae en esa ventana estrecha. Hacer `beta=beta(n)` requeriria
reparametrizar toda la prueba; no es una consecuencia de FK.

## 5. Lema local mod 4 suficiente

La reduccion correcta debe trabajar sobre los nucleos `R_i`, no sobre los bloques completos
`U_i` ni sobre casi-cliques sinteticos con cap `0.15s`.

> **Lema local objetivo (Abierto).** Existe `A>0` tal que todo grafo `H` de orden `s>=10` que
> tiene un vertice universal y satisface
> `Delta(complemento(H)) < (10/171)(s-1)` contiene un conjunto `S` de orden al menos
> `s/(log s)^A` cuyos grados en `H[S]` son todos congruentes con un mismo residuo modulo 4.

Una version con perdida constante seria mas fuerte de lo necesario. Tampoco hace falta prescribir
el residuo.

### Reduccion global

Aplicar el lema a cada `G[R_i]` produce `S_i` y un residuo `r_i in {0,1,2,3}`. Los nucleos son
anticompletos, de modo que la union de soluciones con el mismo residuo conserva ese residuo.
Elegir por palomar el residuo de mayor masa cuesta a lo sumo un factor 4. Como
`sum_i |R_i| >= 10n/273`, se obtiene

```
|S| >= (1/4) sum_i |S_i|
     >= (5/546) n/(log n)^A.
```

Si el lema local produjera siempre residuo cero, el factor `1/4` desapareceria. Por lo tanto, este
lema cierra por si solo la salida mod 4 de la rama `|L|` chica, con perdida polilogaritmica.

### 5.1 La rama de defectos de baja degeneracion ya esta cerrada

Sea `D=complemento(H)` y sea `K>=0`. Considere el `(K+1)`-core `C` de `D`, obtenido eliminando
repetidamente vertices de grado a lo sumo `K`.

> **Reduccion por core (Probado).** O bien `|C|>=s/2` y `delta(D[C])>=K+1`, o bien
> `M_4(H)>=s/(2(K+1))`.

**Demostracion.** Si `|C|<s/2`, el grafo `D-C` es `K`-degenerado por el orden inverso de
eliminacion. Por tanto es `(K+1)`-coloreable y tiene un conjunto independiente `I` de orden

```
|I| >= |V(D)\C|/(K+1) > s/(2(K+1)).
```

Como `I` es independiente en `D`, induce un clique en `H`; todo clique es regular y, en
particular, 4-modular. Luego `M_4(H)>=|I|`. Si `|C|>=s/2`, la definicion del core da
`delta(D[C])>=K+1`. Fin.

Tomando `K=(log s)^B`, la primera salida ya prueba el lema local con perdida polilogaritmica. En
consecuencia, un contraejemplo al programa debe contener un conjunto `C` de tamano al menos `s/2`
tal que

```
(log s)^B < delta(D[C]) <= Delta(D[C]) < (10/171)s.
```

Este resultado elimina como caso dificil los grafos de defectos de baja degeneracion. El frente
real es un **core de defectos con grado minimo polilogaritmico**. Esa hipotesis es justamente la
que hace exponencialmente cercana a uniforme la distribucion de `Bin(d,1/2) mod 4`; lo que sigue
faltando es convertir la uniformidad marginal en una seleccion inducida simultanea, controlando
la autorreferencia.

> **Sublema concentrado (Abierto).** Para algun `A,B>0`, todo grafo `D` de orden `m` con
> `delta(D)>=(log m)^B` y `Delta(D)<=20m/171` satisface
> `M_4(D)>=m/(log m)^A`.

La constante `20/171` aparece porque el core puede tener orden `m>=s/2`, mientras la cota
original es `Delta(D)<10s/171`. Probar este sublema, junto con la reduccion por core, cerraria el
lema local FK. Sin embargo, la reduccion de dilucion siguiente muestra que este sublema no es una
simplificacion asintotica del problema general.

### 5.2 Barrera de dilucion: la familia local FK contiene el problema general

Sea `J` un grafo arbitrario de orden `n`. Tome el grafo de defectos

```
D* = 21 copias disjuntas de J, mas un vertice aislado z,
```

y sea `H=complemento(D*)`, de orden `s=21n+1`.

> **Proposicion de dilucion (Probado).** El grafo `H` tiene grado minimo positivo, `z` es
> universal, `L(H;1/20)` es vacio y
> `Delta(complemento(H))<(10/171)(s-1)`. Ademas,
>
> ```
> 21 M_4(J) <= M_4(H) <= 21 M_4(J)+1.
> ```

**Demostracion de la estructura.** El vertice `z` es aislado en `D*`, luego universal en `H`.
Para cualquier vertice `v` dentro de una copia de `J`,

```
d_H(v) >= 21n-(n-1)=20n+1,
d_H(z)=21n,
```

asi que `delta(H)>0`. Tambien

```
Delta(D*) <= n-1 < (10/171)(21n) = (10/171)(s-1).
```

Sean `u,v` un par ordenado adyacente en `H`. Entonces no son adyacentes en `D*` y

```
|N_H(u) \ N_H(v)| <= 1+d_D*(v) <= n.
```

Un vertice fuera de `N_H(u) union N_H(v)` debe ser vecino comun de `u,v` en `D*`. Hay a lo sumo
`n-2`, incluso si ambos estan en la misma copia. Por tanto

```
|N_H(u) union N_H(v)| >= 21n+1-(n-2)=20n+3,
```

y la razon direccional es menor que `n/(20n+3)<1/20`. Lo mismo vale al intercambiar `u,v`,
luego `L(H;1/20)` es vacio. En particular, `H` mismo puede aparecer como el unico nucleo
`R_H(z)=V(H)` en la construccion de FK.

**Demostracion de la relacion modular.** Para un residuo `r`, denote por `M_{4,r}(J)` el mayor
conjunto inducido con todos los grados congruentes con `r`. La anticompletitud de las 21 copias da

```
M_{4,0}(D*) = 21 M_{4,0}(J)+1,
M_{4,r}(D*) = 21 M_{4,r}(J),    r=1,2,3.
```

El aislado `z` solo puede sumarse a la salida de residuo cero. Maximizando en `r` se obtiene
`21M_4(J)<=M_4(D*)<=21M_4(J)+1`. Finalmente `M_4(H)=M_4(D*)` por invariancia por complemento.

**Consecuencia.** El lema local para grafos con centro universal y cap `10/171` implica, con la
misma perdida polilogaritmica, `M_4(J)>=n/polylog(n)` para todo grafo `J`. La reciproca es trivial.
Por tanto

```
lema local sobre nucleos FK  <=>  teorema M_4 general
```

salvo constantes y el exponente de un polilogaritmo. Ni el centro universal, ni el cap de
defectos, ni siquiera `L=0` constituyen una simplificacion asintotica: las 21 copias pueden
agregarlos a un grafo arbitrario.

La reduccion por core de la seccion anterior sigue siendo correcta, pero su rama dificil es
equivalente al problema irrestricto mediante la misma dilucion. Su valor es diagnostico: separa
el mecanismo trivial de degeneracion, no reduce la dificultad final.

### 5.3 Blanco irreducible y obstruccion al absorbedor

Es suficiente concentrarse en grafos conexos, sin ninguna perdida:

> **Teorema mod 4 conectado (Abierto).** Existen `A,c>0` tales que todo grafo conexo `J` de orden
> `n` satisface `M_4(J)>=c n/(log(2+n))^A`.

Esto equivale exactamente al teorema general. Si `J` es desconectado y tiene al menos dos
vertices, su complemento es conexo; por invariancia bajo complemento,
`M_4(J)=M_4(complemento(J))`. Por tanto un teorema para grafos conexos se aplica a `J` o a su
complemento con las mismas constantes. Esta reduccion no elimina la barrera de dilucion: el grafo
`H` construido con 21 copias ya es conexo porque tiene un vertice universal.

El sistema exacto para un soporte final con indicador `x` es

```
x_v ((Ax)_v-r) = 0 mod 4    para todo v.
```

La multiplicacion por `x_v` es la autorreferencia. Uniformidad marginal de
`Bin(d(v),1/2) mod 4` no basta: para un residuo dado, aproximadamente tres cuartos de los vertices
seleccionados tienen otro residuo, y borrar esos vertices cambia nuevamente todos los grados.

Para un soporte `P` y una reserva `W`, los vectores de trazas

```
b_w = 1_{N(w) intersecta P},    w in W,
```

deben detectar toda combinacion no trivial de restricciones. Una obstruccion es un conjunto par
no vacio `Y` contenido en `P` tal que

```
|N(w) intersecta Y| = 0 mod 2    para todo w in W.
```

Entonces las trazas no generan el cociente requerido y ciertos objetivos no son absorbibles.
Las desigualdades de solapamiento de FK dan cotas **superiores** a diferencias de vecindarios;
no proporcionan la expansion de trazas necesaria. La reduccion de 21 copias lo muestra de forma
extrema: una reserva en otras copias tiene traza cero sobre `P` aun cuando `L=0`.

El siguiente frente no es ya explotar una estructura especial de FK, sino demostrar el teorema
conectado convirtiendo una obstruccion de trazas en un testigo modular grande.

### 5.4 Formulacion conjunta sobre un host todo-par

El caso todo-par es suficiente para el teorema general. Gallai da, en todo grafo `G` de orden
`n`, un conjunto inducido `A` de orden al menos `n/2` cuyos grados son todos pares. Por tanto, si
todo host todo-par de orden `m` satisface `M_4>=m/polylog(m)`, entonces todo grafo satisface la
misma cota salvo un factor 2. La reciproca es inmediata. Asi,

```
teorema M_4 general  <=>  teorema M_4 para hosts todo-par
```

salvo una constante absoluta.

Sea `A` todo-par y escriba

```
b_A(v) = d_A(v)/2 mod 2.
```

Para elegir el soporte final `P` y borrar toda la cola `T=A\P`, defina

```
rho_T(p) = |N(p) intersecta T|,    p in P.
```

Como `d_P(p)=d_A(p)-rho_T(p)`, el conjunto `P` es 4-modular si y solo si

```
[2 b_A|_P - rho_T] = 0
```

en `(Z/4Z)^P/<1_P>`. Separando los dos bits, esto equivale a que exista
`epsilon in {0,1}` tal que

```
rho_T = epsilon 1_P mod 2,
[b_A|_P] = [(rho_T-epsilon 1_P)/2] en F_2^P/<1_P>.
```

> **Lema conjunto de borrado total (Abierto).** Existen `A,c>0` tales que todo grafo todo-par
> de orden `m` contiene `P` de orden al menos `c m/log(2+m)^A` que satisface las dos identidades
> anteriores para `T=V(A)\P`.

Este enunciado evita las dos fallas del absorbedor de nucleo fijo:

1. se eligen simultaneamente `P` y su cola, en vez de exigir que todo `P` se extienda;
2. se borra toda la cola, por lo que ningun vertice absorbente sobrevive y no existe self-layer.

Si cada multiplicidad de traza `n_B=|{t in T:N(t) intersecta P=B}|` fuera par, la segunda
identidad tomaria la forma de RHdQ

```
[b_A|_P] = sum_B (n_B/2 mod 2)[1_B].
```

Pero en borrado total los coeficientes estan **forzados** por `P`; no se puede elegir libremente
que pares borrar. Si alguna multiplicidad es impar, hay que conservar la identidad completa sobre
`Z/4`, no solo el span de trazas sobre `F_2`.

La literatura localizada confirma que este blanco sigue abierto. Gallai resuelve modulo 2;
Scott y Ferber-Krivelevich resuelven variantes todo-impar; Scott--Hunter obtiene una salida lineal
de residuo `1 mod 4` para hosts bipartitos sin aislados. No se encontro una cota worst-case
`n/polylog(n)` para `M_{4,0}` o `M_4`, ni una mejora especifica para hosts todo-par. El problema
determinista mas fuerte de particionar todo grafo en un numero acotado de partes con grados
divisibles por 4 tambien figura explicitamente como abierto.

### 5.5 Lo que el corte dual no proporciona

Para un nucleo fijo `P` de orden `p`, si la correccion por pares de trazas falla, RHdQ produce un
conjunto par no vacio `Y` contenido en `P`. Toda traza que cruza `Y` con paridad impar aparece a
lo sumo una vez; por tanto hay a lo sumo `2^{p-1}` vertices excepcionales `X` en la cola y

```
|N(t) intersecta Y| = 0 mod 2    para t fuera de X.
```

Esta conclusion es ajustada y no es una descomposicion. Para todo grafo `Q` de orden par existe
un host conexo todo-par, un nucleo `P` de cuatro vertices y un corte dual `Y` con solo dos
excepciones tales que el resto de la cola induce exactamente `Q`. En particular, la cola puede ser
un expansor conectado arbitrario. El corte no fuerza anticompletitud, baja degeneracion, rango
bajo global ni un separador balanceado.

Tampoco se pueden unir salidas modulares obtenidas recursivamente: las aristas cruzadas agregan a
cada vertice contribuciones modulo 4 no controladas. Por eso el certificado dual de nucleo fijo,
por si solo, no genera una recurrencia con ganancia. El blanco conjunto de borrado total es la
primera formulacion en esta cadena que evita simultaneamente la cola arbitraria y la self-layer.

### 5.6 Restricciones auxiliares descartadas

Se enumeraron todos los grafos todo-par etiquetados hasta orden 7 mediante la parametrizacion del
espacio ciclo, `2^C(n-1,2)` grafos por orden.

1. Exigir que `P` y su complemento formen ademas un corte Gallai puede dejar cero soportes no
   vacios ya en orden 5.
2. Exigir que toda traza de la cola sobre `P` tenga multiplicidad par puede dejar como mejor
   soporte un solo vertice en orden 7, aunque el mismo grafo tenga `M_4>=4`.

Por tanto ni la restriccion a cortes Gallai ni el emparejamiento completo de la cola pueden
imponerse sin una perdida incontrolada. El criterio all-tail de RHdQ sigue siendo exacto cuando las
multiplicidades son pares, pero esa hipotesis es demasiado rigida para garantizar un soporte
grande.

El mismo censo conto todos los soportes 4-modulares. El minimo para `n=2,...,7` fue

```
3, 7, 11, 16, 26, 38.
```

Esta escala es apenas superior a los soportes triviales de orden 1 y 2; no respalda un argumento
que primero obtenga exponencialmente muchas soluciones y luego extraiga una grande por entropia.

### 5.7 Identidad de Fourier conjunta

Para residuo `r`, defina el generador ponderado

```
Z_r(z) = sum_{S 4-modular de residuo r} z^|S|.
```

Con `i=sqrt(-1)` y `t in Z_4^V`, reagrupar la expansion de caracteres por `T=supp(t)` da

```
Z_r(z) = sum_t (z/4)^|T|
         i^{-r sum_{v in T} t_v + sum_{u,v in T} t_v A_vu}
         product_{w outside T} (1 + (z/4)i^{sum_{v in T} t_v A_vw}).
```

El termino `t=0` es `(1+z/4)^n`. Las variables fuera de `T` se separan en factores lineales; la
dependencia cuadratica queda confinada al soporte del caracter. La identidad coincidio con conteo
directo para todos los residuos en las instancias de validacion hasta orden 7.

> **Criterio Fourier ponderado (Probado).** Si la suma de los valores absolutos de todos los
> terminos `t!=0`, dividida por `(1+z/4)^n`, es menor que `1/2`, entonces
> `Z_r(z)>=(1/2)(1+z/4)^n`.

Para `z=1`, esto fuerza una solucion lineal. El numero de subconjuntos de orden menor que `rho n`
es a lo sumo `2^{H_2(rho)n}`, mientras el lado derecho crece como `(5/4)^n/2`. La desigualdad
`H_2(rho)<log_2(5/4)` vale para `rho<0.058616`. Por tanto el criterio implica un soporte
4-modular de orden al menos `0.058n` para `n` grande.

El criterio es condicional: falta acotar la suma de error o convertir un caracter grande en
estructura explotable. Su ventaja es que formula la dicotomia sobre el soporte final conjunto,
sin fijar un nucleo ni conservar una self-layer.

La auditoria independiente da la magnitud normalizada exacta para `z=1`. Si `T=supp(t)` y

```
k_j(t) = |{w fuera de T : sum_{v in T} t_v A_vw = j mod 4}|,
```

entonces

```
|Phi_r(t;1)|/(5/4)^n
 = 5^{-|T|} (sqrt(17)/5)^{k_1+k_3} (3/5)^{k_2}.
```

La magnitud es independiente de `r`. Para `z>0` general, la formula es

```
(z/(4+z))^|T|
(sqrt(16+z^2)/(4+z))^{k_1+k_3}
(|4-z|/(4+z))^{k_2}.
```

El umbral entrópico ponderado correcto satisface

```
H_2(rho)+rho log_2(z) = log_2(1+z/4).
```

Para `z=1` se recupera `rho=0.058616453...`. Los grados pares dan conjugacion
`Phi(-t)=conjugado(Phi(t))` y algunas cancelaciones bajo shifts por `2*1`, pero no una involucion
que elimine todos los terminos no principales.

> **Lema inverso de caracter grande (Abierto).** Existen `c>0,C>=0` tales que, para todo host
> todo-par de orden `n`, si algun `t!=0` satisface
>
> ```
> 5^{-|T|}(sqrt(17)/5)^{k_1+k_3}(3/5)^{k_2} >= 1/[2(4^n-1)],
> ```
>
> entonces existe un soporte 4-modular de orden al menos `c n/log(2+n)^C`.

Este lema basta para cerrar la dicotomia: si la suma de errores es menor que `1/2`, la rama
Fourier produce una salida lineal; si no, palomar produce un caracter que satisface el umbral.
La tarea es convertir la concentracion de trazas de ese caracter en estructura combinatoria.

## 6. Consecuencia para el programa computacional

Los experimentos anteriores con casi-cliques de cap `Delta(complemento)<=0.15s` estudiaron una
familia mas amplia que la garantizada sobre los nucleos FK. Siguen siendo evidencia sobre un
enunciado fuerte, pero no testean de forma fiel el lema minimo anterior.

La familia adversarial correcta debe imponer simultaneamente:

1. un vertice universal;
2. `Delta(complemento)<(10/171)(s-1)`;
3. idealmente, las restricciones globales de solapamiento que provienen de estar fuera de `L`;
4. minimizacion de `M_4`, no solo fallo de extension de un nucleo fijado.

La reduccion por core agrega un quinto control: hay que separar cuanto de la salida proviene de
un conjunto independiente del grafo de defectos. Las instancias con degeneracion pequena son la
rama facil; una prueba de estres del caso restante debe tener grado minimo de defectos creciente,
sin volver el grafo casi-regular modulo 4.

El contraejemplo candidato con `Delta(complemento)=12` y `s=80` tiene razon `0.15`, fuera del
regimen garantizado para `R_i`. Si se confirma, refuta el lema fuerte de extension universal que
se estaba midiendo, pero no el lema local minimo extraido aqui.

El barrido `fk_core_m4.py` prueba la familia con centro universal y cap correcto. Sus resultados
son evidencia finita para el teorema general bajo dilucion, no evidencia de que la rama FK sea un
subproblema asintoticamente mas facil.

## 7. Detalles de lectura de la prueba publicada

La estructura anterior se recupera con ajustes locales que no cambian el Lema 2.5:

1. Si `L` es vacio, tambien lo es `V_1`; esa frontera debe separarse antes de aplicar el Lema 2.4.
2. Antes de la ecuacion (3), el vertice comun elegido en `R(u) intersecta R(v)` debe ser distinto
   de `u,v`; si coincide, la arista `uv` y la ecuacion (1) proporcionan un vecino comun sustituto.
3. En la ecuacion (4), `R(v)` puede contener un vertice mas que `N(v)`, por lo que una comparacion
   de uniones escrita alli no vale literalmente. La cota inmediatamente anterior, en terminos de
   `N(u) union N(v)`, basta para las conclusiones posteriores.
4. En la contradiccion que prueba `|U_i|<=(1+19beta)|R_i|`, la ultima cadena debe usar
   `d(u,R_i)`, no `d(v,R_i)`; es un cambio de variable local.

Estos puntos no alteran las propiedades ni las constantes registradas en las secciones 1--5.
