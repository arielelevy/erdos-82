> **ARCHIVO (2026-08-15).** Copia verbatim del MAPA.md previo a la compactacion: el MAPA pasa a contener SOLO lo vigente (es interno, orienta el trabajo). El registro completo del proyecto vive en README y en las notas fechadas de documentos/. Nada de este archivo se perdio.
---

# Mapa del proyecto Erdős #82

**Documento VIGENTE — leerlo al empezar cada sesión.** No es archivo histórico: es el mapa de
decisión. Actualizado **2026-08-12** (§4bis–4septies archivadas en
`historia/mapa_secciones_4bis_4septies.md`, nada perdido).

**Orden de lectura**: **[`documentos/estado_2026-08-09.md`](documentos/estado_2026-08-09.md)
manda** (su §0 tiene la actualización del 2026-08-12) → §4undecies acá (estado vigente en
seis líneas) → `documentos/sintesis_RAM_2026-08-08.md` (las demostraciones) → §5 (plan) si
hace falta contexto. §1–§4, §4octies, §4decies y §4novies son el registro de cómo se llegó
acá, con lo vigente marcado.

⚠ Las secciones `## 4*` van en orden **descendente de fecha**: 4quindecies (15/08) es la
más nueva, después 4duodecies (13/08), 4undecies (12/08), 4decies (09/08), 4novies
(07–08/08), 4octies (07/08).

⚠ **2026-08-14**: la v1 del paper type-based (arXiv:2608.08169) fue refutada por la crítica
de Dyson–McKay y la v2 reetiquetada está lista — correspondencia, evidencia de fechas y
pendientes en `documentos/correspondencia_DM_2026-08.md`; toda mención acá a "Teorema A
propio" debe leerse con eso.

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

## 4bis–4septies. Registro de sesiones 2026-08-04 → 2026-08-06 → **archivado**

Movido a **`historia/mapa_secciones_4bis_4septies.md`** para reducir contexto. Nada se perdió;
el índice de lo que contiene:

- **4bis** Ruta B y la curva de compromiso `c_t` (retomable; es la iteración I4 del plan).
- **4ter** Spread 1: `⌊m/2⌋` exacto hasta `m=28`, el mecanismo `t/d = 0.50`, refutación en 32 y
  36, y la familia (H)/(H′) con su cierre.
- **4quater** La constante de Dyson–McKay: dónde hay margen (el cubrimiento del Lema 2.3) y
  dónde no (cambiar la distribución de los `a_i` está descartado).
- **4quinquies** `N_{≥7} ≥ 31`: la reducción a SAT y su cierre por conteo de cláusulas.
- **4sexies** Las nueve ramas del 2026-08-05 con veredicto: la regularidad como **una** ecuación
  (`F` = mayor submatriz principal con `1` como autovector), la barrera de formas, el patrón
  autorreferencial `x_v` (círculo / Chevalley–Warning / Fourier), y la Rama 9 (Motzkin–Straus).
- **4septies** (H″), la escalera de ventanas, la constante `A ≈ 3.96`, CP-SAT validado.

⚠ Sigue vigente de ahí: el **patrón `x_v`** (por qué las tres maquinarias se detienen en el
mismo lugar), la **barrera de formas**, y **(H) cerrada con razón**. Todo lo demás es registro.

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

## 4quindecies. ★★★ ESTADO VIGENTE — 2026-08-15: (RAM) CERRADA como línea; la cadena en 6 lemas

**El checklist maestro es `documentos/RAM_cierre_2026-08-15.md`; el plano del manuscrito,
`documentos/RAM_simplificacion_2026-08-15.md`. Leer esos dos.** En seis líneas:

- **T1**: `F(G) ≥ (½+δ)log₂n`, `δ < 0,0356` — condicional a **gap de gemelos** (única
  hipótesis de host) + **la vara** (único Medido load-bearing: puro exacto `k≤8`, 3×).
- **T2**: `f(n) ≥ 0,521·log₂n` **incondicional** (bancos) — falta sólo DIC-B1/B2 escrito.
- **(F-recentrado) COMPLETO** (rank gratis, tricotomía F.2, F.3(a-c), F.4; FRV1:
  enfermedad 17× a 2²⁴ y cura por-par plana en 1,0). `B_spec` lo entrega el corte.
- **`ε₂(F) ≡ Q(F)`** (simplificación mayor): H-cola, colapso-instancia y la hebra
  (H̄)/B.2 SALEN del camino crítico (a apéndice). La cadena: **6 lemas maestros
  (LM1 Parseval de trazas, LM2 recurrencia, Lema M, Lema E, LM4, motor Gram) + 3
  pruebas largas (S1.1, ensamble, E.2)**.
- El techo `δ*` es EXTERNO (envolvente `h(λ)`, 5 vías); los bancos suben el piso, no el techo.
- **Siguiente**: DIC-B1/B2 (1-2 págs.) → manuscrito con el plano fijado (cuerpo/apéndices
  en `RAM_simplificacion` §5) → gate adversarial → envío.

## 4quaterdecies. ★★★ ESTADO VIGENTE — 2026-08-14 (noche): (RAM) SIN mecanismos por descubrir

