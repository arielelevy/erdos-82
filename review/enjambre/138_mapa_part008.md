# 138 · Mapa de `Part008.lean`

Autor: un agente (Fable 5.2), sin gate. Mapa de lectura, 24/12/2026.
Fuente: `~/howe82/Conjectures/Erdos/P82/Part008.lean` (existe; 2069 líneas; sólo lectura, no se recompiló).
Conteo por `grep`: **125 `theorem`** y **20 `def`/`structure`**, en 21 secciones `Source*`.

**Qué leí y qué no.** Leídas enteras, con sus pruebas: l. 875–1439 (CBS Base/Decay, ScaleCB, Count, Tail) y
l. 1941–2069 (CBSArc); además `choose_depth` y `cb_moment` (417–453). Del resto (1–874 y 1441–1940) leí
**sólo los enunciados** de los lemas que figuran abajo, no las pruebas; los lemas auxiliares de `Pairing`
(163–338), `Ent` binario (466–578), `Angle`/`Arc` box (1448–1811) quedan **sólo por nombre**.
Las definiciones de `senders`, `raw`, `tol`, `log_power_large`, `tol_le`, `Angle.loss`, `rowError` están en
Part003/Part006 y las leí ahí (líneas citadas).

## 1. Qué hace el archivo

1. Es un archivo de **servicio**: no tiene teorema propio de grafos; junta siete bloques independientes.
2. **Entropía/energía (3–455):** bajo `GGMT m C` y `Cap p l`, la energía de la `j`-ésima convolución diádica
   decae (`cap_decay`, `cap_energy`) y de ahí sale una cota de momentos de Fourier de orden `g = 2^{j+1}` (`cb_moment`).
3. **Espectro y signos (456–874):** caracteres binarios, suma de Walsh, y `prior_signs`: los signos de la ley
   a priori condicionada a un átomo están `τ·M/(|Z|·masa)`-cerca de independientes.
4. **Aritmética asintótica de escala (875–1439 y 1941–2069):** todos los «para `L` grande» que consume el
   teorema CB local de Part009: ventana de tilt, normalizador, conteo de patrones, cola, arcos.
5. **Análisis del arco (1441–1940):** integrales en la caja `(−π/2, π/2]^J`, centrado de la función característica
   binomial, pérdida de fase y los radios `radiusX`, `radiusY` del argumento convexo.

## 2. Definiciones y lemas principales (20)

