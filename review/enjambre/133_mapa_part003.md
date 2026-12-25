# 133 · Mapa de `Part003.lean`

24/12/2026. Un agente (Opus 5.6), sin subagentes, **sin gate**. Fuente: `~/howe82/Conjectures/Erdos/P82/` (existe; sólo
lectura, no recompilé). La sesión anterior no dejó archivo: esto se hizo entero en la reanudación.

- **Cobertura:** leí las 2137 líneas: 23 secciones, 122 `theorem` y 52 `def`/`abbrev`/`structure`. En §2 describo 20 entradas.
- De otros archivos leí sólo los tramos citados en «Qué no».
- **Notación:** `ℓ = log L`, `t = senders L`, `q = width L`, `m = mult L`, `tol = tol A L`. «:123» es una línea de `Part003`.

## 1. Qué hace, en cinco líneas

1. **Redondeo (:3–392).** Si la matriz de signos `Z` es `Good`, todo vector entero de norma `≤ q/5000` es `Σ_j Z_ij c_j` con
   `|c_j| ≤ m` entero. Es un método del círculo: masa central positiva contra un borde chico.
2. **Palabras (:393–609, 814–924).** Una familia uniforme de `t` palabras de largo `q` es a la vez redondeable y balanceada, salvo probabilidad `< δ`.
3. **Escalas (:610–813, 925–1302).** Fija `t ≈ L/ℓ²⁴`, `q ≈ L/ℓ⁸`, `m ≈ 20 log q`, `tol ≈ AL/ℓ⁸⁰`, y prueba que el costo de momentos queda `< 1`.
4. **Enganche (:1303–1391).** `numeric`, `wordOK` y `Accurate` empaquetan lo anterior; `at_scale` entrega `HasSample G (A/2·L)`.
5. **Banco (:1392–2137).** Construcción finita y exacta de los «gadgets» que corrigen grados: bloques, cables, transferencias
   y su ensamblaje. Es combinatoria sin asintótica.

## 2. Definiciones y lemas principales (20)

| Línea | Nombre | Enunciado en una frase |
|---|---|---|
| 17 | `measure_good` | Con `Scale` y potencial fuertemente convexo, el conjunto `{G Z = 0}` lleva al menos `7/8` de la masa en la bola de radio `r`. |
| 289 | `Convexity.exp_square` | Si `g ≥ 0` es `R`-Lipschitz, se anula en media masa y `K R²/β ≤ 1/16`, entonces `∫ e^{−V} e^{K g²} ≤ masa·(1 + 64e²·K R²/β)`. |
| 347 | `center_lower` | La parte real de la integral central supera `masa/4`. |
| 381 | `Round82.rounding` | `Scale` + `Good b Z` ⟹ todo `d` entero con `‖d‖ ≤ 4q/20000` es `Z c`, con `\|c_j\| ≤ m`. |
| 516 | `Shift.bit_failure` | `P(no Balanced) ≤ 4/q¹⁹`, con umbral `⌊10·t·log q⌋` para el cuadrado del desvío. Pide `t` par y `q ≥ 2`. |
| 581 | `Shift.word_failure` | `P(no (Good ∧ Balanced)) ≤ errorRate t q b + 4/q¹⁹`. |
| 616–638 | `raw`, `tol`, `senders`, `width`, `mult` | Las cinco escalas (valores en §3). |
| 751 | `Scale.matrix` | Para `L` grande, `0 < t ≤ q/(log q)³` y `20 log q ≤ m`. |
| 795 | `Scale.bank` | Para `L` grande, `t` es par, `t ≤ qm = 2^h` y `32(⌊10 t log q⌋+1) ≤ qm`. |
| 821 | `eventual_lift` | Existe `b` absoluto tal que, para `q` grande, `t ≤ q/log³q` y `m ≥ 20 log q`, `Good b` implica `Rounded w m (q/5000)`. |
| 914 | `scaled_words` | Para cada `δ > 0` y `L ≥ L₀(δ)`, la probabilidad de que las palabras a escala `L` no sean redondeables y balanceadas es `< δ`. |
| 977 | `cost_lt` | Con `L ≥ 16`, `k ≤ L²/16`, `128·max(1, kt) ≤ R²` y errores chicos, `Moment.cost(…, R/2) < 1`. |
| 1093 | `budget_strict` | Para `A ≥ 1`, `c > 0` y `L ≥ L₀(A,c)`, todo `k` con `\|k − AL\| ≤ tol` cumple siete cotas, entre ellas `k(1+tol) ≤ t²` y `cost < 1`. |
| 1327, 1341 | `numeric`, `eventually_numeric` | `finish_budget` con `c = 1/5000`, como predicado; vale para `L ≥ L₀(A)`. |
| 1356 | `Post.at_scale` | `numeric` + sitios + palabras buenas + `Accurate` ⟹ `HasSample G (A/2·L)`. |
| 1462 | `internal_exists` | Hay un grafo sobre `S × Bool` con grados `\|S\|−1+r` de un lado y `\|S\|−1+r−k` del otro, si `\|S\|` es par, `r < \|S\|` y `2k < \|S\|`. |
| 1737 | `block_exists` | Hay un bloque cuya carga es la prescrita para todo diseño (`Layout`) y paso, si `2t + 2 < \|S\|`. |
| 1804 | `Transfers K h R` | Hay `n ≤ K·2^h·(h+1)²` columnas `±1/0` de suma cero que, con coeficientes en `{−1,0,1}`, generan todo `d` de suma cero con `4‖d‖² ≤ 4^h`. |
| 1969 | `operated_wire` | De `Transfers` sale un cable `P–H` que opera, con `12b ≤ \|H\| ≤ 12b + 2K·2^h(h+1)²` y `b = 2^h`. |
| 2096 | `whole_load` | La carga del banco ensamblado `P ⊕ W ⊕ H³` es constante `= d` si lo son sus tres piezas. |

