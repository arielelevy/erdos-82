# MAPA — secciones 4bis a 4septies (archivadas el 2026-08-08)

> Registro de las sesiones 2026-08-04 → 2026-08-06, movido acá para reducir
> el contexto que se carga en cada request. **No es histórico muerto**: lo
> vigente de estas secciones está resumido en `MAPA.md` §4bis–4septies
> (bloque puntero) y en `documentos/sintesis_RAM_2026-08-08.md`.

---

## 4bis. Retomable — **Ruta B: la curva de compromiso `c_t`**

Lo nuevo que cambia la lectura: (a) el minimizador de `F` **tiene que ser Ramsey**; (b) nuestros
datos de **spread acotado** dan `F/n ≈ 0.33–0.50`, **plano en n** — señal de que el spread
acotado fuerza `F` **lineal**; (c) `min F/n` en spread acotado está muy por encima del piso de
Ramsey (F de 4–9 contra piso 3–5), o sea que esa señal **no** está saturada, a diferencia de
todo lo demás que medimos.

Eso habilita una ruta que **no usa nada del andamiaje modular**:

```
(B1)  Todo grafo tiene un inducido "casi regular" grande.        ← Alon–Krivelevich–Sudakov 2008
(B2)  Un grafo casi regular tiene F ≥ (su orden)^c.              ← nuestra conjetura, con datos
      ────────────────────────────────────────────────
      f(n) ≥ (tamaño de B1)^c
```

- **(B1) es un teorema publicado.** AKS, *Large nearly regular induced subgraphs*, SIAM J.
  Discrete Math. 22 (2008), arXiv:0710.2106. Definen `f(n,c)` = mayor `f` tal que todo grafo de
  orden `n` tiene un inducido de orden `≥ f` con `Δ ≤ c·δ`. **Hay que extraer la forma
  cuantitativa exacta** (tamaño alcanzable en función de `c`): es el número que decide la ruta.
- **(B2) tiene dos versiones y la diferencia importa**: spread **aditivo** (`Δ−δ ≤ t`) es donde
  medimos `F/n ≈ 0.4` lineal; AKS da spread **multiplicativo** (`Δ ≤ cδ`), que sobre grado `δ`
  permite spread aditivo `≈ (c−1)δ`, mucho mayor. En el régimen multiplicativo un grafo
  pseudoaleatorio casi regular tiene `F ≈ m^{2/3}` (KSSS), no lineal — así que la forma correcta
  de (B2) es **polinomial, no lineal**.
- Con `c = 2/3` y (B1) de tamaño `Ω(√n)` saldría `f ≥ n^{1/3}`: **#82 resuelto.**
- Lo que hay que medir para saber si la ruta cierra: la **curva de compromiso** `c_t` contra `t`,
  o sea cuánto cae `min F` cuando se relaja el spread. Datos actuales: `c_t` = 0.50 (t=1), 0.42
  (t=2), 0.44 (t=3), 0.375 (t=4) — cae **lentísimo**, y tiene que llegar hasta `n^{-1/2}` cuando
  `t` se vuelve libre (Dyson–McKay). **Dónde se cae esa curva es la pregunta cuantitativa del
  proyecto.** La máquina para medirla ya existe (`cstar_search.py --spread t`, `exact_F_fast.py`).

**Por qué esto es mejor terreno que la ruta A**: la pieza dura (B1) ya está probada por otros, la
pieza restante (B2) es sobre una clase con muchísima estructura (casi regular), la señal medida
no está saturada, y no hay ninguna hipótesis condicional tipo densidad modular en el camino.

---

## 4ter. Spread 1: exactitud de `⌊m/2⌋` hasta `m=28`, mecanismo, y refutación en 32 y 36

`spread1_certified.py`, `F` exacto **certificado**, barriendo `d` hasta el tope que permite la
reducción por complemento (`d+1 ≤ (m−1)/2`, o sea incluyendo el régimen denso, que es el duro):

```
m=20 → min F = 10 = ⌊m/2⌋      m=24 → 12 = ⌊m/2⌋      m=28 → 14 = ⌊m/2⌋
       (en m=28: m^{2/3} = 9.2 y 2log₂m = 9.6, muy por debajo de 14)
```

