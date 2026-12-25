# 143 · Mapa de `Part013.lean`

24/12/2026, objetivo `17442acd`. Un agente (Opus 5.6), sin subagentes, **sin gate**. La sesión anterior se cortó sin
dejar archivo; este informe es entero de la segunda.

**Fuente:** `~/howe82/Conjectures/Erdos/P82/Part013.lean`, leído entero (2102 líneas: 101 teoremas, 25 `def`,
6 `abbrev`, 6 `structure`, 10 `∀ᶠ`). De Part003, 004, 005, 007 a 010, 012 y 014 leí sólo los tramos que cito. No compilé nada.
«013:235» quiere decir `Part013.lean`, línea 235. `L = log n`.

## Respuesta corta

- Part013 es pegamento: junta el análisis de Part008 a Part012 con la preparación del grafo, y Part014 lo consume casi todo.
- **Tiene un solo umbral propio que llega a `exp₄`:** `prior_density` (013:235), que entra por un único sitio, `prior_depth`
  (013:248). `envelope` (013:21) arrastra otro, `tilt_window`, que es de Part008.
- El recorte del informe 40 ataca justo ese sitio. Los otros dos cambios baratos de §7 mejoran potencias, no alturas.
- No hay factoriales en el archivo.

## 1. Qué hace el archivo

1. **Cotas de signos (1–437).** Con el momento de orden `2^{d+1}` del espectro, prueba que los bits del modelo tienen
   sesgo y correlación de a pares `≤ 1/L^7`.
2. **Condicionamiento (438–610).** De un `Prepared` saca palabras, etiqueta, ley condicionada y `2N` clases ordinarias.
3. **Paso a las pruebas marcadas (611–1092).** Extiende los signos a todo `V` y muestra que un `x` bueno para `suite`
   cumple `Estimate` con error `1/L^N`.
4. **Banco y traza (1093–1639).** Fija la lista de desigualdades `TuningA` y `TuningB`, y controla qué se pierde al
   elegir una fibra de la traza.
5. **Inmersión voraz (1640–2102).** Mete el banco como subgrafo inducido en un conjunto rico, evitando a la vez las
   pruebas de correlación, y contabiliza las ediciones.

## 2. Lemas principales (veinte)

| Línea | Lema | Enunciado en una frase |
|---|---|---|
| 21 | `Post.envelope` | Para `A ≥ 1`, `ρ > 0` y `L` grande valen juntas las siete cotas de `Envelope` (l. 10): `numeric`, ventana, inclinación `≤ ρ`, `e^{−√L} ≤ prior L`, norma |
| 165 | `Ent.fiber_moment` | En cada fibra de palabra, `Σ_z abs(momento)^{2^{j+1}} ≤ momentCost C l (log card F) K j` |
| 176 | `Ent.fiber_signs` | Si las relaciones de hasta 2 columnas caen en una familia `D` sin conjuntos de tamaño 1 o 2, los bits tienen `Signs` con error `σ` |
| 235 | `CBS.prior_density` | Para `L` grande, `K ≤ e^{aL/(log L)⁴}` da `2^{d+1} log K ≤ δL/8` |
| 248 | `CBS.prior_depth` | Existe `d`, que no depende de `a`, con `momentCost ≤ e^{δL/4}` y `2^{d+1}+2 ≤ senders L` para `L` grande |
| 273 | `CBS.prior_cost` | Lo mismo dividido por la masa: `e^{−δL}·momentCost/P ≤ 1/L^7` si `P ≥ e^{−(log L)^{1099}}` |
| 320 | `Support82.suite_prior` | Si `x` es bueno para `suite`, hay una familia `D` como la que pide `fiber_signs` |
| 397 | `Ent.eventually_row_bound` | Existe `g` par con `RowBound` (l. 360): `Σ_z abs(momento)^g ≤ e^{ξL/100}` en todo `Prepared` |
| 412 | `Ent.eventually_prior_bound` | Para `L` grande vale `PriorBound` (l. 374): `x` bueno implica `Signs … (1/L^7)` |
| 452 | `Condition.ordinary_data` | Arma las `2N` clases disjuntas, de tamaño `≥ L`, dentro de los vértices utilizables |
| 524 | `Condition.from_prepared` | De `Allowed` y `Prepared` salen `w, s, μ, C` con `Selected` y `OrdinaryData`, y `w` buena |
| 560 | `Condition.eventually_condition` | Lo anterior para todo `n` grande, con los parámetros escritos en función de `L` |
| 669 | `Support82.pad_prepared` | Se puede cambiar `A` por `A'` con la fórmula de carácter en todo `y ∈ V`, sin perder `Prepared` |
| 703 | `Support82.ordinary_chars` | Cada fila de una clase ordinaria es un signo por un carácter que vale 1 en `s` |
| 939 | `MarkedQC.suite_far` | Con `x` bueno y `Σθ² ≥ ηL`, cada factor regular es `≤ e^{−(log L)^{27}}` |
| 978 | `MarkedQC.suite_estimate` | Con `x` bueno, cada prueba de la lista cumple `Estimate` con error `1/L^N` |
| 1372 | `Trace.conditional_error` | La varianza de grados en una fibra de la traza queda `≤ 8γ` por vértice |
| 1610 | `Trace.sites_of_hits` | Si cada sitio tiene un intento en blanco en las tres muestras, la inmersión da `Sites` |
| 1874 | `Trace.embed` | Inmersión inducida voraz de `H` en un conjunto rico, que además pasa una familia de pruebas |
| 1956 | `Trace.embed_traced` | `embed` con cinco pruebas de correlación: da planitud de las trazas y control de la varianza |

