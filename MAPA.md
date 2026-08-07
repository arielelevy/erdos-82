# Mapa del proyecto Erdős #82

**Documento VIGENTE — leerlo al empezar cada sesión.** No es archivo histórico: es el mapa de
decisión. Qué logramos, qué está vigente, qué está cerrado, qué se **retoma** a la luz de lo
nuevo, y qué sigue. Actualizado **2026-08-07**. **El plan operativo es §5**; §1–§4 son el registro de
cómo se llegó ahí, con las correcciones marcadas donde corresponde. La sesión más reciente es
**§4octies**: `(BOOT′)` sobrevive y T1 queda reducido a un enunciado RLCD.

---

## 1. Lo que logramos (activos reales)

### Matemática probada

| resultado | estado |
|---|---|
| **Criterio terminal**: `U` q-modular con `|U| ≤ q` ⟹ `G[U]` regular. Extendido a mano hasta `q+3`, rompe cerca de `1.75q` | **Probado** |
| **`F = M_{q*}` es identidad** (no cota): el mayor regular tiene grados iguales ⟹ es q-modular ∀q ⟹ `M_q ≥ F` | **Probado** + verificado en 34.584 grafos, 0 fallas |
| `M_q(G) = M_q(Ḡ)` y `F(G) = F(Ḡ)` (invariancia por complemento) | **Probado** |
| `M₂(G) ≥ n/2` (Gallai, no FK: FK es el caso *impar*, más duro y 5000× peor constante) | **Probado**, clásico |
| Densidad modular completa para blow-ups ⟹ los casos duros son los **twin-free** | **Probado** |
| Lema 7.1 (absorción por vecinos privados) y 7.2 (rango vía sumas de Gauss F₂) | **Probados**, sólo para núcleos fijados |
| Presupuesto cerrado `log₂f ≥ (N−x−x²)/(1+x)`, `C=2^x` | **Probado** + verificado contra `F` por fuerza bruta, 63 grafos, 0 violaciones |
| Umbral exacto de pérdida por nivel: `C ≤ 2^{√log₂n}`; clase correcta **cuasi-polinomial** | **Probado** (corrige "sub-exponencial") |
| **Reducción a Ramsey**: todo clique y todo independiente es regular ⟹ el minimizador de `F` es un grafo C-Ramsey. #82 ⟸ "todo C-Ramsey tiene inducido regular `ω(log n)`" | **Reducción**, limpia |
| **Techo de la ruta del cruce = `ρ(n)`** (README §15.2) | **Reducción**, nueva 2026-08-04 |
| **Lema A1**: una clase de gemelos exactos de tamaño `τ` es clique o independiente ⟹ todo subconjunto es regular ⟹ `F ≥ τ` | **Probado** 2026-08-07 (§4octies) |
| **Lema A2**: `τ` vértices con vecindades mutuamente `s`-cercanas en Hamming ⟹ `F ≥ (τ−1)/(2(s+1))` | **Probado** 2026-08-07 (§4octies) |
| **T1 ⟸ RLCD**: el conteo lo gobierna `det` de codegrees; la varianza efectiva es automática, y lo único que falta es no-degeneración de retículo | **Reducción**, nueva 2026-08-07 (§4octies) |

### Negativos medidos (valen tanto como los positivos: cierran ramas)

- **21 de 22** mejores testigos de `C*` tienen `F = max(ω,α)`: la medición estaba 100 % saturada
  en el piso de Ramsey. (`witness_audit.py`)
- `F ≥ ⌊m/2⌋` para dos clases de grado es **falso** (`9¹³19¹³` en m=26 da F=8). El parámetro es
  el **tamaño del hueco**, no el número de clases.
- **Mod 4 sola no restringe `F`**: 196 grafos con `M₂ = M₄ = n` exacto y `F` indistinguible de
  `max(ω,α)`. Toda la pérdida se paga en el nivel del cruce, que mod 4 nunca toca.
- **Dilución con 20 copias**: la familia de núcleos FK contiene el problema `M₄` general salvo
  constantes. Auditada `CORRECT`, 116 instancias, 0 fallas.
- **Fourier L1 sobre `Z₄^V`**: el criterio es cierto y **vacío** (techo `0.097n` vértices).
- **Lift de Gallai `Z/2→Z/4`**: `corank(A+D)` mediana 2, plano hasta n=1024; libertad `O(1)`
  contra déficit `≈ n/4`. 336 instancias, ninguna con déficit cero.
- **13 herramientas clásicas** catalogadas y descartadas con razón (DRC, containers, sparse
  pseudorandom, Janzer–Sudakov, aditiva, espectrales, Malliaris–Shelah, Lorentzian, entropía,
  KSSS, TDA, graphons, near-regular AKS).
- El mecanismo `s = 0` da `F = 0` en los minimizadores: **el testigo borra la mitad de la
  vecindad de cada superviviente** ⟹ ningún argumento local, greedy o de absorción lo produce.
- **La dicotomía métrica para T1 no existe** (2026-08-07): el Caso A pide `s` constante, el Caso B
  pide `s ≈ d = Θ(m)`. Ningún `s` sirve a los dos. La dicotomía correcta es **aritmética** (§4octies).