El mínimo se sienta **exactamente** en `⌊m/2⌋` en tres valores de `m`. La predicción de que caería
a `m^{2/3}` (por analogía con grafos pseudoaleatorios) era **equivocada**: el spread aditivo 1 no
se comporta como `G(n,½)`, porque condicionar a spread 1 es un condicionamiento enorme.

**Mecanismo, extraído de los testigos** (`spread1_mechanism.py`):

```
m=20  d=6   grado del testigo d'=3    t/d = 0.50
m=24  d=8   d'=4                      t/d = 0.50
m=28  d=10  d'=5                      t/d = 0.50
```

En los tres, `|S| = m/2` y `d' = d/2` **exacto**. Y la condición equivalente es que cada
superviviente conserve la mitad de su vecindad: para `v ∈ A` (grado `d`) hace falta
`|N(v) ∩ S| = d/2`, y para `v ∈ B` (grado `d+1`) hace falta `⌊(d+1)/2⌋ = d/2`. Los dos coinciden
cuando `d` es par, y de ahí sale la regularidad. Luego el enunciado a probar **no es sobre
subgrafos regulares**:

> **(H)** Todo grafo tiene un conjunto `S` con `|S| ≥ m/2` y `deg_S(v) = ⌊deg(v)/2⌋` para todo
> `v ∈ S`.

Es un problema de **grados prescriptos** — la misma familia que Gallai (paridad prescripta) y
Ferber–Krivelevich (todos impares), que este proyecto ya estudió a fondo, apuntada ahora a un
objetivo nuevo. Un conjunto aleatorio de tamaño `m/2` acierta cada grado **en esperanza**; el
teorema sería que las fluctuaciones `O(√d)` se corrigen todas a la vez.

⚠ **Por dónde NO va**: `t/d = 0.50` significa que el testigo borra la mitad de la vecindad de cada
superviviente. Ningún argumento local, greedy o de absorción produce eso (ya estaba anotado como
límite para la rama mod 4, y acá reaparece idéntico). Necesita álgebra o conteo global.

### Barrido completo de spread 1 (cerrado)

`spread1_certified.py`, 125 instancias, 5 valores de `d` por `m` hasta el tope del complemento:

```
m=20:  25/25 certificadas    min F cert = 10 = ⌊m/2⌋
m=24:  25/25                 min F cert = 12 = ⌊m/2⌋
m=28:  25/25                 min F cert = 14 = ⌊m/2⌋
m=32:  10/25                 min F cert = 17 > 16     pero cota inferior mínima = 14
m=36:   6/25                 min F cert = 20 > 18     pero cota inferior mínima = 14
                          violaciones certificadas de F ≥ ⌊m/2⌋:  0
```

Donde se certifica, el mínimo se sienta **exactamente** en `⌊m/2⌋`. Lo no certificado es
exactamente el régimen denso de `m = 32, 36`, y ahí las cotas inferiores bajan a 14, por debajo de
`⌊m/2⌋`. **La pregunta abierta es si el `O(1)` es constante o se abre con `m`**, y se decide con
una sola pregunta al solver, no con `F` exacto:

> ¿existe un inducido regular de tamaño `≥ ⌊m/2⌋`? Infactibilidad certificada ahí **refuta**.

Es un nivel de la escalera en vez de toda la escalera. `refute_half.py`.

### (H) refutada por exactamente 1, y el enunciado corregido

`half_degree_set.py`, ILP exacto con verificación a mano, seis familias:

```
G(m,1/2)  0.500   G(m,1/4)  0.500   G(m,3/4)  0.500   spread1 denso  0.500
spread1 medio 0.500   Dyson-McKay  0.500/0.542   cliques distintas  0.625
                    una sola caída: G(28,1/2) con |S| = 13 < 14, certificado
```

`|S|/m = 0.500` **exacto** en casi toda instancia de seis familias distintas. Luego (H) con el
`m/2` estricto es **falsa**, y el enunciado correcto es

> **(H′)** Todo grafo tiene `S` con `|S| ≥ m/2 − O(1)` y `deg_S(v) = ⌊deg(v)/2⌋` para todo `v ∈ S`.

