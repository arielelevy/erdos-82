# (TD): reparación del hueco troncal — la cancelación de signos, localizada y cuantificada

**2026-08-09.** Ítem (i)′ de la lista final: el hueco que dejó
`molienda_TD_constantes_2026-08-09.md` §4 (`ε ≤ 1.36(2y−1)m^{c−½}/x` ⟹ (TD) sólo para
`c < ½`, muere en la ventana (RAM) por `m^δ·y²`). Encargo: reparar por **segundo momento
sobre pares de cores**, calco de M1 §3.

**Resultado en una línea.** El segundo momento sobre pares **se calcula exacto** (tres
identidades nuevas, 0 fallas en la verificación) y, junto con una cuarta identidad
—**la factorización del signo sobre los vértices del core**—, transforma el hueco
`2^y` en **una sola constante `κ`**: la tasa de cancelación por vértice. La cadena cierra
sii

> **`κ > 2 − 2^{1/(2c)}`**,  o sea **`κ ≳ 0.08` en `c = 0.52` y `κ ≳ 0.10` en `c = 0.53`**
> (con margen `θ = 0.01` para absorber `y²`).

La negación de eso es un **sesgo `t ≥ 0.90`** de un XOR de `≤ y+1` filas — objeto que la
rama GNNW/boost de la dicotomía ya existente se come con margen **10.3×** sobre
`t_boost = 0.087` (⚠ corregido: era 6.7× con el `t_boost = 0.134` pre-fix) y **4.0×**
sobre `t_free = 0.225`. Medido: la tasa por vértice en `G(m,½)` y en los minimizadores es
**0.56–0.74** (`κ_emp ≈ 0.26–0.44`, margen 3–4× sobre lo pedido), y en el contraejemplo
**0.88** (`κ_emp = 0.12`, todavía pasa).

**Pero (TD) NO queda cerrada.** Dos cosas quedan, ambas localizadas con precisión:
(1) la implicación *"sin cancelación ⟹ sesgo grande"* está **probada sólo para la familia
libre** (identidad de Krawtchouk exacta); la transferencia a la **familia de cores
compatibles** es el eslabón que falta; (2) medido, `κ` **no vale punto a punto**
(hay `J₀` con tasa 1.000) ⟹ la hipótesis tiene que ser **agregada + layer-cake**, la misma
arquitectura de `Hcola_layercake` §3bis.

**Además, un descarte nuevo y firme: la ruta CV de `molienda` §4.3 no puede cerrar.**
`n_j(v)` depende del grado `d_v` de forma sistemática (medido: cociente máx/mín de la
curva `n_j(v)` vs `d_v` = **2.0–2.9** en hosts con spread de grados contra **1.5** en el
control `G(28,½)`). La cuenta da `CV(n_j) = Ω(y·Var(p_v))`, no `o(1/y)`. ⚠ El
crecimiento exponencial en `y` es Cuenta, no medido (§5).

Código: `codigo/verificar_TD_reparacion.py`; datos y log:
`codigo/resultados_funsearch/verificar_TD_reparacion.json` / `.log` (25 s, reproducible).
Etiquetas: **Probado / Cuenta / Pendiente**.

---

## 0. Convención del patrón — una corrección de `molienda` §2(d)

El patrón vigente en el código y en M2-min (`medir_Q.py`, `M2min_ensamblaje` §1) es
**ventana-1 deficiente en el par fijo `(a,b)`**: `a ≁ b`, `S = E ∪ {a,b}` con `|E| = y−2`,
`deg_S(a) = deg_S(b) = q` y `deg_S(u) = q+1` para todo `u ∈ E`. Con el par deficiente
**fijo**, el conteo de perfiles compatibles no es `2y−1`:

> **Lema Π (Probado, verificado 0 fallas).** Sea `F` un core (`|F| = y−3 =: k`),
> `P := F ∪ {a,b}` (`|P| = y−1 = k+2`), `α = |N(a)∩F|`, `β = |N(b)∩F|`. Un perfil
> `π ∈ {0,1}^P` es compatible sii
> - `α + π_a = β + π_b =: q` (⟹ `π_a − π_b = β − α`, a lo sumo **dos** pares `(π_a,π_b)`),
> - `π_u = q + 1 − (deg_F(u) + A_{ua} + A_{ub}) ∈ {0,1}` para todo `u ∈ F` (**forzado**),
> - `Σ_{u∈F} π_u + π_a + π_b = q + 1` (grado de `v`).
>
> Luego **`|Π(F)| ≤ 2`** y `R_Π = Π_max/Π̄ ≤ 2` sobre la familia de cores compatibles.

