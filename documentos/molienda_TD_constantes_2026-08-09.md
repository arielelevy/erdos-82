# (TD), pasada de constantes: la cadena de ε con todos los índices — y el hueco que aparece

**2026-08-09.** Ítem "(TD): constantes de §2 de `TD_formal`" de la lista de molienda
(`teorema_RAM` §3). Se escriben los cuatro términos declarados con constante explícita
(bordes de `U`, exclusiones `T_π∩F`, estratificación de `#F_j`, variación de `|Π(F)|`)
y se re-arma la cadena completa. **Tres de los cuatro cierran, dos de ellos con
identidad exacta verificada** (`codigo/verificar_TD_constantes.py`, 0 fallas en 1085
casos). **El cuarto expone un hueco en la cuenta troncal, no en los términos de borde**:
la suma sobre pesos `w` de la Cauchy–Schwarz de `TD_formal` §2 contribuye `2^{y} = m^c`,
no `polylog`. La cota resultante es

```
ε  ≤  1.13·(2y−1)·m^{c−½}/x  +  (términos de borde, todos O(log m / m^{1−c}))
```

⟹ `yε = o(1)` **vale para `c < ½`** y **falla exactamente en la ventana de (RAM)**
(`c = ½+δ`, `δ ≥ 0.02`), por un factor `≈ 2.3·y²·m^{δ}/x`. La autopsia (§4) localiza
la pérdida en un solo paso — la desigualdad triangular sobre los cores `F` — y da la
dirección de reparación (reordenamiento exacto de dos líneas, §4.3), pero **la reparación
no está escrita y no sale de las herramientas existentes tal como están enunciadas**.
Etiquetas: **Probado / Cuenta / Pendiente**.

---

## 0. Notación, índices y una corrección de índice

Plantilla fija `(a,b,c)`: `a ≁ b`, `c ∼ b`. `D' = D'_ac = (N(a)ΔN(c))∖{a,b,c}`,
`D = |D'|`, `x = D/m` (⚠ ver §2(a) para la versión relativa a cada universo).

| símbolo | significado | tamaño |
|---|---|---|
| `y` | `= c·log₂m`, `c < c* < 1/log₂3 = 0.63093` | `Θ(log m)` |
| `E` | conjunto candidato, `S = E∪{a,b} ∈ 𝒲(a,b)` | `y−2` |
| `F` | core del switching, `E = F+v` | `y−3` |
| `U_F` | universo `V∖(F∪{a,b,c})` | `m−y` ⚠ |
| `U₀` | universo común `V∖{a,b,c}` | `m−3` |
| `π` | perfil de `v` sobre `F∪{a,b}` | `π ∈ {0,1}^{y−1}` |
| `Π(F)` | perfiles compatibles con el patrón ventana-1 | `≤ 2y−1` (§2d) |
| `T_π` | clase de tipo `{v ∈ U_F : perfil(v) = π}` | `≈ 2m^{1−c}` |
| `𝔉_j` | estrato `{F : \|F∩D'\| = j−1}` | `#F_j` |
| `J` | `J = J₀ ∪ τ`, `J₀ ⊆ V∖{a,b,c}`, `τ ⊆ {a,b}`, `w = \|J₀\|` | `w ≤ y−3` |

⚠ **Corrección de índice.** El pedido de la pasada dice `|U| = m − y − 3`. Con
`|F| = y−3` (la parametrización de `R1` §1, la que hace `#F_j ~ C(m,y−3)`) el universo
es `U_F = V∖(F∪{a,b,c})` con **`|U_F| = m − (y−3) − 3 = m − y`**. Se usa `m−y` en todo
lo que sigue; la diferencia entre `m−y` y `m−y−3` es un factor `1+O(y/m)` y no cambia
ninguna conclusión.

**Lo que hay que probar (R1 §2).** `|T_π∩D'| = x·|T_π|·(1±ε)` en el agregado por
estrato, con **`yε = o(1)`** (es todo lo que pide el telescopio; `y = c·log₂m`).
La cantidad agregada es