| # | Línea | Nombre | Enunciado en una frase |
|---|---|---|---|
| 1 | 72 | `Ent.cap_decay` | Con `GGMT m C`, `C ≥ 1`, exponente `m`, `Cap p l`, `0 < l ≤ 1`: `log|F| − (−log energy(dyad p j)) ≤ 2 log|F|·exp(−l·j/(100C))`, para todo `j`. |
| 2 | 100 | `Ent.cap_energy` | Si además `100·C·log 8 ≤ l·j`, entonces `energy(dyad p j) ≤ |F|^{−3/4}`. |
| 3 | 402 | `Ent.moment_labels` | Si `b ≤ K·a` punto a punto y `Cap (push a f) l`: `Σ_z |Σ_x b(x) s(z,f(x))|^{2^{j+1}} ≤ exp(2 log|F|·e^{−lj/(100C)} + 2^{j+1} log K)`. |
| 4 | 429 | `Ent.cb_moment` | Para `D, ε > 0` existen `g` par y `δ > 0` (dependen de `C, l, D, ε`) tales que, si `log|F| ≤ D·L` y `b ≤ e^{δL} a`, el momento `g`-ésimo es `≤ e^{εL}`; vale para **todo** `L ≥ 0`, sin `∀ᶠ`. |
| 5 | 658 | `Spectrum.short_mass` | Si ningún par de frecuencias `τ`-grandes suma `r`, la masa del átomo torcida por `χ_r` en la fila `i` es `≤ τ·M/|Z|`. |
| 6 | 756 / 840 | `Spectrum.prior_signs` / `Ent.prior_signs` | La ley a priori condicionada al átomo cumple `Moment.Signs` con error `τ·M/(|Z|·masa)`; la versión `Ent` pone `M = momentCost C l (log|F|) K d` y pide `2^{d+1}+2 ≤ |I|`. |
| 7 | 832 | `def momentCost` | `exp(2R·e^{−l·d/(100C)} + 2^{d+1}·log K)`. |
| 8 | 881 | `def CBS.cutoff` | `cutoff A L = ⌊A·L/(10·log(A·L)^325)⌋`. |
| 9 | 891 | `cutoff_large` | Para `A ≥ 1`, `p`, `X`: `∀ᶠ L`, `X·(log L)^p ≤ cutoff A L`. |
| 10 | 1032 | `tilt_window` | Para `A ≥ 1`, `η > 0`: `∀ᶠ L`, todo `h` con `|h − senders/2| ≤ 3·tol A L` cumple `|2h/senders − 1| ≤ η`. |
| 11 | 1048 | `moment_window` | Ídem, y además `h/senders ∈ [1/4, 3/4]` y `240(|2h/senders − 1| + 32/√senders) ≤ e^{−R}`. |
| 12 | 1072 | `M_pos_uniform` | En esa ventana, `‖Angle.M‖ ≤ ((97/100)^3)^l·(1/16)` para `0 < l ≤ senders`. |
| 13 | 1085 | `normalizer` | `∀ᶠ L`, `36·√senders·(4/5)^{senders−3} ≤ L^{−N}`. |
| 14 | 1107 | `norm_power` | Si `k ≤ 2AL` y `0 ≤ x ≤ Angle.loss(senders)`: `(1+x)^k ≤ 2` y `k·x·(1+x)^k·64 ≤ L^{−N}`. |
| 15 | 1339 | `pattern_uniform` | Si `v ≤ e^{δL/1000}`, `d ≤ L^C`, `n ≤ senders`, `s ≤ 3`: `v·d^n·v^s ≤ e^{δL/100}`. |
| 16 | 1355 | `restoration_uniform` | Con lo anterior, `k ≤ 2AL`, `M, D^{-1} ≤ e^{δL/100}`: `(n+1)·e^{−δL}·M/D·(patrones)·(1+loss)^k ≤ L^{−N}`. |
| 17 | 1399 | `tail_uniform` | El error de cola `(1+loss)^k·(2^s)^u·((1+0,97^n)^k(1+d·0,97^{cutoff})^n(1+e·(2^s/16)^{cutoff}) − 1) ≤ L^{−N}`, con `n+s = senders`, `s ≤ 3`, `u ≤ 2`, `d, e ≤ L^C`. |
| 18 | 1819 / 1842 | `def Arc.loss`, `scale_envelope` | `loss t d = (432·384³ + 216·64·d)/t + 5√t(4/5)^t`; la envolvente por arcos cuesta `e^{|J|·loss}` cerca y `(5√t)^{|J|}` lejos, por átomo `∏ 2B(p_j,t,h_j)`. |
| 19 | 1891 / 1895 | `def radiusX`, `radiusY` | `radiusX = (1+K·i)·δ·M·(1+ε·e^{r₀/4})^i`; `radiusY = 2·z·K·(e^{−r₀/64} + ε + γ)^i`. |
| 20 | 2044 | `integrated_uniform` | `(radiusX·e^{k·loss} + radiusY·(5√senders)^k)/P ≤ L^{−N}` con `k ≤ 2AL`, `senders−3 ≤ n ≤ senders`, `z ≤ e^{DL}`, `d ≤ g+4`, `R ≥ 64 log^27 L`, `P^{-1} ≤ e^{δL/100}`. |

Otros que se usan fuera: `prior_window` (1136), `row_uniform` (1152), `counts` (1164), `demand_range` (1176),
`sender_range` (1187), `integrated` (1861), `radius_inner_scalar` (1899), `radius_outer_scalar` (1919),
`binaryOrthogonal` (567), `log_sign_moment` (331).

