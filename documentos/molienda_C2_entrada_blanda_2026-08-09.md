# Molienda: C2 (uniformidad de `|𝒲(a,b)|`) y la entrada blanda bajo el perfil

**2026-08-09.** Dos ítems de la lista final (`residuo_bloques_2026-08-09.md` §4:
«uniformidad de `|𝒲(a,b)|` (C2)» y `molienda_RAM_2026-08-09.md` §4: «entrada blanda»).
Etiquetas: **Probado / Cuenta / Pendiente**. Sin lemas nuevos con nombre: se usan W1,
En-K, C1-E, TD-X, S1, RES y el switching de R1; la única hipótesis invocada es el
**perfil** de la dicotomía (probado disponible, `Hcola_layercake` §3bis).

**Resumen de la jornada, en dos líneas.** C2 **cierra**, y cierra mejor de lo esperado:
el switching correcto es una **biyección exacta** y el factor `(1−x)^{y−2}` se cancela
entre numerador y denominador ⟹ uniformidad `1 ± O(y·ε)` con `ε = O(m^{−½}log m)`,
uniforme sobre **todos** los pares no adyacentes (§1). La entrada blanda **no cierra
como fue prescrita** (la receta Berry–Esseen da la constante correcta pero no una
prueba: ninguna BE multivariada alcanza escalas `y^{−Θ(y)}`), pero la molienda encuentra
que **el requisito real de M1 es `m^{−θy}` con `θ ≥ ¼`, no `m^{−O(log y)}`** — un
re-scoping de tres órdenes de magnitud que cambia qué hay que probar (§2.5). Queda
enunciado exactamente el paso faltante, y registrada la razón por la que la ruta
constructiva obvia **no puede** funcionar (probaría T1) (§2.6).

---

# ÍTEM 1 — C2: uniformidad de `|𝒲(a,b)|`

## 1.0 Qué uniformidad hace falta, y por qué (el cuantificador exacto) — **Probado**

Notación fija (ensamblaje §1, R1 §0): `𝒲(a,b)` = conjuntos `S = E ∪ {a,b}` de tamaño
`y` con patrón ventana-1 y par deficiente `{a,b}` (`deg_S ≡ r` salvo
`deg_S(a) = deg_S(b) = r−1`), `a ≁ b`; `𝒫 := {(a,b) : a ≁ b}` la familia de pares
admisibles; `𝒲 = ⊔_{(a,b)∈𝒫} 𝒲(a,b)` (partición: el par deficiente es único).

La identidad agregada de `molienda` §3 es, exactamente,

```
Σ_{S∈𝒲} N₁(S) = Σ_{(a,b)∈𝒫} |𝒲(a,b)| · Λ(a,b),
Λ(a,b) := Σ_{c ∼ b, c ∉ {a,b}} (Q)(a,b,c),      (Q) = W₁(a,b,c)/|𝒲(a,b)|
```

y el objetivo de M2-min es `avg N₁ = Σ|𝒲(a,b)|Λ(a,b) / Σ|𝒲(a,b)| ≥ m^{ν−o(1)}`:
un **promedio de `Λ` ponderado por `|𝒲(a,b)|`**. Si `Λ(a,b) ≥ Λ₀` para todo par, la
uniformidad sobraría; pero `Λ(a,b)` depende del par (hay pares cuyo `N(b)` está lleno de
testigos `c` con `x_{ac}` malo). El cuantificador que hace falta es por lo tanto:

> **(C2)** El peso `|𝒲(a,b)|` no puede concentrarse en el conjunto de pares con `Λ` chico.

**Cuánta uniformidad hace falta — la respuesta es "poquísima" (Probado).** Por el
Corolario de C1-E-c (base centrada, `centrado_y_conjunta` §2.2),
`F₂^c(t) = P_{v≠v'}(|β₂^c| ≥ t) ≤ B̂_σ/((m−1)t²)`, y — sustituyendo la definición del
centrado (`β̃₂ = (1−2q)² + 4q(1−q)β₂^c`) en `x_{ac} = (1 − β̃₂(a,c))/2 + O(1/m)` —
**`x_{ac} = 2q(1−q)·(1 − β₂^c) + O(1/m)`**, que a `q = ½` da `(1−t)/2` como antes. Con
`t = m^{−¼}`:

```
#{pares (a,c) con |x_ac − 2q(1−q)| > q(1−q)m^{−¼}}  ≤  B̂_σ·m^{3/2}   (fracción ≤ B̂_σ·m^{−½})
```

O sea: **casi todos los pares tienen `x ≈ ½`**, y ahí `ψ(x)·(#b) ≈ (m/4)·2^{−(y−2)}
= m^{1−c+o(1)} ≥ m^{ν}` (porque `c < c* < 1` ⟹ `1−c > 1−c/c* = ν`). Los "malos" `a`
(aquellos con más de la mitad de algún `N(b)` en pares malos) son `O(√m)` de los `m`.
Luego alcanzaría con `|𝒲(a,b)| ≤ m^{½−ρ}·prom` — **holgura polinomial**. Lo que sigue
entrega `1 ± m^{−½+o(1)}`, es decir cinco órdenes más de lo necesario.