Definiciones que importan para la tasa: `Room` (1099), `cost u = 2·2^u` (1105), `TuningA` (1108), `TuningB` (1124),
`Index` (1510) y `Traced` (1944).

**Sin usos en los 37 archivos** (por `grep`): `reference_sign` (1040), `split_range` (752) y `estimates_of_splits` (1072).
`estimates_of_tests` (1047) sólo lo usa el último.

## 3. Constantes y parámetros

| Línea | Valor | Papel |
|---|---|---|
| 13, 14, 47 | `2A`, factor 3 en `tol`, `2D log 2` | tamaño de la muestra, ventana, orden de `F` |
| 18, 573–574 | `ξ/8`, `ξ/4` | exponentes de `wordCost` y `opCost` |
| 26, 28 | 80, 2198 | `log_power_large 80 4`; `(log L)^{2198} ≤ L`, para `e^{−√L} ≤ prior L` |
| 217, 231, 276, 389 | 1099 | masa mínima `e^{−(log L)^{1099}}` |
| 231, 277, 393 | 7 | error `1/L^7` de los signos |
| 236, 250, 267, 275, 369, 387 | 4 | densidad `K ≤ e^{aL/(log L)⁴}` |
| 237, 251 | `δ/8`, `δ/4` | reparto del exponente en `momentCost` |
| 371, 401 | `ξ/100`, `ξ/25` | cota de fila y argumento con que se llama a `prior_depth` |
| 402 | `g = 2^{j+1}` | orden del momento |
| 463, 531 | `1/8`, `1/16` | retención de clases; palabras malas |
| 571 | 1100, 83, `e^{−L/log L}` | exponentes y densidad del pool |
| 574 | `8(log L)⁴/L` | varianza `γ` |
| 581, 583 | `(width/5000)²/128`; `e^{−(log L)^{1098}}` y su raíz | límite de momento; `α` y `θ` |
| 584 | `10·80+20 = 820` | exponente de la cota de operador entre clases |
| 951 | 27 | decaimiento de los factores lejanos |
| 1101 | `1/8` | excepciones de riqueza, `n^{1/8}` |
| 1102, 1980 | 5 | cantidad de familias de pruebas |
| 1117–1121, 1129–1136 | `2η₀`; `2^u d ≤ 1/2`; `cost³`; `4·2^u d`; `100(u+1)err` | restricciones de `TuningA` y `TuningB` |
| 1306, 1320 | 6 → 100, 8γ | pérdida al elegir fibra; varianza final |

- **Parámetros que se eligen acá: uno.** Es `d` en 013:253, por `choose_depth` con `2D log 2` y `δ/4`; de ahí salen `g` y
  `2^{d+1}`. El resto llega de afuera.
- **La tasa `l` y la constante `a` se fijan en Part014.** `l = min(ξ/8, σ/4096)/(2(D+1) log 2)` (014:1501). `a` es
  `expandedBound C_b + 2` (014:1423), con `expandedBound C = 4 + 216·C·(2^{648}+1)` (Part004:1469–1475). O sea
  `a ≥ 2^{655}·C_b`: es absoluta, pero no es chica.

## 4. Los diez `∀ᶠ`

| Línea | Lema | Condición que pide |
|---|---|---|
| 22 | `envelope` | `L > 0`, `log L > 0`, `numeric`, `4 ≤ (log L)^{80}`, `raw (AL) 80 ≥ 1`, `(log L)^{2198} ≤ L` y `tilt_window` con `ρ`: `(log L)^{56} ≥ 6A/ρ` |
| 216 | `prior_scalar_pow` | `L ≥ (4/δ)(log L)^{1099}` y `e^{−δL/4} ≤ 1/L^N` |
| 230 | `prior_scalar` | el anterior con `N = 7` |
| 236 | `prior_density` | **`(log L)⁴ ≥ 8·2^{d+1}·a/δ`**, `L > 0`, `log L > 0` |
| 249 | `prior_depth` | `senders L ≥ 2^{d+1}+2`, `prior_density`, `L > 0`; el umbral depende de `a`, y `d` no |
| 266 | `prior_moment` | el de 249 con `a` fijo |
| 274 | `prior_cost` | `prior_moment`, `prior_scalar`, `L > 0` |
| 399 | `eventually_row_bound` | `prior_depth` con `ξ/25` |
| 414 | `eventually_prior_bound` | `prior_cost` con `δ`, `L > 0` |
| 562 | `eventually_condition` | en `n`: `eventually_allowed` (Part012:2080) en `L = log n`, y `n > 0` |

