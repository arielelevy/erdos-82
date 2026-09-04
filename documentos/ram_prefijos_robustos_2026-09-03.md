# El atajo por prefijos robustos: la versión uniforme es falsa; el cuello está en la última extensión

> **Qué es esto (03/09).** Después de probar la masa media del ensemble
> (`lema_masa_admisible_2026-09-03.md`), intenté usarla para evitar toda la vara: construir
> directamente un core compatible, eligiendo en cada paso una fila dentro de una familia de
> patrones cuya masa supere la energía de (H∞). Resultado: el umbral `c<2/3` aparece exacto,
> pero el lema uniforme de prefijos que haría funcionar el greedy es **FALSO**. El residuo
> correcto es un lema de **orden/pruning ponderado por completaciones**, no una cota para todo
> prefijo.
>
> Script: `codigo/ram_prefijos_regulares.py`. Completabilidad exacta por f-factor: DP +
> Erdős–Gallai para el control regular; CP-SAT para el predicado literal compatible de (RAM).
> Todos los criterios se fijaron en el docstring antes de correr.

## 1. Por qué el atajo habría cerrado — **Cuenta**

Para un prefijo `S`, sea `𝒜(S)` la familia de patrones del próximo vértice que mantienen
alguna completación compatible. Parseval bajo (H∞) da

```
N_S(𝒜) ≥ m μ(𝒜) − m√(μ(𝒜)e(S)) − O(k),
e(S) ≤ 2^{|S|}m^{−1+2η}.
```

Luego `N_S(𝒜)>0` en cuanto `μ(𝒜)>e(S)(1+o(1))`. Si existiera un árbol de prefijos con
`μ(𝒜) ≥ 2^{−k/2-o(k)}`, en el último nivel tendríamos

```
2^{−k/2}  ≫  2^k/m    ⟺    3k/2 < log₂m    ⟺    c<2/3.
```

Eso construiría directamente un core compatible de tamaño `k=c log₂m`; por el mecanismo
del par `(a,b)`, daría el regular buscado en la clase (H∞), sin usar la vara. La coincidencia
con el umbral del Lema Agregado no es casual: es la misma CS, leída como existencia.

## 2. Control: regularidad directa — **Refutado, como debía**

Para grafos `d`-regulares sobre `k=10,12`, mezclados por 2-switches, se calculó exactamente
la masa de patrones que permiten completar cada prefijo a un `d`-regular. En `6/6` órdenes,
el último paso fue singleton:

```
k=10: μ=1/2^9,  −log₂μ/k=0,900;
k=12: μ=1/2^11, −log₂μ/k=0,917.
```

El patrón real siempre fue completable (control `P3`, 66/66 niveles). Esto certifica la
barrera conocida: imponer regularidad exacta directamente vuelve al umbral `c<1/2`.

## 3. Objeto de (RAM): la ventana evita el singleton, pero no para todo prefijo — **Medido; versión uniforme refutada**

Se construyeron configuraciones compatibles exactas: `k=2q+1`, `F∪{a}` `q`-regular y
`deg_F(b)=q`; el predicado `compat_slice` acepta `(p_a,p_b)=(0,0)`. Para un orden aleatorio
de `F`, CP-SAT contó TODOS los patrones del próximo vértice que admiten alguna completación
compatible:

```
k=7, seed 1: último 20/256, tasa 0,525 por k
k=7, seed 2: último  2/256, tasa 1,000 por k    ← refuta uniformidad
k=9, seed 1: último 20/1024, tasa 0,631
k=9, seed 2: último 20/1024, tasa 0,631
```

En las cuatro corridas el peor nivel fue el último y el patrón real perteneció a la familia
en todos los niveles. Pero `2/256` viola incluso la barra finita floja `2^{-0,75k}`. Por tanto:

> **Falso:** «todo prefijo extendible de la familia compatible tiene masa de extensión
> `≥2^{-k/2-o(k)}`».

Esto no contradice el lema de masa: aquél es un promedio sobre subcores admisibles; acá se
pidió un mínimo sobre prefijos. Es exactamente el error de cuantificador que el gate había
marcado.

## 4. La estructura que sobrevive — **Probado (promedio final) / Abierto (pruning)**

Para un core compatible final, si `L/H` son sus vértices bajos/altos, al borrar `x` el
número de coordenadas libres es

```
n₀(x) = |L∖(N(x)∪{x})| + |H∩N(x)|.
```

Sumando sobre `x` y usando `deg_F(u)+A_au+A_bu=q` en `L`, `q+1` en `H`, se obtiene
`Σ_x n₀(x)=k²/2+O(k)` en la franja central. En particular **todo core tiene algún vértice
de borrado con `n₀(x)≥k/2−O(1)`**, aunque un orden arbitrario pueda terminar en `n₀=O(1)`
(la fila `2/256`). Para ese borrado bueno, la familia final tiene masa
`2^{-k/2-o(k)}` por el binomial central.

⟹ El enunciado mínimo que podría dar el atajo es:

> **(ROB-PATH).** La familia compatible admite un orden de eliminación tal que, en cada
> prefijo, la masa de los patrones que conducen a algún prefijo superviviente es
> `≥2^{-k/2-o(k)}`.

La última etapa de (ROB-PATH) está probada por la identidad anterior. Los datos muestran que
las etapas anteriores tienen mucha más masa, pero eso es sólo `4×(k−1)` puntos. Probar
(ROB-PATH) exige podar el árbol con el número de completaciones como peso; es una forma más
constructiva de la iteración MW, no un reemplazo gratuito. **Etiqueta: Abierto.**

### 4.1 El mal caso `2/256` se repara eligiendo el orden — **Medido exacto**

Para no confundir el fallo de un orden con el de (ROB-PATH), se calcularon por CP-SAT las
masas de soporte para los `2^7` subconjuntos del core malo (`k=7`, seed 2) y después se hizo
DP exacta sobre el retículo de subconjuntos, maximizando el mínimo a lo largo del orden. El
orden óptimo encontrado fue

```
[0,1,2,4,3,6,5]
```

y su cuello fue

```
20/256 = 0,078125,   −log₂(20/256)/7 = 0,5254,
```

contra `2/256` y tasa `1,0000` en el orden aleatorio. Las masas por nivel fueron
`1,1,1,1,1,73/128,20/256`. Así, el único testigo que refutaba la versión uniforme **no
refuta (ROB-PATH)**: el orden adaptativo recupera exactamente el nivel de la seed 1.

Esto es evidencia a favor, no prueba asintótica. La DP optimiza órdenes de una hoja final
fija; todavía no controla de manera uniforme la poda cuando la fila elegida cambia la
completación futura.

## 5. Veredicto para (RAM)

```
masa media del ensemble                         PROBADA (nota separada)
greedy sobre todo prefijo                       REFUTADO
último borrado robusto elegido dentro del core  PROBADO
orden óptimo del único mal caso k=7             MEDIDO EXACTO; repara 2/256 → 20/256
(ROB-PATH), orden robusto completo              ABIERTO = iteración/pruning MW
vara / T2                                       sin cambio de etiqueta
```

La corrida fue útil: eliminó la versión demasiado fuerte y fijó el cuantificador correcto.
El próximo ataque debe ponderar cada prefijo por su número de completaciones (medida de
Doob/MW); volver a pedir un mínimo uniforme repetiría el error `2/256`.