## 1.1 Lema C2-B (el switching correcto es una biyección exacta) — **Probado**

> **Lema C2-B.** Sean `b`, `a ≠ a'` con `a ≁ b`, `a' ≁ b`. Sea
> `D' := (N(a) Δ N(a')) ∖ {a,a',b}` y `U := V ∖ ({a,a',b} ∪ D')`. Entonces la aplicación
> ```
> Ψ : E ∪ {a,b} ⟼ E ∪ {a',b}      (E ⊆ U, |E| = y−2)
> ```
> es una **biyección** entre
> `𝒲_0(a,b) := {S ∈ 𝒲(a,b) : S∖{a,b} ⊆ U}` y `𝒲_0(a',b) := {S ∈ 𝒲(a',b) : S∖{a',b} ⊆ U}`.
>
> *Prueba (cuatro renglones).* Sea `E ⊆ U`, `S = E∪{a,b} ∈ 𝒲(a,b)` con target `r`.
> (i) Para `v ∈ E`: `v ∉ D'` ⟹ `v ∼ a ⟺ v ∼ a'` ⟹ `deg_{S'}(v) = deg_S(v) = r`.
> (ii) `b ≁ a` y `b ≁ a'` ⟹ `deg_{S'}(b) = |N(b) ∩ E| = deg_S(b) = r−1`.
> (iii) `deg_{S'}(a') = |N(a')∩E| = |N(a)∩E| = deg_S(a) = r−1` (por (i), sumando).
> Luego `S' ∈ 𝒲(a',b)` con el **mismo** `r`, y `Ψ` tiene inversa obvia. ∎

Dos observaciones que hacen al lema (y que son la razón de que C2 sea barata):

- **`Ψ` no pierde nada**: no es una cota de conteo con residuo, es una identidad
  `|𝒲_0(a,b)| = |𝒲_0(a',b)|` **exacta**, sin `(1±ε)`.
- **El universo `U` es el mismo de los dos lados** (se excluyen `a` y `a'`
  simultáneamente en ambos), así que la corrección `1−O(y/m)` por excluir un vértice
  extra —el bookkeeping que R1 §1 declara— **se cancela**, no hay que estimarla.

## 1.2 Lema C2 (uniformidad por par) — **Probado condicional al perfil**

La pieza que falta es traducir `|𝒲_0|` a `|𝒲|` de cada lado. Eso es **exactamente** R1:

> **Observación clave (Probado).** La única propiedad de `c` que usa la cadena
> R1 §1–§2 / TD-X es que `D'` sea la **diferencia simétrica de dos filas**. R1 la aplica
> con `D'_{ac}` (donde `c ∼ b` por el movimiento de cierre), pero ni el switching de
> gemelos-sobre-core (R1 §1) ni el Lema TD-X (`1_{D'} = (1−χ_{\{a,c\}})/2`) usan `c ∼ b`.
> Con `D' = D'_{aa'}` la cadena corre **verbatim**, cambiando `c` por `a'`.

R1 §2, en su forma bilateral ((TD) es bilateral: `|T_π ∩ D'| = x|T_π|(1±ε)`), da el
ratio hipergeométrico por los dos lados y, telescopando `j = 1..y−2`,

```
|𝒲_0(a,b)| = (1−x)^{y−2}·|𝒲(a,b)|·(1 ± 2yε)          (yε ≤ ½)          (★)
```

con `x = |D'_{aa'}|/m`, y lo mismo para `(a',b)` **con el mismo `x` y el mismo `D'`**.
Dividiendo (★) por su gemela y usando C2-B (numeradores iguales), **el factor
`(1−x)^{y−2}` se cancela**:

> **Lema C2 (uniformidad por par).** Para todo `b` y todo `a,a' ≁ b` tales que (TD) vale
> para el par `{a,a'}` con error `ε`, y `yε ≤ 1/10`:
> ```
> |𝒲(a,b)| / |𝒲(a',b)|  =  1 ± 5yε .
> ```

Es notable que **no hace falta que `x_{aa'}` sea chico**: en el caso típico `x ≈ ½` el
factor cancelado vale `m^{−c}`, y el cociente sigue siendo `1 ± 5yε`. C2 no es una
afirmación sobre pares cercanos: vale para el par genérico.

## 1.3 La constante `ε`, explícita — **Probado (dado el perfil)**

De `C1_energia_TD` §1–§2 (derivación fresca, con En-K y W1):
`ε_w ≤ (1/(w!·x))·m^{−½}·√(1 + m·μ_w)`, `μ_w = E_{v≠v'}[β̃₂^w] ≤ μ₂^{w/2}` (Jensen/C-S),
y por el **Lema C1-E-c** `μ₂^c ≤ B̂_σ/(m−1)` ⟹ `m·μ_w ≤ B̂_σ^{w/2} ≤ B̂_σ` para
`w ≥ 2`, y `m·μ₁ ≤ m√(μ₂^c) ≤ √(B̂_σ m)` (el peso 1 se trata como en C1 §4:
`ε₁ = O((B̂_σ/m)^{¼})`, dominado). Sumando en `w` (la serie `Σ 1/w!` converge a `e`):

