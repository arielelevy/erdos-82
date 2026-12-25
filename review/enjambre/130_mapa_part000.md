# Encargo 130 · Mapa de `Part000.lean`

Autor: un agente (Fable 5.2), sin gate. Lectura de `~/howe82/Conjectures/Erdos/P82/Part000.lean` (existe; 2319 líneas,
124 `theorem`, 107 `def`/`structure`/`abbrev`). No se compiló nada ni se editó el proyecto. Todo lo que sigue es
**leído en la fuente**, salvo donde dice «inferido».

**Alcance de la lectura.** Enunciados: los 124 teoremas y las 107 definiciones (líneas 1–2319). Pruebas leídas línea
por línea: sólo las de 1–962 (`exact_limit`, `regular_of_choice`, `finish`, `Sites.installed`, `compare_post` y las
de `Law` hasta `mean_sum`). De 962 en adelante se leyeron enunciados y definiciones, **no** las pruebas.

## 1. Qué hace el archivo

1. Copia la definición de `F(n)` de `formal-conjectures` (commit `7d1a8c9`, l. 3–9) y la traduce a conjuntos
   (`Regular G S`), reduciendo `F(n)/log n → ∞` a `Exclusion`: para todo `C`, eventualmente no hay grafo `Bad C`.
2. Fija el **esqueleto de ensamblaje**: vértices ordinarios `X`, emisores `Y` y un banco `Z = Pair S`; si los grados
   cierran, la unión es regular de orden `|X| + |Y| + 2|S|` (`assemble`, `regular_of_choice`, `finish`).
3. **Enuncia como `Prop`, sin probar,** los dos lemas estructurales de la prueba: `SplitLemma` y `PoolLemma`, con
   todos sus parámetros y sus `∀ᶠ`. Se prueban en Part014–017.
4. Arma una mini-teoría de probabilidad finita (`Selection.Law`: media, probabilidad, condicionamiento, producto,
   remuestreo) y el método de momentos que elige el punto bueno (`Moment.choose`, `compare_after_count`).
5. Deja las herramientas de Fourier abstractas: codificación de patrones (`code`, `fiber_card`), cota de núcleo
   (`kernel_bound`), inversión de caracteres (`restore`) y truncamiento (`missing_loss`).

No hay ningún umbral numérico en `n` en este archivo: es interfaz y lemas finitos exactos.

## 2. Definiciones y lemas principales (20)