El primitivo `log_power_large p x` (Part003:994) no pide la raíz: pide `log L ≥ max(x, 1)`.

**Alturas (tomadas de los informes 16 y 40, no recalculadas).** Con los recortes 02 y 03, `prior_density` y `tilt_window`
están en `exp₄`; `prior_scalar_pow` y la condición de `senders`, en `exp₃`.

## 5. Dependencias y usos

**De qué depende** (definición o lema leído en la línea citada):
- Part000: `NormLE`, `IsRich`, `Sites`, `Sparse`, `Signs`, `Conclusion`.
- Part003: `raw`, `tol`, `senders`, `width`, `log_power_large`, `numeric`.
- Part004: `Flat`, `fiber`, `corr`, `walsh`, `recode`, `Hits`, `flat_of_corr`, `degree_restriction`.
- Part005: `GGMT`, `Prepared`, `Query`, `regular`. Part006: `ClassBudget`, `paired_families`, `norm_to_each_word`, `query_estimate`.
- Part007: `Precount`, `Selected`, `OrdinaryData`, `select_data`, `usable_size`, `fiber_prior`.
- Part008: `moment_labels`, `choose_depth`, `momentCost`, `prior_signs`, `cutoff`, `log_power`, `exp_linear`, `tilt_window`.
- Part009 y 010: `Budget`, `family_bound`, `Ready`, `Ready.numerator`.
- Part012: `far_bound`, `reg_relations`, `mark_relations`, `suite`, `Allowed`, `eventually_allowed`.

**Quién lo usa.** Los tres lemas principales para la tasa:

| Lema | Uso posterior |
|---|---|
| `eventually_row_bound` | 014:1540 (con `ξ/8`, da `m`) y 014:1542 (con `δ`, da `g`) |
| `eventually_prior_bound` | 014:1547 (con `δ`) |
| `suite_estimate` | 014:1614 |

- Los tres terminan en `Post.parameters` y `Parameters.realize`, de Part014.
- `envelope` va a 014:1546, `eventually_condition` a 014:1654, `embed_traced` a 014:672 y `conditional_error` a 014:179.
- `TuningA` y `TuningB` se instancian en 014:1338 (`tuningA`) y 014:916 (`tuningB`).
- Fuera de Part014 encontré un solo uso: `pad_prepared`, en 017:556. Los demás aciertos del `grep` en Part015 a 036 son
  nombres comunes (`cost`, `word`, `cell`, `choose`); descarté así los que miré, no todos uno por uno.

## 6. Dónde se pierde

1. **`2^{d+1}`, línea 237 (y 249, 402).** Es la pérdida cara. `d ≍ (100C/l)·log(16D log 2/δ)`, porque `choose_depth` gana en
   cada paso un factor fijo `1 − Θ(l/C)`. Así `2^{d+1}` es exponencial en `C/l`, y entra en el umbral de `log L`.
2. **La raíz cuarta, líneas 238–241.** La condición es `(log L)⁴ ≥ B`, pero el filtro pide `log L ≥ B`.
3. **`e^{1/γ}`, líneas 1118 y 1133.** Con `γ = (log L)⁴/L`, vale `e^{L/(log L)⁴}`. Junto con `cost u` es el origen de `K`.
4. **`2^u`, líneas 1101–1102, 1105, 1129–1131, 1135 y 1754.** Aparece por las `2^u` trazas y los `2^u` conjuntos de pruebas;
   en 1131 entra como `2^{2u}·(2·2^u)³`. La línea 1129 obliga a `u ≤ (ξ/4)·log₂ n − 1` con `d = n^{−ξ/4}`.
   Para `u ≍ L/(log L)⁴` sobra lugar: `Slack` (014:700) lo paga con `log L ≥ c(1+abs(log ρ))/r`, `r = min(σ/2048, ξ/128)`.
5. **`ρ^u`, líneas 1100, 1102, 1878 y 1888.** Lo que se achica la celda en `u` pasos.
6. **`(log L)^{1099}` y `(log L)^{2198}`, líneas 217 y 28.** Condición absoluta aparte de `δ`: `(log L)^{2198} ≤ L` recién vale
   de forma sostenida desde `log L ≈ 2,2·10⁴`; con 1099 sería `≈ 1,0·10⁴` (cuenta numérica de `x = p·ln x`).