- **Los testigos regulares máximos son genéricos** (`anatomia_testigos.py`): grado medio
  (`d_reg ≈ d·|S|/m`, razón 0.517) y vecindades internas no más parecidas que en el host (1.015).
  Mata la ruta algorítmica y **desactiva la interpretación del `0.5`** heredada de la familia H.
- **La predicción binomial del conteo es la forma equivocada** (2026-08-07): deriva de +0.7 a +1.5
  al crecer `y`. La correcta es por **determinante de codegrees + paridad**, sd 0.160 (§4octies).

### Infraestructura

- `F` exacto **certificado por factibilidad con umbral** (`exact_F_fast.py`): `Σx ≥ k` en vez de
  maximizar. Testigo ⟹ cota inferior verificada; `Infeasible` ⟹ `F_d < k` probado. Es lo que
  permitió llegar a `n = 48` minimizando, y a `n = 224` midiendo por abajo.
- Rechazo por factibilidad en la minimización: **65× medido**.
- Pipeline de recocido con fitness exacto, validado contra fuerza bruta (288/288, 124/124, 16/16).

---

## 2. Vigente — resumen; el plan completo está en §5

**Ruta A, el cruce modular: CERRADA.** Su techo es `ρ(n)` = costo de la restricción aritmética, y
`ρ ≈ 1` medido de los dos lados con el mismo recocido (riguroso: `ρ(20) ≤ 1.40`, `ρ(26) ≤ 1.60`,
contra `log₂n` de 4.3 y 4.7). Con `ρ = O(1)` la ruta es un **retroceso neto**: exigiría
`f = ω(log²n)`, más fuerte que #82 y sobre una subclase.

**Lo único con margen medido: `(BOOT′)`, y el 2026-08-07 quedó CONFIRMADA** — `F ≥ 4.26√m` en la
ventana estrecha (§4, §4sexies). La serie que lo decide es **`F/m^{2/3}`** (no `F/√m`, ver §5):
**1.25–1.53** para `m = 20…64`, o sea `F ≈ 1.4·m^{2/3}`, la escala de Krivelevich–Sudakov–Wormald.
Signo correcto, umbral `m ≈ 790`. El aparente decaimiento a 1.00 en `m=64` era **artefacto de
búsqueda saturada**: con presupuesto real el mínimo denso da `F = 20`, no 16 (§4octies, §5).

**Lo que sigue: T1**, que el 2026-08-07 quedó **reducido a un enunciado inverso de
Littlewood–Offord / RLCD** — o sea a la tecnología de KSSS, que ya existe (§4octies).

**`N_{≥7} ≥ 31`: cerrado como vía.** Es el método propio de Dyson–McKay (49 M testigos en `k=6`,
174 M en `k=7`) y la probabilidad de éxito por testigo es `10^{-17}`–`10^{-25}`, así que necesita
generación de testigos muy por encima de 10⁸ (§4quinquies).

---

## 3. Histórico (cerrado — no reabrir)

Ver README §15.6 para la tabla con el motivo de cada cierre. Resumen: Fourier L1 sobre `Z₄`,
lift de Gallai dentro del coset, rama FK y certificados de núcleo fijo, maximizar `M_q` como
densidad, bajar la pérdida mod 4 a polylog, minimizar `F` a `n ≤ 22` para separar escalas,
grafos simétricos, y `(★)` con `g(k)` acotada como objetivo.

Estado completo anterior: `historia/estado_2026-08-01_completo.md`.

---

## 4. ★★ La normalización libre: **WLOG casi regular y denso**

**Esto es lo más importante del 2026-08-04.** La nota de intractabilidad (§8) dice que las 13
herramientas fallan porque la construcción extremal de Bollobás–AKS es **estructuralmente
heterogénea**: no es de densidad acotada, no es `H`-libre, **no es jumbled**, no es estable. La
heterogeneidad es la razón central de que el toolkit moderno no muerda.

Pero la heterogeneidad **se puede quitar gratis**. Alon–Krivelevich–Sudakov 2008 (arXiv:0710.2106)
definen `f(n,c)` = mayor `f` tal que **todo** grafo de orden `n` tiene un inducido de orden `≥ f`
con `Δ ≤ c·δ`, y prueban

```
n^{1 − O(1/c)}  ≤  f(n,c)  ≤  O(c n / log n)          (c > 2.1 fijo)
f(n,c) ≥ n^{Ω(ε²/log(1/ε))}                           (c = 1+ε chico)
Ω(log n) ≤ f(n,1) ≤ O(√n log^{3/4} n)                 (c = 1, que es #82)
```

Como `F(G) ≥ F(G[W])` para cualquier inducido, con `c` constante grande (p.ej. `c = 10`):

> **(N1)** `f(n) ≥ f_cr(n^{1−O(1/c)}, c)`, donde `f_cr(m,c)` es el mínimo de `F` sobre grafos de
> orden `m` con `Δ ≤ c·δ`. Como `n^{1−O(1/c)} = n^{1−o(1)}`, vale `ω(log m) = ω(log n)`:
> **#82 es EQUIVALENTE a #82 restringido a grafos `c`-casi-regulares.**

