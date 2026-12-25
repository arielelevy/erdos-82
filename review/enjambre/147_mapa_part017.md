# Encargo 147 · Mapa de `Part017.lean`

24/12/2026. Un agente (`claude-opus-5-6`), sin subagentes, sin gate. Fuente: `~/howe82/Conjectures/Erdos/P82/` (sólo lectura,
nada recompilado). `Part017.lean` leído entero: 752 líneas, 35 teoremas y 23 definiciones, abreviaturas o estructuras.
`l. N` es siempre una línea de Part017; las de otros archivos llevan su nombre.

**Respuesta corta.** Es un archivo de armado. Tiene un solo `∀ᶠ` (l. 516, dentro de una definición) y no fija ninguna
escala que mande en la tasa. Para la tasa importan tres interfaces: `Trials` (l. 512), `cost` (l. 437) y `Entropic` (l. 680).

## 1. Qué hace

1. Elige palabra por palabra las adyacencias de un bloque nuevo, con las filas exactas y las columnas casi parejas (l. 11–226).
2. Si todos los bloques se aceptan y el perfil cierra, sale un regular inducido de orden `≥ k` dentro de `W` (l. 239–360).
3. Acota por unión la probabilidad de que falle la repetición adaptativa y extrae una cinta `ω` que sobrevive (l. 376–475).
4. Define `Trial` y `Trials`, y arma `Trials ⇒ SplitLemma` y `GGMT 2 H + Trials ⇒ F(n)/log n → ∞` (l. 489–563).
5. Aparte, traduce la forma entrópica de Marton a `GGMT` y conecta las sumas finitas con medidas (l. 575–749).

## 2. Definiciones y lemas principales (20)

| # | Línea | Nombre | Enunciado en una frase |
|---|---|---|---|
| 1 | 11 | `ideal` | Matriz fraccional objetivo: `r_x/\|Z\|`, más `(W/\|Z\| − a_z)/\|owner\|` si `x` es dueño. |
| 2 | 57 | `ideal_interval` | Si `p ± 5θ` está en `[β, 1−β]`, las filas distan `≤ 4θ\|Z\|` de `p\|Z\|` y el puntaje se aparta `≤ θ\|owner\|`, toda entrada de `ideal` está en `[β, 1−β]`. |
| 3 | 77 | `balance` | Con eso y el paso `Packet.Realizes β`, hay una matriz 0/1 con filas exactas `r_i` y columnas a distancia `≤ Packet.budget Z β` del promedio. |
| 4 | 151 | `received` | El bloque `t` cumple las cuentas con `x`, las pedidas por los bloques previos, y `Close K`. |
| 5 | 158 | `seen_word` | Los registros y la palabra determinan la columna: `seen = a_z + Σ_i u_{i,z}`. |
| 6 | 185 | `choose_words` | Existe una palabra `u` admisible tal que todo `t` que respete los registros y calce con `u` cumple `received`. |
| 7 | 239 | `Profile` | Paquete de condiciones finales: `k ≤ \|X\|`, `D` par, banco, y `K + \|cola\|·\|Z\| ≤ E`. |
| 8 | 283 | `Profile.complete` | `Profile` más todos los bloques listos dan `S ⊆ W` regular con `k ≤ \|S\|`. |
| 9 | 304 | `Offer` | Si los pedidos distan `≤ 4δ` de `μ`, hay un `t` con la propiedad pedida y `received`. |
| 10 | 313 | `Provides` | La máquina ofrece en cada paso: en el bulk por `emit`, en la cola por existencia. |
| 11 | 327 | `Provides.realize` | `Provides` más una repetición sin fallas dan los `N` bloques listos. |
| 12 | 354 | `Equipped.regular` | `Equipped` más `Passes` dan el regular de orden `≥ k`. |
| 13 | 384 | `Bounds` | Tres hipótesis: marca `≤ b`, terminal `≤ C·base`, mezcla `≤ D·producto`. |
| 14 | 404 | `Bounds.one` | Con mensaje y par fijos, la falla tiene probabilidad `≤ C·D·\|H\|·b`. |
| 15 | 441 | `Bounds.replay` | Con mensaje dependiente de `ω`, la falla total es `≤ cost`. |
| 16 | 465 | `Bounds.survival` | Si `v + cost < u`, hay `ω` de peso positivo con el cronograma cumplido, sin falla de dueño y con `Passes`. |
| 17 | 489, 504 | `Trial`, `Trial.regular` | Existencia de toda la maquinaria anterior; implica el regular de orden `≥ k` en `W`. |
| 18 | 512, 524 | `Trials`, `split_of_trials` | Un `W` rico sin `RefSplit` admite `Trial` con `k = ⌈A log n⌉`; eso implica `SplitLemma`. |
| 19 | 544, 561 | `construct_sample`, `limit_of_trials` | `GGMT 2 H` con `H ≥ 1` da `SampleConstruction`; sumando `Trials`, `F(n)/log n → ∞`. |
| 20 | 680, 686, 697 | `Entropic`, `quotient_bounds`, `gGMT_of_entropic` | `d(p, U_V) ≤ C·d(p,p)` para algún subgrupo `V` implica `GGMT m C`, con la misma `C`. |