**El documento que manda sigue siendo `documentos/estado_2026-08-09.md`** (§0quinquies es
esta entrada en largo). Lo de §4terdecies vale entero; lo nuevo de la noche:

```
(RAM) ⟸ (TRANS) + stack probado
  (TRANS)-rebanado ......... PROBADO
  (TRANS)-compatible ⟸ (RATIO-EQ) ⟸ (SMOOTH)      [dimensión 1: 8 estados de u₀]
  (SMOOTH): identidad switching PROBADA sin (TD)  +  anti-concentración ⟸ (H_w) EN MEDIA
    (S1) RESUELTO   ley de conservación L = k(q+1)−α−β−2e(F); Lema S1.1 exacto
                    (947 keys, 0 fallas; reproducido en Linux)
    (S2) RESUELTO   Parseval en Z₂^k (134k F₀ exacto); admisibilidad gratis por
                    positividad; control bloques-gemelos clava t
    (S2b) PROBADO   media ensamblada con B_spec (Schur/Hadamard, uniforme en w),
                    módulo BK-K ⚠ 5ª moneda: positividad cruda pide c<½; salida =
                    condicionar con el rebanado PROBADO ⟹ (S2b-cond), Reducción
    (S3) nombrado   Paley–Zygmund + no-degeneración X̄,Ȳ
```

Retomable inmediato: **(S2b-cond)** (calco adversarial de `TRANS_rebanado` sobre el
indicador de ventana) → (S3) → cola `Hw` §2 → redacción. Docs: `RATIO_EQ_2026-08-14.md`,
`SMOOTH_2026-08-14.md`, `SMOOTH_S1/S2/S2b_2026-08-14.md`.

## 4terdecies. ★★★ ESTADO — 2026-08-14: v2 type-based ENVIADA; nace la línea (LLT)

**El documento que manda sigue siendo `documentos/estado_2026-08-09.md`** (§0quater es
esta entrada en largo). Lo de §4duodecies vale entero; lo que cambió hoy:

La crítica de Dyson–McKay (12/08, verificada punto por punto: correcta) desarmó las dos
pruebas de la v1 (arXiv:2608.08169); su v3 (arXiv:2604.08215v3, 13/08) probó la cota
superior con `√(2e)` por vía logística, **dejando explícitamente la dirección inversa**
("that nice idea was entirely yours"). La v2 —reposicionada: conjetura de optimalidad +
Teorema condicional `F ≥ n^{1/2−ε}` bajo (LLT)+(COR) + lemas incondicionales nuevos
(traza uniforme, overlap grande por anticoncentración, segundo momento ponderado)— pasó
un **gate adversarial de 3 revisores** (cazó un bug de paridad en (LLT) pre-publicación)
+ dos pasadas a mano, y quedó **submitted como replacement** (`submit/7951719`, 14/08).
Gist actualizado (108/108). Detalle: `plan_v2_typebased_2026-08-13.md` (checklist +
gate); correspondencia y pendientes con D–M: `correspondencia_DM_2026-08.md`.

**⚠ HACER — línea nueva (LLT), retomable apenas se anuncie la v2. NO OLVIDAR:**
1. **Ruta perturbativa de (LLT)**: en la ventana el modelo es casi homogéneo (variación
   `≤ 2Lw → 0`) ⟹ perturbar la enumeración homogénea McKay–Wormald/Liebenau–Wormald.
   Anunciada en el paper como trabajo en curso ("the author is pursuing it"). Exploración
   acotada estilo JT con criterios de corte prefijados. **Es pariente directo de (TRANS)**:
   la crítica certifica por vía independiente que el cuello de TODO (la v2 y (RAM)) es la
   familia (LLT)/(P1-EQ)/(TRANS) — misma pared, geometría más blanda en la ventana.
2. **(COR) no se ataca de frente**: se reduce a una (LLT) bilateral con precisión
   `1+o(1)` (el condicionamiento corre los grados de T en `~√κ` y el drift gaussiano lo
   tarifa en `e^{O(κ²/y)}` — la forma exacta de (COR)). Registrado en el paper, Remark 4.4.
3. Post-anuncio v2: pedido suave a D–M de nota "independently announced" (ver
   `correspondencia_DM_2026-08.md` §Pendientes, con la evidencia de fechas).

Nada de esta jornada toca la cadena (RAM) de abajo.

## 4duodecies. ★★★ ESTADO — 2026-08-13 (superado en el orden por 4terdecies)

**El documento que manda sigue siendo
[`documentos/estado_2026-08-09.md`](documentos/estado_2026-08-09.md).** Lo de §4undecies
vale entero salvo los dos puntos corregidos abajo. Lo que cambió hoy:

- **★★★ (TD): LA MEDICIÓN QUE DECIDÍA ESTÁ HECHA, y cae del lado Krawtchouk.**
  `Σ^{1/k}` completa (todos los `w`) **sobre la curva**, subiendo presupuesto hasta que
  **no queda ninguna plantilla sin resolver**:
  ```
  k            4        5        6      vara 1,947 · trivial 2 · piso firmado 1,41
  Σ^(1/k)    1,6878   1,6140   1,6549   pendiente en k = −0,016
  S4            —      1,200    1,208   vara 1,377
  ```
  Conservador y puntual **coinciden** en las tres ⟹ no queda relleno conservador que
  interpretar. Criterio prefijado: `Λ_w ≍ (C/k)² ∀w ⟹ → 2` y **(TD) muere**; Krawtchouk
  `⟹ → 1,41` y **cierra**. Control S6 (`twin`, mismo `k`) = **1,9054**, pegado a la vara
  ⟹ margen **0,29** sobre el 0,10 exigido. **Etiqueta: Medido, no Probado.**
  `port_sigma_julia_2026-08-13` §8.