```
Dev_j  :=  Σ_{F∈𝔉_j} Σ_{π∈Π(F)} ( |T_π∩D'| − x·|T_π| ) ,
M_j    :=  Σ_{F∈𝔉_j} Σ_{π∈Π(F)} x·|T_π| ,        ε_j := |Dev_j| / M_j .
```

---

## 1. La cadena de ε, con todos los índices — **Cuenta (completa)**

### 1.1 Paso 1 — universo común y desarrollo de Fourier — **Probado** (TD-X + R1 §3)

Con `ξ_v = 1_{D'}(v) − x` y `1[compat](v) = Σ_{J⊆F∪{a,b}} ĉ_J(F)·χ_J(v)`,
`|ĉ_J(F)| ≤ 2^{−(y−1)}|Π(F)|` y `ĉ_∅(F) = 2^{−(y−1)}|Π(F)|` (exacto):

```
Dev_j  =  Σ_{J≠∅} B_J · Ĉ_J  +  ρ_borde ,
B_J = Σ_{v∈U₀} ξ_v χ_J(v) ,      Ĉ_J = Σ_{F∈𝔉_j, F⊇J₀} ĉ_J(F) ,
```

con `ρ_borde` = el precio de reemplazar `U_F` por `U₀` (término (a), §2a).

### 1.2 Paso 2 — TD-X: `B_J` son sesgos (H_w) puros, anclados — **Probado (0/200)**

`1_{D'}(v) = (1−χ_{\{a,c\}}(v))/2` ⟹

```
|B_J| ≤ ½·|S_{JΔ\{a,c\}}| + (|S_{ac}|/(2|U₀|))·|S_J| .
```

Como `c ∉ F∪{a,b}`, `JΔ{a,c} = J₀ ∪ {c} ∪ (τΔ{a})`: **siempre lleva el ancla `c`**, con
parte "core" de tamaño `w` y ancla `R` de tamaño `≤ 3`. Usando `(p+q)² ≤ 2p²+2q²` y
`|S_{ac}| ≤ |U₀|`, y sumando sobre las 4 etiquetas `τ`:

```
ℬ_w := Σ_{|J₀|=w, τ} B_{J₀∪τ}²  ≤  4 · max_{R: |R|≤3} Ê_w(R) ,
Ê_w(R) := Σ_{|J₀|=w, J₀∩R=∅} S_{J₀∪R}² .                                      (1)
```

### 1.3 Paso 3 — En-K **anclada** (En-K′) — **Cuenta, verificada exacta (0/300)**

⚠ **Lo que la molienda encuentra acá**: el Lema En-K (`molienda_RAM` §1) está enunciado
para la familia completa `Σ_{|J|=w}S_J²`, y TD-X **no** produce esa familia: produce la
familia anclada `(1)`. La extensión es de una línea (mismo cómputo con pesos
`σ_v = χ_R(v) ∈ {±1}`), pero hay que escribirla:

> **Lema En-K′ (anclada).** Para todo `R ⊆ V` y todo `w`, con `W = V∖R`:
> ```
> Σ_{|J₀|=w, J₀⊆W} S_{J₀∪R}²  =  Σ_{v,v'} χ_R(v)·χ_R(v')·K_w( D_W(v,v') )
> ```
> *(Verificada exacta: 300 casos, `m ≤ 10`, `|R| ≤ 2`, `w ≤ 4`, 0 fallas —
> `verificar_TD_constantes.py`.)*
>
> *Prueba:* `χ_{J₀∪R}(v)χ_{J₀∪R}(v') = χ_R(v)χ_R(v')·(−1)^{|J₀∩(N(v)ΔN(v'))|}` y la suma
> sobre `|J₀| = w` es la definición de `K_w` sobre `W`. ∎

**Consecuencias, con constantes** (idénticas a las de `C1_energia` §2 porque la diagonal
no cambia y la fuera-de-diagonal se acota en módulo):