## 3. Constantes y parámetros que fija

Heredados (Part003:616–622), que este archivo explota: `raw L p = L/log^p L`; **`senders L = 2⌈raw L 24/2⌉ ≈ L/log^24 L`**;
**`tol A L = A·L/log^80(A·L)`**.

| Línea | Constante | Papel |
|---|---|---|
| 75, 102, 833 | `1/(100C)` en `exp(−l·j/(100C))`; `100·C·log 8` | tasa de contracción de la energía por paso diádico; profundidad para llegar a `|F|^{−3/4}` |
| 55 | `13·C` | constante del paso `cap_contraction` |
| 103 | `3/4` | exponente de energía final |
| 363, 377 | `K^{2^j}`, `K^{2^{j+1}}` | costo del cambio de medida tras `j` duplicaciones |
| 441 | `δ = ε/2/2^{j+1}`, `g = 2^{j+1}` | parámetros de `cb_moment`; `j > 100C·log(4D/ε)/l` (l. 421) |
| 881 | **325** | exponente de log en `cutoff` |
| 1037 | **56 = 80 − 24** y `6A/η` | `3·tol/senders ≤ 6A/log^56 L` |
| 1051 | 240, 32, `η = e^{−R}/480`, `(32/η)²` | ventana de momentos |
| 1075, 1390, 1403 | `97/100`, `(97/100)^3`, `1/16` | razón geométrica de `M` y de la cola |
| 1087 (Part006:33) | `36·√t·(4/5)^{t−3}` | `Angle.loss` |
| 1110 | `8^2`, cota 2 | `rowError` con `u ≤ 2` |
| 1137 | `exp(−√L)`, `δL/100`, umbral `(100/δ)²` | piso del prior |
| 1202–1204, 1341 | `X/1000`, `X/200`, `X/100` | reparto del presupuesto `δL` en el conteo de patrones |
| 1214 | 64 = `(2²)³` | marcas `m ≤ 3`, `t ≤ 2` |
| 1226, 1258, 1273 | `200 ≤ X`, `20 ≤ X`; salidas `e^{−X/2}`, `e^{−X/8}`, `e^{−X/4}` | con `X = δL` |
| 1296 | `64·S ≤ r`, `4 ≤ S` | `mid_bound` |
| 1406 | 768, 128 (1111) | umbrales numéricos de `L` |
| 1820, 1966 | `432·384³ + 216·64·d` (= 24 461 180 928 + 13 824 d) | `Arc.loss` |
| 1992, 2015 | **`R ≥ 64·log^27 L`**, `γ = exp(−log^27 L)` | radio del arco; 27 = 24 + 3 (l. 1959) |
| 2054 | `ε = δ/(200A)` | pérdida de arco admitida |

Parámetros libres que entran por argumento (los elige quien llama): `A ≥ 1`, `δ > 0`, `η > 0`, `D ≥ 0`, `N`, `C`, `g`, `R`.

## 4. Cada `∀ᶠ` (todos son `∀ᶠ L : ℝ in atTop`; 28 enunciados, `grep -c` = 28)

Columna «umbral»: lo que la prueba pide de `L`, leído en el `filter_upwards`. «pol.» = polinomial en los parámetros
salvo logaritmos; «exp» = exponencial de una potencia de los parámetros. Es lectura mía, no teorema.