- **★★ Lo habilitó el port a Julia**, aceptado **13/13 celdas con tolerancia 0** — no ±0,01
  estadístico — porque se replicó el **MT19937 de CPython** (`pyrandom.jl`) y el stream de
  sorteos es idéntico. 44–124× sobre Python.
- **★★ Ψ-q RESUELTO EXACTO en el host puro** (`Psiq_resuelto_2026-08-13.md`). En `G(m,½)`
  los grados internos de un `S` de tamaño `y` dependen **sólo de las `C(y,2)` monedas de
  adentro** ⟹ `Ψ_q` **no depende de `m`** y sale exacto por caracteres:
  `r₃ → 1` a **seis decimales desde `y = 13`**, `r₅ → 1`, y `r₄ → 2` **exacto** (la paridad
  del handshake, constante conocida). **La falla del 2026-08-08 era `y = 6` y nada más**:
  ahí el valor verdadero es **1,5907**, contra una banda puesta en `[0,85, 1,15]`.
  ⚠ Y el test que se diseñó esa misma mañana (convergencia en `m`) medía **la variable
  equivocada**: `r_q` es constante en `m`. Falta la versión con host bajo el perfil.
- **★ Grilla 108/108** — ver §4duodecies. Autopsia: los 4 puntos estuvieron **22,5 h cada uno
  sin decidir** por correr **en paralelo** (1,8 threads efectivos) y con `--ilp-time` en
  `1e8`, o sea **sin tope por consulta** ⟹ los cuatro adentro de la **primera** consulta
  dura. **Concentrando** un punto con 10 workers + `lb0 = F_previo` + paridad exacta:
  **69 min**. Sólo **5 de 32** consultas son duras (`d ∈ [8,13]`); 21 salen en 0,0 s.
- **Chuffed para la repesca: IDEA CERRADA, negativa.** Su 1,47× en UNSAT (medido a
  `m=32,36`) **no sobrevive a que CP-SAT paralelice**: seis consultas seguidas indecisas a
  120 s, y `d=10` sin cerrar en 53 min cuando CP-SAT-10 la probó en 26. Sirvió de
  **reconocimiento** —mapeó la franja dura exacta— y nada más.

- **★★★ `δ*` estaba SUBVALUADO 18 %, y el `λ` que ata NO es 3,6**
  (`delta_star_gamma_2026-08-13.md`). Salió de preguntar *"¿se abre con herramienta
  diagonal?"*, que obligó a mirar dónde ata realmente la región `ℛ`:
  - **`δ*` es una CURVA en `γ`**. `Hcola_layercake` §3 autoriza `γ → 0` pagando
    `w₃ = O(c/γ)` **constante**, pero el repo sólo evaluó `γ ∈ {0,02, 0,01, 0,005}`:
    ```
    gamma   0,02     0,01     0,005    0,001    0 (lím)
    delta*  0,01417  0,02488  0,03024  0,03453  0,035596      vs vara GNNW: 1,85x
    ```
    **`sup_γ δ* = 0,0356`**, +18 % sobre 0,03024 y +43 % sobre el 0,02489 que usa el
    break-even. Controles: `K(0,614)` exacto, los dos `δ*` publicados reproducidos, **dos
    implementaciones independientes**, **spread de grilla 0,0**, y el binding **invariante**
    (`s=0,5`, `t=0,6225`) en las nueve filas.
    ⚠ Trampa: en `δ = min(2γ₀,…)` de layercake §2(v), **`γ₀` es el gap de gemelos**, no
    esta `γ`. Leerlo mal hace creer que `δ ≤ 2γ`.
  - **El `λ` que ata es 2,56 (base 7,106), no 3,60/9,304.** El binding de la conjunta está
    en `p = 0,8112` (`t = 0,6225`, que ya figuraba en `perfil_capas` §5 y `teorema_RAM`);
    `p = 0,6125` con `λ = 3,60` es el **borde de la zona libre**, donde **satura** la
    mejora — es el estudio de **techo**, otro objeto. ⟹ el pedido externo correcto es
    **`R(k, 2,56k) ≤ 7,106^k`**, más cerca de la diagonal.
  - **La diagonal no abre nada, con número**: `λ=1` tiene **+17,9 %** de holgura en el
    binding y `λ_bind(p)` **nunca baja de ~2,16** para ningún punto de operación. Y mejorar
    la diagonal **sube el piso heredado**: juega en contra.
  - **El mínimo es PLANO** (`λ=2,5`: +0,01 %; `λ=3,0`: +0,25 %) ⟹ la restricción es una
    **ENVOLVENTE sobre `λ ∈ [2,3]`**, no una cota puntual: mejorar un solo `λ` no compra
    nada. **Esto ENDURECE el cierre** — "cuelga de UNA cota" era optimista.
  - ✗ **Ruta propia descartada con criterio prefijado**: cubrir la franja de `t` chico con
    otro mecanismo **no compra nada** (`δ*` idéntico para todo `t₀ ≤ 0,6`). El binding está
    arriba, no abajo.