- diagonal: `Σ_v χ_R(v)²K_w(0) = m·C(|W|,w)` — el mismo piso `m`;
- fuera-de-diagonal: `|Σ_{v≠v'}| ≤ C(|W|,w)·m²·μ̄_w·(1+θ_w)` con
  **`μ̄_w := E_{v≠v'}[ |β̃₂(v,v')|^w ]`** (⚠ módulo, no potencia con signo: el ancla
  puede voltear signos) y `θ_w` el error de la estimación de Krawtchouk de W1
  (`K_w(D)/C(|W|,w) = (1−2D/|W|)^w(1+θ)`, `|θ| ≤ c_K w²/|W|`, válida para `w ≪ √m`).

Con `w ≤ y = c log₂m` y `m ≥ m₀(c_K)`: `|θ_w| ≤ c_K y²/(m−3) ≤ 0.01` ⟹ absorbible en un
factor `1.01`. Definimos

```
A_w := 1.01·( 1 + m·μ̄_w ) ,        Ê_w(R) ≤ C(m,w)·m·A_w .                    (2)
```

**Cota de `A_w` por Lema C1-E-c** (base centrada, `centrado_y_conjunta` §2.2, verificado
0/8; reemplaza al C1-E viejo, que no era density-free): `|β₂^c| ≤ 1` ⟹
`μ̄_w ≤ μ̄_2 = μ₂^c ≤ B̂_σ/(m−1)` para `w ≥ 2`, y `μ̄_1 ≤ √(μ₂^c) ≤ √(B̂_σ/(m−1))` (C-S),
con `B̂_σ = ‖P^{−1/2}(A−p𝟙ᵀ)‖²_op/m ∈ [3.87,4.37]` **density-free**. Luego

```
A_w ≤ 1.01·(1 + B̂_σ)   (w ≥ 2) ,        A_1 ≤ 1.01·(1 + √(B̂_σ·m)) .           (3)
```

*(⚠ Renombre, no cambio de valor: la versión vieja decía `1.01(1+4B̂_spec)` con
`B̂_spec = ‖A−½J‖²_op/m ≈ 1` a `q = ½`, y `4·1 = B̂_σ ≈ 4` — el número final `√(1.01·5)`
es el mismo. Fuera de `q = ½` sólo el centrado es correcto.)*

### 1.4 Paso 4 — el lado `Ĉ` y la Cauchy–Schwarz por peso

Con `N_w(J₀) := #{F ∈ 𝔉_j : F ⊇ J₀}` y `Π_max(j) := max_{F∈𝔉_j}|Π(F)|`:

```
𝒞_w := Σ_{|J₀|=w, τ} Ĉ_{J₀∪τ}²  ≤  4·(2^{−(y−1)}Π_max)²·Σ_{|J₀|=w} N_w(J₀)²
                                 ≤  4·(2^{−(y−1)}Π_max)²·N_max·#F_j·C(y−3,w)     (4)
```

usando la identidad exacta del término (c) (§2c). Cauchy–Schwarz por peso:
`|Dev_j| ≤ Σ_w √(ℬ_w)·√(𝒞_w)`, y con `M_j = x·#F_j·2^{−(y−1)}·Π̄·|U₀|·(1+δ_a+δ_b)`:

> **La cadena, término a término** (`R_Π := Π_max/Π̄`, `ρ_w := N_max·C(m−3,w)/(#F_j·C(y−3,w))`):
> ```
> ε_w  ≤  4 · R_Π · C(y−3,w) · √( ρ_w · A_w · m ) / ( x·(m−3) ) · (1+2w/m) .    (5)
> ```

Es la forma **corregida** de `C1_energia` §1 (`ε_w ≈ (1/(w!·x))√(E_w/C(m,w))·m^{−1}`):
la única diferencia es el factor combinatorio, `C(y−3,w)` en vez de `1/w!` — y es
justamente donde está el hueco (§3).

---

## 2. Los cuatro términos declarados, uno por uno

### (a) Bordes del universo `U` — **Cuenta, cierra: `δ_a ≤ 2y/(x·m)`**

Dos efectos, ambos por el mismo mecanismo (`U_F` depende de `F`; la suma intercambiada
necesita `U₀` fijo):