## 3. Constantes y parámetros

**Escalas (lo que importa para la tasa)**

| Línea | Parámetro | Valor |
|---|---|---|
| 616 | `raw L p` | `L/ℓ^p` |
| 619 | `tol A L` | `AL/(log(AL))^80` |
| 622 | `senders L` | `2⌈L/(2ℓ²⁴)⌉` |
| 635 | `width L` | menor potencia de 2 que es `≥ L/ℓ⁸`; `≤ 2L/ℓ⁸` si `L ≥ ℓ⁸` |
| 638 | `mult L` | menor potencia de 2 que es `≥ 20 log(width L)` |
| 1156, 1168, 1251, 1330 | errores `α`, `β` | `exp(−ℓ^1098)`, `exp(−ℓ^1098/2)` |
| 1253, 1332, 1352 | errores `η, ε, σ` | cada uno `≤ L^{−7}`; suma ponderada `≤ L^{−6}` (:1201) |
| 1331, 1342 | radio y momento inicial | `c = 1/5000`, `H ≤ (q/5000)²/128` |

**Constantes del redondeo:** `rho = 1/(256e²·17500)` (:92); corte `1/32` y masa `7/8` (:20, 25); anillo `‖x‖² ≥ 1/64` con
energía `q/20000` (:69–70); radio `4q/20000 = q/5000` (:384); `1/16` y `5/4` de pérdida (:128, 133); `17/16` central (:366).

**Constantes del balance:** `10·t·log q` (:518, 548); punto de silla `a² = 40 t log q`, exponente `−20 log q` (:508); factor de
unión `4q`, de donde sale `4/q¹⁹`.

**Constantes del costo:** `16`, `1/8`, `1/L²`, `1/L⁶`, `R²/128`, `L³` pruebas (:939–982).

**Banco:** `|u|, |v| ≤ 4b` (:1762); `12b` ranuras y factor 2 (:1972); tres copias de `H` (:2019); `K` viene de afuera, existencial.

### Qué ata a los exponentes 80, 24 y 8 (cuenta a mano sobre las pruebas)