- **★★ La VIDA ÚTIL es 2,4× mayor de lo declarado.** `robustez_conjunta.jl` calcula el
  break-even con `γ = 0,01`, o sea con el `δ*` **más bajo**. Reparametrizado
  (`robustez_gamma.jl`, control `η_crit = 0,662` / `B = 3,6719` reproducido exacto):
  ```
  gamma    0,01     0,005    0,002    0,001
  delta*   0,02488  0,03024  0,03345  0,03453
  B diag   3,6719   3,5643   3,5058   3,4873
  margen   -3,35 %  -6,18 %  -7,72 %  -8,21 %
  ```
  El salto CGMS→GNNW fue **4,8 %**: con la ventana declarada de 3,4 % el teorema **no**
  sobrevivía a otro salto igual; con **8,2 %** sí. ⟹ **la urgencia del manuscrito baja**
  (§7 lo había subido justamente por el 3,4 %). El piso sigue subiendo 1,7× más rápido
  que `δ*`, pero la carrera es más larga.
- **★★ Grilla 108/108 — COMPLETA** — los 4 pendientes cayeron con la receta
  concentrada. 98/99 corriendo.

### Correcciones a §4undecies

- ⚠ El bullet **"REFUTADO — `TD_lambda_deriva` §5"** queda **explicado, no vigente**:
  `TD_leyk` (11/08 18:50, posterior) muestra que **`ϱ_typ → 1` es la firma de *cualquier*
  ley `1/k`** ⟹ la deriva `+0,034…+0,055/k` **no discrimina nada**, y por eso el observable
  decisivo pasó a `Σ^{1/k}`. Los datos de `E[s²]` siguen valiendo; la lectura no.
- ⚠ "**104/108** (en repesca al 2026-08-12)" ⟹ **108/108, COMPLETA** (idx 99: F=17, 2,5 h), con la
  receta concentrada.

## 4undecies. ★★ ESTADO — 2026-08-12 (superado en el orden por 4duodecies)

**El documento que manda sigue siendo
[`documentos/estado_2026-08-09.md`](documentos/estado_2026-08-09.md), §0 actualizado hoy.**
Lo de §4decies vale entero; lo que cambió es **el orden de trabajo**:

- **(TD) no admite abaratamiento** (2026-08-11, tres rutas independientes). **`δ` y la
  cancelación son la misma moneda: el teorema *es* la cancelación.** Atacarlo por
  re-derivación queda descartado con evidencia — los dos eslabones siguen abiertos, pero
  no por esa vía.
- **★ La conjunta `(w,t)` quedó HECHA (12/08) y CONFIRMA `δ* = 0,0249–0,0302`** ⚠ *(esos
  dos valores son `γ = 0,01/0,005`; el supremo en `γ` es **0,0356** — ver §4duodecies)*, con
  `s = ½` derivado como peor caso (peso binomial máximo y nivel de cake mínimo pican
  juntos). Nunca se había implementado. ⚠ Muere la ruta "subir `ℓ/y`".
- **★★★ TODA (RAM) CUELGA DE UNA SOLA COTA DE RAMSEY OFF-DIAGONAL:
  `R(k, 3,6k) ≤ 9,304^k`** (13/08). El binding queda clavado en el borde de la zona libre
  (`p = 0,6125`) y ahí el `λ` que ata la región `ℛ` es **3,60** — no la diagonal. Palanca
  real `dδ*/dK = 0,66` (el `7,4` que reporté primero era artefacto de la rampa; dos
  mediciones independientes la cruzan). Traducido: `δ* = 0,03` pide `R(k,3,6k) ≤ 8,70^k`;
  `δ* = 0,05` pide `6,35^k`. Erdős–Szekeres da 11,12 y todo CGMS/GNNW la bajó a 9,30
  (−16 %). ⟹ **`δ* ≈ 0,025–0,030` está atado a una constante EXTERNA dura, no a
  bookkeeping**, y la conjunta queda **cerrada sin margen**.
- **★★ Robustez conjunta HECHA (13/08): break-even `B = 3,6719`.** `teorema_RAM` §0.16
  parametrizaba sólo por la constante **diagonal** y con `δ*` **fijo**; las dos salen de la
  misma `G` de GNNW y juegan al revés. Medido: el piso sube **1,7× más rápido** que `δ*`
  ⟹ hay carrera **incluso dentro** del interfaz de books, y la perdemos — pero el
  break-even se corre de `3,698` a **`3,6719`** (margen **3,4 %**, no 2,7 %) ⚠ *(eso es con
  `γ = 0,01`; con `γ = 0,001` da `B = 3,4873`, margen **8,2 %** — §4duodecies)*. §0.16
  reescrita.