No cambia el veredicto de `molienda` (allí `R_Π ≤ 2y−1` era polylog y no cargaba), pero
sí simplifica todo lo que sigue: `ĉ_J(F)` toma a lo sumo tres valores.

**Notación** (la de `molienda` §0, con `k = y−3`):
`U₀ = V∖{a,b,c}`, `D' = (N(a)ΔN(c))∖{a,b,c}`, `x = |D'|/|U₀|`, `ξ_v = 1_{D'}(v) − x`,
`𝔉_j` = cores **compatibles** (`Π(F) ≠ ∅`) con `|F∩D'| = j−1`, `#F_j = |𝔉_j|`,
`ĉ_J(F) = 2^{−(k+2)}Σ_{π∈Π(F)}(−1)^{⟨J,π⟩}`, `Ĉ_J = Σ_{F∈𝔉_j, J₀⊆F}ĉ_J(F)`,
`B_J = Σ_{v∈U₀}ξ_vχ_J(v)`, `ℬ_w = Σ_{|J₀|=w,τ}B_J²`, `𝒞_w = Σ_{|J₀|=w,τ}Ĉ_J²`,
`n_j(v) = #{F ∈ 𝔉_j : v ∉ F, v compatible con F}`, `n̄ = media de n_j sobre U₀`,
`Dev_j = Σ_{F,π}(|T_π∩D'| − x|T_π|)`, `M_j = x|U₀|n̄`.

---

## 1. El descarte (i) confirmado: el espectro es plano — **Probado (0 fallas)**

> **Lema TD-P (espectro plano).** Para todo core compatible `F`:
> `max_J |ĉ_J(F)| = 2^{−(k+2)}|Π(F)|` y `Σ_J ĉ_J(F)² = 2^{−(k+2)}|Π(F)|` (Parseval).

*(C-TD1, 0 fallas sobre todos los cores de 30 plantillas.)* Consecuencia: la desigualdad
triangular **por `J`** es ajustada en su máximo, y Parseval-por-core sólo puede ganar
`√|Π| ≤ √2` — polylog, como decía el encargo. **La ganancia sólo puede venir de la
cancelación de signos sobre cores.** Confirmado, no se vuelve a tocar.

---

## 2. El segundo momento sobre pares de cores, EXACTO — **Probado (identidades, 0 fallas)**

El encargo pedía estratificar `Σ_v n_j(v)²` por solapamiento. El cálculo cierra en forma
cerrada — no hace falta acotar: **se calcula**.

### 2.1 Identidad I1 (la de `molienda` §4.3) — **Probado**

```
Dev_j = Σ_{v∈U₀} ξ_v · n_j(v) = Σ_{v∈U₀} ξ_v · (n_j(v) − n̄) ,   M_j = x|U₀| n̄
⟹  ε_j ≤ √((1−x)/x) · CV_{U₀}(n_j)
```
*(C-TD2: `|Dev_j − Σξ_v(n_j−n̄)| ≤ 2.8·10^{−14}`, 0 fallas.)* Ver §5: esta ruta **no
sirve sola**.

### 2.2 Identidad I2 (pares de cores, forma cerrada) — **Probado**

Sea `s = |F∩F'|`, `r = k − s`, `G = (F∩F')∪{a,b}`, y
`M(F,F') := #{(π,π') ∈ Π(F)×Π(F') : π|_G = π'|_G}`. Entonces, para todo `J ⊆ G`,
`Σ_{J⊆G}ĉ_J(F)ĉ_J(F') = 2^{−2(k+2)}·2^{|G|}·M(F,F')`, y sumando sobre pares:

> **I2.** `Σ_J Ĉ_J² = Σ_{F,F'∈𝔉_j} 2^{−(k+2)−r(F,F')} · M(F,F')` **(exacta)**,
> y `Σ_{J≠∅} Ĉ_J² = (esa suma) − n̄_ideal²` con `n̄_ideal = Ĉ_∅ = #F_j 2^{−(k+2)}Π̄`.