1. **`x` depende del universo.** `x_F := |D'∩U_F|/|U_F|` vs `x₀ := |D'∩U₀|/|U₀|`:
   quitar `|F| = y−3` vértices mueve numerador y denominador a lo sumo en `y−3`, luego
   `|x_F − x₀| ≤ (y−3)/(m−y)`. Cada término de `Dev_j` cambia en `≤ |x_F−x₀|·|T_π|`, y
   sumando contra `M_j = x·Σ|T_π|`:
   ```
   δ_a^{(1)}  ≤  (y−3)/( x·(m−y) )  ≤  2y/(x·m)      (m ≥ 2y) .
   ```
2. **`B_J` sobre `U₀` en vez de `U_F`.** `B_J^{(F)} = B_J^{(0)} − Σ_{v∈F}ξ_vχ_J(v)`, y
   `|Σ_{v∈F}ξ_vχ_J(v)| ≤ (y−3)·max(x,1−x) ≤ y−3`. Pero `T_π ⊆ U_F` ya excluye `F`, así
   que este término **no aparece**: el desarrollo de `1[compat]` se evalúa sólo en
   `v ∈ U_F`, y el paso a `U₀` es exactamente el efecto 1. No hay término 2 independiente.

**Cierre**: `δ_a ≤ 2y/(x·m) = 2c·log₂m/(x·m)`. Con `x ≥ m^{−o(1)}` es `O(log m/m)`:
**margen `m^{1−o(1)}` sobre lo requerido (`o(1/y)`)**. ✓

### (b) Exclusiones `T_π ∩ F` y `v' ∉ E∪{a,b,c}` — **Probado, corrección nula (y cota de repuesto explícita)**

Con las definiciones de §0 la corrección es **exactamente 0**:

- `T_π ⊆ U_F = V∖(F∪{a,b,c})` ⟹ `T_π∩F = ∅` por construcción; no hay que excluir nada.
- La exclusión `v' ∉ E∪{a,b,c} = F∪{v,a,b,c}` se reduce a `v' ≠ v`, y es automática:
  el switching toma `v ∈ T_π∩D'` y `v' ∈ T_π∖D'`, conjuntos disjuntos.
- Las dos identidades de `R1` §1 (`j|𝒲_j|` y `(y−1−j)|𝒲_{j−1}|`) corren sobre el mismo
  conjunto de pares `(F,π)` y con el mismo `T_π`: el "residuo `O(y)` ítems por clase" de
  `R1` §1 es contabilidad pesimista, no una corrección real.

**Cota de repuesto** (si alguna variante del patrón obligara a excluir `s` vértices por
clase): el error relativo agregado es `δ_b ≤ s·#clases/Σ|T_π| = s·2^{y−1}/|U₀|`, o sea

```
δ_b  ≤  s·m^{c}/(2(m−3))   ⟹   con s ≤ y+3:   δ_b ≤ (y+3)·m^{c−1}/2 = O(log m·m^{−0.37}) .
```

**Margen `m^{1−c} ≈ m^{0.47}` sobre lo requerido.** ✓

### (c) Estratificación de `#F_j` — **Probado (identidad exacta, 0/785)**, con un residuo `ρ_w` acotado

> **Identidad de estratificación.** Para todo estrato `j` y todo `w ≤ y−3`:
> ```
> Σ_{|J₀|=w} N_w(J₀)  =  #F_j · C(y−3, w)      (exacto)
> ```
> *Prueba:* doble conteo de pares `(J₀,F)` con `J₀ ⊆ F`, `F ∈ 𝔉_j`. ∎
> *(Verificada: 785 casos, 0 fallas.)*

**Esto es exactamente lo que la pasada pedía mostrar**: numerador y denominador comparten
el factor combinatorio del estrato — `#F_j = C(D,j−1)·C(m−3−D, y−2−j)` se cancela
idénticamente, para **todo** `j`, sin aproximar. Lo que queda es `C(y−3,w)` (ver §3).

⚠ **Lo que queda del término (c)**: la C-S necesita `Σ_J N_w²`, no `Σ_J N_w`, y ahí entra
`ρ_w := N_max·C(m−3,w)/(#F_j C(y−3,w)) = N_max/N̄_w`. Como `N_w(J₀)` depende de `J₀`
sólo a través de `w_in = |J₀∩D'|`, con
`N_w(w_in) = C(D−w_in, j−1−w_in)·C(m−3−D−w_out, y−2−j−w_out)`, el orden dominante es

