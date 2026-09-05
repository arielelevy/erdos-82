# RAM: la torre a profundidad fija, contada por filas

> **Salida del ataque:** la reparación y el abierto vigente están en
> `iteracion_raices_2026-09-04.md`. Allí se prueba el lema uniforme de perfiles
> para la familia con raíces y se registra un contraejemplo certificado al
> atajo de reducir puntualmente todos los caminos mixtos a la cadena pura.
> Las obstrucciones asintóticas de esta nota siguen como pruebas candidatas
> sin gate independiente y con el alcance `J0` vacío expresamente delimitado.

## Protocolo previo a la medición

**Estado inicial: Abierto.** Se ataca un solo frente: el asintótico de la torre
`v_{d+1}=K(v_d^2)` de `iteracion_MW_2026-09-03.md`, no la paridad directamente.

Hipótesis a testear: a profundidad `d` fija, las restricciones de una fila vieja
se cuentan mediante

```
g_0 = (1,1),
g_{d+1}(j) = g_d(j)^2 + g_d(j-1)^2,
B_d = (d+3) sum_j g_d(j)^2 / (sum_j g_d(j))^2.
```

El candidato para el exponente es `X_d=(1+log2 B_d)/2`. La recurrencia cuenta
asignaciones en un árbol de réplicas; todavía hay que justificar su transporte
al grafo, las restricciones globales y el arranque `J0`.

Criterios fijados antes de ejecutar el instrumento:

1. La enumeración independiente de bits del árbol debe reproducir todos los
   coeficientes hasta `d=4`, sin tolerancia (enteros).
2. El caso `d=0` debe dar `B_0=3/2`, el exponente ya probado de la masa admisible.
3. No se exige coincidencia a `k` finito con el DP: se compara `log2 R_d` con
   `k log2 B_d + O_d(log k)`, usando los logs existentes y separando con/sin anclas.
   Los datos chicos no convierten esa forma en un teorema.
4. El cierre de T2 por el Teorema C requiere `X<1/(2*0.5224)` aun con `eta=0`.
   Una cota inferior demostrada que supere ese umbral descarta ese cierre en el
   régimen y la medida efectivamente demostrados. No refuta la vara ni T2.
5. Si la recurrencia solo cuenta un modelo relajado y no se pueden satisfacer
   las restricciones de grado y número de bajos sin pérdida exponencial,
   el transporte queda **Abierto** y no se declara una obstrucción probada.

No se modifica ningún script con corridas vivas ni sus logs.

## 1. El conteo de una fila — Probado; verificado en enteros

Al desplegar `v_d`, cada cuadrado crea dos continuaciones independientes con el
mismo prefijo. Los vértices agregados forman un árbol binario de profundidad
`d`, con `s_d=2^d-1` bits desde una fila vieja. Para un déficit `j`, cada camino
desde la raíz hasta una hoja debe terminar con déficit `0` o `1`.

Sea `g_d(j)` el número de asignaciones de esos `s_d` bits que cumplen todas las
hojas. En profundidad cero se permiten `j=0,1`. Condicionar el primer bit,
que baja el déficit en cero o uno, y multiplicar las dos ramas independientes
da exactamente la recurrencia del protocolo. Fuera del soporte se pone cero.

El instrumento `codigo/torre_filas.py` enumera todas las máscaras de bits sin
usar esta recurrencia: **20/20 coeficientes coinciden**, hasta profundidad 4
(`2^15` máscaras en el último control). Resultados:

| d | g_d | B_d | X_d (candidato salvo el caso demostrado abajo) |
|---|---|---|---|
| 0 | 1, 1 | 3/2 | 0,792481 |
| 1 | 1, 2, 1 | 3/2 | 0,792481 |
| 2 | 1, 5, 5, 1 | 65/36 | 0,926221 |
| 3 | 1, 26, 50, 26, 1 | 5781/2704 | 1,048112 |
| 4 | 1, 677, 3176, 3176, 677, 1 | 36908571/14853316 | 1,156585 |

El control `d=0` reproduce el exponente de la masa admisible. No se ajustó
ninguna constante de esta tabla a los logs.

## 2. Enunciado delimitado — prueba propuesta, pendiente de gate

Se usa **exactamente el modelo producto del DP**, con anclas `a,b`, `p=1/2`
y arranque `J0` vacío. Sean

```
n = k-4,  q=n/2+1,  (pa,pb)=(0,1),
v_0=1_compat,  v_{j+1}=K(v_j^2),
A_n=P(T es tipo-admisible),
S_a=E[a_{v_3}(T)],  S_b=E[b_{v_3}(T)],
R_3=A_n S_b/S_a^2.
```

Las expectativas no condicionadas son sobre el prefijo `T` de `n` vértices
y sus incidencias a las anclas. Esta expresión de `R_3` coincide con el
cociente condicionado a admisibilidad del DP.