| Línea | Lema | Condición | Umbral que pide |
|---|---|---|---|
| 885 | `log_power` | `X·log^p L ≤ L` | pol.: `L/log^p L ≥ X` |
| 892 | `cutoff_large` | `X·log^p L ≤ cutoff A L` | pol.: `A·L ≥ 20·max(X,1)·log^{p+325}(AL)`, `log L ≥ 1` |
| 916 | `senders_large` | `X·log^p L + 3 ≤ senders L` | pol.: `L ≥ (X+3)·log^{p+24} L` |
| 928 | `senders_upper` | `senders L ≤ L` | `raw L 24 ≥ 2`, `log L ≥ 2` |
| 940 | `log_count` | `2AL ≤ L²` | `L ≥ 2A` |
| 946 | `sender_log_small` | `senders·C·log L ≤ εL` | **exp:** `log L ≥ max(2C/ε, 1)` (la prueba sólo usa `log^23 L ≥ 2C/ε`) |
| 1033 | `tilt_window` | ver §2 fila 10 | **exp:** `log^56 L ≥ 6A/η` |
| 1049 | `moment_window` | ver fila 11 | `tilt_window` con `η = e^{−R}/480` y con `1/2`; `senders ≥ (32/η)²` |
| 1073 | `M_pos_uniform` | ver fila 12 | `moment_window` con `R = log 16`; `senders ≥ 2` |
| 1086 | `normalizer` | ver fila 13 | `senders ≥ 5(2+N)·log L + 3`, `L ≥ 36` |
| 1108 | `norm_power` | ver fila 14 | `normalizer (N+3)`, `L ≥ 2A`, `L ≥ 128` |
| 1137 | `prior_window` | `e^{−√L} ≤ P ⇒ P^{-1} ≤ e^{δL/100}` | pol.: `L ≥ (100/δ)²` |
| 1153 | `row_uniform` | `rowError(senders,k,u) ≤ L^{−N}` | `norm_power` |
| 1165 | `counts` | ventana ⇒ `p ∈ [¼,¾]`, `p·t = h`, `240(…) ≤ 1/16` | `moment_window (log 16)` |
| 1177 | `demand_range` | `|h − t/2| ≤ 1 + tol ⇒ ≤ 3 tol` | `tol A L ≥ 1` |
| 1188 | `sender_range` | `12 ≤ senders`, `g < n`, `2(b+1+g) ≤ senders` | `senders ≥ 12 + 2g` |
| 1319 | `linear_log` | `C·log L ≤ δL` | pol.: `L/log L ≥ C/δ` |
| 1326 | `exp_linear` | `e^{−δL} ≤ L^{−N}` | `linear_log δ N` |
| 1332 | `exp_senders` | `senders + 1 ≤ e^{δL}` | `linear_log δ 2`, `L ≥ 2` |
| 1340 | `pattern_uniform` | ver fila 15 | **exp:** `sender_log_small C (δ/200)`: `log L ≥ 400C/δ` |
| 1356 | `restoration_uniform` | ver fila 16 | `pattern_uniform`, `norm_power`, `δL ≥ 200`, `exp_senders (δ/100)`, `exp_linear (δ/2) N` |
| 1390 | `support_decay` | `d·x^{cutoff} ≤ L^{−N}` si `d ≤ L^C`, `x ≤ 0,97` | `cutoff ≥ (C+N)/0,03·log L` |
| 1400 | `tail_uniform` | ver fila 17 | `L ≥ 768`, `norm_power`, `senders ≥ (N+3)/0,03·log L + 3`, `support_decay` ×2 |
| 1948 | `many_regular` | `senders ≤ n+3 ⇒ C·L·log L ≤ n·log^27 L` | **exp:** `log² L ≥ 2C`, `senders ≥ 6` |
| 1965 | `arc_loss_small` | `d ≤ g+4 ⇒ Arc.loss(senders, d) ≤ ε` | pol.: `senders ≥ 2(432·384³ + 13824(g+4))/ε`, `L ≥ 2/ε`, `normalizer 1` |
| 1992 | `near_uniform` | `radiusX(…) ≤ e^{−δL/4}` | `L ≥ (100/δ)·log L`, `δL ≥ 20`, `log L ≥ 1` |
| 2013 | `mid_uniform` | `radiusY(…)·(5√senders)^k ≤ e^{−δL/4}` | `many_regular (4+4D+δ)` y `(δ+16A)`, `L ≥ 5`, `log L ≥ 4` |
| 2046 | `integrated_uniform` | ver fila 20 | los tres anteriores con `ε = δ/(200A)`, `δL ≥ 20`, `L ≥ (8N/δ)·log L` |