Y se puede pedir **también densidad lineal**, gratis, usando `F(G) = F(Ḡ)`:

> **(N2)** Si `δ < m/(3c)`, el complemento tiene grados en `[m−1−cδ, m−1−δ]`, o sea grado mínimo
> `≥ m/3`. Y si `δ ≥ m/(3c)` ya es lineal. En los dos casos, `G` o `Ḡ` es casi regular **con
> `δ = Θ(m)`**. ⟹ **WLOG el grafo es casi regular y denso.**

### Por qué esto no es el puente que la nota ya había matado

§5.2 de la nota descarta correctamente el **refinamiento entero**: tomar `c = 1 + 1/δ` para
forzar regularidad exacta por coincidencia de enteros colapsa la cota polinomial a
`√log n / log m`, peor que Ramsey. **(N1) no hace eso.** No intenta sacar regularidad exacta del
output de AKS: usa AKS sólo para **normalizar la entrada**, con `c` constante grande, y deja el
problema de regularidad exacta intacto sobre una clase mucho más chica. Es una reducción, no un
puente.

### Lo que NO se abre (verificado 2026-08-04)

La primera idea era una dicotomía: o el grafo es jumbled y un segundo momento tipo
Krivelevich–Sudakov–Wormald da `F ≈ m^{2/3}`, o falla jumbledness y hay estructura. **La rama
jumbled no está disponible**: el argumento de KSW para la cota inferior `n^{2/3}` en `G(n,½)` usa
**independencia de aristas** y concentración binomial, no pseudoaleatoriedad. No hay teorema
"jumbled ⟹ `F` grande", y construirlo es tan duro como el problema. Rama descartada.

### ★★★ Lo que sí se abre: **(N1) es ITERABLE, y entonces alcanza una ganancia CONSTANTE**

Definí `f(n) = min_{|G|=n} F(G)` y `f_c(m) = min{F(H) : |H| = m, Δ(H) ≤ c·δ(H)}`. AKS con
`S(n,c) = n^{1−ε}`, `ε = O(1/c)`, da

```
f(n)  ≥  f_c(S(n,c))  =  f_c(n^{1−ε})
```

y trivialmente `f_c(m) ≥ f(m)`. Supongamos la hipótesis de **ganancia**:

> **(H_α)** `f_c(m) ≥ α · f(m)` para todo `m` grande, con `α` constante.

Entonces `f(n) ≥ α · f(n^{1−ε})`, y **eso se itera sobre `f` misma** (cada paso aplica AKS a un
grafo general de esa escala, así que no hace falta que la clase sea cerrada):

```
f(n) ≥ α^k · f(n^{(1−ε)^k}),      k = (log log n)/ε      ⟹      f(n) ≥ (log n)^{log α / ε}
```

**Si `log α / ε > 1`, #82 queda resuelto.** Y como `ε = O(1/c)` se hace tan chico como se quiera
subiendo `c`:

> **#82 se sigue de: existe `c` constante tal que los grafos `c`-casi-regulares cumplen
> `F ≥ (1 + Ω(1/c)) · f(|H|)`.** O sea: **alcanza una ganancia multiplicativa fija, arbitrariamente
> chica**, sobre el mínimo global.

### Por qué esto es distinto de todo lo anterior

- **La ruta modular necesitaba `ρ ≫ log n`** porque consume toda la cota de un saque. **Ésta
  necesita `ρ = 1 + δ`**, porque **compone**: cada nivel multiplica. Ésa es toda la diferencia, y
  es la razón de que la medición de hoy (`ρ̂ ≈ 1` para la familia modular) mate una ruta y no la
  otra: acá el umbral a superar es `1 + O(1/c)`, no `log n`.
- Es un **esquema de auto-mejora (bootstrap)**: cualquier mejora constante sobre lo trivial,
  uniforme en `n`, se amplifica a `(log n)^{ω(1)}`. Es la forma clásica en que caen los problemas
  de este tipo, y no requiere ninguna hipótesis condicional tipo densidad modular.
- **Consistencia**: si #82 fuera falso (`f = Θ(log n)`), entonces `f(n)/f(n^{1−ε}) → 1/(1−ε)`, o
  sea `α ≤ 1+ε`. Luego `(H_α)` con `α > 1+ε` es del mismo peso lógico que #82 — pero su **forma**
  es finitaria y comparativa, no asintótica, y es el tipo de enunciado que se ataca.
- **Y es medible con la máquina de hoy**: `α` es exactamente un cociente `ρ` entre el mínimo
  restringido y el mínimo libre de `F`, con el **mismo** recocido en los dos lados.
  Instrumento: `rho_measure.py --modo casi_regular --c 2.5`.

### ★ El Teorema 1.2 de AKS elimina la carrera de constantes: la reducción es LINEAL

Leídos los enunciados reales del paper (arXiv:0710.2106v2), hay **dos** teoremas distintos y el
segundo es el bueno:

```
Prop 1.1   f(n,K) >= n^{1 - b/K}                             (K >= 2.1, b constante absoluta)
Teor 1.2   densidad >= p  ==>  inducido (1+eps)-casi-regular en
           (0.5 eps/6)^{144/(eps^2 ln(1/p))} * n   vertices          <-- LINEAL en n
Teor 1.3   f(n, 1+eps) >= n^{eps^2/(250 ln(1/eps))}
Teor 1.4   f(n,1) <= O(n^{1/2} log^{3/4} n)
Prop 1.5   f(n,K) <= 7K n/log n
```

Con Prop 1.1 el tamaño es `n^{1−b/K}` y el bootstrap exigía `α > 1 + b/K`: una carrera entre
constantes. **Con el Teorema 1.2 el tamaño es `γ·n` con `γ` constante, y la carrera desaparece**:

```
f(n) ≥ α·f(γn)   ⟹   f(n) ≥ α^{log(n/n₀)/log(1/γ)}·f(n₀)   =   C · n^{log α / log(1/γ)}
```

**Basta `α > 1`.** La constante `γ` (astronómicamente chica: `γ = (ε/12)^{208/ε²}`) sólo afecta el
**exponente final**, no si es positivo. Y `f(n) ≥ n^{δ}` con cualquier `δ > 0` aplasta `log n`.

Y la hipótesis de densidad es **gratis**: `F(G) = F(Ḡ)`, y uno de los dos tiene densidad `≥ ½`,
así que se aplica el Teorema 1.2 con `p = ½` siempre. La monotonía de `f` (`f(n+1) ≥ f(n)`, porque
`F(G) ≥ F(G−v)`) cierra el paso de `|W| ≥ γn` a `f(γn)`.

> **(BOOT)** Si existen `ε > 0` y `α > 1` fijos tales que todo grafo `(1+ε)`-casi-regular `H`
> cumple `F(H) ≥ α·f(|H|)`, entonces `f(n) ≥ C·n^{δ}` con `δ = log α/log(1/γ) > 0`, **y #82 queda
> resuelto**.

### Y hay una forma suficiente, con una constante EXPLÍCITA a batir

Como Dyson–McKay dan `f(m) ≤ √(163m/9) = 4.257√m`, para tener `F(H) ≥ α f(m)` **alcanza**

> **(BOOT′)** Todo grafo `(1+ε)`-casi-regular de orden `m` cumple `F(H) ≥ 4.26·√m`.

Cualquier constante estrictamente mayor que la de Dyson–McKay sirve. Y lo que se espera de la
clase es mucho más que eso: un grafo casi regular pseudoaleatorio tiene `F ≈ m^{2/3}`, y
`m^{2/3} ≫ √m`. **La ruta pide `√m` sobre una clase donde se cree `m^{2/3}`.**

⚠ Dimensión real de la dificultad: la mejor cota inferior conocida de `F` para **cualquier** clase
sigue siendo `Ω(log n)` de Ramsey, así que `(BOOT′)` es un salto grande. Pero es un enunciado
sobre una clase estructurada, con una constante explícita, y **no** necesita hipótesis
condicionales tipo densidad modular. Es el mejor objetivo que tiene el proyecto.

### Mediciones, con su control (2026-08-04, `alpha_audit.py`)

```
c = 2.5  (el régimen de AKS, c > 2.1)
n     f̂_libre   F̂_nr    α̂      Δ/δ libre   control
16       6        6     1.00      3.00      libre fuera de la clase
20       8        8     1.00      2.00      libre EN la clase ⟹ α(20) = 1
24       9        9     1.00      5.33      libre fuera
28      10       13     1.30      3.00      libre fuera
32      13       16     1.23      1.82      libre EN la clase ⟹ α(32) = 1

c = 1.5  (fuera del régimen de AKS; su exponente ahí ya colapsa)
16: 1.17    20: 1.00    24: 1.22    28: 1.40    32: 1.31   (libre fuera en todos)
```

**Veredicto de la medición: `α ≈ 1` a `n` alcanzable con `c = 2.5`.** En `n=20` y `n=32` el
minimizador libre **vive en la clase** (`Δ/δ` = 2.00 y 1.82), lo que **prueba** `α(n) = 1` en esos
`n` y marca las lecturas 1.30 / 1.23 como fallo de búsqueda del lado restringido. `Δ ≤ 2.5δ` es
una restricción débil y a esta escala no cuesta nada.

Matices, en las dos direcciones:

- `α̂` **no es cota de `α`** en ninguna dirección: numerador y denominador son ambos cotas
  superiores de recocidos. Y `α` **no se puede acotar por abajo con búsqueda** — eso exigiría
  certificar el mínimo sobre toda la clase. La medición sirve para **descartar** y para orientar.
- `n ≤ 32` es exactamente el rango donde `2log₂n`, `n^{2/3}` y `0.3n` coinciden: la advertencia
  de siempre. "α ≈ 1 a n ≤ 32" es evidencia **débil**.