*(C-TD3: error relativo `0.00e+00`, 0 fallas sobre 30 plantillas con pares completos.)*

**Lectura de I2 (Cuenta).** El término `F = F'` (diagonal) vale exactamente
`Σ_F 2^{−(k+2)}|Π(F)| = n̄_ideal` — el **piso de Poisson**, que da `CV = n̄^{−1/2}` y es
`m^{−Θ(y)}`: enorme margen. El valor "independiente" de `M(F,F')` es
`|Π||Π'|2^{−(s+2)}`, y con él la suma **cancela exactamente contra `n̄²`**. O sea:
toda la dificultad de (TD) vive en la **desviación de `M(F,F')` respecto de su valor
independiente**, sumada sobre pares. La cota trivial `M ≤ |Π||Π'|` (= la triangular)
da `Σ_JĈ_J² ≤ 4n̄²(1+O(y²/m))`, es decir **`CV = O(1)`, no `o(1/y)`**: el factor que
falta es exactamente `y²`, y no más.

### 2.3 Identidad I3 (peso por peso: Krawtchouk) — **Probado**

Estratificando por `w = |J₀|`, con `d = #{u ∈ F∩F' : π_u ≠ π'_u}` y
`K_w(d;s) = Σ_i(−1)^iC(d,i)C(s−d,w−i)`:

> **I3.** `𝒞_w = 4·2^{−2(k+2)} Σ_{F,F'} Σ_{(π,π') que coinciden en \{a,b\}} K_w(d;s)` **(exacta)**

*(C-TD4: error relativo `0.00e+00`, 0 fallas.)*

**Consecuencias inmediatas (Cuenta).**
1. `K_w(d;s) = 0` si `w > s` ⟹ **el peso `w` sólo recibe pares con `|F∩F'| ≥ w`**. La
   estratificación por solapamiento que pedía el encargo es automática y **exacta**.
2. `s − d = #{u ∈ F∩F' : Δ_u = ρ}` con `Δ_u = |N(u)∩(F∖F')| − |N(u)∩(F'∖F)|` y
   `ρ = q_F − q_{F'}`: el análogo exacto del `e^{qr}` de M1 §3 es
   **`1 − 2d/s = 2·frac{u ∈ F∩F' : Δ_u = ρ} − 1`** — gemelos/anti-gemelos generalizados
   entre `F∖F'` y `F'∖F`, o sea la familia (H_2)/(H_w) de siempre.
3. ⚠ **El estrato dominante es `s = w`, y ahí `|K_w(d;w)| = 1 = C(w,w)`: no hay ganancia
   de módulo.** La cota de ortogonalidad `K_w(d;s)² ≤ 2^sC(s,w)/C(s,d)` (exacta) tampoco
   gana en `s = w`. **Confirmado por segunda vía: la ganancia sólo puede ser de signos.**

---

## 3. La pieza nueva: el signo factoriza sobre los vértices del core — **Probado (0 fallas)**

Es la identidad que reparametriza el hueco. De la forma forzada de `π_u` (Lema Π),
`π_u ≡ q+1+deg_F(u)+A_{ua}+A_{ub} (mod 2)`, y
`Σ_{u∈J₀}deg_F(u) = Σ_{u'∈F}|N(u')∩J₀|`, luego

> **Lema TD-F (factorización del signo).** Para todo `F ∈ 𝔉_j`, todo `π ∈ Π(F)` y todo
> `J = J₀∪τ` con `J₀ ⊆ F`, `w = |J₀|`:
> ```
> (−1)^{⟨J,π⟩} = ρ(J₀) · (−1)^{w(q_F+1)} · (−1)^{⟨τ,π⟩} · Π_{u∈F∖J₀} χ_{J₀}(u) ,
> ρ(J₀) = Π_{u∈J₀}(−1)^{A_{ua}+A_{ub}}  (depende sólo de J₀) ,
> χ_{J₀}(u) = (−1)^{|N(u)∩J₀|} .
> ```
> *(C-TD5: 0 fallas sobre 4348 tests exactos.)*
> Usando `(−1)^{q_F} = (−1)^{π_a}Π_{u∈F}χ_{\{a\}}(u)`, para `w` impar el mismo cómputo
> da `Π_{u∈F∖J₀}χ_{J₀∪\{a\}}(u)` por un signo que depende sólo de `J₀` y de `π_a`.