```
ρ_w  ≈  [ max(κ_j,1) / (x·κ_j + 1−x) ]^w ,      κ_j := ((j−1)/(y−2−j))·((1−x)/x) ,
```

`κ_j` = desbalance del estrato `j` respecto de la razón de chances `x/(1−x)`.
**Medido** (`verificar_TD_constantes.py`, `m = 4096`, `y−3 = 10`):

```
estrato central (κ=1):   ρ_w = 1.00–1.40   (w = 1..5)   ⟹ √ρ_w ≤ 1.19
offset +1 (z ≈ 1):       ρ_w = 1.20–3.03
offset +2 (z ≈ 2):       ρ_w = 1.40–10.4
```

⟹ en la banda central `√ρ_w = O(1)` y `ρ_w^{1/2} ≤ (1+O(w/y))^{w}`; **en los estratos
extremos `ρ_w` crece como `exp(Θ(w·z/√y))`, o sea `m^{Θ(1)}` si se admiten `|z| ≈ √log m`.
Pendiente declarado (§5): cortar el telescopio en `|z| ≤ z_max = O(1)` y tratar las colas
de `j` por masa.** En §3 se usa `√ρ_w ≤ 1.19` (banda central).

### (d) Variación de `|Π(F)|` — **Cuenta, cierra: `R_Π ≤ 2y−1`**

`Π(F)` = perfiles `π ∈ {0,1}^{y−1}` compatibles con el patrón ventana-1. Fijado
`F∪{a,b}` con sus grados internos, la condición "todos los grados de
`S = F∪{v,a,b}` iguales salvo un vértice a distancia 1" **fuerza `π(u)` para cada
`u ∈ F∪{a,b}`** una vez elegidos (i) cuál es el vértice de la ventana y (ii) el signo.
Luego, cuando `Π(F) ≠ ∅`:

```
1 ≤ |Π(F)| ≤ 2(y−1)+1 = 2y−1        ⟹        R_Π = Π_max/Π̄ ≤ 2y−1 .
```

Es un factor **polylog**: `2y−1 = 2c·log₂m − 1`. La holgura `m^{1/2}` de la cadena lo
absorbe con margen amplísimo. ✓ (Cota fina disponible si hiciera falta: sobre los cores
que dominan la masa el número de slots de ventana es `y−1`, luego `R_Π = 1+O(1/y)`; no se
usa.)

---

## 3. La cota final, con constante numérica — y el veredicto

Sustituyendo en (5) las constantes de §1–§2 (banda central, `√ρ_w ≤ 1.19`,
`R_Π ≤ 2y−1`, `A_w ≤ 1.01(1+B̂_σ)`, `(1+2w/m) ≤ 1.01`):

```
Σ_{w≥2} ε_w  ≤  4·(2y−1)·√(1.01(1+B̂_σ)·m)/(x(m−3)) · 1.19·1.01 · Σ_{w≥2}C(y−3,w)
             ≤  4.81·(2y−1)·√(1.01(1+B̂_σ))·2^{y−3}/(x·√m)·(1+o(1))
```

y con `B̂_σ ≤ 4.37` (density-free, Bai–Yin; medido `3.87–4.37` en todo `q` y todo `m`;
antes se escribía `B̂_spec ≤ 1` con la normalización a `q = ½`, mismo número):
`√(1.01·5) = 2.247`, `4.81·2.247/8 = 1.351`. Sumando el peso `w = 1` (que usa `A_1` de
(3): `ε_1 ≤ 5.7·y²·B̂^{1/4}·m^{−1/4}/x`) y los bordes `δ_a, δ_b`:

> **Cota final de la pasada.** Para `m ≥ m₀`, `B̂_σ ≤ 4.37`, estratos con `|z| ≤ z_max = O(1)`:
> ```
> ε  ≤  1.36·(2y−1)·m^{c−½}/x   +   5.7·y²·m^{−¼}/x   +   2y/(x·m)   +   (y+3)m^{c−1}/2
> ```
> con `y = c·log₂m`. **El término dominante es el primero.**

