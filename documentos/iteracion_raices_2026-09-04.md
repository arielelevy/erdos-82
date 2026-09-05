# RAM: iterar con raíces y conservar la Cauchy–Schwarz por tipo

> **05/09:** la demanda uniforme del §5 es **falsa** para todos los J0
> gráficos admisibles. `raices_J0_forzado_2026-09-05.md` da una familia
> con `|J0|/k -> 1/2` y `X_top -> 1` en todos los caminos, incluida M.
> Sobreviven los lemas algebraicos y por filas. La continuación es agregada
> con peso de celdas, no un transporte uniforme de `(RF)`.

**Estado:** lemas algebraicos **Probado** con verificación local independiente;
cierre para RAM **Reducción / Abierto**. No hubo gate multiagente: los intentos
no iniciaron por límite de uso y Ariel indicó después no lanzar subagentes.
La revisión independiente sigue pendiente; esto no detiene el trabajo local.

El frente es el mismo de `iteracion_MW_2026-09-03.md`: transportar un conteo del
host fijo al producto. El cambio evita la segunda Cauchy–Schwarz, la que
introducía `F(1)F(b_w)` y obligaba a una torre de cuadrados. La pérdida no era
necesaria para escribir la inducción.

El protocolo previo, la prueba candidata de la obstrucción y sus controles
viven en `torre_filas_2026-09-04.md`, §§0, 8 y 9. No se reabre una ruta enterrada
por `L^infinito`: acá se conserva el segundo momento **dentro de cada tipo**.

## 1. Lema A con una sola Cauchy–Schwarz — Probado

Se mantienen la celda `(a,b,J0)`, los tipos admisibles y el kernel producto `K`
de la nota de iteración. Para un peso no negativo `w` sobre el nivel siguiente,

```
a_w(T) = K w(T),
b_w(T) = K(w^2)(T),
c_w(T) = sqrt(b_w(T)).
```

Para un peso con signo `f`, se usa un dominante `|f|<=w`.
Sea `N_ell=|Omega \ T|`, independiente de `T` a nivel fijo; si `Omega` excluye
`J0`, es `|Omega|-(ell-|J0|)`. Las normalizaciones no sustituyen ese número
por otro. Con los mismos conteos `N_T(pi)=N_ell mu_T(pi)(1+D_T(pi))`,
`e_T=sum_pi mu_T(pi) D_T(pi)^2`, el doble conteo da

```
(ell+1-|J0|) F_{ell+1}(f) = N_ell [F_ell(a_f)+E_f],
|E_f| <= sum_T sqrt(e_T b_w(T))
      <= sqrt(e_bar_ell) F_ell(c_w).                         (A-raiz)
```

**Prueba.** En cada tipo se aplica Cauchy–Schwarz sólo a
`sum_pi mu_T D_T f`. El resultado es `sqrt(e_T b_w(T))`.
Se suman esas cotas, sin volver a aplicar Cauchy–Schwarz en `T`.
La identidad de conteo y la monotonía de admisibilidad son las del Lema A.
Para `f=w>=0` el mismo paso controla el denominador. Fin.

Esto nunca es peor que la cota anterior porque

```
F(c_w)^2 <= F(1) F(b_w).
```

La hipótesis de energía y la aproximación entre densidades de `Omega` y
`Omega\T` son las del aparato original; esta mejora no las demuestra.
La identidad producto de la inducción presupone kernels consistentes con
esa ley (en particular el producto homogéneo). El error al reemplazar
perfiles no homogéneos por esa ley debe seguir contabilizado por separado.

## 2. Telescopio de paridad e inducción — Reducción exacta

Sea `M_ell=K M_{ell+1}` la masa descendiente, y `chi_ell` la cadena del
numerador con `|chi_ell|<=M_ell`. Definimos

```
u_ell^host := sqrt(e_bar_ell) F_ell(c_{M_{ell+1}})/F_ell(M_ell).
```

Si todos los denominadores son positivos y `u_ell^host<=1/2`, el argumento
de cocientes del Teorema B da

```
|par_host-par_producto| <= 4 sum_ell u_ell^host.              (B-raiz)
```