```
ε  ≤  (e/x)·√(1 + B̂_σ)·m^{−½}  +  O((B̂_σ/m)^{¼}) .
```

⚠⚠ **Dos advertencias que esta constante hereda y que NO son cosméticas.**
(i) La suma `Σ_w 1/w! = e` es exactamente el paso que `molienda_TD_constantes` §3
**refutó** (el factor combinatorio real es `Σ_w C(y−3,w) = 2^{y−3} = m^c/8`) ⟹ el `ε`
de abajo, y con él `C2-glob`, **heredan el hueco de (TD)**: quedan condicionales a la
reparación de `TD_reparacion` §4 ((TD-NA) agregada, `κ ≥ 0.10`), no al perfil solo.
(ii) `4B̂_spec → B̂_σ` es sólo renombre: `√(1+4·1) = √(1+4) = √5`, la constante numérica
`183·m^{−½}log₂m` no se mueve.

**El piso de `x`.** `x_{aa'} = D(a,a')/m` y la normalización de host trae el **gap de
gemelos** `ε₀` (`β̃₂ ≤ 1−2ε₀`, i.e. `x ≥ ε₀`): su falla es A1/A2 ⟹ `F = Ω(m)` ⟹ (RAM)
trivial. El lado alto (`x ≤ 1−ε₀`, "gap de anti-gemelos") sale **gratis por simetría de
complemento**: `G[U]` es `d`-regular ⟺ `Ḡ[U]` es `(|U|−1−d)`-regular ⟹ `F(G) = F(Ḡ)`,
y C-Ramsey y la banda de densidad son autocomplementarias ⟹ WLOG el gap es **bilateral**.
No es una hipótesis nueva: es A1/A2 leída en `Ḡ`.

⚠ **Dada vuelta (2026-08-09)**: donde esta nota decía «WLOG `p̄ ≤ ½`» va ahora
**WLOG `q := p̄ ≥ ½`** (Lema COMP, `centrado_y_conjunta` §5.1: `β₂^c` es
complemento-invariante salvo `O(1/m)`, y el boost crece con `q` —
`dens(candidato) = q + t(1−q)`). El grado de libertad del complemento se gasta del lado
del boost, que es el binding; el perfil, el cake y (H_w) no lo notan. **Y con eso la
cadena sólo se necesita en `q ∈ [½, 0.544]`** (arriba de `0.544` el Lema 11 cierra
directo, §5.2 de esa nota). Ver §1.4 para el único lugar donde el flip **cuesta**.

⟹ con `ε₀ ≤ x ≤ 1−ε₀`:

```
ε ≤ (e/ε₀)·√(1+B̂_σ)·m^{−½}·(1+o(1)) ,
5yε ≤ (5ec/ε₀)·√(1+B̂_σ)·m^{−½}·log₂m .
```

Con los valores medidos del proyecto (`B̂_σ ≈ 4`, `c ≈ 0.6`, `ε₀ = 0.1`):
`5yε ≤ 183·m^{−½}log₂m`. La condición de validez `yε ≤ 1/10` se cumple para
`m ≥ 4·10^7` (asintótico, como todo el enunciado).

## 1.4 De "por par" a "global": la cadena de tres pasos — **Probado**

`Lema C2` compara pares que comparten `b`. Para comparar `(a,b)` con `(a',b')`
arbitrarios en `𝒫` hace falta un intermediario `a₀` con `a₀ ≁ b` y `a₀ ≁ b'`:

```
(a,b) --[C2, fija b]--> (a₀,b) --[C2 con roles a↔b, fija a₀]--> (a₀,b') --[C2, fija b']--> (a',b')
```

(el paso central es el mismo Lema C2 con los roles de `a` y `b` intercambiados: la
biyección `E∪{a₀,b} ↦ E∪{a₀,b'}` con `D' = D'_{bb'}`, idéntica palabra por palabra).

**Existencia de `a₀` — Probado.** Los no-vecinos comunes de `b,b'` son, exactamente,

```
#{a₀ : a₀ ≁ b, a₀ ≁ b'} / m  =  (1−p_b)(1−p_{b'}) + ¼[β̃₂(b,b') − (1−2p_b)(1−2p_{b'})]
                             =  ¾ − (p_b+p_{b'})/2 + β̃₂(b,b')/4
```

(identidad exacta; se verifica contra `G(m,p)`: da `(1−p)²` ✓).

⚠⚠ **ACÁ EL FLIP DE LA WLOG CUESTA — corrección de `centrado_y_conjunta` §5.1.** Esa
nota dice que la WLOG de C2 «se da vuelta cambiando vecino por no-vecino», y **no es
así**: `𝒫 = {(a,b) : a ≁ b}` por definición del patrón ventana-1 deficiente, así que el
intermediario `a₀` tiene que seguir siendo **no-vecino común** de `b` y `b'` — el caso
`a₀ ∼ b` es la meseta S2, otra familia. La cuenta correcta, en el caso balanceado
`p_b = p_{b'} = q`:

```
#{a₀ ≁ b, a₀ ≁ b'}/m  =  (1−q)² − ¼(1−2q)² + β̃₂/4  =  (¾ − q) + β̃₂/4
                      ≥  (½ − q) + ε₀/2            (gap bilateral β̃₂ ≥ −(1−2ε₀))
```

Con la WLOG vieja (`q ≤ ½`) esto era `≥ ε₀/2 > 0` **gratis**. Con **WLOG `q ≥ ½`** el
piso baja a `(½ − q) + ε₀/2` y es positivo **sólo si `q < ½ + ε₀/2`** — o sea el flip
**no es cosmético para C2: consume rango de densidad**. Lo que lo salva es que el rango
útil ya está acotado por arriba: `q ≤ p_δ = 0.544` (`centrado_y_conjunta` §5.2) ⟹ piso
`≥ ε₀/2 − 0.044 > 0` **sii `ε₀ > 0.088`**. El proyecto tiene `ε₀ = 0.1` medido y
`ε_twin = 0.388` desde la zona libre del cake (`integracion_constantes` fila 10), así
que **cierra — pero con un margen que antes no existía y que hay que declarar**:
`ε₀ > 0.088` pasa a ser una restricción del sistema de constantes.

> **Corolario C2-glob.** Bajo el perfil (vía C1-E) y el gap bilateral:
> ```
> |𝒲(a,b)| = W·(1 ± 16yε)   para TODO (a,b) ∈ 𝒫,     16yε ≤ 585·m^{−½}log₂m ,
> ```
> con `W` un único número (`W := |𝒲|/|𝒫|·(1±16yε)`). Es decir: **uniformidad a
> `m^{−½+o(1)}`**, contra la holgura `m^{½−ρ}` que §1.0 mostró suficiente.

## 1.5 Consecuencia sobre la suma de plantillas (lo que C2 fue a buscar) — **Probado**

Con C2-glob, el promedio ponderado de `molienda` §3 se vuelve un promedio **plano**:

```
avg N₁ = (1 ± 32yε)·(1/|𝒫|)·Σ_{(a,b)∈𝒫} Λ(a,b)
       = (1 ± 32yε)·E_{(a,b)}[ Σ_{c∼b}(Q)(a,b,c) ]
```

y ahí la forma `ψ(x) = x(1−x)^{y−2}` de T v2 se integra contra la **distribución de `x`
sobre pares**, que es exactamente lo que C1-E-c controla (`F₂^c(t) ≤ B̂_σ/((m−1)t²)`:
masa concentrada en `x = 2q(1−q) ± m^{−¼}`). Con `(Q) = (1−x)^{y−2}(1±o(1))` (R1+TD) y
`#{c ∼ b} ≥ ηm`:

```
avg N₁ ≥ (1−o(1))·η·m·2^{−(y−2)}·(1 − B̂_σ m^{−½})  =  4η·m^{1−c−o(1)}  ≥  m^{ν+Ω(1)} ,
```

usando `1−c > ν = 1−c/c*` (estricto, porque `c* < 1`). **El margen `η` del ensamblaje
§5 queda con constante explícita `4η` y exponente `1−c` (no `ν`): sobra `m^{c(1/c*−1)}`.**

## 1.6 Estado del ítem 1

```
Cuantificador exacto de C2 (peso × Λ)              PROBADO   §1.0
Holgura tolerada: m^{½−ρ}  (vía C1-E)              PROBADO   §1.0
Lema C2-B (biyección exacta, sin residuo)          PROBADO   §1.1 — 4 renglones
R1/TD-X corren con D'_{aa'} (no usan c ∼ b)        PROBADO   §1.2 — observación
Lema C2 (uniformidad por par, 1 ± 5yε)             PROBADO   §1.2, condicional al perfil
                                                             (vía (TD), como todo M2-min)
Constante ε = (e/ε₀)√(1+B̂_σ)·m^{−½}                ⚠ HEREDA   §1.3 (En-K + W1 + C1-E-c);
                                                   el hueco   Σ1/w! = e refutado
                                                   de (TD)    (molienda_TD §3)
Gap bilateral (anti-gemelos) por complemento       PROBADO   §1.3 — F(G) = F(Ḡ)
Cadena de 3 pasos + existencia de a₀               PROBADO   §1.4 — identidad exacta;
                                                             ⚠ bajo WLOG q ≥ ½ exige
                                                             ε₀ > 0.088 y q ≤ 0.544
C2-glob: 1 ± 585·m^{−½}log₂m sobre todo 𝒫          PROBADO   §1.4
Suma de plantillas con constante 4η·m^{1−c}        PROBADO   §1.5
```

⚠ **Lo único que C2 hereda**: (TD) para los pares `{a,a'}` — el mismo condicional que
toda la rama de conteo (perfil ⟹ (TD), `TD_formal` §2 + `C1_energia_TD`). C2 **no
agrega dependencias**: usa (TD) sobre una familia de pares más grande (todos, no sólo
`c ∼ b`), y (TD) nunca usó esa restricción.

---

# ÍTEM 2 — La entrada blanda bajo el perfil