**Los que no entran en la tabla.** `ideal_row` (17), `ideal_col` (30), `score_error` (41), `ownerMark_size` (127),
`received.accepted` (261), `Plan.ready.extend` (276), `tape_pos` (452), `dist_self` (585), `av_difference` (590),
`prob_difference` (602), `H_le_difference` (610), `card_pos` (624), `prob_uniform` (628), `H_uniform` (636),
`difference_uniform` (645), `H_difference_uniform` (657), `real_pmf` (720), `prod_singleton` (725) y `real_difference` (732).
Son identidades o pasos cortos.

## 3. Constantes y parámetros

| Línea | Constante | Qué es |
|---|---|---|
| 43 | `2U` | `score_error`: el puntaje se aparta del promedio a lo sumo el doble que del centro `C`. |
| 59–61, 190–194 | `4θ` y `5θ` | Tolerancia de filas y margen contra `β`; `5θ = 4θ + θ` del dueño. |
| 89, 189 | `Packet.budget Z β = 2\|Z\|/β + √\|Z\|` | Definido en Part016:2143. Es el error de columna y entra en `K`. |
| 250–252 | `2m`, `D`, `D − m` | Ajuste del banco para los originales llenos; objetivos del bulk y de la cola. |
| 307 | `4δ` | Tolerancia de los pedidos; es `4θ\|Z\|`. |
| 438 | `\|M\|·\|Pairs N B\|·C·D·\|H\|·b` | `cost`: cota de unión sobre todos los mensajes, pares y pruebas. |
| 499 | `a + cost < s` | Único margen que exige `Trial`. |
| 513 | `ρ, σ < 1/4` | Rango de riqueza; `A, M > 0` libres. |
| 514–515 | `τ` constante `≤ σ`, o `(log log n)^{−b}` | Las dos únicas ramas de `τ`. |
| 519 | `n^{1−τ/64}`, `n^{1−τ/16}` | Tamaños de `RefSplit` que se niegan. |
| 520 | `C(1+log(1/τ))·log n` y `exp(−(log log n)^M)` | Rango y error de `RefSplit`. |
| 521 | `⌈A log n⌉` | Orden del regular. |
| 550 | `a = expandedBound C + 2` | Parámetro de `Post.parameters`. `expandedBound C = 4 + 216·C·(2⁶⁴⁸+1)` (Part004:1469 y 1475). |
| 578 | `½`, `½` | `dist p q = H(p*q) − H(p)/2 − H(q)/2`. |
| 687–688 | `2` y `2` | `H(p/V) ≤ 2d`, `log\|V\| ≤ H(p) + 2d`; son el `2C` de `GGMT` (Part005:462). |

El archivo **no elige** valores: `β, p, θ, N, B, P, b, C, D` llegan por hipótesis y se fijan en Part028–035. La excepción es
`a` (l. 550). La constante de Marton llega de Part026:1865 y 1886: `64m³`, que vale `512` con `m = 2`.

## 4. `∀ᶠ`

| Línea | Dónde | Condición |
|---|---|---|
| 516 | `Trials` (definición) | `∀ᶠ n`: todo `G`, `W` con `\|W\| = n`, `Rich5 G W ρ σ` y sin `RefSplit` con los parámetros de l. 519–520 cumple `Trial G W ⌈A log n⌉`. Se prueba en Part036:253 (`direct_trials`). |

**Umbrales sin el símbolo `∀ᶠ`** (no agregan condición propia, salvo la intersección):
- l. 528: `split_of_trials` pasa el filtro de `Trials` a `SplitLemma` sin tocarlo.
- l. 547–551: `construct_sample` interseca tres: `Trace.bank_preparation` (Part014:1461, en `n`), `Condition.eventually_matrix`
  (Part014:1632, en `n`) y `Post.parameters` (Part014:1524, en `L = log n`).