**Y hay una razón estructural de por qué aparece `m/2` y no `m^{2/3}`**: para `S` aleatorio de
tamaño `m/2`, `⌊d_v/2⌋` es exactamente **la media** de `deg_S(v)`. El objetivo está en el centro de
la distribución, no en la cola — a diferencia de la regularidad exacta en un grafo cualquiera, que
es un evento de cola y de ahí sale `m^{2/3}`. El complemento cumple la versión con techo:
`deg_{V∖S}(v) = d_v − ⌊d_v/2⌋ = ⌈d_v/2⌉`.

**Por qué importa**: hoy la mejor cota inferior de `F` para **cualquier** clase natural sigue
siendo `Ω(log n)` de Ramsey. Probar (H) daría la primera cota **superlogarítmica** para una clase
natural, y sería un resultado propio, independiente de #82.

## 4quater. Mejorar la constante de Dyson–McKay: dónde hay y dónde no hay margen

Con el funcional reingenierizado se puede ver qué parte de su prueba es ajustada.

**Cambiar la distribución de los `a_i` NO sirve** *(verificado)*. En su Lema 2.3 la uniformidad
entra sólo como densidad `(1−2α)^{-k}` sobre el cubo; para una densidad general `ρ` el mismo
argumento da `M^{k−1}·k^{1/2}·(π/β)^{(k−1)/2}` con `M = sup ρ`. Como la uniforme **minimiza**
`sup ρ` para un soporte dado, **la uniforme es óptima dentro de su método**, y la optimización de
`α` que ellos hacen numéricamente ya agota el grado de libertad.

Y la mejora "obvia" es peor: concentrar `a_i` en dos puntos `{α, 1−α}` triplica la varianza
`Σ(z_i−z̄)²`, pero el `s²` que importa es el del `k`-subconjunto **elegido**, y con dos puntos un
`k`-conjunto puede caer entero dentro de un bloque, donde `s² = 0` y el bound no decae. Peor: cada
bloque es `G(m/2, α)` homogéneo, que por Krivelevich–Sudakov–Wormald tiene regulares inducidos de
tamaño `(m/2)^{2/3} ≫ √m`. **La uniformidad hace trabajo real**: garantiza que *todo* `k`-conjunto
tenga valores desparramados.

**Dónde sí hay margen**: el paso lossy es el **cubrimiento** del Lema 2.3, donde acotan `T(Q)` por
`ℝ^{k−1} × [−½(1−2α)k^{1/2}, ½(1−2α)k^{1/2}]`. Cuantificar esa pérdida es una cuenta concreta y
cualquier ganancia mejora la mejor cota superior conocida de `f(n)`.

## 4quinquies. `N_{≥7} ≥ 31`: la formulación que lo vuelve tratable

Los testigos existen y son públicos: **`regsub_ge7.29some.g6.gz`** en
`users.cecs.anu.edu.au/~bdm/data/ramsey.html` — 10⁶ grafos de orden 29 sin inducido regular de
orden `≥ 7` (muestra, no conjunto completo). También `regsub_ge6.20some.g6.gz` y
`regsub_ge5.16.g6` (completo, 954 grafos).

Extender a orden 30 se reduce a un **SAT sobre 29 variables**, y ésta es la clave que lo vuelve
tratable. Si `G` ya no tiene inducido regular de orden `≥ 7`, todo inducido regular de orden `≥ 7`
de `G+v` **contiene a `v`**. Sea `N ⊆ V(G)` la vecindad del vértice nuevo, `S ∋ v` regular de
grado `d`, y `T = S∖{v}` con `|T| ≥ 6`. Las condiciones son

```
deg_T(u) + [u ∈ N] = d   para todo u ∈ T,        |N ∩ T| = d
```

Luego `T` es **peligroso** sólo si sus grados inducidos toman a lo sumo dos valores consecutivos
`{d−1, d}` — o sea si `G[T]` tiene **spread ≤ 1**, lo mismo que aparece en §4ter — y en ese caso
la única `N` que rompe es la que cumple `N ∩ T = {u ∈ T : deg_T(u) = d−1}`, con la restricción
adicional de que ese conjunto tenga exactamente `d` elementos. Cada `T` peligroso aporda entonces
**una sola cláusula** "`N ∩ T ≠ D_T`", trivial de satisfacer aislada. El problema es si todas se
satisfacen a la vez.