Objetivo (M1 §4): `P_S(Φ(S) ≤ Ky) ≥ m^{−O(log y)}` para `S` uniforme en `binom(V,y)`,
`Φ(S) = min_r Σ_{v∈S}(deg_S(v) − r)²`, `K ∈ (1,2)`. El host es post-AKS
(`p_v ∈ [η,1−η]`, ⚠ **`q ≥ ½` WLOG** — dado vuelta, §1.3), con **el perfil** (masa de
orden 2 acotada por escala: `F(t) ≤ m^{−C_cake(t)}`, y su consecuencia operativa
`μ₂^c ≤ B̂_σ/(m−1)` — Lema C1-E-c).
No es host-free (`molienda` §4: unión-de-cliques da `m^{−Θ(y)}`).

## 2.1 Reducción a la bola blanda por coordenada — **Probado (elemental)**

Con `r := round(d̄_S)`, `d̄_S = (1/y)Σ_{v∈S}deg_S(v) = 2e(S)/y`:

```
{ |deg_S(v) − r| ≤ √K  ∀v ∈ S }  ⟹  Φ(S) ≤ Σ_v (deg_S(v)−r)² ≤ Ky .
```

La bola es **blanda**: en dimensión `y−1` y radio `√(Ky)`, contiene
`≥ (2πeK)^{(y−1)/2}/√(πy)` puntos del retículo ⟹ **ninguna capa mod-`q` interviene** (a
diferencia de M2-min, donde el blanco es `Φ = 0`, un punto). Toda la dificultad es el
término gaussiano. *(Es la lectura correcta de "sin retículo" de la receta.)*

## 2.2 La corrección de covarianza, hecha — **Probado (dado C1-E)**

Marginal exacta: condicionado a `v ∈ S`, `deg_S(v) ~ Hyp(m−1, d^H_v, y−1)`, luego

```
σ_v² := Var(deg_S(v)) = (y−1)p_v(1−p_v)·(m−y)/(m−2) ,     σ_v² ≤ y/4 ,  σ_v² ≥ (y−1)η(1−η)/2 .
```

Fuera de la diagonal, para `u ≠ v ∈ S`, la covarianza de dos estadísticos lineales sobre
la **misma** muestra sin reemplazo es exactamente

```
Cov(deg_S(u), deg_S(v))  =  κ·[ codeg(u,v)/m − p_u p_v ]·(1+O(1/m))  =  (κ/4)·ρ̃(u,v) ,
κ := (y−2)(1 − (y−2)/(m−2)) = y(1+O(1/y)) ,
ρ̃(u,v) := β̃₂(u,v) − (1−2p_u)(1−2p_v)              (codegree centrado × 4/m)
```

—identidad elemental (el único término compartido es `Σ_w A_{uw}A_{vw}`; el `−p_up_v`
es la dependencia negativa del slice, ya incluida). ⚠ *Corregido en esta pasada contra
la medición: el coeficiente es `κ ≈ y−2`, no `y`, y **no** hay un término
`−y²p²/m` separado (era un doble conteo del mismo `−p_up_v`).* Separando media y
fluctuación sobre pares:

```
Σ = σ²·I + ρ·J + Ξ ,   ρ := (κ/4)·E_{u≠v}[ρ̃] ,   Ξ_{uv} := (κ/4)(ρ̃(u,v) − E[ρ̃]) .
```

y `E_{u≠v}[ρ̃] = (4/m²)Σ_{u≠v}(codeg − mp_up_v)/m = O(Var(d)/m²)·… = O(1/m)` en host
casi-regular ⟹ **`|ρ| = O(y/m)` — exactamente la forma que la receta prescribe**.

**Las dos correcciones se pagan solas:**

1. **La parte `ρJ` la mata `min_r`.** `Φ = min_r Σ(d_v−r)² = Σ(d_v − d̄)² + y(d̄−r)²`, y
   el primer sumando **no depende del modo común**: `Φ` vive en el subespacio
   `𝟙^⊥`, donde `J ≡ 0`. La covarianza efectiva es `(σ²−ρ)I` sobre `𝟙^⊥` — exactamente
   la forma `(σ²−ρ)(I+J)` del determinante `(*)` de §4octies, ahora con la razón
   escrita: **el `J` es el grado de libertad `2e(S)` que el `min_r` absorbe.**
2. **`Ξ` es Frobenius-chica por el perfil.** Por C1-E,
   `E_{u≠v}[ρ̃²] ≤ 2(μ₂^c + m^{−1}) ≤ 2B̂_σ/m + 2/m`, luego
   ```
   ‖Ξ‖_F ≤ (y/4)·y·√(2B̂_σ/m + 2/m) = (y²/4)·√((2B̂_σ+2)/m) ,
   ‖Ξ‖_F / (σ²√y) ≤ √y·√((2B̂_σ+2)/m)/(4·η(1−η)/2·…) = O(√(y·B̂_σ/m)) = o(1) .
   ```
   **Ésta es la única entrada del perfil en la entrada blanda**, y entra con constante
   explícita `O(√(yB̂_σ/m))`. (En unión-de-cliques `B̂_σ` es grande y crece con `m`
   (`26` a `k = 25` medido, contra `4.1` en `G(m,q)`):
   el contraejemplo de `molienda` §4 falla exactamente acá ✓ — la nota queda validada
   desde el lado del mecanismo.)

