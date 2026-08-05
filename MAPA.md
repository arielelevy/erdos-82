# Mapa del proyecto Erdős #82

**Documento VIGENTE — leerlo al empezar cada sesión.** No es archivo histórico: es el mapa de
decisión. Qué logramos, qué está vigente, qué está cerrado, qué se **retoma** a la luz de lo
nuevo, y qué sigue. Actualizado 2026-08-04.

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

### Infraestructura

- `F` exacto **certificado por factibilidad con umbral** (`exact_F_fast.py`): `Σx ≥ k` en vez de
  maximizar. Testigo ⟹ cota inferior verificada; `Infeasible` ⟹ `F_d < k` probado. Es lo que
  permitió llegar a `n = 48` minimizando, y a `n = 224` midiendo por abajo.
- Rechazo por factibilidad en la minimización: **65× medido**.
- Pipeline de recocido con fitness exacto, validado contra fuerza bruta (288/288, 124/124, 16/16).

---

## 2. Vigente

**Ruta A — el cruce modular.** Necesita dos piezas: (i) `C*` acotado, vía `(R)`; (ii) densidad
modular en **forma de cociente**. Su **techo** es `ρ(n)` = costo de la restricción aritmética.

- Medición en curso (`rho_measure.py`, n=16…40, modos libre y modular con el mismo recocido).
- Primeros valores rigurosos: `ρ(20) ≤ 1.40`, `ρ(26) ≤ 1.60`, contra `log₂n` = 4.3 y 4.7.
- **Si `ρ` queda acotado, la ruta A es un retroceso neto** y hay que abandonarla como atajo.

**Escala pseudoaleatoria** (`scale_separation.py`, en curso hasta n=224): mide si `F` en la
familia modular se despega del piso y sigue a `n^{2/3}`. Usa la dirección barata del solver.

**`N_{≥7} ≥ 31`**: computacional, independiente de todo lo demás, publicable por sí mismo.

---

## 3. Histórico (cerrado — no reabrir)

Ver README §15.5 para la tabla con el motivo de cada cierre. Resumen: Fourier L1 sobre `Z₄`,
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

### La forma exacta de lo que hay que probar: **una carrera entre dos constantes**

`α(c)` es **decreciente** en `c` (más `c` = restricción más débil = menos ganancia) y `α(∞) = 1`.
Y `ε(c) = K/c` para alguna constante `K` de la prueba de AKS. La condición del bootstrap
`log α(c) > ε(c)` es entonces literalmente

```
α(c)  ≥  1 + k/c   con   k > K
```

**Es una carrera entre la constante `k` de la ganancia y la constante `K` del exponente de AKS.**
Los dos lados son explícitos, y esto convierte el objetivo en una pregunta cuantitativa cerrada:

1. **`K`**: extraer la constante del exponente `1 − K/c` de la prueba de AKS 2008. Requiere leer
   la demostración, no el abstract.
2. **`k`**: cuánto cuesta prohibir la heterogeneidad. Es lo que mide
   `rho_measure.py --modo casi_regular`.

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
- La pregunta equivalente, limpia: **¿existe una construcción CASI REGULAR con `F = O(√m)`?** Si
  sí, `α = O(1)` y la ruta necesita la carrera de constantes justa. Si no, `α` crece y la ruta
  cierra con holgura. Las construcciones conocidas (Bollobás–AKS, Dyson–McKay) son heterogéneas.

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

## 5. Futuro

1. Cerrar `ρ` y decidir la ruta A (en curso, horas).
2. Extraer la forma cuantitativa de AKS 2008 y armar la cuenta de la ruta B. **Es el paso de
   mayor valor esperado del proyecto ahora mismo.**
3. Medir la curva `c_t` contra `t` con `F` exacto certificado, a `n` tan grande como el solver
   permita, y en el régimen **multiplicativo** además del aditivo.
4. `N_{≥7} ≥ 31`.
5. Escribir la nota de ramas cerradas: tiene valor propio para la comunidad (el catálogo de 13
   herramientas + cinco ramas cerradas con medición, no con opinión).
6. Sólo si la ruta A sobrevive: densidad modular en forma de cociente, que no tiene ataque
   diseñado.