**Proposición.** Para los `n` positivos múltiplos de `92496`, suficientemente
grandes,

```
R_3 >= n^{-C} (5781/2704)^n,
liminf_{n->infinito, 92496|n} x_3/(n+4) >= 1,048111960...
```

con `C` absoluto. En la subsucesión `4809792 | n` vale además
`log2 R_3 = n log2(5781/2704) + O(log n)`.

Esto contradice el lema asintótico del árbol **sin condicionar J0** que se
estaba intentando obtener del DP: su cierre de T2 pide `X<0,957120980...`
incluso con `eta=0`. No es un contraejemplo a la vara, a T2, ni a toda versión
que condicione previamente un `J0` de tamaño lineal en `k`.

## 3. La probabilidad de cada secuencia de grados del prefijo

Insumo externo: Liebenau–Wormald, **Corollary 1.5 y fórmula (1.1)** de
[arXiv:1702.08373v3](https://arxiv.org/html/1702.08373v3#S1.SS1).
El enunciado y la uniformidad se leyeron en la fuente primaria el 04/09.
El Theorem 1.4 por sí solo tiene una restricción de densidad pequeña;
para densidad `1/2` se usa el corolario completo (o MW en el rango denso).

Para todo `L` fijo y toda secuencia de suma par con
`|d_i-(n-1)/2|<=L`, la fórmula y Stirling implican uniformemente

```
P(deg(G(n,1/2))=d) = Q_n exp(O_L(1)),
Q_n := (2/(pi(n-1)))^{n/2}.
```

En efecto, `mu=1/2+O_L(1/n)`, de modo que el factor de entropía de (1.1)
es `2^{-C(n,2)} exp(O_L(1))`. Cada binomial central es
`2^{n-1} sqrt(2/(pi(n-1))) exp(O_L(1/n))`. Se multiplica por
`2^{-C(n,2)}` para pasar de número de grafos a probabilidad; las potencias
de 2 se cancelan. El factor de corrección de (1.1) está acotado arriba y
abajo por constantes. Para suma impar sólo se usa la cota superior cero.
La fórmula también garantiza realizaciones para las secuencias pares
del rango, para `n` suficientemente grande.

Aquí un tipo de fila es `(j,A_au,A_bu)`, con `0<=j<=5`, y prescribe

```
d_u(T)=q+1-j-A_au-A_bu=n/2+2-j-A_au-A_bu.
```

Todos esos grados están a distancia menor que 5 de `(n-1)/2`. Se aplica
el mismo `Q_n` a todos los perfiles, incluso cuando sus sumas difieren:
la densidad central hace que esa variación cueste sólo `exp(O(1))`.

## 4. Los tres conteos y sus restricciones globales

Una realización del borde contiene una cantidad **fija** de vértices y
bits, independiente de `n`. En `a_{v_3}` hay 8 vértices nuevos: una raíz
y un árbol binario de profundidad 3. En `b_{v_3}` hay 15: un árbol
binario de profundidad 4. En cada hoja se usa sólo su camino de cuatro
vértices; las aristas entre ramas distintas no se muestrean.

Para una fila vieja, las multiplicidades permitidas son

```
A:     6 déficits,
a_v3:  g_3(j)+g_3(j-1),              suma 208,   8 bits,
b_v3:  g_3(j)^2+g_3(j-1)^2,          suma 7708, 15 bits.
```

Las dos incidencias a las anclas agregan cuatro tipos equiprobables por
fila. Ignorando las restricciones globales, el §3 da las cotas superiores

```
A_n <= C Q_n 6^n,
S_a <= C Q_n (208/256)^n,
S_b <= C Q_n (7708/32768)^n.                         (U)
```

No se omiten probabilidades de borde: al sumar sobre todos los bordes
posibles su masa total es 1. Para obtener cotas inferiores fijamos un
borde de probabilidad positiva constante.

### Un borde que satisface el predicado literal

El core de cuatro vértices es el camino `0-1-2-3`, con `a` adyacente
sólo a `0` y `b` sin vecinos en el core. En la rebanada
`(q_suffix,pa,pb)=(1,0,1)`:

```
deg_a=1, deg_b=0, D_suffix=(2,2,2,1), #low_suffix=1.
```

Es compatible. Para el árbol fijamos las mismas incidencias según la
profundidad de cada vértice; cada camino reproduce ese core. Todas las
aristas entre ancestro y descendiente quedan fijadas consistentemente.

### Balance exacto de las filas

La involución

```
(j, bits_del_arbol, A_au,A_bu)
  -> (5-j, complemento(bits_del_arbol), 1-A_au,1-A_bu)
```

preserva los tipos admisibles. Cambia cada bit de columna por su
complemento y cada indicador de bajo en una hoja por su complemento.

Para `S_b`, usamos **cada uno de los 30832 tipos** (`4*7708`) exactamente
`n/30832` veces. Entonces cada columna de vértice nuevo y cada columna
ancla tiene `n/2` unos; en cada hoja hay `n/2` filas viejas bajas. El
borde fijado suma precisamente lo que falta:

```
deg_a(F)=n/2+1=q-pa, deg_b(F)=n/2=q-pb,
D_x=n/2+D_suffix(x) in {q,q+1},
#low(F)=n/2+1=q+1-pa-pb.
```

Las filas viejas cumplen por definición del tipo. Su déficit medio es
`5/2` y la suma media de los bits ancla es 1; por tanto la suma de
grados interna de `T` es `n(n-3)/2`, **par si 4 divide n**.
El prefijo es gráfico por §3. Este chequeo cubre todas las hojas a la vez.

El multinomial central aporta `30832^n n^{-C}` asignaciones distintas
de tipos a vértices. Sus probabilidades de bits son `2^{-17n}`;
el borde cuesta una constante. Por tanto

```
S_b >= n^{-C} Q_n (7708/32768)^n       si 30832 | n.              (Lb)
```

Para `S_a` se repite el argumento con sus **832 tipos** y 10 bits por
fila, obteniendo

```
S_a >= n^{-C} Q_n (208/256)^n          si 832 | n.                (La)
```

Para `A_n` usamos cada uno de los **24 tipos** `(j,A_au,A_bu)` por igual.
Se asignan cuatro bits de completación a cada par complementario:
`j=0,1,2` reciben `0000,1000,1100`, y `j=5,4,3` sus complementos.
Todas las columnas quedan balanceadas y el borde anterior completa.
El multinomial y la probabilidad `4^{-n}` de las anclas dan

```
A_n >= n^{-C} Q_n 6^n                 si 24 | n.                 (LA)
```

El instrumento verificó por enumeración los 208/7708 tipos y el balance
de cada columna y de cada hoja; también el predicado del borde.

## 5. El cociente que descarta el cierre

De `(LA)`, `(Lb)` y la cota superior de `S_a` en `(U)`, se cancela `Q_n`:

```
R_3 >= n^{-C} [6 * (7708/32768) / (208/256)^2]^n
    = n^{-C} (5781/2704)^n.
```

Las divisibilidades se satisfacen en `n` múltiplo de
`lcm(24,30832)=92496`. Agregar `(La)` da el sandwich de la proposición
en `n` múltiplo de `lcm(24,30832,832)=4809792`.

Como `ell=n` y hay dos anclas,

```
x_3/k = [n+2+log2 R_3]/[2(n+4)],
X_3 = (1+log2(5781/2704))/2 = 1,048111960...,
c_necesario <= 1/(2 X_3) = 0,477048272...  (eta=0).
```

Es una subsucesión explícita; no se promete un umbral finito pequeño
ni se confunde con el `k` medido. Conservar el término `O(log n)` evita
leer el primer múltiplo como el punto donde ya se produjo el cruce.

## 6. Control contra el DP existente — Medido

Se usaron los `log2 R` impresos, sin copiar el `+2` incorrecto de
las series sin anclas. No hubo corridas nuevas del DP. A `d=3`, el
residuo `[log2 R - (k-4)log2 B_3]/log2 k` está en:

- con anclas, `k=10..17`: aproximadamente `[-0,293,-0,197]`;
- sin anclas, `k=12..24`: aproximadamente `[-0,856,-0,671]`.

Es compatible con una corrección logarítmica y con el signo de la
deriva medida. No prueba el transporte: la prueba está en §§3–5.
Las variantes permanecen separadas y no se ajustó una asíntota libre.

## 7. Alcance para RAM y siguiente decisión

El resultado ataca el cociente de **la torre auxiliar**, que el Teorema C
usa para transportar todos los pesos. El Teorema B sólo consume la
cadena `M`; esa cadena no contiene los cuadrados iterados de `v_3`.

La distribución del DP arranca en `J0` vacío. No se puede deducir por
promedio que algún `J0` grande conserve el mismo cociente: un cociente
de segundo momento puede crecer por diferencias entre grupos aunque
los cocientes dentro de cada grupo sean pequeños. Por eso no se declara
refutado el Teorema C como implicación condicional, ni su hipótesis para
todos los arranques de la franja media.

Si pasa el gate, se descarta obtener el cierre por el **lema uniforme
del árbol sin condicionar J0** que justificaba las extrapolaciones del DP.
La siguiente decisión útil es controlar los `R_ell^host` de la cadena
`M` directamente, o explotar el condicionamiento real; no prolongar
la misma torre esperando un plateau bajo el umbral.

No cambia la etiqueta de la vara ni de T1/T2. El resto de RAM
(E.2-B, P2–P8, alcance de la clase y manuscrito) sigue según
`pelicula_completa_RAM_2026-09-02.md`.

## 8. Segundo control dentro del mismo frente: la cadena M

**Protocolo, antes de medir esta extensión.** Sustituir el árbol de `v_d`
por una sola continuación de `d` vértices: sus coeficientes deben ser
`h_d(j)=binom(d+1,j)`. El segundo momento tiene una primera fila común
y dos colas independientes de longitud `d`. Se conserva el criterio
`X<1/(2*0.5224)` de §0; no se cambia a posteriori.

El candidato es

```
B_d^M=(d+3) binom(2d+2,d+1)/4^{d+1}.
```

Primero se enumerarán las máscaras de dos colas a `d=7`, se verificará
el balance de todas las restricciones y un borde compatible de ocho
vértices. Sólo si esos controles pasan se aplicará el mismo sandwich.
El alcance sigue siendo `J0` vacío; no se transporta por mezcla a una
celda condicionada.

Los dos agentes del gate no pudieron iniciar por límite de uso.
Por tanto **ninguna prueba nueva de esta nota está gateada**.

### 8.1 Resultado del control y extensión del sandwich

**Prueba escrita, pendiente de gate.** El control pasó: `h_d` coincide
con la enumeración hasta `d=8`; a `d=7` hay **25740 tipos** de fila en
dos colas que comparten el primer vértice (15 bits, dos hojas).
Sus 102960 tipos al agregar anclas equilibran todas las columnas y
los bajos de ambas hojas.

El borde de ocho vértices es el cubo `Q3`, de grado 3, con tres
vecinos de `a` y dos vecinos de `b`, disjuntos. Tiene
`D=(4,4,4,4,4,3,3,3)` y es compatible para `(q_suffix,pa,pb)=(3,0,1)`.
Se copia en ambas colas según la posición del vértice.

Tomamos `n=k-8`, `q=n/2+3`, y `n` múltiplo de `102960`. Los déficits
van de 0 a 9. El mismo prefactor uniforme de §3 vale con otro `L`
constante. Los tres conteos son ahora

```
A_n >= n^{-C} Q_n 10^n                    (40 tipos con anclas),
S_a <= C Q_n 2^n                         (una continuación),
S_b >= n^{-C} Q_n (25740/32768)^n         (dos colas).
```

La involución cambia `j` por `9-j`; déficit medio `9/2` y bits ancla
de suma media 1 vuelven a dar `sum deg(T)=n(n-3)/2`, par. El resto del
balance es el de §4 con ocho vértices y el borde `Q3`.

Por tanto, para **el peso de la propia cadena M** en `ell=k-8`,

```
R_ell^M >= n^{-C} (32175/16384)^n,
liminf x_ell/k >= 0,986826264 > 0,957120980,
c_necesario <= 0,506674800 < 0,5224.
```

Así, la lectura asintótica «la cadena M siempre está dominada por el
tope» también falla en el modelo sin `J0`, si esta prueba pasa el gate.
La identidad del Teorema B permanece válida: lo que no alcanza es
insertarle estos cocientes junto con `max_T e_T` y la **segunda**
Cauchy–Schwarz. No es evidencia de alineación de la paridad.

## 9. Reparación a testear: conservar la primera Cauchy–Schwarz

**Reducción exacta.** Antes de hacer Cauchy–Schwarz en `T`, el Lema A
ya tiene

```
|E| <= sum_T sqrt(e_T b_w(T))
    <= sqrt(e_bar) F_ell(c_w),       c_w(T):=sqrt(b_w(T)).
```

El error relativo consume `F(c_w)/F(a_w)`, en vez de
`sqrt(F(1)F(b_w))/F(a_w)`. Para transportarlo por inducción se cierra
la familia bajo `a_w=K w` y `c_w=sqrt(K w^2)`. Ambos son homogéneos
de grado uno. Repetir `c` da `c^r(w)=sqrt(K^r(w^2))`, con los kernels
de cada nivel en el orden correspondiente: las raíces cancelan los
cuadrados del siguiente paso. No aparece la torre `v_{d+1}=K v_d^2`.

**Criterio previo al test.** (i) Verificar algebraicamente el paso y su
inducción, incluyendo pesos con signo dominados. (ii) Calcular los
cocientes de la familia `a/c` con el DP pequeño y sembrar también los
indicadores de admisibilidad de niveles intermedios. (iii) En el modelo
por filas, verificar la fórmula

```
B_sharp(g) = [sum_j sqrt(g(j)^2+g(j-1)^2)]^2 / [2(sum_j g(j))^2].
```

No se declarará transporte al host ni cierre asintótico del árbol
`a/c` a partir de estos tests; sus cuantificadores siguen incluyendo
el `J0` real. Ésta es una reparación de la desigualdad dentro del
mismo frente de iteración, no un cambio de problema.