> **Corolario TD-F′ (la forma multilineal).** Con `J' := J₀` (`w` par) o `J₀∪{a}`
> (`w` impar),
> ```
> Ĉ_J = ± 2^{−(k+2)} · T(J₀,τ) ,     T(J₀,τ) = Σ_{F∈𝔉_j, F⊇J₀} η_F · Π_{u∈F∖J₀} χ_{J'}(u)
> ```
> con `η_F = Σ_{π∈Π(F)}(−1)^{wπ_a+⟨τ,π⟩} ∈ {0,±1,±2}`.

**Qué dice.** El signo de cada core en `Σ_F ĉ_J(F)` es un **producto de signos por
vértice**, y el signo de cada vértice es `χ_{J'}(u)` — **exactamente el mismo carácter
que aparece en `B_J`**, es decir la familia (H_w). La "cancelación de signos sobre cores"
que pedía el encargo no es un objeto nuevo: es la **no-alineación entre la familia de
cores compatibles y un XOR de `≤ y+1` filas**.

**Contraste de control (Probado, exacto).** Si `𝔉_j(J₀)` fuera la familia **libre** (todos
los `(k−w)`-subconjuntos de un `Ω`), entonces
`T = e_{k−w}(χ_{J'}|_Ω) = K_{k−w}(N;|Ω|)` con `N = #{u : χ_{J'}(u) = −1}`, y
```
|T| / C(|Ω|, k−w)  =  |1 − 2N/|Ω||^{k−w} · (1+O((k−w)²/|Ω|))  =  ( |S_{J'}|/|Ω| )^{k−w} ,
```
o sea **la tasa por vértice ES el sesgo (H_w)**. (Krawtchouk otra vez, tercera aparición
en esta nota: I3, la cota de ortogonalidad, y acá.)

---

## 4. La cadena reparada y el número que decide — **Cuenta (constantes explícitas)**

Definimos la única hipótesis de trabajo, en la forma que la cadena consume:

> **(TD-NA) (no-alineación multilineal, agregada).** Existe `κ > 0` tal que, para todo
> peso `w` y todo estrato `j`,
> ```
> 𝒞_w  ≤  (1−κ)^{2(k−w)} · 𝒞_w^{tri} ,    𝒞_w^{tri} := Σ_{|J₀|=w,τ} ( Σ_F |ĉ_J(F)| )² .
> ```
> (`κ` = tasa de cancelación **por vértice del core**; `κ = 0` es la cota triangular.)

Sustituyendo en la cadena de `molienda` §3 — que es `ε_w ≤ 4R_Π C(k,w)√(A_w/m)/x` con
`A_w ≤ 1.01(1+4B̂_spec)` (En-K′ + Lema C1-E) y `√ρ_w ≤ 1.19` (banda central) — el único
cambio es `C(k,w) → (1−κ)^{k−w}C(k,w)`, y

```
Σ_{w} C(k,w)(1−κ)^{k−w} = (2−κ)^k          [en vez de 2^k = 2^{y−3}]
```

⟹ **la cota final reparada**

```
ε  ≤  4.81·(2y−1)·√(1.01(1+4B̂_spec))·(2−κ)^{y−3}/(x·√m)  +  (bordes de molienda §2)
   =  1.36·(2y−1)·(1−κ/2)^{y−3}·m^{c−½}/x  +  O(y m^{c−1})
y·ε ≤ 2.72·y²·m^{ c·log₂(2−κ) − ½ }/x
```

> **Condición de cierre.** `y·ε = o(1)` sii `c·log₂(2−κ) < ½`, o sea
> ```
>            κ  >  2 − 2^{1/(2c)}                (θ = 0, umbral exacto)
>            κ  ≥  2 − 2^{(½−θ)/c}               (θ > 0 fijo, absorbe el y²·polylog)
> ```

