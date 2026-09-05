# RAM: prefijo central con completación forzada en toda la cadena

## 0. Protocolo previo al cómputo

**Hipótesis a testear:** el obstáculo de completación única puede persistir
hasta el tope aunque el **J0 inicial** esté en la franja media. No alcanza
con acotar el primer paso `ell=|J0|`.

Familia candidata: `q>=2`, `k=2q+1`, `(pa,pb)=(1,1)`,
`J0=K_{q+2}` y ningún vecino de `a` ni de `b` en `J0`.
Los `r=q-1` vértices restantes deberían formar `K_r`, sin aristas a
`J0`, y todos adyacentes a ambas anclas.

**Criterio de corte fijado antes de medir:** una segunda completación
compatible en la enumeración literal, o una transición admisible distinta
de la predicha en el DP, descarta la afirmación de unicidad. Si pasa,
se escribe la prueba para todo `q`; los valores chicos no prueban el
enunciado asintótico. No se infiere pertenencia a la clase de hosts RAM.

Instrumentos: Julia, enumeración literal independiente para `q=2,3`
y chequeo del kernel desde este J0, sin forward desde vacío, para
`q=2:18` (la codificación del DP usa Int128). Se construye y verifica
además el grafo completo para `q=2:128`. No se modifica el instrumento original.

## 1. Familia y unicidad — Probado, verificación local; sin gate independiente

Fijar `q>=2`, `k=2q+1`, `w0=q+2`, `r=q-1` y la rebanada `(q,1,1)`.
El prefijo etiquetado `J0` es una clique de tamaño `w0`, sin aristas a
las anclas. Para cada `u` de J0,

```
D_u(J0)=w0-1=q+1.
```

La compatibilidad exige `D_u(F)<=q+1`: **ninguna arista puede unir J0
con los r vértices restantes**. Las anclas necesitan cada una `q-1=r`
vecinos y no tienen ninguno en J0: todos los vértices restantes deben
ser vecinos de ambas. Para cada uno de ellos,

```
D_v(F)=deg_{F\J0}(v)+2 <= (r-1)+2=q.
```

Como también se exige `D_v(F)>=q`, la igualdad fuerza todas las aristas
dentro de `F\J0`. Hay exactamente una completación **como patrón sobre
un conjunto etiquetado de r vértices**: `K_{q+2} disjunto de K_{q-1}`,
con ambas anclas unidas a la segunda componente. Los `q-1` vértices de
esa componente son bajos y los `q+2` de J0 son altos. Se cumple
`#low=q+1-pa-pb=q-1`. Fin.

**No equivale a `den_c=1` en un host.** Un mismo patrón puede aparecer
en muchos subconjuntos de r vértices. La unicidad es del patrón de
aristas, no del conjunto de etiquetas que realiza un core.

## 2. La ley condicionada fuerza todos los niveles — Probado

Después de agregar `t` vértices, `ell=w0+t`, todos los prefijos admisibles
tienen el mismo tipo: déficit cero en J0, déficit `r-t+1` en los t
vértices agregados, y `da=db=r-t`. La siguiente fila está completamente
forzada: ceros hacia J0, unos hacia los t anteriores y hacia ambas anclas.

En producto homogéneo `p=1/2`, su masa es

```
mu_ell=2^{-(ell+2)},   ell=w0,...,k-1.
```

La distribución forward condicionada a este J0, restringida a los
estados con descendencia compatible, tiene **un solo estado** por nivel.
Para cualquier peso descendiente positivo `v`, incluidos todos los
caminos a/c sembrados en compatibilidad o admisibilidad,

```
K v=mu_ell v_next,    K v^2=mu_ell v_next^2,
Q_ell = F_ell^P(sqrt(K v^2))/F_ell^P(Kv)=mu_ell^{-1/2},
Rsharp_ell=Q_ell^2=2^{ell+2},
X_ell=(ell+2+log2 Rsharp_ell)/(2k)=(ell+2)/k.
```

El peso forward del único estado cancela en Q. No hay mezcla de tipos
que permita ganar con la primera CS frente a la segunda.

Al tope `ell=k-1`, `X=(k+1)/k -> 1`, mientras `w0/k -> 1/2`.
La franja `[0.2,0.8]` contiene estos J0 para todo `q>=2`.
La cota propuesta que inserta `e_bar_ell=2^{ell+2}m^{-1+2eta}` vale
al tope `2^{k+1}m^{-1/2+eta}`: con `k=c log2 m+O(1)` su escala es
`m^{c-1/2+eta}`, creciente para T2 (`c=0.5224`) incluso con `eta=0`.
**Esto refuta el cierre uniforme de esa cota**, no afirma que la energía
real de todo host alcance e_bar ni que todo error real alcance CS.

## 3. Qué corrige y qué no

**Refutado:** el enunciado sobre *todos* los J0 gráficos admisibles y
todos los niveles que la nota `iteracion_raices_2026-09-04.md` §5 proponía
transportar desde filas. La obstrucción existe en la propia cadena M;
no requiere caminos mixtos ni torre de cuadrados.

**Corrección de `iteracion_MW_2026-09-03.md` §11:** su umbral calculado
en `ell=w0` sólo atiende el primer paso. No permite concluir que el
obstáculo desaparezca para J0 iniciales de franja media: el mismo J0
central puede forzar también los niveles posteriores. Además, patrón
único no implica que la celda del host tenga uno o pocos cores.

**Sobrevive:** el álgebra de raíces, el lema autónomo por filas y el
telescopio como implicación bajo sus hipótesis. **RAM y la vara no quedan
refutadas**: no se ha certificado un host de su clase ni la masa de estas
celdas bajo `nu_w proporcional a den_c^2`. Sobre esta rebanada toda la
paridad de J0 es constante; ése es un motivo más para conservar la
contabilidad pesada y no pedir cancelación puntual a cada celda.

## 4. Verificación — Medido

`codigo/raices_j0_forzado.jl`, salida
`codigo/resultados_funsearch/raices_j0_forzado_2026-09-05.log`:

- Enumeración literal **independiente del DP**: 64 y 32768 configuraciones
  (`q=2,3`), exactamente una completación en cada una.
- 127 grafos construidos (`q=2:128`), predicado literal de compatibilidad
  satisfecho en todos.
- Kernel existente iniciado en el **J0 fijo** (`q=2:18`): 153 transiciones,
  todas únicas, con masa exacta `2^{-(ell+2)}` y déficits predichos.
- `Pr(compat|J0)=2^{-B}`, `B=r(w0+2)+r(r-1)/2`; verificado en todos los casos.

La prueba para todo q está en §§1–2; la corrida sólo controla la construcción
y la correspondencia con el instrumento. No hubo subagentes.

## 5. Siguiente paso del mismo frente — Abierto

La contabilidad `nu_w` de `COLAe_A3_markov_layercake_2026-09-02.md` ya
identificó el peso correcto. Se prueba ahora un telescopio **absoluto**
antes de dividir por `den_c`: sumar errores sobre niveles y después
tomar norma L2 en celdas. Esto puede evitar exigir una cota relativa
uniforme falsa; no entrega automáticamente la cota pesada restante.