Consecuencia práctica: hay que enumerar los `T` con spread inducido `≤ 1`, que el filtro reduce
drásticamente, y resolver el SAT. No hace falta ILP por candidato.

### Resultado: la extensión por un vértice está muerta, y por conteo

`extend_rge7_n30.py`. Las cláusulas de `|T| = 6` son ~4900 por grafo (rango observado
**4736–4937**, muy concentrado) y sólo matan los regulares de orden **exactamente 7**; las de orden
`≥ 8` se agregan **perezosamente** (CEGAR): se resuelve el SAT, se certifica con el ILP forzando el
vértice nuevo dentro, y el testigo se convierte en cláusula. Con `pysat` la decisión es **exacta**,
así que un `UNSAT` es demostración y no búsqueda fallida.

```
66 testigos de orden 29 procesados  ->  66 UNSAT
    típicamente tras 5-10 cláusulas perezosas (testigos de orden 8, 9, 10, 11)
```

Y no es mala suerte, es conteo. Cada cláusula prohíbe una fracción `2^{-|T|} = 1/64` de las `2^29`
vecindades, así que el número esperado de `N` sobrevivientes es

```
2^29 · (1 − 1/64)^4900  ≈  e^{20.1 − 76.6}  ≈  10^{-25}
```

Para tener chance harían falta **≤ 1277** cláusulas contra las 4736–4937 medidas. **⟹ probar más
testigos de la muestra no sirve: la extensión por un vértice es imposible por densidad de
restricciones, y la evidencia apunta a `N_{≥7} = 30` exacto.**

Bug propio que vale registrar, porque el CEGAR lo delató: la enumeración de `|T|=6` omitía el caso
`K₆ → K₇`. Cuando los grados de `T` son todos iguales a `g` hay **dos** candidatos de `d`, no uno:
`d = g` (que exige `g = 0`) y `d = g+1` (que exige `|T| = g+1`). Con el arreglo, `d ∈ {0,2,4,6}`
para `|T|=6`, que es exactamente el hecho de que un regular de orden 7 tiene grado par.

## 4sexies. ★ Las nueve ramas evaluadas el 2026-08-05, con veredicto

### Rama 1 ★★ — La regularidad es UNA ecuación (**verificada**)

`G[S]` regular parece `|S|−1` ecuaciones. No lo es. Con

```
Q(S) = |S|·Σ_{v∈S} deg_S(v)²  −  (Σ_{v∈S} deg_S(v))²  =  |S|²·Var(deg_S)  ≥ 0
```

por Cauchy–Schwarz, con igualdad **si y sólo si** todos los grados inducidos coinciden. Luego

```
F(G) = max{ |S| : Q(S) = 0 },        Q un cuártico explícito y NO NEGATIVO en variables 0/1
```

y en forma matricial, con `A_S` la submatriz principal y `P` la proyección ortogonal a `1`:
`Q(S)/|S| = ‖P·A_S·1‖²`, o sea

> **`F(G)` = el mayor orden de una submatriz principal de `A` que tiene al vector de unos como
> autovector.** Equivalentemente: `(A − rI)·1_S` está soportado **fuera** de `supp(1_S)`.

**Verificado exhaustivamente**: 180 grafos de orden 7–9 en tres densidades, **53.580 subconjuntos**,
0 fallas en `Q(S) = 0 ⟺ G[S] regular`, y `max{|S| : Q(S)=0} = F(G)` en **180/180**.

**Por qué cambia la arquitectura**: mi objeción #2 a KSSS era "la codimensión es `s−1`, ellos
manejan 1". Con `Q` la **representación** es de codimensión 1 y las herramientas para
anticoncentración de un polinomio de grado fijo (Carbery–Wright, Kwan–Sauermann) aplican — `Q`
tiene grado 4. ⚠ Lo que **sobrevive** de la objeción, y es más fino: `Q ≥ 0`, así que `Q = 0` es el
**mínimo**, un punto de frontera, y la anticoncentración no dice nada en la frontera. El problema
pasa de existencia combinatoria a **optimización**: `min_{|S|=s} Var(deg_S) = 0`.