**Verificación del telescopio (`yε = o(1)`, R1 §2):**

```
y·ε  ≤  1.36·y·(2y−1)·m^{c−½}/x  ≈  2.72·y²·m^{c−½}/x .
```

| régimen | `y·ε` | veredicto |
|---|---|---|
| `c < ½ − 3loglog m/log m` | `≤ 2.72y²m^{c−½}/x → 0` | ✓ **cierra** |
| `c = ½` | `≈ 2.72·y²/x` | ✗ falla por `y²` |
| `c = ½+δ`, `δ ∈ [0.02, 0.13]` (**la ventana de (RAM)**) | `≈ 2.72·y²·m^{δ}/x → ∞` | ✗ **falla por `m^{δ}·y²`** |

**El hueco, dicho sin adornos**: la pasada de constantes de (TD) **prueba (TD) exactamente
en el régimen `c < ½`** — el régimen que Ramsey ya cubre — y **muere exactamente donde
(RAM) empieza**, por un factor `m^{δ}·y²` con el mismo `δ` que (RAM) reclama. Los cuatro
términos de borde declarados en `TD_formal` §2 **no son el problema**: los cuatro cierran
con margen `m^{0.37}`–`m^{1}`. El problema está en la cuenta troncal.

**Dónde falló `TD_formal` §2 concretamente.** Dice: *"el factor `C(m,w)·m^{−w} ≤ 1/w!` hace
la suma sobre `w` geométrica"*. Eso supone `N_w/#F_j ≈ m^{−w}`. El valor correcto sale de
la identidad exacta de §2c:

```
N̄_w/#F_j = C(y−3,w)/C(m−3,w)   ⟹   C(m,w)·N̄_w/#F_j = C(y−3,w) ,  no 1/w! .
```

La diferencia es `y^w`: al escribir `#F_j ~ m^{y−3}` se perdió el `(y−3)!` (contabilidad
de tuplas ordenadas vs. conjuntos). Y `Σ_w C(y−3,w) = 2^{y−3} = m^{c}/8`, no `e`.
**La suma sobre pesos no es geométrica: es binomial completa.**

---

## 4. Autopsia: dónde está la pérdida y hacia dónde va la reparación

### 4.1 La cota NO es ajustada — por mucho — **Cuenta**

Tres controles dicen que `ε` real es astronómicamente menor que la cota:

1. **Genérico** (`R1` §2): `ε ≈ m^{−(1−c)/2} ≈ m^{−0.24}`.
2. **Medido** (`R1` §4, criterio prefijado CT1/CT2): `z² = 0.985–1.03` en `G(256/512,½)`,
   0 clases con `|z| > 4`.
3. **Estructural**: `Dev_j = Σ_{v∈U₀} ξ_v·n_j(v)` con
   `n_j(v) := #{F ∈ 𝔉_j : v compatible con F}`, `n̄ = #F_j·2^{−(y−1)}Π̄` — enorme; la
   fluctuación genérica de `n_j(v)` es `√n̄` ⟹ `CV(n_j) ≈ n̄^{−1/2} = m^{−Θ(y)}`.

La cota de §3 da `Θ(m^{δ})`. **La cadena pierde `m^{Θ(y)}`**: es artefacto, no obstrucción.

### 4.2 El paso que pierde — **Cuenta, cuantificada**

| paso | pérdida | ¿evitable? |
|---|---|---|
| `\|Ĉ_J\| ≤ Σ_{F} \|ĉ_J(F)\|` (triangular **sobre cores**) | hasta `√#F_j = C(m,y−3)^{1/2}` si hay cancelación raíz-cuadrada | **es la pérdida dominante** |
| `\|ĉ_J(F)\| ≤ 2^{−(y−1)}\|Π(F)\|` (triangular sobre perfiles) | `√\|Π\| ≤ √(2y−1)` (Parseval: `Σ_J ĉ_J(F)² = 2^{−(y−1)}\|Π(F)\|`) | sí, cuesta `√(2y)` — insuficiente sola |
| energía completa en el lado `B` (En-K′) | ninguna más allá de la fuera-de-diagonal | no: (2)–(3) son ajustadas |
| `R_Π`, `ρ_w`, bordes | `polylog` | irrelevantes |

