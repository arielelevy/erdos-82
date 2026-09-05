# F-DENS: control de dilución antes de abrir un nuevo ataque

**Autor: Codex. Estado: Cuenta exacta y reducción escrita, verificadas
localmente; sin gate independiente. No es una prueba de #82.**

## Protocolo previo

La sugerencia de atacar la densidad bajo `F(G)<=K log n` se somete al
control `H=G disjoint_union complement(G)`, con copias disjuntas.
Antes de medir se fijan los siguientes predicados:

1. `F(G)<=F(H)<=2F(G)` y `F(complement(G))=F(G)`.
2. `F(H)=max_d (F_d(G)+F_d(complement(G)))`, tomando F_d=0 si no
   existe un inducido no vacío d-regular.
3. `|H|=2n`, `e(H)=n(n-1)/2`, luego
   `density(H)=(n-1)/(2(2n-1)) -> 1/4`.
4. Para tres copias de G, `F(3G)=3F(G)`.

**Criterio:** cualquier falla exacta corta la interpretación. Se
enumeran todos los grafos etiquetados hasta n=5 y todos los subconjuntos
del grafo transformado de hasta 10 vértices; el control de tres copias
va hasta n=4. Bucles en Julia, sin solver, sin extrapolación numérica.

La pregunta lógica que se resolverá con el control es la diferencia
entre `existe K` (enunciado del 22/08, potencialmente vacuo) y `para
todo K` (el que necesitaría la propuesta de avance hacia #82).

Antecedente del mecanismo en el repo: `estado_y_plan_2026-07-25.md`
§2 ya usa dilución por copias para M4. Acá se verifica el efecto
sobre F y la consecuencia para F-DENS; no se reclama novedad externa.

## 1. La transformación y su prueba

Para un grado d, sea F_d(G) el máximo tamaño de un inducido d-regular,
o cero si no existe uno no vacío. Si A y B son anticompletos, un
inducido d-regular en `A union B` se restringe a inducidos d-regulares
en ambos bloques. Recíprocamente, la unión de dos de esos inducidos
es d-regular. Por tanto

```
F_d(A disjoint_union B)=F_d(A)+F_d(B),
F(A disjoint_union B)=max_d [F_d(A)+F_d(B)] <= F(A)+F(B).
```

Tomar una copia de G y otra de su complemento, ambas de orden n.
La invariancia `F(complement(G))=F(G)` da

```
H=G disjoint_union complement(G),
F(G) <= F(H) <= 2F(G),
e(H)=e(G)+binom(n,2)-e(G)=binom(n,2),
q(H)=binom(n,2)/binom(2n,2)=(n-1)/(2(2n-1)) -> 1/4.     (DIL)
```

Es una construcción para TODO grafo G, no una familia aleatoria.
Su complemento es conexo y tiene el mismo F y densidad tendiendo a
3/4: pedir sólo conectividad no evita el control.

## 2. Los cuantificadores cambian por completo el problema

Definir `FD(K)` como la afirmación uniforme: para todo epsilon>0,
existe N tal que, si n>=N y `F(G)<=K log_2 n`, entonces
`|q(G)-1/2|<epsilon`.

### 2.1 «Existe K» no define el abierto que se pretendía

El enunciado del 22/08 y `prob:fdens` del manuscrito preguntan
`existe K`. Para K suficientemente chico, la hipótesis es vacía
por la cota logarítmica de Ramsey. Por ejemplo, cualquier
`0<K<1/2` sirve a n suficientemente grande usando la cota elemental
`F(G)>=(1/2-o(1))log_2 n`.

La pregunta necesita fijar un K no trivial o cuantificar sobre todos
los K. No se puede intercambiar esas dos versiones.

### 2.2 «Para todo K» es equivalente a #82

**#82 implica FD(K) para todo K:** eventualmente no hay grafos que
satisfagan la hipótesis. La implicación es vacía.

**La recíproca:** si #82 falla, hay un K finito y una secuencia
`n_j -> infinity` de grafos G_j con `F(G_j)<=K log_2 n_j`.
Aplicar (DIL):

```
|H_j|=2n_j,
F(H_j)<=2K log_2 n_j <= 2K log_2 |H_j|,
q(H_j)->1/4.
```

Esto contradice `FD(2K)`. En consecuencia,

```
[para todo K>0, FD(K)]  <=>  [f(n)/log_2 n -> infinity].
```

No refuta FD universal: identifica que tiene toda la dificultad
lógica de #82. Una equivalencia puede ser una coordenada útil, pero
todavía falta un mecanismo que haga más abordable este lado.

### 2.3 Un K fijo ofrece sólo una cota de constante

Si se probara FD(K0), los grafos H de (DIL), que tienen q<1/4,
deberían satisfacer, para n grande,

```
2F(G)>=F(H)>K0 log_2(2n).
```

Eso da una cota general con coeficiente K0/2. No da coeficientes
arbitrarios a menos que se pruebe FD(K0) para K0 arbitrariamente
grande. Éste es el alcance que mi propuesta anterior no distinguía.

## 3. El argumento con las construcciones extremales tampoco discrimina

Para cualquier función a(n), una familia con `F(G_n)<=a(n)` produce
otra de orden 2n, densidad tendiendo a 1/4 y `F(H_n)<=2a(n)`.
En particular,

```
F(G_n)=O(sqrt(n)) => F(H_n)=O(sqrt(|H_n|)), q(H_n)->1/4.
```

El mismo orden de la construcción de Dyson--McKay se conserva lejos
de 1/2. Su Theorem 1.1 en la versión v3 da una cota cuadrática para
N_{>=k}, equivalente a una cota superior de orden sqrt(n) para f:
https://arxiv.org/html/2604.08215v3 . No se necesita su constante
para esta observación.

Por eso la evidencia del 22/08 «las construcciones que logran el
orden sqrt(n) viven en densidad 1/2» no sobrevive al cierre por
uniones disjuntas. Las densidades calculadas para los kernels
particulares siguen siendo datos correctos; su lectura como
evidencia para una restricción de densidad general se retira.
La construcción no conserva una constante óptima: no decide dónde
viven los minimizadores exactos ni un problema con K óptimo fijado.

## 4. Verificación local

`codigo/F_dens_dilucion.jl`, log
`codigo/resultados_funsearch/F_dens_dilucion_2026-09-05.log`:

- 1.099 grafos etiquetados hasta n=5; todos los subconjuntos de H
  hasta orden 10; igualdad de perfiles y cotas de F: cero fallas.
- 75 grafos hasta n=4: tres copias verifican `F(3G)=3F(G)` y la
  igualdad completa de perfiles, con subconjuntos hasta orden 12.
- Densidad y conteo de aristas se verifican en enteros. El factor
  dos se alcanza en el control; no se lo reemplaza por uno.

Esto verifica la transformación finita. La equivalencia asintótica
se apoya en la prueba de §2, no en extrapolar los tamaños medidos.
No hubo gate independiente y no se etiqueta el resultado como tal.

## 5. Disposición estratégica

**Decisión de Ariel (05/09):** congelar RAM como frente prioritario
y pensar un ataque a #82 usando lo acumulado. Se preservan los
instrumentos y notas; RAM no se declara resuelto ni refutado.

**Corrección de mi recomendación:** la hipótesis F chico sigue siendo
la correcta, pero F-DENS universal no es un escalón independiente.
Mi frase «resolverla sola tampoco probaría #82» era incorrecta para
esa cuantificación; sí sería insuficiente para un K fijo.

**Qué debe superar la próxima propuesta:** además de complementar,
testear uniones de un número fijo de copias. Cambian la densidad
pagando sólo una constante en F y conservan el régimen O(log n).
No se selecciona otro lema sólo por parecer estructural.

El perfil por grado sí retiene información que hom pierde: en bloques
anticompletos se suma F_d para un MISMO d. Un posible ataque de
ensamblaje tendría que encontrar suficientes contribuciones al mismo
grado, con un presupuesto de vértices útil. Esa disponibilidad sigue
Abierta; la identidad de §1 no la demuestra y no justifica por sí
sola abrir una nueva campaña de cómputo.