### Rama 5 — El método del círculo: **CERRADA, y con razón** (corregido 2026-08-05)

> ⚠ **Primero la escribí como "la más prometedora". Hice la derivación en detalle y no cierra.**
> La identidad de producto de abajo, integrada contra el carácter, cuenta los `S` tales que **TODO**
> `v ∈ V` tiene `r` vecinos en `S`, no sólo los de `S`. La regularidad inducida restringe la
> condición a `v ∈ S`, el exponente queda `Σ_{v∈S}θ_v(deg_S(v) − r)`, y el factor `x_v` acopla la
> suma y **rompe el producto**. No hay escapatoria: sustituyendo `y = θ⊙1_S` la identidad se vuelve
> `∏_{v∈S}1[(A1_S)_v = r]`, circular. El salvataje es válido y **vacío**: como
> `{S : todo v∈V tiene r vecinos en S} ⊆ {S : G[S] regular}`, el producto acota `F` por abajo, pero
> por el mayor "código perfecto", cuya probabilidad en `G(n,½)` es `≈ s^{-n/2}`.
> **⟹ La pieza faltante NO es la cancelación en arcos menores**: esa cantidad gobierna un problema
> de conteo distinto y vacuo. Lo que bloquea es la autorreferencia. Ver el patrón, abajo.

Con `1[deg_S(v) = r] = ∫₀¹ e^{2πiθ(deg−r)}dθ`, el conteo es una integral oscilatoria en `n` fases:

```
#{S : G[S] es r-regular} = ∫_{[0,1)^n} ∏_v ( 1 + z·e^{2πi Σ_u A_vu θ_u} ) · e^{−2πi r Σθ} dθ
```

No es analogía: **es la maquinaria con la que McKay–Wormald enumeran grafos regulares**, y es el
hogar clásico del TLC local multivariado que falta. La pieza faltante tiene nombre técnico:
**cancelación en los arcos menores** para la acción de `A` sobre el toro. Dos anclas concretas:

- la dicotomía RLCD de KSSS **es** el análisis de arcos menores del caso escalar; falta la misma
  dicotomía sobre los **vectores de vecindad** (filas de `A`), no sobre la secuencia de grados;
- nuestra identidad de Fourier conjunta sobre `Z₄^V` es **la discretización gruesa de esta
  integral**, y lo que la mató fue que el error dominaba — o sea que **ya está medido que los arcos
  menores no cancelan a resolución 4**. El círculo completo tiene mucho más margen.

### ★ El patrón, que es lo que quedó de valor de la Rama 5

Tres maquinarias independientes se detienen **en el mismo lugar**:

| maquinaria | qué la detiene |
|---|---|
| método del círculo (McKay–Wormald) | el factor `x_v` rompe el producto sobre vértices |
| Chevalley–Warning (Alon–Friedland–Kalai) | el factor `x_v` sube el grado a 2: `n` ecuaciones de grado 2 contra `Σ deg < n`, falla por **factor 2 exacto** |
| Fourier conjunta sobre `Z₄^V` | el factor `x_v` genera el término de acarreo cuadrático |

En los tres la condición se aplica **sólo a los vértices elegidos**, y esa autorreferencia es lo que
sube el grado, rompe el producto y crea el acarreo. Es un enunciado más filoso que "el output no
coincide", y explica por qué el análogo **no inducido** sí es teorema (Alon–Friedland–Kalai: grado
promedio `> 4p−2` ⟹ subgrafo `p`-regular): ahí la condición es **lineal** en las variables de arista,
que es exactamente la razón por la que el producto factoriza.

### Rama 9 ★ (nueva) — Motzkin–Straus: existencia por **alcanzarse un óptimo**, no por conteo

Para el programa cuadrático estándar `max{ xᵗAx : x ∈ Δ }` sobre el simplex, la condición de KKT en
un punto crítico es exactamente

```
(Ax)_v = λ   para todo v ∈ supp(x),        (Ax)_v ≤ λ   para v ∉ supp(x)
```