Con `t = L/ℓ^a`, `q = L/ℓ^w`, `tol = L/ℓ^T` (hoy `a = 24`, `w = 8`, `T = 80`):

| Condición | Lema | Exige | Holgura hoy (potencias de `ℓ`) |
|---|---|---|---|
| `k(1+tol) ≤ t²` | `count_tolerance` :1030 | `T > 2a` | 32 |
| `128·k·t ≤ (cq)²` | `ratio_small` :1061 | `a > 2w` | 8 |
| `t ≤ q/(log q)³` | `matrix` :751 | `a > w + 3` | 13 |
| `t² + t³·Mℓ⁴/L ≤ d·q²` | `variance_small` :1214 | `a > w` | 16 (32 al cuadrado) |
| `M·tol ≤ m·q` | `ordinary_balance` :1279; el que se usa es `tolerance_width`, Part007:1045 | `T > w` | 72 |
| banco `N·ℓ⁵ ≤ C·L` | `slots`, Part004:1605 | `w ≥ 8` | **0** en `w` |

La última fila: `N` tiene el término `K·qm·(h+1)² ≈ K·L·ℓ^{3−w}`. O sea que el 8 es el mínimo para el `ℓ⁵` que se pide,
el 24 es `2·8 + 8` y el 80 es `2·24 + 32`. Coincide con 39 (`moment_ceiling`) y con 63.

## 4. Los 18 `∀ᶠ`

Las alturas en `n` ya están en `M_umbrales.md` (filas 14 a 31), y mi lectura coincide. «Abs.» quiere decir umbral absoluto.

| Línea | Lema | Variable | Lo que pide el filtro |
|---|---|---|---|
| 752 | `matrix` | `L` | `L > 0`, `ℓ ≥ 2`, `log q > 0`, `raw 8 ≥ 1`, `raw 24 ≥ 2`, `q, t > 0`. Abs. |
| 795 | `bank h₀` | `L` | 752, `log q ≥ 32`, `t ≥ 2^{max(2,h₀)}` (se usa `h₀ = 0`). Abs. |
| 822 | `eventual_lift` | `q` | `eventually_scale opConstant r` (Part001:1611): `log q ≥ max(10⁶, 20000/r², N)`, `q ≥ 49π²B`, `q > 1/r²`. Abs. |
| 833 | `eventually_rounded δ` | `q` | 822 y `eventually_good b δ`. Sin usos |
| 859 | `bit_error δ` | `q` | `q > 4/δ`, `q ≥ 1` |
| 872 | `eventually_rounded_balanced δ` | `q` | 822, `eventually_error b (δ/2)`, 859 con `δ/2`, `q ≥ 2` |
| 904 | `eventually_uniform_words δ` | `q` | 872 |
| 915 | `scaled_words δ` | `L` | 752 y 904 en `q = width L`. Se usa `δ = 1/16` |
| 995 | `log_power_large p x` | `L` | `ℓ ≥ max(x, 1)`, para concluir `x ≤ ℓ^p`, con `p ≠ 0`. Paramétrico |
| 1094 | `budget_strict A c` | `L` | `L ≥ 16`, `L ≥ 32A`, `ℓ > 0`; 995 con `(80; 4)`, `(24; 8)`, `(32; 4A²)`, `(8; 512A/c²)`; `raw 24 ≥ 2`, `raw 80 ≥ 1`, `q > 0` |
| 1134 | `budget A c` | `L` | 1094. Sin usos |
| 1168 | `edit_scales` | `L` | `L ≥ 8`, `ℓ ≥ 4`. Abs. |
| 1184 | `test_bound` | `L` | `L ≥ 2`, `ℓ ≥ 2`, `raw 24 ≥ 2`. Abs. |
| 1215 | `variance_small M d` | `L` | `L > 0`, `ℓ ≥ 2`, `ℓ ≥ 4(1+M)/d`, `raw 24 ≥ 2` |
| 1249 | `finish_budget A c` | `L` | 1094, 1168, 1184, `L ≥ 5` |
| 1280 | `ordinary_balance A M` | `L` | `L > 0`, `ℓ > 0`, 995 con `(72; MA)`, `m ≥ 1`. Sin usos |
| 1321 | `fair` | `L` | 915 con `1/16`. Sin usos |
| 1341 | `eventually_numeric A` | `L` | 1249 con `c = 1/5000`: pide `ℓ ≥ max(4A², 1,28·10¹⁰·A)` |