Las demás apariciones de `∀ᶠ`/`eventually` (l. 886–1997) son los `filter_upwards` de esas mismas pruebas, no enunciados nuevos.
`cb_moment` (429) **no** tiene `∀ᶠ`: vale para todo `L ≥ 0`, y el costo va a `g` y `δ`.

## 5. Dependencias

**Hacia atrás.** Un solo `import`: `Part007` (l. 1), que arrastra la cadena. Lo que usa por nombre: Part003 (`raw`, `tol`,
`senders`, `senders_low/high`, `raw_tendsto`, `senders_tendsto`, `log_power_large`, `tol_le`), Part005 (`energy`,
`GGMT`, `Angle.M_geometric`), Part006 (`Angle.loss`, `rowError`). `Cap`, `dyad`, `push`, `Prob`, `Moment.Signs`,
`Fourier.mass/cond`, `b`, `B`, `meanArc` vienen de Part000–007; no ubiqué su línea.

**Hacia adelante** (`grep -lw` del nombre en los otros Part; un nombre corto como `counts` puede dar homónimos):

| Lema | Lo usa |
|---|---|
| `tilt_window` | Part009:1845, Part013:28 (`envelope`) |
| `integrated_uniform`, `restoration_uniform`, `tail_uniform`, `row_uniform`, `prior_window` | Part009:654–656 (un mismo `filter_upwards`, con `N+1`) |
| `sender_range`, `demand_range`, `counts` | Part009:1893 (`counts` aparece además en Part028/030/035, sin verificar que sea el mismo) |
| `cutoff_large` | Part009:1768 |
| `def cutoff` | Part009, 010, 012, 013, 014 |
| `Ent.prior_signs`, `moment_labels` | Part013:194, Part013:171 |
| `cap_energy`, `log_sign_moment` | Part015 (1340) |
| `binaryOrthogonal` | Part014 |
| `integrated`, `radius_inner_scalar`, `radius_outer_scalar` | Part010 |
| `pattern_uniform`, `moment_window`, `near_uniform`, `mid_uniform`, `many_regular`, `arc_loss_small`, `support_decay`, `M_pos_uniform`, `cb_moment`, `short_mass`, `precondition`, `scale_envelope` | sólo dentro de Part008 (cero apariciones fuera) |

Consecuencia para la tabla de `AGENTS.md`: `pattern_uniform` (Part008:1339) no se cita fuera; entra al resto sólo por
`restoration_uniform` → Part009:655.

## 6. Dónde se pierde cuantitativamente

1. **Potencias de logaritmo fijas** (l. 881; Part003:619, 622): `senders = L/log^24`, `tol = AL/log^80`, `cutoff = AL/(10 log^325)`,
   `R ≥ 64 log^27` (1992). Son pérdidas polilogarítmicas en `L`: no cambian la altura de ningún umbral.
2. **Umbrales exponenciales en un parámetro** (lo que puede subir un nivel de `exp`): `tilt_window` (1037: `L ≥ exp((6A/η)^{1/56})`),
   `pattern_uniform` vía `sender_log_small` (1343, 948: `L ≥ exp(400C/δ)` tal como está escrito; la prueba sólo necesita
   `exp((400C/δ)^{1/23})`, l. 952), `many_regular` (1951: `L ≥ exp(√(2C))` con `C = 4+4D+δ` o `δ+16A`, l. 2017–2018).
   Coincide con que la cabecera nombre `tilt_window` y `pattern_uniform` como cuellos. **La altura final depende de cómo
   Part009/013 eligen `η`, `δ`, `D`, `C`, que no leí:** este archivo aporta un nivel de `exp` sobre esos parámetros, no más.
3. **Doble exponencial en la profundidad** (363, 377, 833, 441): `K^{2^{j+1}}`, `g = 2^{j+1}`, `δ = ε/2^{j+2}` con
   `j ≈ 100C·log(4D/ε)/l`. O sea `g ≈ (4D/ε)^{100C·ln 2/l}` y `δ ≈ ε·(ε/4D)^{69C/l}`: potencia alta de `D/ε`. Si ese `δ`
   llega a `pattern_uniform` o `prior_window`, el umbral pasa a `exp` de una potencia enorme de `D/ε`. No verifiqué el cableado.