y si `x = 1_S/|S|` entonces `(Ax)_v = deg_S(v)/|S|`, luego **la condición KKT sobre el soporte ES la
regularidad inducida de `G[S]`**, más una desigualdad hacia afuera. Motzkin–Straus es el caso del
máximo global, cuyo soporte es una clique y da `ω(G)`; los máximos **locales** y los puntos KKT
"espurios" son los que corresponden a los demás conjuntos regulares (literatura de programa
cuadrático estándar: Bomze, Pelillo–Torsello).

**Por qué no es una rama más**: deriva existencia de que **un máximo se alcanza**, no de un conteo.
Por lo tanto **evade la barrera de formas del Teorema 5.1**, que sólo capa a los argumentos que
exhiben una forma o cuentan sobre una familia. Es el único mecanismo que se me ocurrió que la evade.

⚠ Su límite, dicho de entrada: KKT da `Σ_u A_{vu}x_u = λ` con `x` **no necesariamente uniforme** en
su soporte, o sea un conjunto regular **fraccionario**. La versión fraccionaria **siempre existe**
(el máximo se alcanza), así que toda la dificultad queda concentrada en la **integralidad**:
redondear un autovector local no negativo a uno 0/1. Eso es consistente con todo lo demás y localiza
el problema en un punto único.

### Rama 3 — Weisfeiler–Leman / particiones equitativas: **MUERTA por medición**

Si las clases del refinamiento de grados son `C_1..C_k` con `b_{ij}` vecinos, entonces
`U = ∪_{j∈J}C_j` es regular ⟺ `Σ_{j∈J}b_{ij}` es constante en `i ∈ J`: un sistema de tamaño `k`,
no `n`. Medido sobre nuestros minimizadores **certificados**:

```
caso                        F    clases WL
spread1 m=28 (F ≤ 14)      14       28
spread1 m=32 (F ≤ 14)      14       32
spread1 m=36 (F ≤ 14)      14       36
libre n=24 (F = 9)          9       24
libre n=28 (F = 10)        10       28
libre n=32 (F = 11)        11       32
```

**El refinamiento es totalmente discreto (`k = m`) en los seis casos.** La reducción a nivel de
clases es vacía exactamente sobre las instancias duras. Rama cerrada.

### Rama 6 — Entrelazado espectral: débil

Si hay un inducido `r`-regular, Cauchy da `λ₁(A) ≥ r`. Medido: `λ₁ ∈ [10.08, 15.65]` y
`λ_min ∈ [−5.69, −4.66]` en los mismos seis casos, contra `F ∈ [9, 14]` con grados de testigo
chicos. La condición no restringe nada. Queda sin probar la teoría de **star sets / star
complements**, que es la maquinaria real para inducidos con espectro prescripto.

### Rama 2 — Método polinomial: por qué se detiene, con precisión

Hay un teorema exactamente de este sabor: **Alon–Friedland–Kalai**, todo grafo con grado promedio
`> 4p−2` (`p` primo) tiene un subgrafo `p`-regular, vía Chevalley–Warning y el teorema de Olson.
Es el análogo **no inducido**, y funciona porque la condición es *lineal* en las variables de
arista. El caso inducido pide `Σ_u A_{vu}x_u x_v = d·x_v` — grado 2 por la autorreferencia — o sea
`n` ecuaciones de grado 2, y Chevalley–Warning necesita `Σ deg_i < n`. **Falla por un factor 2
exacto.** Y mod 2 la Rama 1 se vuelve vacía: `Q ≡ |S|·W₂` y `W₂ ≡ Σdeg = 2e ≡ 0`. Pregunta abierta:
¿hay un anillo, o una combinación lineal de las `n` ecuaciones, donde el conteo de grados cierre?

### Rama 7 — Minar los certificados duales: **sin hacer**

Nuestras refutaciones certificadas producen certificados de infactibilidad que nadie leyó. Leer el
del refutador de `m=32` diría *por qué* `F` es chico ahí, y así se encuentran construcciones. Es la
ruta empírica al lado alcanzable (la cota **superior**).

### Rama 8 — La dualidad de los `n^{2/3}`: **sin cerrar**

Bukh–Sudakov/JKLY dan que todo `C`-Ramsey tiene un inducido con `Ω(n^{2/3})` grados **distintos**;
KSW dan que `G(n,½)` tiene un regular inducido de tamaño `Θ(n^{2/3})`. **Mismo exponente**, y no es
coincidencia: los dos salen del mismo conteo de fluctuaciones `√`. Sugiere una dicotomía por orden
`t`: los inducidos de orden `t` tienen pocos grados distintos (⟹ clases grandes) o muchos (⟹
régimen Bukh–Sudakov), y los regímenes se cruzan en `t^{2/3}`.