## 5. Dependencias

**Hacia atrás (importa sólo Part002, que trae las demás):**
- Part000: `Rounded`, `Balanced`, `CanCorrect`, `Correct`, `Design`, `step_sum`, `Moment.cost` (l. 354–645, 1817).
- Part001: `Round82.Scale`, `beta`, `eventually_scale`, `lift_annulus`, `torus_scale`, `realize`, `Estimates`, `HasSample`.
- Part002: `Good`, `errorRate`, `opConstant`, `choose_radius`, `eventually_error`, `tilt_pair`, `form_concentration`,
  `potential_strong`, `inside_lower`, `integral_extract`, `pointwise`.

**Hacia adelante (`grep` en Part004–Part036):**

| Lema | Quién lo usa |
|---|---|
| `scaled_words` | Part014:1655 (`eventually_matrix`), con `δ = 1/16` |
| `eventually_numeric` / `numeric` | Part013:24 (`envelope`), Part007:1440, 1457 |
| `at_scale` | Part007:1476 (`finish_trial`) |
| `operated_wire` | Part004:626 (`specification`) |

Otros usos:
- `bank` en Part004:1702; `variance_small` en Part012:1902.
- `log_power_large` en Part007:1083, Part008:1037 y 1951, Part012:199, Part013:26 y 238.
- `block_exists`, `layout_exists`, `whole_gain` y `whole_load` en Part004:448–613; `halve` en Part004:762.
- `senders` es la escala más citada: Part004, 007–010, 012–014.

**Sin ningún uso (`grep` por nombre):** `exists_good_words`, `mult_min`, `eventually_rounded`, `budget`, `transfer_cost`,
`ordinary_balance`, `fair`.

## 6. Dónde se pierde

1. **`log_power_large` (:994–998).** Para tener `x ≤ ℓ^p` pide `ℓ ≥ x`, y alcanzaba `ℓ ≥ x^{1/p}`. No sube el nivel de
   exponenciales, pero multiplica por `p` el exponente interno. Lo pagan `tilt_window` (`p = 56`) y `prior_density` (`p = 4`).
2. **Constante del redondeo.** `rho ≈ 3,0·10⁻⁸` (:92) obliga a un radio `r` minúsculo. Con los testigos que construye la
   prueba de `choose_radius` (Part002:382), `r² ≈ 2,6·10⁻¹⁷`, y `eventually_scale` pide **`log q ≥ 20000/r² ≈ 7,8·10²⁰`**.
   Es el umbral absoluto más grande de los que alimentan este archivo. No depende de `C`: no cambia la forma de la
   tasa, sí el valor de `c` y desde qué `n` dice algo.
3. **`budget_strict`.** `512A/c² = 1,28·10¹⁰·A` (:1107) y `4A²` (:1106). Es doble exponencial en `n`: `n ≥ exp₂(O(A²))`.
4. **`variance_small` (:1219).** Pide `ℓ ≥ 4(1+M)/d ≈ 9,2·10¹¹`; la prueba usa `ℓ^32` y alcanzaba la raíz 32, que es `< 3`.
5. **Potencias altas del logaritmo.** `t = L/ℓ²⁴`, `tol = L/ℓ⁸⁰`, `q = L/ℓ⁸`. El tamaño final es `k ≈ AL`, así que estas
   potencias no aparecen como factor en `F`; sólo entran por los umbrales.