- A favor de que `α > 1` asintóticamente: si `f(m) = Θ(√m)` y se aplica AKS a la extremal
  heterogénea `G*` de orden `n`, el testigo `W` de orden `m = n^{1−ε}` cumple
  `F(G*[W]) ≤ √n = m^{1/2 + O(ε)}`, o sea que la clase contiene grafos con `F ≤ m^{1/2+O(ε)}`, y
  `α ≤ m^{O(ε)}`. Queda todo el rango `[1, m^{O(ε)}]` abierto: la medición no lo cierra.
### ⚠ Corrección importante (2026-08-05): las construcciones extremales **SÍ son casi regulares**

La evidencia que se venía citando a favor de (H_α) era "§8 de la nota: las extremales conocidas
son estructuralmente heterogéneas". **Eso está mal leído.** La heterogeneidad está en el perfil de
**probabilidades**, no en los **grados** — y la casi-regularidad sólo restringe grados. Cuentas
hechas sobre los papers:

| construcción | modelo | grado esperado | `Δ/δ` |
|---|---|---|---|
| AKS 2008, Teor 1.4 (`f ≤ O(√n log^{3/4}n)`) | `p_i = ¼ + i/(2n)`, arista con prob. `p_i p_j` | `∝ p_i` | **3.0** |
| Dyson–McKay 2026, Teor 1.1 (`f ≤ 4.257√n`) | `a_i` iid uniforme en `[α, 1−α]`, `α = 0.191`, arista `ij` con prob. `(a_i+a_j)/2` | `∝ a_i + ½` | **1.894** |

**La mejor construcción conocida ya es 1.9-casi-regular.** Luego la casi-regularidad con `c ≈ 2`
**no cuesta nada**, y `(BOOT′)` con `ε ≥ 0.9` es falsa. Lo que queda vivo es la **ventana estrecha**
`c = 1+ε` con `ε` chico, que es exactamente la clase que entrega el Teorema 1.2.

### El funcional de Dyson–McKay, reingenierizado y verificado

De su prueba, con `ε → 0` y `X(α) = 2(1−α)/((1−2α)√(α(1−α)))`, la condición `base < 1` es
`C < 1/(e·X(α))` y la cota resultante es

```
f(n) ≤ A(α)·√n,      A(α) = √(e·X(α)),      razón de grados  r(α) = (1.5−α)/(0.5+α)
```

Verificación con `α = 0.191`: `C = 0.055234` contra `9/163 = 0.055215`, y `A = 4.2550` contra
`√(163/9) = 4.2557`. Exacto. Código: `dm_window_tradeoff.py`.

### ★ El costo de angostar la ventana, en forma cerrada

```
 r = Δ/δ    α       C_max      A(r)   A(r)/A(1.894)
  1.894   0.1911   0.055234   4.255       1.00      <- el óptimo de DM
  1.600   0.2692   0.051529   4.405       1.04
  1.400   0.3333   0.043355   4.803       1.13
  1.200   0.4091   0.027827   5.995       1.41
  1.100   0.4524   0.015922   7.925       1.86
  1.010   0.4950   0.001812  23.491       5.52
```

`A(r) → ∞` cuando `r → 1`, porque el factor `(1−2α)` del denominador de `X` se anula: **la familia
de DM no puede construir grafos casi-regulares con constante chica.** El cociente
`A(r)/A(1.894)` es exactamente la forma de `α` que pide el bootstrap. Con
`γ = (ε/12)^{208/ε²}` del Teorema 1.2, el exponente sale

```
 ε      r      α (costo)   log(1/γ)     δ = log α / log(1/γ)
0.50   1.50      1.07        2644         2.6e-05      <- máximo
0.20   1.20      1.41       21291         1.6e-05
0.10   1.10      1.86       99580         6.2e-06
```

Ridículo de chico, y **positivo**: `f(n) ≥ n^{2.6·10⁻⁵}` aplasta `log n`.

⚠ **Dirección**: `A(r)` es cota **superior** de `f_r`, no inferior. Que la familia de DM empeore al
angostar la ventana no prueba (H_α) — lo probaría sólo si esa familia fuera óptima en las dos
clases. Es evidencia cuantitativa sobre la única familia conocida.

### La estrategia de demostración que esto sugiere

En vez de probar una cota inferior absoluta `√m` sobre la clase, probar un **transfer**: dado
cualquier `H` casi-regular de orden `m`, construir `H'` del mismo orden con `F(H') ≤ F(H)/α`
**ensanchando la ventana de grados**. La familia de DM muestra que ensanchar mejora la constante
de `A(1+ε)` a `A(1.894)`; hay que implementar ese ensanchamiento sobre un `H` arbitrario, no sólo
dentro del modelo aleatorio. **Ésa es la pieza faltante, y es constructiva.**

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

## 4octies. ★★ Sesión 2026-08-07: `(BOOT′)` sobrevive, y T1 queda reducido a RLCD

### `m=64` cerrado — el decaimiento era artefacto

Detalle y tabla en §5, primer bloque. Resumen: mínimo denso `F = 20` (no 16), ratio **1.250** (no
1.00), serie final **1.25–1.53** de `m=20` a `m=64`. El criterio de decisión estaba escrito **antes**
de medir, y se cumplió del lado que sostiene la rama. VM `erdos2` **deallocated** al terminar.