| # | Línea | Nombre | Enunciado en una frase |
|---|---|---|---|
| 1 | 23 | `Erdos82.F` | `F(n) = sSup{k : todo grafo en Fin n tiene subgrafo inducido regular con ≥ k vértices}`. |
| 2 | 42, 117 | `Regular`, `Bad` | `Regular G S`: todos los `x ∈ S` tienen el mismo `degIn G S x`; `Bad C G`: todo `S` regular tiene `|S| ≤ C·log n`. |
| 3 | 141 | `Exclusion` | `∀ C > 0, ∀ᶠ n, ¬∃ G en Fin n, Bad C G`. |
| 4 | 145, 162 | `exact_limit`, `from_exclusion` | `F(n)/log n → ∞ ⟺ Exclusion` (equivalencia exacta; usa `n > 1`). |
| 5 | 263 | `assemble` | Tres familias inyectivas disjuntas `x, y, z` con `total` hacia `x∪y` igual a `d` en `x`, hacia `z` igual a `M` en `x`, `M + déficit` en `y`, y suma `d + M` en `z` ⟹ la unión es `(d+M)`-regular de orden `|X|+|Y|+|Z|`. |
| 6 | 246 | `sender_parity` | Si `d` es par y los ordinarios tienen grado `d`, la suma de déficits de los emisores es par (handshaking, l. 231). |
| 7 | 384 | `Bank.Design` | Un banco: aristas `edge` y golpes `hit` binarios sobre `Vertex S = S × State × Bool`, con `|State| = 108` (l. 330). |
| 8 | 413–427 | `Rounded`, `Centered`, `Balanced`, `Correct` | Condiciones sobre palabras `w` y déficits `z` bajo las que el banco puede corregir (ver §3). |
| 9 | 623 | `Assembly.Ready` | `Installed` más: `d` par, ordinarios de grado `d`, equilibrio de lados, `|2d − (|X|+|Y|)| ≤ 2`, `32(U+1) ≤ mq`, `4|Y| ≤ R²`. |
| 10 | 637, 647 | `CanCorrect`, `finish` | Si el diseño `CanCorrect D m |Y|` y la configuración está `Ready`, existe `T` regular con `|T| = |X| + |Y| + 2|S|`. |
| 11 | 454–482 | `RankLE`, `NormLE`, `RowLE`, `ColLE`, `Crossing` | Cruce `S×T`: plantilla `A` de rango `F₂` `≤ r`, signo de norma de corte `≤ ε√(|S||T|)`, error por fila y columna `≤ δ`. |
| 12 | 500 | `Pool.Conclusion` | Cuatro bloques de tamaño `≥ N^{1−σ/1024}` con cruces `(D log N, N^{−ξ}, exp(−(loglog N)^M))` y, en todo `S` de tamaño `≥ N^{1−σ/32}`, `⌈(loglog N)^B⌉` bloques «ordinarios» de tamaño `≥ density·|S|`. |
| 13 | 515, 531 | `Rich.IsRich`, `Pool.Rich5` | Para todo `S ⊆ R` con `|S| ≥ |R|^{1−σ}`, los vértices con grado en `S` fuera de `[ρ|S|, (1−ρ)|S|]` son `≤ |R|^{1/8}` (resp. `|R|^{1/5}`). |
| 14 | 543 | `SplitLemma` (**Prop**) | Para `W` rico (`Rich5`), o hay regular de orden `⌈A log n⌉` o hay `S, T ⊆ W` con `|S| ≥ n^{1−τ/64}`, `|T| ≥ n^{1−τ/16}`, rango `≤ C(1+log(1/τ))log n` y error medio `≤ exp(−(loglog n)^M)`. |
| 15 | 555 | `PoolLemma` (**Prop**) | Si `R` es rico y `Bad C`, vale `Conclusion` con `density = exp(−log n/loglog n)`. |
| 16 | 667–693 | `Trace.Sites`, `loss`, `Sparse`, `Signs` | Sitios del banco dentro de `W`, ediciones permitidas con densidad `≤ ε`, y signos como producto de unidad por carácter. |
| 17 | 888–1191 | `Selection.Law` y `product`, `resample`, `resample_one`, `cylinder_probability` | Ley finita; producto de leyes; remuestreo de un bloque de coordenadas; independencia de eventos cilíndricos sobre coordenadas disjuntas. |
| 18 | 1817, 1823 | `Moment.cost`, `Moment.choose` | Si `cost(|I|,|J|,|U|,α,β,D,ε,R) < 1` y hay `Comparison μ ν`, existe `x` en el soporte de `ν` sin eventos malos, con sumas de columna exactas, `|avg déficit| ≤ 4|I|` y varianza de déficit `≤ R²`. |
| 19 | 1867, 1895 | `Inversion`, `compare_after_count` | Estimaciones de numerador a precisión `ε` + sesgos de signo `≤ δ` + masa a `η` ⟹ `Comparison` con error `η + ε + 3δ`. |
| 20 | 2045, 2157, 2249, 2297 | `fiber_card`, `kernel_bound`, `restore`, `missing_loss` | Fibra del código `≤ (2^{|c₃|+|T|})^{|H|}`; `‖kernel‖ ≤ C^{|J|}·a^{3·weight}·b^{#soporte}`; inversión de caracteres da la esperanza condicional; truncar factores chicos cuesta `|I|·δ·M`. |