- **La cancelación mostraba 3,9–6,8× de holgura en `δ`** a `k` chico (`c = ½/log₂Σ^{1/k}`,
  controles ✓: `Σ^{1/k}=1,787 ⟹ δ = 0,097` contra `δ* = 0,0249`). ⚠⚠ **REFUTADO — `TD_lambda_deriva_2026-08-11` §5.** El margen 4–6× es **una foto a `k` chico de una cantidad que deriva**: `E[s²]` NO decae con `k` (sube), `ϱ_typ` deriva **+0,034…+0,055 por unidad de `k`** (S1 falla en los tres hosts) y **no es artefacto** de `k/log₂m` (S2 falla en spread y twin). Cruces proyectados en `k ≈ 9` y `k ≈ 23`, ambos **debajo** del `k` operativo ≈ 30. ⟹ **el margen de (TD) NO está establecido**, y decidirlo pide `k ≥ 8` (`m ≥ 2^22`) con 200 plantillas por celda.
  ⚠ Y ese margen tampoco se cobraría por la conjunta: cerrada el 13/08, cuello externo.
- **Línea `k`-swaps: viva, prioridad BAJA.** `c*_k < c_k → ∞` derivado (clausura acotada
  por disponibilidad), `k/log₂3` refutado, Lema P no transfiere a `k ≥ 2`, falsificador C2
  **sin activar**. Cae por el **hueco de `log m`** en la única rama estructural disponible
  a escala `ω(log m)` (A2 da `O(1)` contra `Θ(log m)` del boost).
- ⚠ **Corrección al bullet "umbral móvil" de §4decies**: `c_k → ∞` (disponibilidad, ley
  medida 45/45) **sigue valiendo**. Lo que NO se puede afirmar es que la escalera *medida*
  lo respalde: el `c*_k` medido y el teórico son **objetos distintos**, y el medido resultó
  ser `F/log₂m` desde `k ≥ 6` (`F` exacto, 7/7 certificados). Observable correcto: la
  holgura `F − y*(k)` y `k*(m)`.
- **Control nuevo que PASA: `δ* = 0,025–0,030` no es artefacto de grilla** (12/08,
  `K_p_refinar.py`). `K_p_gnnw.py` discretiza `μ` (un máximo ⟹ conservador) y `λ` (un
  **mínimo** ⟹ *optimista*), así que el "sólo puede mejorar" de `perfil_capas` §5 no valía
  para `λ`. Refinado hasta **100×**: `K(p)` se mueve **≤ +0,00004** y siempre hacia arriba;
  cruce en `p ≈ 0,5313` contra el 0,531 declarado. Reserva cerrada.
- Medición: **104/108 certificados** (faltan 4, todos `m=48`; en repesca al 2026-08-12)
  ⚠ *(hoy **108/108, completa** — §4duodecies)*.

## 4decies. ★ ESTADO — 2026-08-09 (superado en el orden por 4undecies)

**El documento que manda es [`documentos/estado_2026-08-09.md`](documentos/estado_2026-08-09.md).**
En diez líneas:

- **(RAM) NO está probada.** Arquitectura completa (dicotomía perfil ↔ boost GNNW), todas
  las piezas cerradas **menos (TD)**, más el abierto secundario **(EB-Ψ)**.
- **(TD)** quedó reducido a un número: `Σ^{1/k} ≤ 1.947` (`κ ≥ 0.0526`), **medido
  1.678–1.787 en 7 hosts duros — margen 4–6×**, plano en `k`, controles separados.
- Le faltan **dos eslabones**: (i) `casi-regularidad interna ⊥ paridad Σ_u|N(u)∩J'|`;
  (ii) conectividad de 2-swaps entre clases de tipo (**herramienta existente**) ⟹ la
  negación fuerza XOR-módulo lineal (sesgo `t ≈ 0.89` vs `t_boost ≤ 0.11`, margen 8×).
- **Ventana**: `δ* = 0.0249–0.0302` sobre la vara GNNW `0.0193`; `q = ½` es **peor caso
  probado**; break-even paramétrico `B ≈ 3.70–3.745` contra `3.8` *(⚠ superado: el
  break-even CONJUNTO medido el 13/08 es `B = 3,6719` — ver §4undecies)*.
- **La cuatricotomía de host COLAPSA**: WLOG `q ≥ ½` (Lema COMP) deja vacías las tres
  ramas ralas; rango operativo `q ∈ [0.500, 0.544]`.
- **Rutas muertas registradas hoy**: I2/I3 gemelos generalizados; CV de `molienda_TD`;
  Halász/KSSS (tres auditorías); "matar la dinámica".
- **Fuera de (RAM)**: el **umbral de movimientos es móvil** (`c_k → ∞`, ley medida 45/45)
  ⟹ `k = ω(1)` es ruta a #82; y 7 técnicas exportables (README §15.4quater).
- Medición: **100/108 certificados** *(al 2026-08-09; hoy 104/108 — ver §4undecies)*.

## 4novies. Sesiones 2026-08-07 (tarde) y 2026-08-08 — resumen; el detalle está en la síntesis

**★ Documento de entrada de esta línea: `documentos/sintesis_RAM_2026-08-08.md`.** Consolida
trece notas con todas las demostraciones. Resumen en diez líneas:

- **Plan vigente**: `documentos/plan_iteraciones_2026-08-07.md` (27 propuestas con criterio de
  corte + 10 iteraciones). I1, I2, I3 hechas; I5 hecha y adelantada.
- **La vara baja (Probado)**: T1-débil con **cualquier** `g = ω(log)` + T2 ⟹ #82. El `2/3`
  queda para optimalidad, no para resolver.
- **Arquitectura de dos rondas (Probada salvo un nodo)**: Teoremas 1 y 2, Lemas E1, E2, E3′
  (el steering de `e(G[T])` resultó **innecesario**) y F ⟹ **(EQ) ⟹ T1-débil para `ε < 1/2`**.
- **(EQ) resistió por el régimen `t ≪ k`**, forzado por Ramsey; los **tres** accesos quedan
  cerrados (arcos menores piden `η ≳ k/t`; la inclinación deja el mismo CLT local; greedy
  muere por conteo). Para #82 hace falta una idea nueva ahí.
- **★ Teorema de umbral (Probado y medido)**: los 1-swaps existen sii `y < log₂ m`, y **eso
  unifica cuatro negativos** sueltos del proyecto. Álgebra: un swap mueve exactamente dos
  grados ⟹ genera el **subretículo de suma par** = lo que la paridad permite.
- **★ Pivote a (RAM)** (`f ≥ (½+δ)log₂n`, primera cota con **mecanismo no-Ramsey**;
  ⚠ vara 2026-08-09: el piso heredado ya es `0.5192·log₂n` — GNNW 2024, `R ≤ 3.8^{k+o(k)}` —
  ⟹ ventana publicable `δ ∈ (0.02, 0.131)`, ver `piso_GNNW_2026-08-09.md`): cae del lado
  **constructivo** del umbral. **Lema D** (distancia media entre filas `≤ m/2`, dos líneas) +
  **Lema A1** ⟹ **Teorema T v2**: `F ≥ ηm` o `E[#swaps] = Ω(y²)`. Steering = **b-matching**.
- ⚠ **Hueco cuantificado**: la clausura del steering falla por un **factor ≈3** y el Lema D es
  ajustado ⟹ hace falta **estructura**, no conteo.
- **Cerradas con razón (7)**: Prömel–Rödl (**vacuo**: universalidad `≤ hom`), formas fijas
  (capadas en `hom`), VC/shattering (sólo `loglog m`), clique+genérico (saturación de grado),
  pigeonhole de `S`-gemelos solo (`c < 1/3`), y los tres accesos a (EQ).
- **Medido**: B1 en cinco escalas (`m = 20…36`, bandas planas, salto de paridad donde `(*)` lo
  pone); identidad P7 exacta 6/6; swaps vs predicción (error `≤ 7 %` en `c ≤ 1.25`); retículo
  sin degeneración rala (21 grafos). ⚠ Dos autocorrecciones registradas: la medición de energía
  era coincidencia de `k = 8`, y la abundancia por par no estaba probada.
- **Infra**: `m=64` repescado (`F: 20 → 24`, ratio 1.5 — el piso 1.25 era saturación por tercera
  vez); VM apagada; paquete arXiv verificado y **mail a McKay enviado** (números del mail
  chequeados contra el `.tex`: `0.99986`, `9/163`, Remark 3.8, 106 certificados).
  ⚠ **El dataset crudo de los 106 se había perdido** (no estaba en repo, git ni blob): se está
  **regenerando** con `transicion_heterogeneidad.py --seed 82` (ahora guarda el grafo en el
  JSON) para poder publicarlo como gist. Grilla completa (108 puntos, `F/pred ≈ cte`);
  repesca de certificación en curso.
- **Noche (re-derivación en frío, la regla pagó)**: Lema E resiste; **Lema S2 REFUTADO con
  certificado** (`C₅/y=4`: LHS=1 vs RHS=0; toda cota "producto de sesgos por paso" es falsa
  — `R2_S2_refutacion_2026-08-08.md`) y **Lema W1 probado** (átomo `w=1` del slice,
  Krawtchouk + Cauchy, `κ(η) = log₂ 1/(1−2η)`, verificado 0/560 —
  `R2_w1_slice_2026-08-08.md`). R2 queda obligado a la ruta algebraica (motor Gauss-rango),
  su cuello de botella único. El objetivo sigue vivo medido (`G(m,½)`: sesgo ≈ 0; `K_m`:
  ±1 = caso A1). Identidad del flujo re-derivada: resiste, con dos costuras para M1
  (`RAM_flujo_rederivacion_2026-08-08.md`).