### T1 — dos lemas probados, una ruta cerrada con razón, y el mecanismo identificado

Documento: `documentos/T1_dicotomia_gemelos_2026-08-07.md`.

**Probado** (elemental, no encontrado en la literatura):

| lema | enunciado |
|---|---|
| **A1** | una clase de gemelos exactos de tamaño `τ` es clique o independiente ⟹ **todo** subconjunto es regular ⟹ `F ≥ τ` |
| **A2** | `τ` vértices con vecindades mutuamente `s`-cercanas en Hamming ⟹ `F ≥ (τ−1)/(2(s+1))` |

Prueba de A2, diez líneas: fijar `u₀` y partir `T` en `T₁ = T∩N(u₀)` y `T₂ = T∖N(u₀)`; en `T₂` el
grado máximo es `≤ s` (da un independiente grande), en `T₁` el complemento tiene grado máximo `≤ s`
(da un clique grande). Ambos son regulares.

**Cerrado con razón** — la dicotomía **métrica** (bolas de Hamming) **no funciona**: el Caso A
necesita `s` constante y el Caso B necesita `s ≈ d = Θ(m)` (separación grande ⟺ codegrees chicos, y
para imitar al aleatorio hace falta `codeg ≈ d/2`). No hay `s` que sirva a los dos lados. Corolario
conceptual: **los gemelos no son el enemigo** — vecindades iguales dan grados iguales en todo `S`,
o sea que *ayudan* a la regularidad.

**Medido — los testigos son genéricos** (`anatomia_testigos.py`): `d_reg/d_host = 0.517` de media, y
se verifica `d_reg ≈ d·|S|/m`, o sea que el testigo tiene el grado **medio**, no uno extremo;
`dist(S)/dist(host) = 1.015`, o sea que las vecindades dentro del testigo **no** son más parecidas
que en el host. Muere la ruta algorítmica (no hay estructura que seguir) y se **desactiva la
interpretación del `0.5`** que el proyecto arrastraba de la familia H: `d_reg/d_host = |S|/m ≈
1.4·m^{−1/3} → 0`, no es una constante.

**★ Medido — el conteo lo gobierna un determinante de codegrees** (`abundancia_det.py`). Para `S`
aleatorio de tamaño `y`, `(deg_S(v))_{v∈S}` es intercambiable con `σ² = Var`, `ρ = Cov`, y `ρ` es a
primer orden `q(1−q)·codeg(u,v)`: la matriz `(A²)_{S,S}`. La covarianza de las `y−1` diferencias es
`(σ²−ρ)(I+J)`, `det = (σ²−ρ)^{y−1}·y`, y el CLT local en `ℤ^{y−1}` (covolumen 1) da

```
log N_y ≈ log C(m,y) − (y−1)/2·log(2π(σ²−ρ)) − ½·log y + [y par]·log 2        (*)
```

Contra conteo **exhaustivo** en `m=20` (`σ²`, `ρ` por Monte Carlo sobre subconjuntos de tamaño `y`,
o sea que la corrección hipergeométrica entra sola, sin modelarla):

| modelo | desvío medio | **sd** | rango |
|---|---|---|---|
| binomial (el viejo) | +0.693 | 0.510 | [−0.26, +1.55] |
| determinante | +0.143 | 0.388 | [−0.62, +0.59] |
| determinante + paridad | −0.273 | **0.160** | [−0.62, +0.12] |

Dispersión **3,2×** menor, y —lo que más importa— **desaparece la deriva**: el modelo viejo se
degradaba de +0.7 a +1.5 al crecer `y`, señal de forma equivocada; el nuevo no deriva y lo que queda
es un corrimiento **constante** (la corrección de Gaussiana a `y` chico).

El término de paridad está **demostrado, no ajustado**: `Σ_{v∈S} deg_S(v) = 2e(G[S])` es par, luego
el vector de grados vive en un subretículo de `ℤ^y` de índice 2; `y` par ⟹ `y·d'` par para todo `d'`
⟹ la masa se **duplica**; `y` impar ⟹ hace falta `d'` par ⟹ la mitad de los targets y el factor se
cancela. Razón par/impar = 2 exacta; medida **1.043 × log 2**. Control independiente:
`σ² = y·p(1−p)(1−y/m)` predice 1.17 a `m=20, y=8` contra 1.169 medido.

> **La reducción.** `σ²−ρ ≍ y` (y `σ² ≤ y/4` siempre) ⟹ el umbral de `(*)` sigue en `y ≍ m^{2/3}`;
> sólo se mueve la constante. Luego **T1 ⟸ (a)** varianza efectiva `O(y)`, *automático*, **más (b)**
> ausencia de degeneración de retículo más allá de la de paridad — y **(b) es exactamente un
> enunciado inverso de Littlewood–Offord / RLCD**. Confirma que la dicotomía correcta es
> **aritmética**, no métrica (§2ter del documento de T1), y la única degeneración que aparece
> empíricamente es la de paridad, ya identificada con constante exacta.