Otros de apoyo que conviene conocer: `mean_given_error` (l. 1068: condicionar cuesta `1 − P(E)`), `bit_pair_compare`
(l. 1313, error `ε + 3δ`), `ratio_le_two` (l. 1409), `evenDegree`/`demand_spec` (l. 1432, 1445), `rowErr_le`
(l. 1663), `intErr_compare` (l. 1694), `fail_le` (l. 1752), `select_clean` (l. 1782), `strengthen` (l. 2134),
`code_size` (l. 2071, factor 3), `orthogonal` (l. 2226).

## 3. Constantes numéricas y parámetros, con línea

| Línea | Constante | Dónde |
|---|---|---|
| 330 | `|State| = 108` (`Fin 3 × Bool × Option Bool × Option Bool × Bool`) | tamaño del alfabeto del banco |
| 419 | `|μ| ≤ 4|Y|` y varianza `≤ (R/2)²` | `Centered` |
| 424 | desvío cuadrático `≤ U` respecto de `|Y|/2` | `Balanced` |
| 628–634 | `≤ 2·m·q`; `|2d − (|X|+|Y|)| ≤ 2`; `32(U+1) ≤ m·q`; `4|Y| ≤ R²` | `Ready` (las mismas en `CanCorrect`, l. 640–643) |
| 501 | tamaño de los cuatro bloques `N^{1−σ/1024}` | `Conclusion.four` |
| 501–502 | rango `D·log N`, norma `exp(−ξ log N) = N^{−ξ}`, error `exp(−(loglog N)^M)` | `Conclusion.four` |
| 503–505 | umbral `N^{1−σ/32}`; número de bloques `⌈(loglog N)^B⌉`; tamaño `density·|S|` | `Conclusion.ordinary` |
| 519 | excepciones `≤ |R|^{1/8}` | `IsRich` |
| 535 | excepciones `≤ |R|^{1/5}` | `Rich5` |
| 544 | `ρ < 1/4`, `σ < 1/4` | `SplitLemma` (también l. 556 en `PoolLemma`) |
| 545–546 | `τ` constante en `(0, σ]` **o** `τ(n) = (loglog n)^{−b}` | `SplitLemma` |
| 551–552 | `n^{1−τ/64}`, `n^{1−τ/16}`, rango `C(1+log(1/τ))log n`, error `exp(−(loglog n)^M)` | `SplitLemma` |
| 561 | `density = exp(−log n/loglog n)` | `PoolLemma` |
| 1321 | `ε + 3δ` | `bit_pair_compare` |
| 1409 | `ratio ≤ 2` | cambio de medida por bit |
| 1432 | `evenDegree k t = 2⌊(k+t+2)/4⌋`, a distancia `≤ 1` de `(k+t)/2` | elección de `d` |
| 1568 | `|avg déficit| ≤ 4|I|` bajo `|J|·δ ≤ |I|²` | `avg_deficit_le` |
| 1670–1671 | `|I|·(|J| + |J|²·3ε)` | `rowErr_le` |
| 1700 | `+ |I|³·3ε` | `intErr_compare` |
| 1817–1819 | `cost = (α + uε) + k(2β + tε) + 2[(D + 3t³ε) + t(k + 3k²ε)]/R²` | `Moment.cost` |
| 1904 | error final `η + ε + 3δ` | `compare_after_count` |
| 2047 | `(2^{|c₃|+|T|})^{|H|}` | `fiber_card` |
| 2073 | `|I|·|c₁| + Σ|c₂ i| ≤ 3·weight` | `code_size` |
| 2136 | hipótesis `(d²)^k`, conclusión `d^k·b` | `strengthen` |
| 2160–2162 | hipótesis `‖M j l‖ ≤ (a³)^l·b`; conclusión `C^{|J|}·a^{3 weight}·b^{#soporte}` | `kernel_bound` |

Parámetros libres que el archivo deja cuantificados y no elige: `C, ρ, σ, M, B` (universales en `PoolLemma`),
`D, ξ` (existenciales en `PoolLemma`), `A, M, τ` (universales en `SplitLemma`), `C` (existencial en `SplitLemma`),
y `m, q, U, R, d` del banco.