4. **Exponenciales del presupuesto `δL`** (1226–1308): se gastan fracciones fijas (`X/1000`, `/100`, `/50`, `/8`, `/4`, `/2`);
   son constantes, sin efecto en la tasa.
5. **Constante de arco** `432·384³ ≈ 2,4·10¹⁰` (1820, 1966): pide `senders ≥ 4,9·10¹⁰·200A/δ`. Polinomial en `A/δ`, enorme en valor.
6. **Ventana de momentos** (1051–1056): `senders ≥ (32·480·e^R)²`; con `R = log 16` es `≈ 6·10¹⁰`. Polinomial en `e^R`.
7. No hay factoriales en el archivo (`grep -ci factorial` = 0).

## 7. Tres cambios baratos

1. **`sender_log_small` (946–953): pedir `log^23 L ≥ 2C/ε` en vez de `log L ≥ 2C/ε`.** La prueba ya sólo usa `h2 : 2C/ε ≤ log^23 L`
   (l. 952); el filtro de l. 948 es más fuerte de lo necesario. Cambiar `eventually_ge_atTop (max (2*C/ε) 1)` por
   `log_power_large 23` baja el umbral de `pattern_uniform` de `exp(400C/δ)` a `exp((400C/δ)^{1/23})`. No baja la altura
   (sigue siendo un `exp`), sí el tamaño. PARCIAL: leído, no compilado. El encargo 39 trata este recorte; no lo cotejé línea a línea.
2. **`pattern_uniform` (1341): `d ≤ L^C` es lo que fuerza el `exp`.** `d^n ≤ exp(C·senders·log L) = exp(C·L/log^23 L)` y se compara con
   `exp(δL/200)`. Si quien llama (Part009:655, con `C = v`) pudiera dar `d ≤ polylog L` o `n ≤ δ·L/log L`, el umbral sería
   polinomial en `1/δ`. ABIERTO: depende de qué es `d` en Part009, no leído.
3. **`tilt_window` (1037): el exponente 56 sale de `80 − 24`.** La condición es `log^56 L ≥ 6A/η`. Subir el 80 de `tol` (Part003:619)
   achica la ventana y baja el umbral a `exp((6A/η)^{1/(p−24)})`, pero `tol` se usa en otros archivos como ancho de ventana de
   demanda (p. ej. `demand_range`, 1177, pide `tol ≥ 1`), así que no es local. Tampoco baja la altura: para eso `η` tendría que
   poder depender de `L` (por ejemplo `η = 1/polylog L`), y entonces `tilt_window` vale sin umbral exponencial. ABIERTO.

## Qué queda probado

Nada nuevo: es un mapa. Lo que consta por lectura directa de la fuente: los enunciados de §2, las constantes de §3 y los
filtros de §4, con sus líneas.

## Qué no

No leí las pruebas de l. 1–874 ni de 1441–1940. No leí Part009/010/013, así que **no sé qué valores toman `η`, `δ`, `D`, `C`, `N`**
al llamar; las alturas de §6 son relativas a esos parámetros. La columna «umbral» de §4 es lectura, sin compilar ni gate.

## Primer paso que falta

Leer Part009:640–660 y 1840–1900, y Part013:20–30 y 160–200, para saber con qué `η`, `δ` se instancian `tilt_window`,
`restoration_uniform` y `prior_signs`.

## Siguiente paso concreto

Aplicar el cambio 1 de §7 en una copia (una línea en `sender_log_small`) y recompilar Part008–009; cotejar con el informe 39.

ESTADO: PARCIAL — cubiertos 20 lemas/definiciones principales con enunciado (más 10 por nombre y uso) de 125 teoremas y 20 definiciones; los 28 `∀ᶠ` listados; pruebas leídas sólo en l. 875–1439 y 1941–2069.