En efecto, el error de numerador y denominador tiene la misma cota
`u_ell F_ell(M_ell)`; al dividir aparece `2u/(1-u)<=4u`.
Se arranca en el **J0 real**, donde numerador y denominador son funciones
del único tipo inicial, y se telescopa. No se sustituye por el promedio
del DP que arranca vacío.

Para transportar las sumas se genera una familia desde `1_compat` y los
indicadores `1_admisible` de cada nivel, cerrada bajo **a y c**. Para cada
peso `w` del nivel siguiente, sea

```
t_{ell,w}^P := sqrt(e_bar_ell) F_ell^P(c_w)/F_ell^P(a_w),
t_ell := max_w t_{ell,w}^P.
```

Supongamos que estas cantidades están acotadas en la familia completa y
con el arranque correcto. La inducción con
`|F_ell(w)/F_ell^P(w)-1|<=epsilon_ell` satisface

```
epsilon_{ell+1} <= epsilon_ell+(1+epsilon_ell)t_ell,
epsilon_{|J0|}=0,
epsilon_ell <= prod_{j<ell}(1+t_j)-1 <= exp(sum_j t_j)-1.      (C-raiz)
```

**Prueba.** En `(A-raiz)` entran únicamente `a_w` y `c_w`, ambos pesos del
nivel inferior. Se aplica la hipótesis inductiva a ambos, y se divide por
la identidad producto `N_ell F_ell^P(a_w)=(ell+1-|J0|)F_{ell+1}^P(w)`.
No hace falta transportar por separado el factor `F_ell(1)` del paso viejo.
Los pesos con signo entran en `(B-raiz)` mediante sus dominantes positivos.

No hay cierre demostrado hasta acotar los `t_ell` del **producto con J0**.
El teorema de inducción es una implicación y no entrega su propia hipótesis.

## 3. Por qué no aparece la torre de momentos — Probado

Los operadores `a` y `c` son homogéneos de grado uno. Además, para kernels
sucesivos, incluidos kernels subestocásticos por admisibilidad,

```
c_ell(c_{ell+1}(w))
 = sqrt(K_ell [sqrt(K_{ell+1}w^2)]^2)
 = sqrt(K_ell K_{ell+1} w^2).
```

Por inducción, una cadena de `r` operadores `c` es
`sqrt(K_ell ... K_{ell+r-1}(w^2))`. Si el peso final es un indicador,
el resultado es la raíz cuadrada de su masa descendiente.

Esto **no** dice que `a` y `c` conmuten ni que todos los caminos mixtos
sean una cadena pura. La familia mixta sigue formando parte del abierto.
Sí elimina el mecanismo de `w^(2^r)` de la torre anterior.

## 4. Lema uniforme del modelo por filas — Probado

Este lema es autónomo: no presupone que las restricciones globales de un
core o el `J0` ya se hayan transportado. Se trabaja con perfiles finitos
no negativos `g=(g_j)`, extendidos por cero fuera de su soporte.

Para `0<=p<=1`, `q=1-p`, definimos

```
(A_p g)_j = q g_j+p g_{j-1},
(C_p g)_j = sqrt(q g_j^2+p g_{j-1}^2).
```

**Lema.** Si `g` es unimodal y `max g <= (sum g)/2`, entonces ambos
operadores preservan esas propiedades y

```
sum(C_p g)/sum(A_p g)
 <= 1+(sqrt(p)+sqrt(q)-1) max(g)/sum(g)
 <= (1+sqrt(p)+sqrt(q))/2
 <= (1+sqrt(2))/2.                                        (RF)
```

**Preservación.** La convolución con dos coeficientes positivos adyacentes
preserva unimodalidad: fuera del único punto donde se mezclan una diferencia
positiva y una negativa, el signo de las diferencias ya está determinado.
Esto se aplica a `g` para `A_p` y a `g^2` para `C_p`, seguido de una raíz
monótona. Para las masas y máximos:

```
sum(A_p g)=sum g,       max(A_p g)<=max g,
sum(C_p g)>=sum g,      max(C_p g)<=max g.
```