7. **`L^{u+1}`, líneas 827, 845, 873, 891 y 914.** Acá `u` es el de `Budget`, no el del banco. Descansa en `Budget.poly`
   (Part009:1130), que pide `e(2AL+1)^u + 1 ≤ L^{u+1}`, o sea `L` exponencial en `u ≍ A/ξ`.
8. **Pérdidas constantes:** `(1−δ)³` y 6 → 100 (1304–1306), `8γ` (1320). No cuestan altura.

## 7. Tres cambios baratos

**A. Profundidad rápida en `prior_depth` (013:248–262).** Baja la altura.
- Es el recorte del informe 40: el exceso `1/l − 1` decae con razón absoluta, así que alcanza `d ≍ C·log(D/(lδ))`.
- `2^{d+1}` pasa de exponencial en `1/l` a polinomial en `D/(lδ)`.
- 40 dice que compila hasta el teorema final. Su gate, el 169, figura «recién arrancado» en mi copia: **lo doy como ajeno y
  sin gate**. Lo que confirmo por lectura es que `prior_depth` es el único sitio que llama a `prior_density` y a `choose_depth`
  en este archivo, así que cambiarlo alcanza a `RowBound` y a `PriorBound` juntos.

**B. Usar la raíz que ya está en el enunciado (013:238 y 013:28).** Mejora el exponente, no la altura.
- En `prior_density` alcanza `log L ≥ max(1, B^{1/4})`, con `B = 8·2^{d+1}a/δ`. El informe 50 lo compiló.
- En `tilt_window` la condición es `(log L)^{56} ≥ 6A/ρ`: alcanza la raíz 56.
- Importa después de A: si `B` pasa a ser polinomial en `C`, la raíz multiplica por 4 (o por 56) el exponente que deja ese
  umbral. También achica el peso de la constante: `a ≥ 2^{655}C_b` entra como `2^{164}`.
- Sólo se nota en la tasa si ese umbral es el que manda.

**C. Cambiar `e^{−√L}` por `e^{−δL/100}` (013:17 y 013:984).** Mejora un umbral de `exp₃` sin bajarlo de altura.
- La hipótesis `e^{−√L} ≤ P` se usa en `total_uniform` (Part009:654) sólo por `prior_window` (Part008:1137), para obtener
  `P > 0` y `1/P ≤ e^{δL/100}`. Pedir esto último directamente elimina la condición `L ≥ (100/δ)²` y el 2198.
- Queda `L ≥ (100/δ)(log L)^{1099}`, del mismo tipo que la que ya pide `prior_scalar_pow`. En `1/δ` pasa de cuadrática a
  lineal con logaritmos.
- Hay que tocar cuatro enunciados: `Envelope.mass` (que no conoce `δ`, y pasaría a `Parameters`), `suite_estimate`,
  `Ready.numerator` (Part010:1385) y `Total` (Part009:634). **PARCIAL:** lo leí, no lo compilé.

**Descartados:**
- Cambiar la potencia 4 de `K` por otra: mueve la raíz y no la altura (40, `escala_iff`).
- En `embed`, controlar sólo los `≤ u` patrones que `H` va a pedir, en vez de los `2^u`. Los pasos sólo consultan el patrón
  de `H` en el vértice nuevo (013:1914), así que el término `2^u·n^{1/8}` bajaría a `u·n^{1/8}`. Pero el término de las
  pruebas, `2^u·5(ε/δ)²w`, no cambia, y ninguno de los dos manda.

## Qué queda probado

Nada nuevo en sentido formal. Es lectura de la fuente: enunciados, líneas, condiciones de los diez `∀ᶠ` y usos por `grep`.

## Qué no

- Las alturas son de los informes 16 y 40. No las rehíce.
- El cambio C no está compilado, y no busqué si algún otro frente ya lo hizo más allá de un `grep` en `review/enjambre/`.
- No leí enteros los archivos de los que depende.

## Primer paso que falla o falta

Para la tasa, falta el gate de 40 (encargo 169). Sin él, `prior_density` sigue contando en `exp₄` con 02 y 03.

## Siguiente paso concreto

1. Cerrar 169, mirando `prior_depth` y sus dos consumidores (013:397 y 013:412).
2. Si pasa, componer A con B: `prior_depth` con `d` rápido y umbral `log L ≥ max(1, B^{1/4})`.
3. Dejar C para cuando un umbral de `exp₃` en `1/δ` sea el que manda.

**Cobertura:** leí los 101 teoremas; la tabla de §2 describe 20.

ESTADO: PARCIAL — mapa de lectura: 101 de 101 teoremas leídos y 20 descritos; el único umbral alto propio es `prior_density` (013:235), que entra sólo por `prior_depth` (013:248).