### Descartadas de entrada, con razón

Cuerdas, física, TDA, graphons, teoría ergódica: el objeto es **entero y existencial**, y todas
esas herramientas pasan al continuo, que es donde la integralidad de los grados se pierde. Ya
estaba medido y registrado en el catálogo de 13.

## 4septies. ★★ Sesión 2026-08-06: (H″), la escalera de ventanas, la constante de DM, y CP-SAT

> ⚠⚠ **Enmienda 2026-08-07 (esta sección quedó superada — leer README §15).** Toda la
> familia H está **cerrada**: (H) y (H′) refutadas con certificado, (H″) falsa a escala,
> (H‴) **vacua** (`S = V` la satisface). Razón estructural: targets exactos contraen el
> spread pero chocan con paridad; targets con ventana evitan la paridad pero no contraen
> (punto fijo en spread ≈ 2). En su lugar el proyecto tiene ahora:
>
> - **El paper**: `f_graphon(n) = (√(2e)+o(1))√n`, dos cotas que se tocan, sin huecos de
>   arquitectura (`documentos/paper_type_based_formal_EN.md`).
> - **El programa T1+T2** hacia #82, con la dicotomía RLCD de Kwan–Sah–Sauermann–Sawhney
>   como tecnología existente (`documentos/programa_T1_T2_2026-08-07.md`).
> - **La reducción por retención** medida adversarialmente hasta `m = 44`
>   (`documentos/nota_reduccion_retencion_2026-08-07.md`,
>   `documentos/teorema_pendiente_2026-08-07.md`).

### (H) → (H′) → (H″): refutación con certificado y el enunciado que quedó vivo

- **(H′) con piso clavado `⌊d_v/2⌋` es FALSA**: instancia de `G(36,1/2)` (semilla 82,
  muestra 1) con `max|S| = 0` **certificado** — ni un conjunto no vacío. Culpable: el
  redondeo fijo en grados impares + la paridad de `2e(S) = Σt_v`. Explica la caída "por
  exactamente 1" de `G(28,1/2)`.
- **El enunciado vigente es (H″)**: `deg_S(v) ∈ {⌊d_v/2⌋, ⌈d_v/2⌉}` (redondeo libre), o en
  forma ±1: `|(Az)_v| ≤ 1` en el lado + (**discrepancia unilateral ≤ 1**). En la instancia
  refutadora da `|S| = 20 > 18 = m/2` certificado. Mejor blanco para partial coloring que
  la igualdad exacta.
- **Mediciones que fijan la forma del lema** (`beta_prescribed_scan`, `defect_size_tradeoff`,
  `edit_distance_absorption`, `dualidad_check`): β = 1/2 es **punto crítico** en todas las
  familias (holgura +0.10 → 0.00 → colapso); estante de defecto 0 en `m/2 ± 2` y `D*(t)`
  crece a la mitad de la tasa forzada; distancia de edición ≈ 1 por defecto (absorción
  viable); el mecanismo es **unilateral puro** (el complemento queda al azar). Borrador del
  lema con arquitectura A+B: `documentos/lema_medio_nucleo_borrador_2026-08-06.md`.

### La escalera de ventanas (rotación de targets, medida)

`target_rotation_scan` + `ventana_rotation_scan`: interpolando el target del centro a la
constante, la curva queda **plana mientras el target toma ≥ 2 valores** y colapsa sólo en
ventana 0 (regularidad exacta). A escala: `G(44,1/4)` tiene inducido de **ventana 1**
(grados en `{r, r+1}`) de tamaño `0.57m` **certificado**, mientras el target exacto muere.
⟹ toda la dureza de #82 está en el último escalón ventana 1 → ventana 0; los targets
enteros clavados miden fragilidad de paridad, no la escalera.

### La constante de Dyson–McKay: mejora numérica, teorema a un lema de distancia