La segunda desigualdad de masa viene de
`sqrt(q a^2+p b^2)>=q a+p b`. Por tanto el cociente máximo/masa no aumenta.

**Cota de la masa.** Por desigualdad triangular en dimensión dos,

```
sqrt(q a^2+p b^2)
 <= min(a,b)+sqrt(q)(a-b)_+ + sqrt(p)(b-a)_+.
```

Para una sucesión unimodal de masa `S` y máximo `M`,

```
sum_j min(g_j,g_{j-1})=S-M,
sum_j (g_j-g_{j-1})_+=sum_j (g_{j-1}-g_j)_+=M.
```

Sumar da `sum C_p g <= S+(sqrt(p)+sqrt(q)-1)M`, que prueba `(RF)`.

Todo indicador de un intervalo con al menos dos puntos cumple las
hipótesis. Por ello **todos los caminos mixtos A/C, a cualquier profundidad**,
incluso con `p` variable por paso, cumplen `(RF)`. La cota es ajustada
para `g=(1,1)` y `p=1/2`.

Las hipótesis sí importan: `g=(1)` y `g=(1,0,1)` dan ambos cociente
`sqrt(2)` en `p=1/2`, mayor que `(1+sqrt(2))/2`. El primero viola el
control máximo/masa; el segundo viola unimodalidad. Un condicionamiento
de celda que produzca esos perfiles no está cubierto por el lema.

## 5. Qué número entrega, y dónde no se puede usar todavía

Para un peso **que factoriza por filas** y una suma no restringida sobre
sus déficits, el cociente cuadrado por fila es

```
B_sharp(g) = (sum C_p g / sum A_p g)^2
          <= (3+2sqrt(2))/4 = 1,457106781... .
```

En la contabilidad de exponentes de la iteración esto corresponde a

```
X_sharp <= 1/2+log2((1+sqrt(2))/2) = 0,771553303... .
```

Ésta es **Cuenta del modelo por filas**, no una cota ya demostrada para
el producto completo condicionado. Allí hay restricciones compartidas:
grados de vértices nuevos, conteos de bajos, anclas y un `J0` fijo.
El peso real puede depender conjuntamente de todas las filas. La cota
autónoma del §4 no autoriza borrar esas condiciones ni tomar raíces de
esperanzas como si fueran esperanzas de raíces.

El enunciado que se propuso probar (**refutado el 05/09** bajo este cuantificador) es:

```
sqrt(e_bar_ell) F_ell^P(c_w)/F_ell^P(a_w) <= m^{-delta}
```

uniformemente en la familia `a/c`, en cada nivel y con el `J0` real;
la cadena de paridad necesita además que la suma quede bajo la vara.
Es el transporte agregado de `(RF)`, con sus factores globales contados.

## 6. Validación reproducible — Medido

Los bucles intensivos se ejecutaron en **Julia**, con scripts nuevos y
sin editar el DP original ni sus corridas vivas.

`codigo/iteracion_mw_raices.jl` y
`codigo/resultados_funsearch/iteracion_mw_raices_2026-09-04.log`:

- DP con anclas, `(k,q,pa,pb)=(6,3,0,1)` y `(8,3,0,1)`;
- familia completa `a/c`, sembrando los indicadores intermedios:
  **120+502=622 nodos**, cero casos donde la cota por raíces exceda la global;
- máximo a `k=8`: `x/k=0,99278579`; **todavía no cumple** el umbral
  asintótico de T2. Este `k` sólo valida el instrumento;
- **24564 perfiles**: todos los caminos hasta profundidad 10, semillas
  de largos `2,3,5,8`, `p=0,456/0,5/0,544`. Cero violaciones de `(RF)`,
  unimodalidad o máximo/masa; discrepancia de redondeo `2,22e-16`.

`codigo/validar_paso_raices.jl` y
`codigo/resultados_funsearch/validar_paso_raices_2026-09-04.log`:

- instrumento independiente, **sin importar el DP**;
- grafos de `m=10,12`, tres semillas, `J0` vacío o singleton, cuatro niveles;
- pesos de prueba con signo sobre todos los subconjuntos: comprueba la
  identidad y la desigualdad, no un transporte de compatibilidad;