Sólo la primera fila explica el `2^y`: la triangular sobre `F` es la que convierte una
suma con signos `±(π)` sobre `#F_j ≈ C(m,y−3)` cores en una suma de módulos.

### 4.3 El reordenamiento que pone la pregunta en su lugar — **Pendiente (dos líneas exactas, sin lema nuevo)**

Sin desarrollar en caracteres, y usando sólo `Σ_{v∈U₀}ξ_v = 0` (definición de `x₀`) y
Cauchy–Schwarz:

```
Dev_j = Σ_{v∈U₀} ξ_v·n_j(v) = Σ_v ξ_v·(n_j(v) − n̄) ,      M_j = x·|U₀|·n̄
⟹   ε_j  ≤  √((1−x)/x) · CV_{U₀}(n_j) ,        CV := desviación estándar / media.
```

**Exacto, dos líneas, sin hipótesis.** Traslada toda (TD) a un solo escalar: la
uniformidad, sobre `v ∈ U₀`, del conteo de compatibilidad `n_j(v)`. Requisito:
`CV(n_j) = o(1/y)`; valor genérico `m^{−Θ(y)}`.

Qué gana y qué no:

- **Gana**: el objeto a controlar es **una función `n_j(v)`**, no `C(m,w)` coeficientes;
  y `n_j(v)` depende de `v` a través de su fila (`deg(v)`, `deg(v,D')`, y la interacción
  con la estructura de `𝔉_j`) — la forma exacta que **Lema S1** controla
  (`#{v : |deg(v,D')−D p_v| > t√(Dp_v(1−p_v))} ≤ m·B̂_σ/t²` — forma centrada y **afilada**
  de S1: `dev_v = (Σ·𝟙_{D'})_v` ⟹ `Σ_v dev_v² ≤ ‖Σ‖²_op·D = m·B̂_σ·D`; la versión vieja
  `λ/(κ₀t²)` es más floja por el sandwich `m·B̂_σ ≤ λ/κ₀`; probado para todo par).
- **No gana solo**: `Var(n_j) = Σ_{J≠∅}Ĉ_J²·(1+\text{fuera-de-diagonal }S_{JΔJ'}/|U₀|)`,
  o sea los **mismos** `Ĉ_J`. La pregunta pendiente es idéntica en las dos formas —
  **cancelación en `Σ_F ĉ_J(F)`** — pero en la forma `CV(n)` es una afirmación sobre un
  conteo con sentido combinatorio directo, atacable con S1 + la suavidad del CLT local
  hipergeométrico (`deg_F(v)` sobre `F` uniforme en el estrato), no con energía (H_w).

**Estimación de plausibilidad (Cuenta, no prueba)**: linealizando `n_j(v)/n̄` en
`(θ₁,θ₂) = (deg(v,D')/D, deg(v,V∖D')/(m−D))` y usando `∂ln n/∂θ ≈ z√y`:
`Σ_vξ_v n_j(v)/(n̄|U₀|) ≈ z√y·‖Σ‖·D/(D·m)= z√(y·B̂_σ/m)` ⟹
`ε ≈ √(y·B̂_σ/m)/x = O(√(log m/m))` — con margen `m^{1/2}`. Es la ruta natural, y
usa exactamente `S1`. **Pero requiere escribir la sensibilidad del CLT local del estrato
(la linealización) — no está escrita, y no es un término de borde: es el cuerpo de la
prueba.** No se declara cerrada.

---

## 5. Sub-hueco menor: estratos extremos