| `c = ½+δ` | `κ_min` (θ=0) | `κ_min` (θ=0.01) | sesgo `t` que exige la NEGACIÓN | `t/t_boost` | `t/t_free` |
|---|---|---|---|---|---|
| 0.500 | 0.0000 | 0.0275 | 0.973 | 11.2 | 4.3 |
| 0.520 | 0.0526 | 0.0784 | **0.922** | **10.6** | **4.1** |
| 0.530 | 0.0770 | 0.1019 | **0.898** | **10.3** | **4.0** |
| 0.550 | 0.1221 | 0.1457 | 0.854 | 9.8 | 3.8 |
| 0.600 | 0.2182 | 0.2387 | 0.761 | 8.7 | 3.4 |
| 0.631 | 0.2681 | 0.2870 | 0.713 | 8.2 | 3.2 |

(⚠ **Corregido 2026-08-09**: la tabla usaba `t_boost = 0.134`, que es la tabla `K(p)`
**pre-fix** de `calco_GNNW` §3. Post-fix, `t_boost = 0.0871` en el punto de trabajo
`δ* = 0.0249` — el conservador de los dos valores post-fix, ya que un `t_boost` mayor
achica el margen; a la vara sería `0.0626` y los márgenes suben a `14–15×`. Y `t₁` es
`t_free = 0.2249` de `integracion_constantes` §3.2.)

**La lectura.** En la ventana incondicional vigente (`c ∈ (0.52, 0.53)`) hace falta una
tasa de cancelación **del 8–10 % por vértice**. Su negación es un XOR de `≤ y+1` filas
constante en el **95 %** de los vértices del soporte — un sesgo `t ≈ 0.90`, que la rama
GNNW/boost de la dicotomía de `calco_GNNW_2026-08-09.md` absorbe con margen **10.3×**.
**El hueco `m^δ·y²` de `molienda` quedó convertido en una constante, y la constante
pedida es chica.**

---

## 5. El descarte NUEVO: la ruta CV (molienda §4.3) no puede cerrar — **Cuenta + Medido**

La identidad I1 (§2.1) es exacta, pero la cota `ε_j ≤ √((1−x)/x)·CV(n_j)` **pide
`CV(n_j) = o(1/y)`, y eso es falso para hosts con spread de grados constante**.

**Por qué (Cuenta).** La compatibilidad de `v` con `F` obliga a `v` a tener exactamente
`deg_S(v) = q+1` vecinos en `F∪{a,b}` (Lema Π). Contando cores por grado,
```
n_j(v)/n̄  ≈  ( p_v/p* )^{q+1} ( (1−p_v)/(1−p*) )^{y−2−q}  =  exp( −y (p_v−p*)²/(2p*(1−p*)) + O(y|p_v−p*|³) )
```
con `p_v = d_v/m`. Es decir: **`n_j` depende del grado exponencialmente en `y`**. Luego
`CV(n_j) = Ω( y·Var(p_v)/(2p(1−p)) )`, que es `o(1/y)` sólo si el host es regular a
precisión `o(m/y) = o(m/log m)` — mucho más fuerte que la casi-regularidad `(1+ε₀)` que
la dicotomía provee.

**Medido (C-TD10 + lectura extendida).** Curva media de `n_j(v)/n̄` contra `d_v`, en bins
de grado, promediada sobre 30–40 plantillas (esto separa la señal del piso `n̄^{−1/2}`):

```
host                        spread rel.  k=2 (y=5)  k=3 (y=6)  k=4 (y=7)
spreadC(32), p∈[0.1,0.9]       0.53        2.85       2.08       2.40
spreadC(32), p∈[0.3,0.7]       0.41        1.94       1.46       2.04
spreadC(28), p∈[0.1,0.9]       0.52        2.10       1.84       1.82
G(28,½)  (control)             0.19        1.50       1.61       1.47
bins de grado, spreadC(32)[.1,.9], k=4:  0.545  0.800  1.312  1.055  1.208
bins de grado, G(28,½), k=4:             0.803  0.816  1.079  1.095  1.176
```
La curva es **monótona creciente en el grado** (no la campana centrada en `p*` que
predice la fórmula a segundo orden: a `y ≤ 7` domina el término lineal, `q+1` no coincide
con `p*(y−1)`), y el **nivel** separa el control: `2.0–2.9` en hosts con spread real
contra `1.5–1.6` en `G(28,½)`. La dirección grado es **sistemática**, con un rango de un
factor `≈2.4` sobre el rango de grados.