- **48 identidades con signo exactas**, 2223 prefijos, cero violaciones
  de la cota local, de la cota con `e_bar` o de su comparación con la global;
- **100 pares de kernels subestocásticos** verifican el telescopio de raíces,
  con discrepancia máxima `1,11e-16`.

## 7. Disposición del ataque

**Probado:** el paso `(A-raiz)`, su inducción condicional, la cancelación
de cuadrados al iterar raíces y el lema autónomo `(RF)`.

**Prueba candidata, sin gate:** la obstrucción de la torre y de la cadena
M bajo la cota global, en la subsucesión y con `J0` vacío de la nota hermana.

**Refutado el 05/09:** transportar `(RF)` con uniformidad sobre todos los
J0 gráficos, niveles y caminos. **Abierto:** una versión agregada con
el peso real de las celdas. No se sube la etiqueta de la vara, T1 ni T2.

## 8. Protocolo: ¿domina la cadena pura después de condicionar J0?

Antes de correr: a `k=8`, `(q,pa,pb)=(3,0,1)`, se recorrerán los estados
realizables y admisibles de `|J0|=3,4,5`. Se inicializará el forward en
cada estado real, y se compararán **al mismo nivel y con la misma semilla
final `1_compat`** todos los caminos `a/c` contra el camino sólo `a`.

Criterio: una sola razón `Q_mixto/Q_puro > 1+1e-9` descarta la reducción
puntual a la cadena pura. Si no hay violaciones, sólo se registra evidencia
finita. No se modifica el criterio de cierre asintótico ni se promedian J0.

### 8.1 Resultado: la reducción puntual a la cadena pura es falsa

**Medido por DP:** 804 estados `J0` realizables y admisibles, 2829 comparaciones
al mismo nivel; **19 violaciones**. La máxima razón es `1,005887141143`.

**Certificado independiente (Probado por enumeración e intervalos racionales):**
el testigo tiene `|J0|=5`, dentro de la franja `|J0|/k=5/8`, y se evalúa
en el nivel inicial `ell=5`. Sus cinco vértices etiquetados tienen

```
E(J0)={(1,2),(1,3),(1,4),(2,3)},
N(a) cap J0={1},  N(b) cap J0={4},
D(J0)=(4,2,2,2,0),  deficit=(0,2,2,2,4),  da=2, db=1.
```

En `k=8`, `(q,pa,pb)=(3,0,1)`, sea `M7` la probabilidad de que el último
vértice complete un prefijo de siete. En nivel seis, los pesos comparados son

```
w_puro = K M7,
w_mixto = K sqrt(M7).
```

El segundo es el camino `ca` del instrumento: primero `c` desde el indicador
terminal, después `a`. Para cada uno se mide en el mismo `J0`
`Q(w)=sqrt(K w^2)/(K w)`.

`codigo/certificar_raices_j0.jl` no importa el DP. Enumera literalmente los
patrones de los tres vértices nuevos, encuentra **558 completaciones compatibles**
y obtiene

```
Q(w_puro)^2 = 198976/25947,
Q(w_puro)   = 2,769215616670982...,
Q(w_mixto)  = 2,785518379860966... .
```

La desigualdad estricta no depende del redondeo: para cada conteo entero `z`
se encierra `sqrt(z)` entre `isqrt(z*2^128)/2^64` y el racional siguiente.
Se suman los intervalos y se cruza en enteros la cota inferior de `Q_mixto^2`
con la fracción exacta de `Q_puro^2`. El resultado es `true`. Los numeradores
y denominadores completos están en
`codigo/resultados_funsearch/certificar_raices_j0_2026-09-04.log`.

**Alcance:** refuta sólo `Q_mixto<=Q_puro` puntual, no una comparación con factor
constante o subexponencial, ni el cierre asintótico de la familia `a/c`.
El `J0` es un prefijo gráfico real, no un host completo certificado en la clase
RAM. No es un contraejemplo a la vara. La familia mixta se conserva en el abierto.