- **Noche, frente Gauss-rango abierto y avanzado en tres piezas** (notas
  `R2_G1_dicotomia_slice`, `R2_Rmod_estructura`, `R2_Rmodulacion`): **Lema G1 probado**
  (sesgo slice ≤ perfil de diferencias de filas vía W1; dicotomía transitiva G1′);
  eslabón "gemelos-entre-clases ⟹ A1 ⟹ F lineal" **REFUTADO con certificado** (sesgo
  +0.50 constante con `F = 10,10,11` exacto a `m=24`); **Lema R1 probado** (`a ↦ M_a`
  F₂-lineal, `rank(M_a)` norma de grupo, núcleo = paridad; malas ⟺ **casi-módulos** del
  host = el objeto de N5); **Lema Mod-2 probado y medido clavado** (identidad exacta:
  malas = modulación aditiva `≤ 2Σσ`, calco de la paridad; test prefijado CUMPLE,
  +0.90/+1.01 vs pred +1.00); y **(R-count) DISUELTO + Teorema Ψ probado**
  (`R2_Rcount_capa2`): la capa mod-2 converge por particiones bajo la jerarquía **(H_w)**
  de gaps de gemelos generalizados (`O_c` = soporte de suma de filas; `w=1` normalización,
  `w=2` gap de gemelos, `w≥3` XOR-módulos) — medido 6/6 con criterio prefijado,
  minimizadores reales en el piso de fluctuación `√(2/πm)`. Quedan: capas `q>2` (mismo
  esquema), ensamblaje a cocientes ventana-1, y (H_w) como hipótesis o rama estructural.
- **2026-08-09 — M1 redactado y medido (`M1_bulk_2026-08-09.md`, C2/C3/C4 cumplen)**:
  telescopio destino-agregado probado (cierra costura (a) del flujo); Lema M1-P (pares;
  meseta = ½ de `𝒮₂`, medida 0.50); el calco del Prop 4.2 corregido (`Z` log-normal,
  `Var(lnZ) = Θ(y)` — alcanza igual); **Lema S1 PROBADO** para todo par
  (`Σdev² ≤ λ/κ₀`, `λ = ‖A−p𝟙ᵀ‖²`, 0/2400); ley `avg-baj_t = 0.3(t/y)²E[Z]` universal;
  **v2: sin abierto propio** — el telescopio cierra con subidas triviales
  (`K < 2/(1−ν')`), (M1-tilt) degradado a lectura (1±0.005), y (M1-desc) = kernel (Q)
  de M2-min con multiplicidad `Θ(t²)`. Y **recalibración del piso**
  (`piso_GNNW_2026-08-09.md`): GNNW 2024 ⟹ piso heredado `0.5192·log₂n`, ventana
  publicable de (RAM) `δ ∈ (0.02, 0.131)`, encuadre = mecanismo no-Ramsey.
- **2026-08-09 tarde — rendija Poisson resuelta en marco
  (`rendija_poisson_2026-08-09.md`)**: vacía para `y ≤ 7` (100 % asintótica, ancho 4 %
  mínimo); el CLT-Poisson de la mañana REFUTADO prefijado (8.8×; pares compartidos);
  marco correcto = **𝓗-conteo** (MW 1991, cita del paper) + kernel (Q)/S1, validado
  1.014, que además absorbe el tramo bajo del CLT-ralo.
- **2026-08-09 tarde — R1 ejecutada (`R1_switching_TD_2026-08-09.md`)**: el gaussiano
  de (Q) — medido = 1 exhaustivo la misma tarde (`Q_cociente_medido`, CQ1/CQ2 10/10) —
  quedó **probado condicional a (TD)** vía switching de gemelos-sobre-core (factoriza
  por `(F,π)` sin residuo ⟹ ratio hipergeométrico exacto). (TD) = equidistribución de
  clases de tipo a través de `D'`; por Fourier = sesgos (H_w) cruzados; **medida
  prefijada CUMPLE** (`z² ≈ 1` en `G(256/512)`, contraejemplo elevado 3× = la
  predicción discriminante).
- **2026-08-09 noche — (TD) formalizada y TEOREMA (RAM) REDACTADO**
  (`TD_formal_2026-08-09.md`, `teorema_RAM_2026-08-09.md`): **Lema TD-X** exacto
  (`1_{D'} = (1−χ_{ac})/2` ⟹ sesgos cruzados = (H_w) puros, órdenes ≤ y+1, 0/200) +
  intercambio de sumas + C-S por peso ⟹ (TD) contra energía (H_w), `ε = O(m^{−½})`.
  **Teorema (RAM) condicional SOLO a (H̄-final) + B_spec = O(1)**, enunciado completo
  con dependencias etiquetadas y lista exhaustiva de molienda (§3).
- **2026-08-09 noche, decisión: INCONDICIONAL** (`DIC_Hfinal_2026-08-09.md` +
  `molienda_RAM_2026-08-09.md`): re-scoping — sólo sesgos a escala **constante** cargan
  ((H̄-const), más débil); falla j=2 ⟹ alineación a patrón fijo (pivote/Lema DIC-C ✓);
  queda UN eslabón idea-sized: **alineación ⟹ hom > (½+δ)log₂m** (boost de ES, género
  CGMS). Molienda 1: identidad de Krawtchouk (exacta) + λ↔B_spec unificado
  (`B̂_spec`, ratio 1.000).
- **★★ 2026-08-09 (cierre) — EL CALCO DE GNNW CIERRA LA DICOTOMÍA
  (`calco_GNNW_2026-08-09.md`, `K_p_gnnw.py`)**: Lema 11 de GNNW es **local** ⟹ sesgo
  `t` ⟹ candidato `(B, N(u₀))` con densidad `½+t/2` por fila ⟹ `hom ≥ K(½+t/2)·log₂m`
  con `K(p)` computado de su propia región. (H̄-final) deja de ser hipótesis.