⚠ **El criterio prefijado C-TD10 FALLA en los cuatro hosts.** Su lado de magnitud
(`máx/mín ≥ 1.3 a k=4`) se cumple en todos; su lado de **monotonía en `k`** no se cumple
en ninguno (p.ej. `2.85 → 2.08 → 2.40`). A `y ∈ {5,6,7}` la variación esperada del
exponente es de segundo orden y el ruido de muestreo (30 plantillas) la tapa: **el
crecimiento exponencial en `y` de la dirección grado queda sin certificar
experimentalmente**; sólo queda su presencia (nivel) y su separación del control. Se
reporta tal cual: el argumento de §5 es una **Cuenta** respaldada direccionalmente, no un
hecho medido con criterio cumplido.

**Qué se salva de la ruta CV (Cuenta).** La parte suave se descuenta **gratis**: con
`n_j(v) = g(d_v) + resto`, el término suave es
`Σ_v ξ_v g(d_v) = −½Σ_v χ_{ac}(v)g(d_v) + ...`, un sesgo **anclado** de la familia
En-K′/C1-E; promediando sobre plantillas `(a,c)`,
`E_{a,c}[(Σ_vχ_{ac}g)²] = Σ_{v,v'}g_vg_{v'}·(m β̃₂(v,v'))²/m² ≤ ‖g‖²(1+4B̂_spec)`
⟹ contribución relativa `O(√(1+4B̂_spec)/√m)` — margen `m^{½}`. Pero la **varianza del
resto** vuelve a ser `Σ_{J≠∅}Ĉ_J²`: **la ruta CV no es un atajo, es la misma pregunta
menos un término**. Confirmado numéricamente: `y·√((1−x)/x)·CV = 3.6–8.8` en todos los
hosts a `m ≤ 28`, contra `y·ε_real = 0.5–2.8`.

---

## 6. Verificación: criterios prefijados y veredicto

`codigo/verificar_TD_reparacion.py` (criterios en el docstring, fijados antes de correr).

```
C-TD1  espectro plano (descarte (i))          CUMPLE   0 fallas / todos los cores
C-TD2  identidad I1 (Dev = Σξ(n−n̄))           CUMPLE   err máx 2.8e−14
C-TD3  identidad I2 (pares de cores)          CUMPLE   err rel 0.00e+00, 30 plantillas
C-TD4  identidad I3 (Krawtchouk por peso)     CUMPLE   err rel 0.00e+00
C-TD5  identidad I4 (factorización del signo) CUMPLE   0 fallas / 4348 tests
C-TD6a cadena con 𝒞 exacto, y·ε ≤ 0.5         FALLA    44.2  (ver nota de escala)
C-TD6b cadena triangular, y·ε ≥ 2             CUMPLE   62.3
C-TD7a ruta CV en G(m,½), y·cota ≤ 0.5        FALLA    3.60 (ver nota de escala)
C-TD7b ruta CV en spread, y·cota ≥ 2          CUMPLE   4.23
C-TD7c R² del grado ≥ 0.5 en spread           FALLA    0.13 (piso de Poisson domina a m≤28)
C-TD8  R_align mediana ≤ 0.5 (sz=1)           CUMPLE   0.29–0.39 en G(m,½)
C-TD9a tri/exacta creciente en k              MIXTO    spread ✓ (1.17,1.31,1.32);
                                                       G(24,½) ✗ (1.11,1.44,1.35)
C-TD9b exacta/restr creciente en k            MIXTO    spread ✓ (1.51,1.69,2.37);
                                                       G(24,½) ✗ (1.71,1.58,2.20)
C-TD10 curva de grado ≥1.3 Y creciente en k   FALLA    en los 4 hosts: magnitud ✓
                                                       (2.0–2.9 spread vs 1.5 control),
                                                       monotonía en k ✗ (ruido)
```

⚠ **Nota de escala, dicha sin adornos.** C-TD6a y C-TD7a están mal calibrados y no podían
cumplirse: el régimen asintótico de (TD) pide `n̄ = m^{Θ(y)}` y `|T_π| ≈ 2m^{1−c}`, y a
`m ≤ 28`, `y ≤ 7` se mide `n̄ = 0.1–3` y `|T_π| = O(1)`. A esa escala **ni siquiera (TD)
misma vale numéricamente** (`ε_real = 0.08–0.5`). Lo que las escalas alcanzables sí
contestan son las **identidades** (exactas, independientes de escala: C-TD1..C-TD5,
todas 0 fallas) y las **tasas relativas** (C-TD8). El criterio de cierre absoluto no es
medible con este aparato — la falla es del criterio, no de la matemática.