6. **`ℓ^1098` (:1156–1179).** Acá sobra: `edit_scales` usa sólo `exp(−ℓ^e/2) ≤ L^{−2}`, y con `ℓ ≥ 4` basta `e = 2`. El 1098
   lo piden otros (Part012:1804 lo compara con `64·ℓ^840`).
7. **Transferencias (:1805).** El factor `(h+1)² ≈ ℓ²` del banco es la razón de que `w` no baje de 8.
8. **No hay factoriales ni torres** en el archivo. Las exponenciales grandes que lo atraviesan entran como argumento `x` de `log_power_large`.

## 7. Tres cambios baratos

**(a) Usar la holgura de `matrix` en el redondeo. PARCIAL (cuenta en papel, sin compilar).**
- `matrix` prueba `t ≤ q/(log q)³`, pero su propio cálculo da `t ≤ q/(log q)^e` para todo `e ≤ 15`: usa `ℓ^13 ≥ 2`, y con
  `e = 15` queda `ℓ ≥ 2`, que ya está en el filtro.
- `eventually_scale` tira además dos de las tres potencias (`hl₃ : log q ≤ (log q)³`, Part001:1639).
- Con `e = 15` y sin tirarlas, `20000·t ≤ q·r²` pide `log q ≥ (20000/r²)^{1/15} ≈ 24,7` en vez de `7,8·10²⁰`.
- Los otros requisitos quedan en el mismo orden: malla de `grid_asymptotic`, `log q ≥ 11,7`; `eventually_error` con
  `δ = 1/32`, `log q ≥ 26,2`; `bank`, `log q ≥ 32`.
- Con sólo aprovechar el cubo que ya está (`e = 3`) se baja a unos `9,2·10⁶`.
- **Qué mejora:** el umbral absoluto del redondeo pasa de `log log n ≳ 8·10²⁰` a decenas. No mejora la forma de la tasa.
- **Qué se toca:** la hipótesis `t ≤ q/(log q)³` en :822, 833, 872 y 904, y en Part001:1611 y Part002:401–460.

**(b) `log_power_large` con la raíz `p`-ésima. PROBADO en papel; la forma útil ya estaba en 61 (`tilt_suffices`).**
- Enunciado: si `p ≥ 1`, `x ≥ 0` y `ℓ ≥ x^{1/p}`, entonces `x ≤ ℓ^p`. Es la monotonía de la potencia.
- En `budget_strict`: `512A/c²` pasa de `1,28·10¹⁰·A` a `18,4·A^{1/8}`, y `4A²` a `(4A²)^{1/32}`.
- En `variance_small` el mismo cambio baja `9,2·10¹¹` a 2.
- **Qué mejora:** sólo raíces; `exp₄` sigue `exp₄`. Pesa más si se confirman los recortes de 40, que por su propia lectura dejan esos
  umbrales en `exp₂(C^{O(1)})`: ahí `budget_strict`, con `exp₂(O(C²))`, pasa a ser de la misma altura.

**(c) Subir el exponente de `width` de 8 a 11. PARCIAL (cuenta en papel).**
- `a > 2w` con `a = 24` admite `w = 11`, y las demás filas de §3 siguen cumpliéndose.
- El banco baja de `L/ℓ⁴` a `L/ℓ⁷`, que es la escala `K ≤ exp(aL/ℓ⁴)` de `prior_density` (Part013:235).
- **Qué mejora:** la raíz de ese umbral, de 4 a 7, y sólo si se hace también (b). El nivel no cambia: 40 lo prueba en Lean
  para toda escala `ℓ^p` (`escala_iff`).
- **Costo:** `ratio_small` queda con `512A/c² ≤ ℓ²`, o sea `ℓ ≥ 1,13·10⁵·√A`. Hay que mover junto el `4` de
  `γ = 8ℓ⁴/L` (Part012:2059, Part014:704–916, :1216). Es el menos barato de los tres.