## 4. Cada `∀ᶠ`

| Línea | Dónde | Condición |
|---|---|---|
| 142 | `Exclusion` (def.) | `∀ C > 0, ∀ᶠ n, ¬∃ G, Bad C G`. Es la meta: el umbral lo heredan los archivos posteriores. |
| 149 | prueba de `exact_limit` (⟹) | `filter_upwards` con `F(n)/log n > C` y `n > 1`. Sin pérdida. |
| 156 | prueba de `exact_limit` (⟸) | `filter_upwards` con `Exclusion (max C 1)` y `n > 1`. Sin pérdida. |
| 547 | `SplitLemma` (def.) | `∃ C > 0, ∀ᶠ n`, uniforme en `V, G, W` con `|W| = n`; el umbral depende de `ρ, σ, A, M` y de `τ` (de `t`, o de `b`). |
| 557 | `PoolLemma` (def.) | `∃ D, ξ > 0, ∀ᶠ n`, uniforme en `V, G, R` con `|R| = n`; el umbral depende de `C, ρ, σ, M, B`. |
| 2136 | `strengthen` (hipótesis) | `∀ᶠ n en l, ∀ k ∈ (0, t n], u n k ≤ (d²)^k`. |
| 2138 | `strengthen` (conclusión) | `∀ᶠ n en l, ∀ k ∈ (0, t n], u n k ≤ d^k·b`. |
| 2139–2147 | prueba de `strengthen` | toma `N` con `d^N < b` (`eventually_atTop` sobre `k`, no sobre `n`) y une los `N` filtros de `hsmall` para `k < N`. |

Son todos. Los únicos `∀ᶠ` en `n` con contenido son los de l. 547 y 557, y están **dentro de definiciones**: este
archivo no fija ningún umbral. El de `strengthen` es **no efectivo por construcción**: usa `hsmall` (`u n k → 0` para
cada `k` fijo, sin tasa) para los `k < N(d, b)`, con `N ≈ log(1/b)/log(1/d)`. **No se instancia:** la cadena `strengthen` aparece una sola vez en Part000–036
(`grep -n strengthen Part0*.lean` da sólo Part000:2134), así que ese umbral sin tasa no entra en la prueba final.

## 5. Dependencias

- **Hacia atrás:** sólo `import Mathlib` (l. 1). Es el primer archivo de la cadena.
- **Hacia adelante:** la cadena es lineal (`Part001` importa `Part000`, …, `Part036` importa `Part035`), así que
  todos lo ven. Uso por nombre (`grep -w` del nombre desnudo en Part001–036; puede haber homónimos en otros
  espacios de nombres, marcados con †):

| Objeto | Archivos que lo nombran | Uso leído |
|---|---|---|
| `PoolLemma` | 01, 15 | hipótesis de `exclude` (Part001:1378); se prueba en `pool_lemma` (Part015:113) y `pool_of_ggmt` (Part015:1900). |
| `SplitLemma` | 14, 15, 17 | hipótesis de `local_splits`, `get_blocks` (Part014:1143, 1862), `get_ordinary` (Part015:62); se prueba en `split_of_trials` (Part017:524). |
| `from_exclusion` | 01 | `conditional_limit` (Part001:1407–1409). `exact_limit` no se nombra fuera. |
| `Assembly.finish` | 01, 17† | Part001:1364, cierre de la construcción. |
| `CanCorrect` | 01, 03, 04 | se produce en Part004 (l. 624, 1306, 1661) y se consume en Part001:1356 y Part003:1371. |
| `Moment.choose` | 01 | Part001:456. |
| `compare_after_count` | 01 | Part001:558. |
| `Conclusion` | 01, 13, 14 | |
| `IsRich` | 01, 13, 14, 15, 32 | |
| `Rich5` | 14, 17, 29, 30, 32, 33, 34, 35 | |
| `RefSplit` | 06, 14, 17, 33, 34, 35 | |
| `resample_one` | 01, 07, 15, 27, 28, 31, 32, 34, 35 | el lema de `Law` más usado. |
| `cylinder_probability` | 27 | |
| `Fourier.kernel_bound` | 09 (l. 282) | en Part002 hay otro `kernel_bound` homónimo †. |
| `fiber_card`, `missing_loss` | 09 | |
| `restore` | 09, 34† | |
| `select_clean` | ninguno fuera | se usa dentro de Part000, en la prueba de `Moment.choose` (l. 1850). |
| `strengthen` | **ninguno** | la cadena no aparece en ningún otro lugar de Part000–036: lema sin uso. |
| `Sites.clean` | ninguno encontrado | ni `Sites.clean` ni `h.clean` sobre un `Sites`; los `.clean` de 07, 10, 31, 32, 35, 36 son `Packet.clean`, `hord.clean` y `b.clean`, de otros tipos (Part007:1480 no lo descarté leyendo el tipo de `hord`). |