- l. 562: el límite final, vía `conditional_limit` (Part001:1407).

Altura según los informes 26, 27 y 45, que no rehíce: `Trials` queda en `exp₃`; el tercer filtro de `construct_sample`
trae los cuellos de `exp₄`.

## 5. Dependencias y usos

Entradas, tomadas de `_gate38/_tmp/deps.tsv` (dependencias que extrajo el gate 38) y cotejadas a ojo con el texto:

| Parte | Qué usa Part017 |
|---|---|
| 000, 001 | `Law`, `Regular`, `Rich5`, `RefSplit`, `SplitLemma`; `SampleConstruction`, `conditional_limit` |
| 003, 004 | `Scale.width`; `Bank.AtScale`, `expandedBound` |
| 005 | Entropía: `H`, `H_mix`, `push`, `diffLaw`, `GGMT` |
| 007, 012, 013 | `Selected`, `OrdinaryData`; escalas de `Condition` y `SamplingScale.crop`; `pad_prepared` |
| 014 | `bank_preparation`, `eventually_matrix`, `Post.parameters`, `Parameters.realize` |
| 015 | `pool_of_ggmt`; `stopped_test_bound`, `fresh_coordinate_bound`, `adaptive_tests`, `message_bound`, `surviving_schedule` |
| 016 | `Controller`, `Replay.play`, `Plan.finish`, `ready.advance`, `Packet.online`, `Packet.budget` |

No aparecen dependencias directas de 002, 006 ni 008 a 011. El `import` es lineal: Part017 importa sólo Part016.

Quién lo usa (`grep` en 018–036, más el mismo `deps.tsv`):

| Lema o definición | Uso |
|---|---|
| `choose_words` | Part030:870, en `Visit.Passed.works` |
| `Bounds`, `Bounds.survival` | Part030:1208 (se construye); Part035:783, 860 y 876 |
| `cost` | Part030:101 (`cost_bound`), 118 (`margin`), 218, 271 y 357; Part035:784–785, 861–862, 942–943 |
| `limit_of_trials` | Part027:9 (`from_direct`), y de ahí `target` en Part036:262 |
| `Trials`, `Trial` | Part035:2019 (`trials_of_single`), Part036:253; `trial_of_laws`, Part035:764 |
| `Profile`, `Provides`, `Equipped` | Part030:1339–1358, Part032:163 y 248, Part035:789, 901, 912, 1255 y 1470 |
| `gGMT_of_entropic`, `Entropic` | Part026:1887 y 1865 |
| `real_difference`, `dist`, `uniform`, `real_pmf` | Part023:1316–1324, Part026:1865–1882 |

`score_error` (l. 41) no aparece por nombre ni en el resto de Part017 ni en 018–036.

## 6. Dónde se pierde

Part017 no contiene ningún factorial, ninguna exponencial iterada ni potencias altas de `log`. Lo que hay:

1. **Unión sobre mensajes, l. 438 (vía Part015:1987).** `cost` lleva el factor `|M|` entero. En el uso
   `|M| = (1+Hk)^{T·J²}` (Part030:146), así que se exige `T·J²·log(1+Hk) ≤ (τ/4096)·log n`. Es la única pérdida
   exponencial del archivo. Afecta la rama `SplitLemma`.
2. **Cambio de medida, l. 393–396.** Los factores `C` y `D` multiplican todo. En el uso `C = 2·exp(τ/4096·log n)`
   (Part030:363) y `D ≤ Z`.
3. **Constante de Marton, l. 697.** `C` pasa sin pérdida, pero acá se enchufa `64m³`: `H = 512` en `limit_of_trials`, y
   `64q³` para cada primo `q ≤ Q` en la rama `SplitLemma` (Part034:220).
4. **Exponentes `τ/64` y `τ/16`, l. 519.** Son los de `SplitLemma` (Part000:543). Fijan cuánto se achican los
   conjuntos y pesan como constante en `1/ξ`; no seguí esa cadena.
5. **Rango `C(1+log(1/τ))·log n`, l. 520.** Esa `C` es la `D` de la rama directa: `K_r ≍ C⁴log⁴C` según el informe 67
   (`K_r ~ 8CP·log D₀`, `log D₀ ≍ C³log⁴C`), no releído.
6. **Cambio de variable `L = log n`, l. 547–550.** Todo umbral `T` en `L` cuesta `n ≥ e^T`. Es parte del enunciado,
   no una pérdida que se pueda sacar acá.