- **★★★ 2026-08-09 (cierre real) — LA CONJUNTA (w,t) CORRIDA Y CUMPLE
  (`perfil_capas_2026-08-09.md` §5)**: `j ≥ 4` cerrado (pivote de prefijo); la pared
  del `+¼` se disuelve (layercake §3, `γ` chico); bug de `K(p)` encontrado y corregido
  (`λ>1 ⟹ λ·G(1/λ)`); **`δ* = 0.025–0.030 > vara 0.0192`** (binding `t = 0.63`).
  **(RAM) INCONDICIONAL con `δ ∈ (0.02, ~0.03)` — arquitectura completa, dos ramas
  demostrables, CERO hipótesis con nombre.** Queda molienda declarada (ℛ*/L₀/o(k),
  constantes de (TD), S2/S3, plantillas, telescopio) + redactar Teorema (RAM) v2.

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

### Inventario: 8 abiertas, 16 cerradas  *(actualizado 2026-08-08 noche; revisión integral
en `plan_iteraciones_2026-08-07.md` §1ter)*

| # | abierta | calidad |
|---|---|---|
| 0 | **R2 frontera**: (H_w) jerarquía XOR-módulos + ensamblaje ⟹ cocientes ventana-1 | ★★★ **el frente central**: capa mod-2 probada condicional, 6/6 medido; queda el cierre |
| 1 | **(BOOT′ v2)**: `F ≥ 2.34√m` en la ventana estrecha (vara del Teorema A) | ★★★ confirmada: serie 1.25–1.53 no decae; adversarial (P13) pendiente de VM |
| 1b | **T1** → RLCD → **el núcleo R2** (misma maquinaria; M2-min es su caso base) | ★★★ ya no es "aplicar KSSS": es el frente 0 |
| 1c | **T2 rama "contar"**: `B_spec` chico ⟹ `(*)` sin degeneración | ★★ nueva 2026-08-08: hosts duros medidos balanceados; traducción corta |
| 2 | **Rama 9**: redondear el autovector local no negativo a 0/1 | ★★ único mecanismo que evade el Teorema 5.1 |
| 3 | **Rama 1 como optimización**: SDP/Lasserre sobre `Var(deg_S)` | ★★ concreto y sin explorar |
| 4 | **N3/P27**: caza del enemigo no-graphon (ataca (H-typ) y `√(2e)` a la vez) | ★★ [CL] primera de la cola con P15/N10 |
| 5 | **P4**: T1 para SRGs (codegrees bi-valuados = caso limpio de la maquinaria Ψ/W1) | ★★ ⬆ subió: lateral publicable natural |

Cerradas (16): las once anteriores (cruce `ρ≈1` · WL · círculo · Chevalley–Warning ·
entrelazado · transplante KSSS · Caro–Yuster · extensión `N_{≥k}` · `(H)`/`⌊m/2⌋` ·
dicotomía métrica T1 · ruta algorítmica T1) **más cinco del 2026-08-08**:
**Lema S2** (refutado con certificado, `C₅/y=4`) · **eslabón "entre-clases ⟹ A1 ⟹ F
lineal"** (refutado, `F = 10` certificado) · **constante de DM vía Lema 2.3** (obsoleta:
el Teorema A propio da `2.3316 < 3.96`) · **cirugía de ensanchamiento P14** (innecesaria
por N1: `A_ε` ya probada) · **P6 forma original** ("degeneración ⟹ gemelos": el
contraejemplo la refuta; el objeto correcto es casi-módulo/XOR-módulo, vive en (H_w)).

⚠ "Abierta" no es "prometedora": la inversión real va al **frente 0** (que arrastra 1b y
1c); la 4 y la 5 son las laterales con mejor cociente valor/costo.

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

> ★ **Recalibración 2026-08-08 — el Teorema A abarata `(BOOT′)`.** La forma suficiente usaba
> la constante de Dyson–McKay (4.257). Con el paper enviado (`f(m) ≤ (√(2e)+o(1))√m`,
> arXiv `submit/7926821`), **alcanza cualquier constante `> √(2e) = 2.3316`**:
>
> > **(BOOT′ v2)** Todo grafo `(1+ε)`-casi-regular de orden `m` cumple `F(H) ≥ 2.34·√m`.
>
> Consecuencias: (i) el umbral empírico `1.4·m^{1/6} > A` pasa de `m ≈ 790` a **`m ≈ 34`** —
> dentro del rango ya medido: `m=48`: min denso `≥ 22` vs objetivo `16.2` ✓; `m=64`: `≥ 20`
> vs `18.7` ✓. (ii) La advertencia "`F/√m` no informa" **caduca**: `2.34√m ≤ 0.4m` desde
> `m ≈ 34`, la comparación es estructuralmente posible ahora. (iii) La repesca de certificar
> el `≥ 20` de `m=64` sube de valor: es un punto **en la región viva** del nuevo umbral.
> ⚠ Sin inflar: muestras que cumplen no prueban el ∀ de la clase — sólo dejan de refutar, y
> con margen. McKay confirmó por mail (2026-08-08) que su v2 llega a `2.424√n`: nuestro techo
> `√(2e)` sigue siendo el mejor y el Teorema B acota su ruta.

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