## 6. Dónde se pierde cuantitativamente

Este archivo casi no pierde: sus lemas son identidades o desigualdades finitas con constantes chicas. Lo que importa
para la tasa son **las formas que fija en los enunciados**, porque los archivos posteriores sólo pueden instanciarlas:

1. **l. 142 y 117, `Exclusion`/`Bad` con `C` fijo.** La meta está escrita como `∀ C, ∀ᶠ n`; la tasa es la inversa de
   `C ↦ N₀(C)`. Nada en Part000 permite un `C(n)` creciente: `PoolLemma` (l. 556–560) toma `C` como real fijo y
   devuelve `D, ξ` y un umbral que dependen de `C` sin forma explícita.
2. **l. 501–505, `exp(−(loglog N)^M)` y `⌈(loglog N)^B⌉`.** El error de los cruces es cuasi-polilogarítmico en
   `log N`, no potencia de `N`; el número de bloques ordinarios es una potencia de `loglog N`. Toda cuenta posterior
   que sume errores sobre pares de vértices contra este `δ` queda atada a escalas `loglog`.
3. **l. 561, `density = exp(−log n/loglog n) = n^{−1/loglog n}`.** Los bloques ordinarios tienen tamaño
   `|S|·n^{−1/loglog n}`: pérdida subpolinomial pero mayor que cualquier polilogaritmo.
4. **l. 546 y 551–552, `τ = (loglog n)^{−b}`.** Con `τ` decreciente el rango sube a `C(1 + b·logloglog n)·log n` y
   los tamaños bajan a `n^{1−τ/64}`: aquí entra un tercer logaritmo iterado en la interfaz.
5. **l. 2047, `fiber_card ≤ (2^{|c₃|+|T|})^{|H|}`.** Exponencial en `|H|·(|c₃|+|T|)`: es el conteo que la cota de
   núcleo tiene que pagar (Part009). Único exponencial genuino del archivo.
6. **l. 2160–2162, `kernel_bound`: factor `C^{|J|}`.** Exponencial en el número de columnas `|J|`, con `C ≥ 1` cota
   de `‖M j 0‖`. Si `C = 1 + o(1/|J|)` no cuesta; si no, obliga a `|J|` chico.
7. **l. 2134–2138, `strengthen`.** Pasa de `(d²)^k` a `d^k·b` gastando la mitad del exponente y usando convergencia
   sin tasa para `k < N`: sería una fuente de umbral no explícito, pero **no se usa** (§4, §5): no pesa en la tasa.
8. **l. 1817–1819, `cost`.** Términos `t³ε`, `k²tε/R²`, `kε·t` y `uε`: la precisión `ε` de la comparación debe ser
   `≪ 1/max(u, kt, t³/R², tk²/R²)`. Polinomial, no exponencial; con `4|Y| ≤ R²` (l. 634) y `t = |I|`, `k = |J|`.