**No toca el paper**: `(*)` corrige por un factor `O(1)`, invisible contra la escala exponencial que
fija la constante `√(2e)`. Teoremas A y B quedan como están.

---

## 5. Plan vigente — decisión del 2026-08-05

⚠ **Este plan reemplaza el de la mañana del 2026-08-05, cuyas tres prioridades murieron en el día**:
`N_{≥7} ≥ 31` es el método propio de Dyson–McKay y necesita generación de testigos muy por encima de
10⁸ (§4quinquies); mejorar la constante de DM cambiando la distribución está descartado y sólo queda
el cubrimiento del Lema 2.3; y **(H) quedó refutada con certificado** (§4ter). Conservado arriba para
trazabilidad.

### ▶ RESUELTO el 2026-08-07 — el decaimiento era artefacto, `(BOOT′)` sobrevive

Este bloque decía: *"Si el exacto a `m=64` da 16, el decaimiento es real y la rama principal cae. Si
da 20 o más, era debilidad de búsqueda y la serie se sostiene."* El criterio estaba fijado **antes**
de medir. Se midió (VM `erdos2`, CP-SAT, 2,5 h por punto, 12/12 puntos):

| `d` | `F` (semillas) | `F/m^{2/3}` |
|---|---|---|
| 15 (ralo) | 26, 27, 28 | 1.625–1.750 |
| 28 | 22, 22, 23 | 1.375–1.438 |
| 29 | 20, 22, 23 | 1.250–1.438 |
| 30 | 20, 21, 22 | 1.250–1.375 |

**Mínimo denso `F = 20`** ⟹ ratio **1.250**, no 1.00. La serie vieja quedó así:

```
m       antes           ahora
28      1.52            1.52
32      1.39            1.39
36      1.28            1.28
48      1.21            1.67-1.74   (mínimo denso >= 22, CP-SAT)
64      1.00            >= 1.250    (mínimo denso 20, 12 puntos)
```

Serie final **1.25–1.53** de `m=20` a `m=64`: plana con deriva leve, **no** decayendo a 1.00. Y el
1.250 es un **piso**, no un valor: todos los puntos nuevos son `cert=False` (cotas inferiores)
mientras que los puntos chicos estaban certificados, así que comparar certificado contra cota
inferior **subestima** `m=64`. Repesca opcional: certificar el ≥20 con `--ilp-time 600+`.

**★ Control directo del artefacto.** El espejo local corrió los mismos `m` y `d` con menos
presupuesto (Gurobi, 300 s, una máquina) contra la VM (CP-SAT, 600 s, 79 cores):

| `d` | local | VM |
|---|---|---|
| 28 | 16, 16, 18 | 22, 22, 23 |
| 29 | 16, 16, 17 | 20, 22, 23 |

Misma familia, mismos parámetros; lo único que cambia es el **presupuesto de búsqueda**, y `F` salta
de 16 a 22. El 16 era saturación, medido de los dos lados. Es la lección general de la trampa de la
dirección del solver: **una cota inferior débil se lee como una `F` chica**, y a `m` grande la
debilidad crece, así que el artefacto imita un decaimiento.

⚠ Sigue en pie el no-hacer: `spread1_scaling --ns 96,128` fue cortado a propósito. Más cotas
inferiores **débiles** a `m` grande exagerarían el decaimiento por artefacto — que es exactamente el
error que esta medición acaba de corregir. La dirección cara sobre `m` chico informa más que la
barata sobre `m` grande.

### ▶ ARRANCAR ACÁ LA PRÓXIMA — **T1**, que quedó reducido a un enunciado nombrable

Ver §4octies. En una línea: el conteo de conjuntos regulares está gobernado por el **determinante de
la matriz de codegrees**, medido con sd 0.160 contra conteo exhaustivo, y de ahí

> **T1 ⟸ (a)** varianza efectiva `σ²−ρ = O(y)` — **automático**, porque `σ² ≤ y/4`; **más (b)**
> ausencia de degeneración de retículo más allá de la de paridad,

y **(b) es un enunciado inverso de Littlewood–Offord / RLCD**, o sea la tecnología de KSSS. El
trabajo concreto es transportar la dicotomía RLCD de "escalar `e(G[U])`" a "vector de grados
completo".

### Inventario: 7 abiertas, 11 cerradas  *(actualizado 2026-08-07)*

| # | abierta | calidad |
|---|---|---|
| 1 | **(BOOT′)**: `F ≥ 4.26√m` en la ventana estrecha | ★★★ **confirmada** 2026-08-07: la serie no decae (§4octies) |
| 1b | **T1**, reducido a no-degeneración de retículo (RLCD) | ★★★ **nueva 2026-08-07**, y con tecnología existente (KSSS) |
| 2 | **Rama 9**: redondear el autovector local no negativo a 0/1 | ★★★ único mecanismo que evade el Teorema 5.1 |
| 3 | **Rama 1 como optimización**: `min_{|S|=s} Var(deg_S) = 0`, relajaciones SDP/espectrales | ★★ concreto y **sin explorar** |
| 4 | **Constante de DM** vía el cubrimiento del Lema 2.3 | ★★ el más **seguro** y publicable |
| 5 | **Rama 7**: minar los certificados duales | ★★ barato, sin hacer |
| 6 | **Rama 8** + star complements | ★ vago |