7. **Error de columna `2|Z|/β`, l. 89.** Es lineal en `1/β` y obliga a que la cola tenga del orden de `1/(βθ)` bloques
   (`Plan.slack`, Part016). Es polinomial.

`expandedBound` (l. 550) trae un `2⁶⁴⁸`, pero es absoluta; el informe 67 la da por despreciable.

## 7. Tres lugares donde tocar

Las tres son **PARCIAL**: cuentas de papel, nada compilado.

**(a) El grado de `64m³` en `Entropic` (l. 680), para `m` primo impar.** Es el único que movería el exponente de la tasa.
El informe 67 da `depth ≍ C⁵log⁶C`, con tres de las cinco potencias salidas de `log D₀ ≍ Q³log C` y `Q ≍ C log C`. Si
`Entropic q (c·q^a)` valiera para los primos `q`, la misma cuenta daría `depth ≍ C^{2+a}·log^{3+a}C` (con `a = 3` recupera
`C⁵log⁶C`), y en la tasa candidata el exponente `1/5` pasaría a `1/(2+a)`. Part017 no cambia: `gGMT_of_entropic`
(l. 697) vale con cualquier `C`. Lo caro es la entrada, el teorema de Part026:1804, y habría que cambiar también
`entropyConstant` (Part034:220). **ABIERTO:** si existe una cota con `a < 3`; no busqué bibliografía. Hereda además las
salvedades de 67, que no tiene gate.

**(b) La constante `H = 512` para `m = 2` (l. 561).** `limit_of_trials` acepta cualquier `H ≥ 1`. En la cuenta de 67, `H` entra
dos veces de forma casi lineal en `K_∞` (`51200 = 100·512` y `51300 = 100·513`). Con otro teorema para `m = 2` y constante `h`, `K_∞`
bajaría cerca de `(512/h)²` y la `c` candidata subiría cerca de `(512/h)^{2/5}`. No cambia el exponente ni la altura. Es
barato en Part017 y Part027:8, pero pide formalizar o importar ese teorema.

**(c) La holgura de `cost` (l. 437 y 469).** `Trial` sólo pide `a + cost < s`. El uso toma `b ≤ Z^{−50}` y obtiene
`cost ≤ 2/Z⁴⁴` (Part030:101–116), cuando `margin` (Part030:118) sólo gasta `cost ≤ 1/8` y `|Q|·r ≤ 1/16`. Rehice la cuenta:
`cost ≤ Z·Z²·2Z·Z·Z·b = 2Z⁶b`, así que con `Z ≥ 16` alcanza `b, r ≤ Z^{−7}`: `2/Z ≤ 1/8` y `Z²·Z^{−7} ≤ 1/16`.
A `b = exp(−50·(τ/4096)·log n)` fijo, `Z` podría ser `b^{−1/7}` en vez de `b^{−1/50}`, y el presupuesto de mensajes del punto
6.1 crecería un factor `50/7 ≈ 7,1`. Sólo mejora una constante de la rama `SplitLemma`, que hoy no manda. No verifiqué
que los demás usos de `Z` en Part030–035 toleren el cambio.

**Lo que no conviene tocar.** `quotient_bounds` (l. 686): de l. 657 y 636 sale la identidad
`2·H(p/V) + (log|V| − H(p)) = 2·d(p, U_V)`. El 2 de la primera cota se alcanza cuando `p` es uniforme en una unión de
coclases de `V`, y el de la segunda cuando `p` está concentrada en una coclase (`H(p/V) = 0`). Ninguno baja por separado;
sólo se podría conservar la suma.

## Cierre

**Qué queda probado.** Nada nuevo: es un mapa de lectura.

**Qué no.** No rehíce las alturas (`exp₃`, `exp₄`) ni la cadena `C⁵log⁶C`; vienen de los informes 26, 27, 45 y 67.
No recompilé nada. De los archivos vecinos leí sólo los fragmentos citados.

**Primer paso que falta.** En 7(a), saber si hay una cota entrópica de Marton para torsión `q` con dependencia menor que `q³`.

**Siguiente paso concreto.** Buscar esa cota en la bibliografía. Si existe con `a < 3`, rehacer la tabla de 67 con `c·q^a` y
revisar si `log d_q ≍ q^a·log C` sigue siendo la exigencia que manda.

ESTADO: PARCIAL — mapa de lectura: los 35 teoremas del archivo leídos y listados, y 20 filas con los principales (16 de los 35 teoremas, más definiciones); mejoras de la sección 7 sin compilar ni gate.