`nota_DM_constante_lema22_2026-08-06.md`. (1) El cubrimiento del Lema 2.3 NO es el paso
flojo (pierde `1−O(1/√k)`) — corrige §4quater. (2) El margen está en el Lema 2.2: curvatura
por signo + **LP de transporte** sobre acoplamientos λ-regulares fraccionarios ⟹ cota
**uniforme sobre H** (sin estratificación ni switchings — el politopo fraccionario contiene
a todo `H` entero). (3) Cadena de DM pasa textual con `c₂ → c*_min(λ)`. (4) Peor-μ
(Dinkelbach + QP no convexo): **A ≈ 3.96 en α = 0.15** (el 3.76 del primer pase tenía un
perfil contaminado en los extremos; el límite degenerado es analítico y da la curvatura
ideal `1/(2λ(1−λ))`). Refinamiento en `α ∈ {0.08–0.13}` en curso — los factores interiores
de α = 0.08 vienen en 2.4–3.2. **Queda UNA pieza para teorema**: certificar el peor perfil
(discretización + Lipschitz, computer-assisted).

### Cerradas hoy, por medición

- **Rama 9b (simplex recortado `x ≤ 1/k`)**: el tope fuerza soporte pero el KKT en el techo
  es desigualdad — los maximizadores 0/1 no son regulares. No detecta `F`.
- **Rama 9c (flujo espectral `xᵀ(A−τI)x`)**: 6/6 instancias sin soportes regulares no
  triviales en el camino de bifurcaciones (sólo la clique del extremo MS). El redondeo de
  la Rama 9 no sale de esta homotopía.
- **IIS de los refutadores (Rama 7, hecha y leída)**: la obstrucción está **localizada**
  (en `m=32`, 16 vértices cargan los núcleos de casi todos los grados; en `m=36`, 15) pero
  es **estadísticamente invisible a primer orden**: sin enriquecimiento por clase de grado,
  densidad interna ≈ global, grados internos desparramados. Lo que la define es un patrón
  conjunto de vecindades — ningún atajo local para construcciones. Profundizar (vecindades
  comunes, posición espectral) queda con retornos decrecientes.

### Infraestructura y contexto

- **CP-SAT (OR-Tools) validado 10/10** — 2.5× en infactibilidad, 10–300× en testigos vs
  Gurobi (`exact_F_cpsat.py`). Gurobi queda para `computeIIS`. Benchmark SAT puro
  (Kissat/CaDiCaL + DRAT como meta) en curso.
- **VM Azure `erdos`** (16 cores): decisivo `m=48/64` corriendo con CP-SAT×12 (~24× la
  máquina local); cola encadenada → serie `m=80,96` exacta → **auto-deallocate**; resultados
  fluyen a blob storage (`erdosres5121/resultados`) cada 10 min. Ya certificó `F=23` exacto
  en `m=48, d=11` (extiende la refutación de `F ≥ ⌊m/2⌋` a m=48).
- **arXiv:2604.23882** (Ramos–Hulak–de Queiroz, 26/04/2026): desarrolla el marco modular
  independientemente y ANTES que este proyecto (verificado con el thread completo: los dos
  comentarios de Ariel son posteriores y no contienen el marco). **Citarlos en el writeup y
  la nota de intractabilidad.** No reabre nada (su Conjecture 7.1 = el lift en cociente,
  capado por `ρ ≈ 1`). Además: **Zach Hunter planteó públicamente α(n) mod 3 el 19/09/2025**
  ("debería ser lineal") — es exactamente la pregunta `M₃` worst-case del proyecto, blanco
  público abierto.
- **COMENTARIO PUBLICADO en erdosproblems.com/82 (07/08/2026, 01:26)**: el método del
  extensor rápido (reducción de T peligrosos + CEGAR) respondiendo el pedido público de
  McKay, con 66/66 no-extensibles certificados, el censo de cláusulas (**10.000 grafos:
  4.467–5.343 contra umbral 1.276, NINGUNO debajo** — censo completo, comentario editado
  con los números finales) y la lectura `G(7) = 30` exacto como evidencia, con cautela de
  muestra parcial. Gist público (3 archivos, ejecutable end-to-end):
  gist.github.com/arielelevy/0968dfbd5395921ea73a725259c3d36c. Declaración de IA incluida.