La cota (5) usa `√ρ_w ≤ 1.19`, válida en la banda central `|κ_j − 1| = O(1/√y)`. El
telescopio de `R1` §2 multiplica ratios para **todos** los `j = 1,…,y−2`, y en los
extremos `ρ_w = exp(Θ(w·z/√y))` alcanza `m^{Θ(1)}`. **Pendiente declarado**: cortar en
`|z| ≤ z_max = O(1)` y acotar las colas de `j` por masa (`|𝒲_j|` cae como la
hipergeométrica). Es plantilla estándar, pero no está escrita, y con la cadena actual
no se puede evaluar si el corte alcanza (la cadena falla ya en el centro).

---

## 6. Tabla de estado

```
TÉRMINO / PASO                                 ESTADO       CONSTANTE / VEREDICTO
─────────────────────────────────────────────────────────────────────────────────────
(a) bordes del universo U (|U_F| = m−y)        CIERRA       δ_a ≤ 2y/(x·m) = O(log m/m)
                                               Cuenta       margen ~m sobre lo pedido
(b) exclusiones T_π∩F, v'∉E∪{a,b,c}            CIERRA       corrección EXACTAMENTE 0;
                                               Probado      repuesto δ_b ≤ (y+3)m^{c−1}/2
(c) estratificación de #F_j                    CIERRA       Σ_{|J₀|=w}N_w = #F_j·C(y−3,w)
                                               Probado      exacto, 0/785 — el factor del
                                               (exacto)     estrato se cancela idéntico
(c′) residuo ρ_w = N_max/N̄_w                   PARCIAL      √ρ_w ≤ 1.19 (banda central,
                                               Cuenta       medido); extremos: m^{Θ(1)} ⚠
(d) variación de |Π(F)|                        CIERRA       R_Π ≤ 2y−1 (polylog)
                                               Cuenta
Lema En-K′ (En-K anclada) — pieza faltante      NUEVA        1 línea; verificada 0/300;
  que TD-X exige                               Cuenta       misma constante que En-K
Lema C1-E-c ⟹ A_w ≤ 1.01(1+B̂_σ)                Probado      centrado §2.2 (constante 1,
                                                            no 4); density-free
─────────────────────────────────────────────────────────────────────────────────────
CADENA TRONCAL: Σ_w C-S por peso               ✗ NO CIERRA  ε ≤ 1.36(2y−1)m^{c−½}/x
                                               (hueco)      ⟹ yε = o(1) sólo si c < ½;
                                                            falla en la ventana (RAM)
                                                            por m^{δ}·y² (δ ≥ 0.02)
Causa localizada                               Cuenta       triangular sobre cores F:
                                                            pierde hasta √#F_j
Reordenamiento ε ≤ √((1−x)/x)·CV(n_j)          PENDIENTE    exacto (2 líneas); reduce
                                                            (TD) a S1 + sensibilidad del
                                                            CLT local del estrato — POR
                                                            ESCRIBIR, no es borde
Estratos extremos (corte |z| ≤ z_max)          PENDIENTE    plantilla, no evaluable aún
─────────────────────────────────────────────────────────────────────────────────────
Consecuencia sobre teorema_RAM §3              (TD) NO está probada condicional a
                                               (H̄-final)+B̂_σ con la cuenta de
                                               TD_formal §2. Todo lo aguas abajo
                                               ((Q) gaussiano ⟸ (TD), M2-min, la
                                               ventana δ) hereda el estado.
```

**Verificación**: `codigo/verificar_TD_constantes.py` — 0 fallas en 1085 casos
(785 estratificación + 300 En-K′), más la tabla de `ρ_w`.

**La foto**: la pasada de constantes hizo lo que las pasadas de constantes tienen que
hacer — los cuatro términos declarados cerraron (dos con identidad exacta) y, al cerrarlos,
dejaron a la vista que el `ε = O(m^{−½}·polylog)` de `TD_formal` §2 no era una cuenta
con bordes pendientes sino una cuenta con un factor `2^y` faltante. La cota real de esa
arquitectura es `m^{c−½}`: prueba (TD) por debajo de `c = ½` y falla por `m^{δ}` justo en
la ventana. La pérdida está localizada en un solo paso (triangular sobre cores) y hay un
reordenamiento exacto que pone la pregunta donde `S1` puede atacarla — pero eso es
matemática por escribir, no bookkeeping, y va a la lista de abiertos, no a la de molienda.