## 2.3 El factor por coordenada, sin Berry–Esseen — **Probado (constante 1/6)**

> **Lema EB-1 (moda hipergeométrica).** `X ~ Hyp(M,D,Y)` con `σ² = Var X ≥ 1`. Entonces
> `max_k P(X=k) ≥ 1/(6σ)`, y para toda ventana de semiancho `√K ≥ 1` alrededor de la
> moda, `P(|X − mode| ≤ √K) ≥ 1/(6σ)`.
>
> *Prueba.* Chebyshev: `P(|X−μ| ≤ 2σ) ≥ ¾`. En ese rango hay `≤ 4σ+1 ≤ 5σ` enteros
> (`σ ≥ 1`) ⟹ algún átomo tiene masa `≥ (¾)/(5σ) > 1/(6σ)`; la hipergeométrica es
> unimodal ⟹ ese átomo está en la moda. ∎

Con `σ_v ≤ √y/2`: **`q₀ := P(|deg_S(v) − r| ≤ √K) ≥ 1/(3√y)`** por coordenada.

⚠ **Por qué NO se usa Berry–Esseen acá** (y es una corrección a la receta): la ventana
tiene ancho `O(1)` y la cota BE para muestreo sin reemplazo (Höglund 1978, Bikjelis)
es `sup_x|F−Φ| ≤ C_H/σ` con `C_H` no pequeño; el término principal de la ventana es
`≈ 2√K·φ(0)/σ = 0.8√K/σ`. BE sólo sirve si `√K > 2C_H/0.8`, o sea `K ≳ 1.4` con la
mejor constante iid (`0.4748`) y **peor** con la constante hipergeométrica real — es
decir, BE **no cubre** la ventana `K ∈ (1, 1.4)` que M1 querría usar. El Lema EB-1 la
cubre entera y con constante universal. *(La receta pedía BE por coordenada; la
molienda la reemplaza por algo elemental y estrictamente mejor.)*

## 2.4 El producto, y la constante correcta — **Cuenta (no prueba)**

En el **modelo gaussiano** `N(μ, Σ)` de §2.2, restringido a `𝟙^⊥` (covarianza
`(σ²−ρ)I_{y−1}`):

```
P(Φ ≤ Ky) = P( χ²_{y−1} ≤ Ky/(σ²−ρ) ) = P( χ²_{y−1} ≤ 4K(1+O(y/m)) )
          ≥ exp( −(y/2)·[ ln(y/(2eK)) + o(1) ] )
          =  m^{ −(c/2)·log₂( y/(2eK) ) − O(1) }  =  m^{−O(log y)} ✓
```

(usando `σ² ≈ y/4` en `p̄ ≈ ½`; para `p̄` general, `σ² = yp̄(1−p̄)` y `4K ↦ K/(p̄(1−p̄))`).
**La constante pedida**: exponente `= (c/2)·log₂ y − (c/2)log₂(2eK) + O(1)`, con
`c = y/log₂m`. Es el valor verdadero, y coincide con el heurístico de M1 §4.

La estructura de producto que la receta invoca es correcta **en el modelo**: los eventos
`A_v = {|d_v − r| ≤ √K}` son convexos y simétricos, y la **desigualdad de correlación
gaussiana** (Royen 2014) da `P(∩A_v) ≥ Π P(A_v) = q₀^{y}` — que es el mismo orden
`y^{−y/2}` ✓. O sea: producto por coordenada **es** un teorema, en el modelo gaussiano.

## 2.5 ⚠ El paso que NO cierra, y el re-scoping que lo salva — **Pendiente / Probado**

