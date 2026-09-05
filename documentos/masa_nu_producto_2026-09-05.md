# RAM: referencia producto para la masa pesada de celdas

**Autor: Codex. Estado: Cuenta y Medido; argumento de límite candidato,
sin gate independiente. No cambia la etiqueta de RAM.**

## Protocolo previo

Se continúa el término `E_nu[(s_c^P)^2]` del telescopio absoluto, no el
supremum sobre celdas. Para un prefijo producto C de tamaño w se propone
como referencia de los hosts aleatorios grandes, a k fijo,

```
L_prod = E_P[chi_w(C)^2] / E_P[M_w(C)^2].
```

No es el cuadrado de la paridad media del ensemble. El peso de C es
`P(C) M_w(C)^2`. La masa determinista de referencia es
`E_P[M_w(C)^2 1{|chi_w|=M_w>0}]/E_P[M_w(C)^2]`.

**Criterios antes de medir:**

- DP con dos colores (vértices de C y vértices agregados) para conservar
  el signo del alto-set sobre C. Control literal independiente a k=5,
  w=1,2,3,4, sobre los `2^20` patrones completos. Diferencia máxima
  admitida: `1e-11`, tanto en masa como en signo, prefijo por prefijo.
- Cualquier falla corta la lectura de la serie. No se modifica el
  instrumento anterior del telescopio.
- Serie exploratoria k=4,5,6,8 con w central: imprimir L_prod, masa
  determinista y tasa `L_prod^(1/(2(k-w)))`. A estos tamaños no se
  deduce una cota asintótica ni se certifican hosts en clase.
- Si la tasa supera 0,947, se registra como falla finita del umbral de
  referencia; no como refutación asintótica de la vara.

Instrumento: `codigo/masa_nu_producto.jl`. Reusa sólo el kernel sin
colores previamente validado para la ley inicial; el backward con
colores se escribe por separado y se contrasta con grafos etiquetados.

## 1. Qué promedio corresponde al host aleatorio grande

Fijar k, w, la rebanada y `p=1/2`, y tomar un host aleatorio con n
vértices elegibles y dos anclas. El bit entre las anclas no se usa.
Sea `r=k-w`, `B=binom(n-w,r)`, `Z_C=den_C/B` y `Y_C=T_C/B`.
Definir

```
D_n = avg_C Z_C^2,
N_n = avg_C (s_C^P)^2 Z_C^2,
D = E_P M_w(C)^2 > 0,
N = E_P chi_w(C)^2.
```

**Cuenta:** `E_nu[(s^P)^2]=N_n/D_n` siempre que `D_n>0`.
Para dos extensiones R1,R2 de C que son disjuntas entre sí, los eventos
de compatibilidad son independientes condicionado al grafo anclado C.
Por eso sus contribuciones esperadas son exactamente D y N. Las aristas
entre R1 y R2 no intervienen en ninguno de los eventos.

Si `epsilon_n` es la probabilidad de que dos r-subconjuntos uniformes
de un universo de tamaño n-w se intersecten, entonces

```
epsilon_n = 1 - binom(n-w-r,r)/binom(n-w,r) <= r^2/(n-w),
|E D_n-D| <= epsilon_n,
|E N_n-N| <= epsilon_n.                                  (EX)
```

La convención es `binom(a,r)=0` para `0<=a<r`; la fórmula se usa
con `n-w>=r`. La cota por unión vale en todo ese rango. Los kernels
están entre cero y uno, incluidas las celdas sin completación.

**Argumento candidato de concentración, sin gate:** cada sumando del
doble promedio depende de a lo sumo `h=2k-w` vértices elegibles. Dos
sumandos con soportes disjuntos usan bits independientes, aunque
compartan los nombres de las anclas. Para dos índices sorteados de
forma independiente, la probabilidad de intersección de sus soportes
es como máximo `h^2/n` por simetría y unión. Expandir la varianza da

```
Var(D_n) <= h^2/n,    Var(N_n) <= h^2/n.                  (VC)
```

En particular, a k fijo, `N_n/D_n -> N/D` en probabilidad, y
`P(D_n=0)->0`. También `avg_C Y_C^2 / D_n -> N/D`: el kernel
del numerador ahora está en [-1,1], su esperanza sobre extensiones
disjuntas sigue siendo N y su varianza se acota por `2h^2/n`.

**Límite práctico explícito:** si `epsilon_n <= tD/2`, `0<t<1`,
Chebyshev y unión dan probabilidad al menos
`1-8h^2/(n t^2 D^2)` de que

```
|N_n/D_n - N/D| <= 2t/(1-t).
```

Esto NO entrega el régimen `k=c log n`: aparece `D^-2` y todavía no
hay una cota útil para ese costo en dicho régimen. El argumento fija
la referencia correcta; no paga el transporte desde (H2)/(Hinf).
Reusa la independencia de extensiones disjuntas de `vara_1r_tipico`
y el objeto de solapamiento de `vara_n3_decorrelacion`; no los presenta
como lemas nuevos.

## 2. Instrumento y medición exacta de la referencia

El forward mantiene el histograma de déficits de los vértices de C.
El backward conserva dos histogramas: marcados (C) y no marcados (R).
Al llegar al terminal el signo es `(-1)^(marcados con deficit 0)`.
Se calculan M y chi, antes de elevarlos al cuadrado. Los prefijos
imposibles tienen masa cero; no se cambia la medida por condicionarlos.

**Medido:** los 16.932 prefijos literales de k=5, w=1,2,3,4
coinciden con el DP en masa y signo, con diferencia flotante cero.
El cociente agregado se contrasta además con sumas de cuadrados
de conteos enteros (BigInt). Log:
`codigo/resultados_funsearch/masa_nu_producto_2026-09-05.log`.

| k | (q,pa,pb) | w | L_prod | masa determinista | tasa |
|---|---|---|---|---|---|
| 4 | (1,0,1) | 2 | 0,172413793 | 0,137931034 | 0,644381408 |
| 5 | (2,1,1) | 2 | 0,100914443 | 0,002094143 | 0,682326472 |
| 6 | (3,0,1) | 3 | 0,060326262 | 0,000007807 | 0,626254803 |
| 8 | (3,0,1) | 4 | 0,020666667 | 0,000000218 | 0,615756215 |

La tasa es `L_prod^(1/(2r))`, para compararla con 0,947, sin afirmar
la desigualdad de colas de A3. En k=5,w=2 el valor exacto es
`4337/42977`. En k=5,w=4, `L_prod=1` y toda la masa es determinista:
el umbral finito falla. Esto se conserva como control y no se elimina
de la tabla literal del log.

El cuadrado de la media global del ensemble es CERO en las tres filas
k=4,6,8; el término pesado sigue siendo positivo. Reemplazar uno por
otro borraría precisamente el término que el telescopio dejó abierto.

## 3. Siguiente paso delimitado

**Abierto:** controlar el cociente N/D, y su versión host pesada,
uniformemente en la franja media con k creciendo. El DP de dos colores
da ahora un instrumento para ese cociente exacto; el DP sin colores
no conserva la información necesaria para chi.

La disminución de la masa determinista en estos pocos tamaños es
**Medido**, no una ley exponencial probada. No se produjo un host
certificado en clase ni se acotó zeta. El telescopio absoluto sigue
siendo la ruta y sus dos antecedentes siguen abiertos.