**Lo que no se puede bajar mucho: el `(h+1)²` de `Transfers`. PROBADO en papel, sin gate.** Si `Transfers` vale con `n`
columnas y `|R| = 2N`, `N = 2^h`, entonces `n ≥ N(h − 3)/(2 log₂ 3)`.
- *Prueba.* Se toma `d = (a, −a)` con `a ∈ ℤ^N` y `|a_i| ≤ s = ⌊√(N/8)⌋`. Suma cero y `4‖d‖² = 8‖a‖² ≤ N²`, así que todos
  estos `d` son admisibles.
- Hay `(2s+1)^N ≥ (N/8)^{N/2}` de ellos, porque `2⌊x⌋+1 ≥ x` para `x ≥ 0`. Cada `d` sale de algún `c ∈ {−1,0,1}^n`, así que
  `3^n ≥ (N/8)^{N/2}`. ∎
- **Consecuencia:** con esta interfaz se puede ahorrar a lo sumo un factor `h`, y `w` bajaría a lo sumo de 8 a 7.

## Script de los números de §6 y §7

```python
from math import *
M=exp(1/16)*sum(exp(-z*z/32) for z in range(-300,301))   # momentConstant, Part002:50 y 36
A=32*(M+1); op=A+2; rho=1/(256*exp(2))/17500             # Part002:233, Part003:92
b=max(0,-log(rho/2/A)); D=(32*b+2)*2048*op; r2=min(.25,rho/2/D)   # testigos de choose_radius
c=min(1e-4,exp(-b)); x=20000/r2
print(M,op,b,r2,x,x**(1/3),x**(1/15))
def low(e):                      # primer l (paso 0,05 %) con c*l^e >= 2(200004+l)
    l=1.0
    while c*l**e<2*(200004+l): l*=1.0005
    return l
print(4/c,low(3),low(15),log(2*log(96)/c))
print(512*25e6,(512*25e6)**(1/8),36*1024*25e6,(36*1024*25e6)**(1/32))
```

Salida: `M = 10,673`; `op = 375,54`; `b = 23,93`; `r² = 2,558·10⁻¹⁷`; `20000/r² = 7,819·10²⁰`, con raíces `9,21·10⁶` y `24,71`;
`4/c = 9,89·10¹⁰`; `low(3) = 2,89·10⁵`; `low(15) = 11,65`; `26,14`; `1,28·10¹⁰ → 18,34`; `9,216·10¹¹ → 2,37`.
Es aritmética de punto flotante sobre las fórmulas de la prueba, no un certificado.

## Qué queda probado
- Nada nuevo en Lean. En papel y sin gate: la cota `n ≥ N(h−3)/(2 log₂ 3)` para `Transfers`, y la monotonía de (b).
- El resto es lectura directa de `Part003`.

## Qué no
- (a) y (c) no están compilados: son cuentas sobre las pruebas leídas.
- De otros archivos leí sólo tramos: Part000:410–426, 635–645, 1810–1830; Part001:1455–1665; Part002:196–300, 380–475;
  Part004:1500–1735; Part007:1036–1062; Part012:1898–1915; Part013:5–45, 232–262; Part014:1420–1452, 1625–1665. Lo demás de
  esos archivos sale de `grep`.
- No seguí de dónde sale el 80 de `tol` ni el valor de `K`.
- «Sin usos» es por nombre en el texto; no revisé con Lean.

## Primer paso que falla o falta
Para la tasa, ninguno de los tres cambios baja un nivel de exponencial: el archivo sólo aporta umbrales `≤ exp₂` por cuenta
propia. Falta compilar (a), que es el que más mueve la constante `c`.

## Siguiente paso concreto
Escribir en una carpeta propia las variantes de `eventually_scale`, `grid_asymptotic` y `matrix` con `(log q)^15`, y
recompilar `scaled_words` encima. El enunciado de `scaled_words` no cambia, así que Part014:1655 queda igual.

ESTADO: PARCIAL — mapa de lectura: leídos los 122 teoremas y 52 definiciones de `Part003` (20 entradas descritas), los 18 `∀ᶠ` listados y tres cambios baratos propuestos, ninguno compilado y ninguno baja un nivel de exponencial.