### La medición que importa: la tasa de cancelación por vértice

`R_align(J₀) = |T(J₀)| / Σ_F|η_F|`, y **tasa por vértice** `= R_align^{1/(k−w)}` — el
`1−κ` empírico, comparable directamente con la tabla de §4 (`1−κ_min = 0.92` a `c=0.52`):

```
host                        tasa mediana (sz=1)   tasa mediana (sz=2)   κ_emp   ¿pasa κ≥0.078?
G(22,½)                          0.739                 0.333            0.26          ✓ (3.3×)
G(24,½)                          0.600                 0.333            0.40          ✓ (5.1×)
G(28,½)                          0.620                 0.333            0.38          ✓ (4.8×)
minimizador(28) F=10             0.620                 0.333            0.38          ✓ (4.8×)
spread(24) / spread(28)          0.674 / 0.559         0.333            0.33/0.44     ✓
contraejemplo cross(28)          0.882                 0.800            0.12          ✓ (1.5×)
```

**El control separa y aun así pasa**: el contraejemplo (el host coherente donde (TD)
salía elevada 3× en `medir_TD.py`) tiene la tasa más alta —0.88 contra 0.62 de los
hosts duros— pero todavía por debajo de la vara 0.92. La predicción discriminante del
§3 se confirma: **la tasa por vértice mide alineación con un XOR de filas, y el host
alineado es el que la sube.**

⚠ **Y el límite duro de la medición**: la **tasa máxima** por `J₀` es **1.000 en todos
los hosts** — hay `J₀` (con pocos cores) sin ninguna cancelación. ⟹ **(TD-NA) es falsa
punto a punto**; sólo puede valer **agregada sobre `J₀`, ponderada por `ℬ`, con
layer-cake para la cola** — exactamente la arquitectura de `Hcola_layercake` §3bis
(dos capas: arriba del umbral paga la fracción, abajo paga el peso `(1−κ)^{ℓ}`).

---

## 7. Tabla de estado

```
PIEZA                                          ESTADO      VEREDICTO / CONSTANTE
──────────────────────────────────────────────────────────────────────────────────────
Lema Π: |Π(F)| ≤ 2 (par deficiente fijo)       PROBADO     corrige molienda §2(d)
Lema TD-P: espectro plano (descarte (i))       PROBADO     0 fallas; Parseval gana √2
I1: Dev_j = Σ_v ξ_v (n_j(v) − n̄)               PROBADO     exacta, 0 fallas
I2: Σ_J Ĉ_J² = Σ_{F,F'} 2^{−(k+2)−r} M(F,F')   PROBADO     exacta, 0 fallas — el 2º
                                                           momento sobre pares NO se
                                                           acota: se calcula
I3: 𝒞_w = 4·2^{−2(k+2)} Σ K_w(d;s)             PROBADO     exacta, 0 fallas; w ≤ s
                                                           automático; 1−2d/s = gemelos
                                                           generalizados (H_2)
Estrato dominante s = w: |K_w| = C(w,w)        PROBADO     no hay ganancia de MÓDULO
                                                           (2ª confirmación del encargo)
Lema TD-F: el signo factoriza por vértice      PROBADO     0/4348; χ_{J'} = el carácter
  Ĉ_J = ±2^{−(k+2)} Σ_F η_F Π_{u∈F∖J₀}χ_{J'}(u)            de B_J ⟹ misma familia (H_w)
Familia LIBRE: tasa por vértice = sesgo (H_w)  PROBADO     e_{k−w} = Krawtchouk exacto
Cadena reparada: Σ_w C(k,w)(1−κ)^{k−w}=(2−κ)^k CUENTA      ε ≤ 1.36(2y−1)(1−κ/2)^{y−3}
                                                           m^{c−½}/x, constantes de
                                                           molienda §2 intactas
Condición de cierre  κ > 2 − 2^{1/(2c)}        CUENTA      κ ≥ 0.078 (c=0.52),
                                                           κ ≥ 0.102 (c=0.53)
Negación ⟹ sesgo t ≥ 0.90 ⟹ rama GNNW          REDUCCIÓN   margen 10.3× sobre
                                                           t_boost = 0.087 (post-fix),
                                                           4.0× sobre t_free = 0.225
κ_emp medido (tasa por vértice)                MEDIDO      0.26–0.44 hosts duros;
                                                           0.12 contraejemplo — todos
                                                           pasan la vara
Ruta CV (molienda §4.3)                        DESCARTADA  CV = Ω(y·Var(p_v)) [Cuenta];
                                                           medido: curva de grado con
                                                           máx/mín 2.0–2.9 vs 1.5 control
Parte suave de CV (dirección grado)            CUENTA      se descuenta gratis por
                                                           En-K′/C1-E, margen m^{½}
──────────────────────────────────────────────────────────────────────────────────────
(TD-NA) punto a punto                          REFUTADA    tasa máx = 1.000 medida
(TD-NA) agregada + layer-cake                  PENDIENTE   arquitectura = Hcola §3bis
                                                           (plantilla existente)
Transferencia familia libre → cores compat.    PENDIENTE   ★ EL ESLABÓN QUE FALTA
Estratos extremos (corte |z| ≤ z_max)          PENDIENTE   heredado de molienda §5
──────────────────────────────────────────────────────────────────────────────────────
(TD) en la ventana c = ½+δ                     NO CIERRA en esta pasada. Cierra
                                               condicional a (TD-NA) agregada con
                                               κ ≥ 0.10, cuya negación cae en la rama
                                               GNNW ya construida.
```