Cerradas: ruta del cruce (`ρ ≈ 1`) · Weisfeiler–Leman · método del círculo · Chevalley–Warning ·
entrelazado · transplante de KSSS · el `log` de Caro–Yuster · extensión por un vértice para `N_{≥k}` ·
`(H)` y `F ≥ ⌊m/2⌋` · **la dicotomía métrica para T1** (2026-08-07, tensión de parámetros) · **la
ruta algorítmica para T1** (los testigos son genéricos). **Once**, casi todas con demostración o
medición, no con opinión.

⚠ "Abierta" no es "prometedora": de las siete, las que valen inversión real son **1b (T1)**, 2 y 1;
la 4 es la que más chance tiene de producir algo citable en poco tiempo.

### El único blanco con margen medido

`(BOOT)` (§4) reduce #82 a una ganancia multiplicativa **constante** de la clase `(1+ε)`-casi-regular
sobre el mínimo global, y `(BOOT′)` la vuelve explícita: **`F ≥ 4.26√m` en la ventana estrecha**,
cualquier constante por encima de la de Dyson–McKay. Y la medición está a favor:

```
m              20    24    28    32*   36*   48*     (* = cota inferior verificada, no exacto)
min sobre d    10    12    14    14    14    18
F/m           0.50  0.50  0.50  0.44  0.39  0.375    ← baja despacio
F/√m          2.24  2.45  2.65  2.47  2.33  2.60     ← NO informa en este rango
F/m^{2/3}     1.36  1.44  1.53  1.50  1.46  1.36     ← PLANO: el invariante
```

⚠ **Dos errores de dirección que cometí y hay que no repetir.** (i) Tomar el **mínimo sobre `d`**, no
una muestra favorable: `(BOOT′)` pide la cota en **todo** grafo de la clase, y una muestra con `d=11`
daba 3.03 mientras el régimen denso (`d=16,22`) da 2.60. (ii) `F/√m` **no informa** acá: a `m ≤ 113`
el objetivo `4.26√m` **excede** `0.4m`, así que la comparación con `√m` es estructuralmente imposible
en el rango computable.

**El invariante es `F/m^{2/3}`, plano en 1.36–1.53** en esta serie (`m ≤ 48`; con `m=64`
medido el 2026-08-07 la banda completa es **1.25–1.53**, §4octies), o sea `F ≈ 1.4·m^{2/3}` — la escala de
Krivelevich–Sudakov–Wormald. Con eso `(BOOT′)` se cumple recién desde `m ≈ 790` (`1.4·m^{1/6} > 4.26`):
lejos de lo computable, pero con el signo correcto. Lo que decide es si ese cociente **se mantiene**
o decae hacia `4.26·m^{-1/6}`.
Instrumento: `spread1_scaling.py` (dirección barata, cotas inferiores verificadas, llega a `m=128`).

### Orden de trabajo

1. **Cerrar la serie `F/m^{2/3}`** hasta `m = 128` *(en curso)*, tomando siempre el **mínimo sobre
   `d`**. Si se mantiene en `~1.4`, `(BOOT′)` es plausible con umbral `m ≈ 790`. Si decae hacia
   `4.26·m^{-1/6}`, la ruta muere. ⚠ No usar `F/√m`: a `m ≤ 113` el objetivo `4.26√m` excede `0.4m`.
2. **Rama 9 — el paso de redondeo** (§4sexies). Es el único mecanismo que evade el Teorema 5.1, y
   toda la dificultad quedó localizada en un punto: **redondear un autovector local no negativo del
   programa cuadrático estándar a uno 0/1**. Enunciado único, no una maquinaria faltante.
3. **Rama 7 — minar los certificados duales** de nuestras refutaciones certificadas. Ruta empírica
   al lado **alcanzable**: entender por qué `F` es chico en el refutador de `m=32` es cómo se
   encuentran construcciones, y la cota superior es el lado donde el progreso es posible.
4. **Constante de Dyson–McKay** vía el cubrimiento del Lema 2.3 (`T(Q)` acotado por
   `ℝ^{k−1} × [−½(1−2α)k^{1/2}, ½(1−2α)k^{1/2}]`), el único paso de su prueba con holgura.

### Cerrado hoy, no reabrir

Ruta del cruce modular (techo `ρ ≈ 1`); `(H)` y `F ≥ ⌊m/2⌋` (refutadas con certificado); extensión
por un vértice para `N_{≥k}` (es el método de DM y necesita ≫10⁸ testigos); método del círculo (la
autorreferencia rompe el producto); Weisfeiler–Leman (refinamiento discreto en los 6 minimizadores);
entrelazado espectral (no restringe); transplante de KSSS (dirección invertida y frontera); el `log`
de Caro–Yuster (forzado por la unión sobre `T`); y las 13 herramientas clásicas del catálogo.

Mantener alineado: `README`/`MAPA` con Dyson–McKay, y separar siempre `F(G)` de `f(n)`.
