# Estado y plan - 25 de julio de 2026

## 1. Estado matematico

### Probado externamente

- Dyson-McKay: `N_{>=5}=17`, `N_{>=6}>=21`, `N_{>=7}>=30`.
- Por inversion: `f(16)=4`, `f(17)=...=f(20)=5` y `5<=f(n)<=6` para `21<=n<=29`.
- Dyson-McKay: `f(n)<=sqrt(163n/9)` para `n` suficientemente grande.
- Gallai: `M_2(G)>=n/2` para todo grafo.
- Ferber-Krivelevich: subgrafo inducido impar lineal y arquitectura de dicotomia.

### Probado en este ataque

- Criterio terminal: un conjunto q-modular de orden a lo sumo q induce un grafo regular.
- Corolario del cruce: `F(G)>=M_{q*}(G)` para `q*=min{q:M_q(G)<=q}`.
- Invariancia por complemento de `M_q`.
- Reduccion de modulo por multiplicidad en blow-ups.
- Lemas de absorcion bajo hipotesis privadas o de rango.
- Identidad del acarreo cuadratico y localizacion de la obstruccion mod 4.
- La perdida polilogaritmica por nivel seria suficiente para resolver #82.

### Evidencia computacional, no teoremas

- Los modelos de autorreferencia coinciden con fuerza bruta en 288/288 instancias pequenas.
- El modelo de `M_4` coincide con fuerza bruta en 112/112 instancias pequenas.
- En hosts `G(n,1/2)`, `|P|=8` fue factible 8/8 a razones 9 y 12. El barrido `|P|=10`
  seguia activo al cerrar este documento.
- En un casi-clique de orden 80 con `Delta(complemento)=12`, HiGHS declaro infactible la
  extension de un nucleo `P` fijado. Es un contraejemplo candidato hasta que CBC y Z3 cierren.
- Los valores de `F(G)` hallados por busqueda son propiedades de grafos concretos; no determinan
  por si solos `f(n)`.

## 2. Hueco exacto para Erdős #82

La rama de expansion dispone de un mecanismo con perdida polilogaritmica. El hueco conceptual
esta en la rama `|L|` chica de Ferber-Krivelevich: los clusters casi-gemelos deben contener un
subconjunto mod-4 grande.

El lema con un nucleo `P` arbitrario fijado de antemano es demasiado fuerte. El objetivo correcto
es una eleccion conjunta:

> **Lema objetivo (abierto).** Dentro de cada cluster casi-gemelo producido por FK, existen
> conjuntos disjuntos `P,R`, elegidos simultaneamente, tales que `G[P union R]` tiene todos los
> grados congruentes modulo 4 y `|P union R|>=|cluster|/polylog(n)`.

Probar este lema en el nivel `2->4`, con constantes uniformizables, es el siguiente paso de mayor
valor para la demostracion asintotica.

## 3. Plan principal

1. Completar la verificacion independiente HiGHS/CBC/Z3 del contraejemplo candidato con `P`
   fijado. Si se confirma, registrar su matriz y hash como resultado negativo.
2. Reemplazar el modelo de extension de `P` por un modelo de seleccion conjunta de `P` y `R` que
   incorpore las hipotesis completas del cluster de FK, no solo grado maximo del complemento.
3. Buscar la hipotesis estructural minima que elimina los contraejemplos. Cada candidato debe
   probarse primero por busqueda adversarial y luego formularse como lema.
4. Intentar la demostracion solo despues de que la formulacion sobreviva familias aleatorias,
   por bloques y busqueda minimizante.
5. Una vez cerrado `2->4`, estudiar la uniformidad `q->2q`; no antes.

## 4. Objetivo computacional independiente

Buscar un grafo en `R_{>=7}(30)` mejoraria `N_{>=7}>=30` a `N_{>=7}>=31`. Se descargo la muestra
publica de un millon de grafos de orden 29 y se implemento un extensor por generacion incremental
de cortes. El prototipo coincide 28/28 con fuerza bruta en instancias pequenas, pero necesita
mas optimizacion antes de recorrer la muestra completa. Este objetivo es publicable si tiene
exito, pero no sustituye el ataque a la cota inferior asintotica.

## 5. Reglas de evidencia

- `F(G)=k` para un grafo concreto solo implica `f(n)<=k`.
- Un incumbent verificado bajo timeout es una cota/testigo, no un optimo.
- `prob.status=Optimal` de PuLP no basta: exigir `prob.sol_status=LpSolutionOptimal`.
- Toda infactibilidad decisiva debe reproducirse con una formulacion independiente.
- Todo proceso largo se ejecuta desacoplado, con log, checkpoint y PID.