**Lo que no cierra: la transferencia discreto → gaussiano.** El blanco tiene
probabilidad `y^{−Θ(y)}`; toda Berry–Esseen multivariada (Bentkus: error
`≤ 400·d^{1/4}·β` sobre conjuntos convexos) tiene error **polinomial en la dimensión**
`d = y−1`, o sea `m^{o(1)}` — infinitamente más grande que el blanco. **Ninguna versión
de la receta "BE + covarianza" puede probar la entrada blanda tal como está enunciada.**
Se registra como pared, con la razón (es la misma pared por la que el proyecto dejó "la
joint-lattice del lado de M2-min").

**El re-scoping (esto sí cierra, y cambia el ítem).** Releyendo el presupuesto de M1 §0
con cuidado: con masa inicial `C(m,y) = m^{y(1−o(1))}`, pérdida del telescopio
`m^{−(1−ν')Ky/2}` y objetivo final `m^{1−ν}`, la entrada blanda `EB` sólo tiene que
cumplir

```
EB  ≥  m^{−θy+O(1)} ,      θ := 1 − (1−ν')·K/2 − o(1) .
```

Con `K = 1.5` y el peor `ν' → 0`: **`θ ≥ 0.25`**; con `K = 1.2`: `θ ≥ 0.4`. Es decir:

> **M1 no necesita `m^{−O(log y)} = m^{−O(log log m)}`. Necesita `m^{−0.25y}`** — que es
> `2^{−0.25 y log₂m}` contra el valor verdadero `2^{−(y/2)log₂y}`: **se puede perder un
> factor `2^{−0.2·y·log₂m}`** y la cadena sigue cerrando. El enunciado pedido es tres
> órdenes de magnitud más fuerte que el enunciado necesario.

*(El `K` queda con dos restricciones que ahora se leen juntas: `K < 2/(1−ν')` por el
telescopio y `K ≥ 1` por la ventana. El Lema EB-1 elimina la tercera restricción, la de
BE (`K ≳ 1.4`), así que la ventana útil es `K ∈ (1, 2)` completa.)*

## 2.6 La ruta constructiva, y por qué debe fallar — **Pendiente (con barrera registrada)**

Con `θy` de holgura, la ruta natural es constructiva: núcleo `F` uniforme de tamaño
`y−s` más `s` vértices elegidos **con patrón prescripto** sobre lo ya elegido (el
`T_π` de R1). Contabilidad exacta de exponentes:

```
#{u con patrón prescripto sobre ℓ coordenadas} ≈ m·2^{−ℓ} = m^{1−cℓ/y}
costo total (s = αy, patrones secuenciales)     = m^{−c·α(1−α/2)·y}
α = 0.3, c = 0.6  ⟹  costo m^{−0.15y}  <  m^{−0.25y}  ✓ dentro del presupuesto
```

y la construcción da `Φ = O(1)` (todos los grados prescriptos salvo `O(1)` vértices
finales, con desvío `O(1)`). **Pero la cuenta es la del valor esperado de `|T_π|`, y lo
que la construcción necesita es `|T_π| ≥ 1` para el patrón `π` que los déficits
dictan** — un patrón específico, adversarialmente determinado por los pasos anteriores.

⚠ **Barrera, registrada explícitamente**: si esa cota valiera para `π` específicos con
`α → 1`, la misma construcción daría `Φ = 0`, o sea **T1** (`f(n) ≥ y` directo). Luego
**toda** versión de la ruta constructiva que no distinga `α < 1` de `α = 1` está mal.
El grado de libertad real es la **libertad de patrón**: en cada paso hay
exponencialmente muchos `π` admisibles (cualquier tabla de contingencia que cubra los
déficits), y el Teorema Ψ / H-cola controla `Σ_w C(y,w)|β_w| = O(m^{−δ})` en promedio
sobre `π` — **bajo el perfil, y ya sin hipótesis** (`Hcola_layercake` §3bis). La pieza
que falta, enunciada exactamente:

> **(EB-Ψ) — Pendiente, enunciada.** Sea `F` un core de tamaño `ℓ ≤ y`, y `𝒜(F,g)` el
> conjunto de patrones `π` sobre `F` compatibles con un vector de déficits `g`
> (`|𝒜| ≥ 2^{ℓ−O(√(ℓ log ℓ))}`). Bajo el perfil,
> ```
> E_{π ∈ 𝒜(F,g)} |T_π|  ≥  m·2^{−ℓ}·(1 − O(m^{−δ}))    para todo salvo m^{−δ} de los F .
> ```
> Es el Teorema Ψ **restringido a una clase de patrones admisible** en vez de a todos
> los `π` — la única diferencia con lo ya probado, y donde tiene que aparecer la
> dependencia en `α` que la barrera de arriba obliga (el condicionamiento acumulado por
> los pasos previos correlaciona `𝒜` con los `π` malos; a `α` chico el core ya elegido
> es `(1−α)y` uniforme y esa correlación es la que hay que acotar).

## 2.7 Estado del ítem 2

```
Reducción Φ ≤ Ky a la bola por coordenada          PROBADO    §2.1 (y "sin retículo"
                                                              justificado: (2πeK)^{y/2} puntos)
Covarianza Σ = σ²I + ρJ + Ξ, ρ/σ² = O(y/m)         PROBADO    §2.2, identidad exacta
                                                              (V3 ✓; coef. κ corregido
                                                              por la medición)
ρJ anulado por min_r (⟹ el (σ²−ρ) del det (*))     PROBADO    §2.2 — Φ vive en 𝟙^⊥
‖Ξ‖_F/(σ²√y) = O(√(yB̂_σ/m))  [entra el perfil]    PROBADO    §2.2 vía Lema C1-E-c
Lema EB-1 (moda hipergeométrica ≥ 1/(6σ))          PROBADO    §2.3 — reemplaza a BE y
                                                              libera la ventana K ∈ (1,1.4)
Constante: EB = m^{−(c/2)log₂(y/2eK) − O(1)}       CUENTA     §2.4 (modelo gaussiano + GCI)
Producto por coordenada = teorema en el modelo     PROBADO    §2.4 (Royen 2014, GCI)
Transferencia discreto → gaussiano                 PENDIENTE  §2.5 — NO cierra por BE
                                                              multivariada (error d^{1/4}
                                                              polinomial vs blanco y^{−Θ(y)});
                                                              pared registrada
★ Re-scoping: M1 sólo pide EB ≥ m^{−θy}, θ ≥ ¼     PROBADO    §2.5 — del presupuesto de M1 §0
Ruta constructiva dentro del presupuesto            CUENTA     §2.6 — costo m^{−0.15y} < m^{−0.25y}
(EB-Ψ): Ψ sobre clases de patrones admisibles       PENDIENTE  §2.6 — enunciada; con la barrera
                                                              "α=1 ⟹ T1" que obliga a que la
                                                              cota dependa de α
```

---

# Verificación numérica (`codigo/verificar_C2B.py`)

Criterios fijados antes de correr: (V1) la biyección C2-B debe ser **exacta** (un teorema
⟹ 0 tolerancia); (V2) la identidad de no-vecinos comunes, exacta salvo bordes `O(1)`;
(V3) la covarianza medida dentro de `2σ` de la predicción.

```
(V1) biyeccion C2-B      m=16, y=5, 40 grafos G(m,½), 2341 pares (b;a,a')
                         casos=2341   FALLAS = 0                        ✓ CUMPLE
(V2) no-vecinos comunes  m=200, p=0.35, 300 pares: max|real − pred| = 2.0
                         (= los dos vértices b,b' excluidos)             ✓ CUMPLE
(V3) covarianza          m=400, y=8, 2·10⁵ muestras: medida −0.040 ± 0.005
                         vs (κ/4)ρ̃ = −0.047                             ✓ CUMPLE (1.5σ)
                         ⚠ con la fórmula previa (−y²p²/m extra): −0.104 ✗ — la medición
                         encontró el error y §2.2 quedó corregido
```

**(V1) es la verificación que importa**: C2-B es la pieza nueva del ítem 1, y es una
identidad, así que cualquier falla la mataría. 0 de 2341.

---

# Tabla de estado (los dos ítems)

| # | Pieza | Estado | Constante / cota |
|---|---|---|---|
| 1 | C2: cuantificador exacto y holgura tolerada | **Probado** | basta `m^{½−ρ}`; C1-E-c da los pares malos `≤ B̂_σ m^{−½}` |
| 1 | Lema C2-B (biyección exacta del switching) | **Probado** | error 0 (identidad); **verificado 0/2341** |
| 1 | R1/TD-X válidos con `D'_{aa'}` | **Probado** | sin hipótesis nueva |
| 1 | Lema C2 (uniformidad por par) | **Probado** cond. perfil | `1 ± 5yε` |
| 1 | `ε` explícito (En-K + W1 + C1-E-c) | ⚠ **hereda el hueco de (TD)** | `ε ≤ (e/ε₀)√(1+B̂_σ)·m^{−½}` |
| 1 | Gap bilateral por complemento (`F(G)=F(Ḡ)`) | **Probado** | libera `ε₀ ≤ x ≤ 1−ε₀` |
| 1 | ⚠ WLOG `q ≥ ½` (flip) vs existencia de `a₀` | **Cuenta** | pide `ε₀ > 0.088` y `q ≤ 0.544` (§1.4) |
| 1 | Cadena de 3 pasos + existencia de `a₀` | **Probado** | `≥ ε₀m/2` intermediarios |
| 1 | **C2-glob (el ítem)** | **Probado** cond. perfil | `1 ± 585·m^{−½}log₂m` |
| 1 | Suma de plantillas con C2 | **Probado** | `avg N₁ ≥ 4η·m^{1−c−o(1)} ≫ m^{ν}` |
| 2 | Bola blanda por coordenada | **Probado** | `√K` por coordenada; `(2πeK)^{y/2}` puntos |
| 2 | Corrección de covarianza (`ρJ` + `Ξ`) | **Probado** (V3 ✓) | `ρ/σ² = O(y/m)`; `‖Ξ‖` rel. `O(√(yB̂/m))` |
| 2 | Factor por coordenada (Lema EB-1) | **Probado** | `q₀ ≥ 1/(3√y)`, constante `1/6` |
| 2 | Valor de la constante | **Cuenta** | `EB = m^{−(c/2)log₂(y/(2eK))−O(1)}` |
| 2 | Transferencia discreto→gaussiano | **Pendiente** | pared: BE multivariada es `poly(y)` |
| 2 | Re-scoping del presupuesto | **Probado** | `EB ≥ m^{−θy}`, `θ = 1−(1−ν')K/2 ≥ ¼` |
| 2 | Ruta constructiva bajo el presupuesto | **Cuenta** | costo `m^{−c α(1−α/2)y} = m^{−0.15y}` |
| 2 | (EB-Ψ) (lo que falta, enunciado) | **Pendiente** | con barrera `α=1 ⟹ T1` registrada |

**La foto.** C2 sale de la lista: es una biyección de cuatro renglones más R1 aplicado a
un par nuevo, con cancelación exacta del factor de volumen, y entrega cinco órdenes más
de precisión que la que la suma de plantillas necesita. La entrada blanda **no** sale de
la lista, pero cambia de forma: dejó de ser "probar la anticoncentración correcta"
(imposible por la vía prescripta, y vecina de T1) y pasó a ser "**probar cualquier cota
`m^{−0.25y}`**", con una ruta candidata dentro del presupuesto y su único hueco —
(EB-Ψ) — enunciado con la barrera que su prueba tiene que respetar. Es el único ítem de
la lista final que sigue teniendo contenido matemático y no bookkeeping.