9. **l. 1671 y 1568.** `rowErr ≤ |I|(|J| + 3|J|²ε)`; `|avg déficit| ≤ 4|I|` con `|J|δ ≤ |I|²`: holgura constante.

No hay factoriales en el archivo. Potencias de logaritmo: sólo las de `loglog` de los puntos 2 y 4.

## 7. Tres lugares donde un cambio barato podría mejorar una cota

Etiqueta de los tres: **ABIERTO** (propuestas de lectura; ninguna está compilada ni contrastada con las pruebas de
Part014–017, que no leí).

1. **Parametrizar `Bad`/`PoolLemma` por una cota `K` en vez de `C·log n` (l. 117, 559).** Hoy la hipótesis es
   `|S| ≤ C·log|R|` con `C` constante y el umbral de `∀ᶠ` es opaco. Reescribir `PoolLemma` como «para todo
   `n ≥ N₀(C, ρ, σ, M, B)` con `N₀` explícita» es puramente de enunciado en este archivo, y es lo que hace falta para
   invertir umbral en tasa (frente 54 del enjambre). El costo real está en Part015/017, no acá.
2. **Exponer el umbral de `SplitLemma` (l. 547) como función explícita de `τ`.** La rama `τ(n) = (loglog n)^{−b}`
   mete `log(1/τ) = b·logloglog n` en el rango y deja el `∀ᶠ` dependiendo de `b` sin forma. Enunciar las dos ramas
   por separado, cada una con su `N₀`, es cambio de enunciado acá y obliga a explicitar Part017 (`split_of_trials`).
   (Descartado como candidato: `strengthen` con tasa, l. 2134, porque el lema no se usa.)
3. **`kernel_bound`: separar `C^{|J|}` en `C^{#{j : mult A j = 0}}` (l. 2157–2162).** La prueba (no leída; inferido
   del enunciado) acota por `C` todas las columnas, también las de multiplicidad positiva, donde ya se paga
   `(a³)^l·b`. Como `C ≥ 1`, la forma `C^{|J| − #soporte}` es más fuerte y gratis, y recorta el exponencial del
   punto 6.6 cuando el soporte del patrón es una fracción de `J`. Ganancia: un factor constante por columna cargada;
   no cambia la altura de ningún umbral por sí sola.

## Qué queda probado

Nada nuevo: es un mapa. Leído en la fuente: los 124 enunciados y las 107 definiciones de `Part000.lean`, los ocho
renglones con `∀ᶠ`, el único `import` y los usos por nombre en Part001–036 listados en §5.

## Qué no

- No leí las pruebas de las líneas 962–2319 (62 teoremas de `Law`, `Moment` y `Fourier`): sus enunciados sí.
- `Sites.clean`: no encontré uso, pero no leí el tipo de `hord` en Part007:1480.
- Los usos marcados † pueden ser homónimos de otro espacio de nombres.
- Las tres propuestas de §7 no están contrastadas con los archivos donde se pagaría el cambio.

## Primer paso que falla o falta

Para la tasa, Part000 no decide nada: sus dos `∀ᶠ` con contenido (l. 547, 557) están dentro de `Prop` que se
prueban en Part015 y Part017. Lo que falta es leer ahí de qué altura es el umbral en función de `C` y de `τ`.

## Siguiente paso concreto

Leer `pool_lemma` (Part015:113) y `split_of_trials` (Part017:524) siguiendo las constantes `C, D, ξ` de l. 547 y
557; y en Part009 (l. 282 y alrededores) cómo se combinan `kernel_bound`, `fiber_card` y `missing_loss`: ahí se ve si el `C^{|J|}` y el
`(2^{|c₃|+|T|})^{|H|}` de §6 son los que mandan en `pattern_uniform` (Part008:1339, cuello en `exp₄` según la cabecera).

ESTADO: PARCIAL — mapa de lectura: cubiertos los enunciados de los 124 teoremas y las 107 definiciones del archivo (20 destacados en la tabla), con las pruebas leídas sólo en las líneas 1–962.