---

## 8. Dónde muere, con qué factor, y qué haría falta

**Dónde muere.** En **una sola implicación**: *"la suma multilineal
`T(J₀) = Σ_F η_F Π_{u∈F∖J₀}χ_{J'}(u)` no cancela ⟹ el carácter `χ_{J'}` está sesgado"*.
Para la familia **libre** es una identidad (Krawtchouk, §3). Para la familia de **cores
compatibles** no está probada.

**Con qué factor.** Ninguno, en el sentido de que el factor ya no es exponencial: el
hueco `2^y = m^c` de `molienda` se reduce a `(2−κ)^y`, y basta `κ ≈ 0.10`. Si `κ = 0`
(cero cancelación) reaparece exactamente el hueco viejo `m^{δ}y²`. El medido es
`κ_emp = 0.26–0.44` en hosts duros ⟹ **margen 3–5×**, y `0.12` en el contraejemplo
⟹ margen 1.5×.

**Qué haría falta (dos ítems, en orden).**
1. **La transferencia.** Un mecanismo que dé cancelación por vértice sobre la familia
   restringida. ⚠ Registro de un intento **muerto**: el switching de tipo (cambiar `u`
   por `u'` con el mismo perfil sobre `(F∖u)∪{a,b}`) **no sirve** — `J' ⊆ J₀∪{a} ⊆ F∪{a}`,
   así que `χ_{J'}(u)` **está determinado por el perfil de `u`** y es constante dentro de
   la clase de tipo: cero cancelación por esa vía. La cancelación tiene que venir de
   *entre* clases de tipo, o del peso `η_F`, no de dentro.
2. **La forma agregada + layer-cake.** Punto a punto (TD-NA) es falsa (medido). Hay que
   escribirla ponderada por `ℬ_w` con dos capas, calcando `Hcola_layercake` §3bis. Como
   la vara es `κ ≈ 0.10` y no `κ ≈ 1`, la capa mala puede ser generosa: alcanza con que
   la fracción de `J₀` sin cancelación sea `≤ m^{−C}`.

**Lo que esta pasada sí deja firme, para no perderlo.** Cuatro identidades exactas (I1,
I2, I3, TD-F), el descarte definitivo de Parseval-por-core y de C-S-sobre-cores
(confirmado por dos vías independientes: espectro plano y `|K_w(d;w)| = C(w,w)`), el
descarte de la ruta CV con su mecanismo (dirección grado, medido), la reparametrización
del hueco en **una constante** con fórmula cerrada `κ > 2 − 2^{1/(2c)}`, y la medición
de esa constante con el control separando en la dirección correcta.
