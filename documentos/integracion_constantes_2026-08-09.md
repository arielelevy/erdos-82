# Integración final de constantes de (RAM): la tabla única, el sistema resuelto, y **tres incompatibilidades**

**2026-08-09 (cierre).** Los ítems (iii) y (iv) de la lista final de `teorema_RAM` §3 /
`adversarial_RAM`: pasada final del telescopio, la banda rala determinística, y —
lo importante — la **integración de punta a punta**: una tabla con todas las constantes
de la cadena y la verificación de que existe una asignación simultánea con
`δ* > 0.0192`. Es lo primero que chequea un referee y es lo que nadie había hecho.

Código: `codigo/integrar_constantes.py` (resuelve el sistema; cachea `K(p)` en
`resultados_funsearch/K_p_grid.json`, salida en `integracion_constantes.json`) y
`codigo/verificar_q_dependencia.py` (criterios Q1–Q5 prefijados; salida
`q_dependencia.json`).

Etiquetas: **Probado / Cuenta / Pendiente / ⚠ INCOMPATIBLE**.

---

## 0. ► VEREDICTO EN UNA LÍNEA

> **El sistema de constantes ES simultáneamente satisfacible a densidad `q = ½`, con
> `δ* = 0.0249` contra la vara `0.01929` (margen `+0.0056` en `δ`, o sea 29 %), y el
> telescopio cierra con `K = 1.5` en toda la ventana con margen 1.51× (conservador)
> a 2.5× (típico).**
>
> **PERO la integración encontró tres incompatibilidades, y la segunda es estructural:
> la cadena de conteo está escrita a densidad `q = ½` y la reducción de host (AKS + el
> Lema RES) entrega densidad `q ≠ ½`. A `q` fijo ≠ ½ el presupuesto de (TD) se viola
> por márgenes de 10⁶ (medido).** El arreglo es mecánico (centrar los caracteres) pero
> **obliga a re-correr la conjunta**, porque toca `C_cake`, `c*` y la conversión
> sesgo→densidad del boost.

---

## 1. ★ LA TABLA ÚNICA DE CONSTANTES

`c = ½+δ`, `y = c·log₂m`, host post-AKS de orden `m`, densidad `q`, grado `d = qm`.
Valores en la columna «valor» = los de la asignación satisfacible del §3.

| # | constante | valor / rango | dónde se FIJA | de qué DEPENDE | contra qué se COMPRIME | estado |
|---|---|---|---|---|---|---|
| 1 | `δ` | **(0.01929, 0.0249]** | el enunciado | todo | vara GNNW abajo, conjunta arriba | Probado (dado §2–§3) |
| 2 | `c = ½+δ` | 0.5249 | id. | `δ` | `c < c*`; `c < 1` (umbral de swaps) | Probado |
| 3 | `c*` | 0.60 (tope 1/log₂3 = **0.63093**) | clausura, `RAM_clausura` §2 | `2(1−x*) < x*` | ν quiere `c*` grande; `x* > ⅔` lo capa | Probado |
| 4 | `x* = 1−2^{−1/c*}` | 0.6850 (piso ⅔) | id. | `c*` | Lema P + Lema E + peso por testigo | Probado |
| 5 | `ν = 1−c/c*` | **0.1252** | consolidación §0 | `c, c*` | peso `m^{−(1−ν)}` ⟹ `E[Z] ≥ (η/2)m^ν → ∞` | Probado |
| 6 | `ν'` (`E[Z]=y²m^{ν'}`) | ≥ ν; **típico 1−c = 0.475** | teorema de umbral | `c`, régimen del host | el telescopio: `K < 2/(1−ν')` | Probado + medido |
| 7 | **`K`** (nivel de entrada `t₁=Ky`) | **1.5** | telescopio, `M1_bulk` §0 | `ν'` | `K > 1` (entrada blanda) vs `K < 2/(1−ν')` | **Probado — §2** |
| 8 | `η` (dirección / A1) | Θ(1) | normalización N1/N2 | AKS | `F ≥ ηm ≫ y`: no binding | Probado |
| 9 | **`ε_reg`** ((1+ε)-casi-reg.) | **≤ 0.0172** | AKS Teor 1.2 | `γ(ε_reg)` en el `−O(1)` | ⚠ **presupuesto de densidad del boost** | **Cuenta — §4.4 (nuevo)** |
| 10 | `ε_twin` (gap de gemelos) | ≈ (1−t_free)/2 = **0.388** | la zona libre del cake | `t_free` | `κ̃ > 0`; lo entrega el perfil | Probado |
| 11 | `κ̃ = log₂1/(1−2ε_twin)` | 2.152 | `Hcola_layercake` | `ε_twin` | `γ₀ = cκ̃/4 > 0` | Probado |
| 12 | `γ₀ = cκ̃/4` | 0.282 | id. | `c, κ̃` | `δ_cake ≤ 2γ₀` | Probado |
| 13 | **`γ`** (holgura del cake) | **≤ 0.0152**; usado 0.005–0.01 | `Hcola_layercake` §3 | trade-off `(γ,r,w₃)` | `C_cake += 4γ` ⟹ come `δ*`; `γ↓ ⟹ w₃↑` | **Cuenta — §3.2** |
| 14 | `r` (orden del momento) | 2 | `Hcola_layercake` §3bis(b) | — | `C_r = (2r)^{2r} = 256` (polylog) | Probado |
| 15 | `w₃ = ⌈2c/γ⌉` | **105** (γ=.01) / **210** (γ=.005) | id. §2(iii) | `c/γ` | `γ·w₃ > c`; paga `(log m)^{w₃}` en `n₀` | Probado |
| 16 | `γ'` (umbral `m^{−γ'}`) | ∈ (0,½), libre | id. §2(ii) | — | `γ'y/4 > C_cake`: automático (`y→∞`) | Probado |
| 17 | `P₀ = e√y·e^{y²/(m−y)}` | ≤ `e²√y` | Lema W1 | `m ≥ 2y²` | absorbido en polylog | Probado |
| 18 | `δ_cake` | **= 4γ = 0.040** (con `w₃ = ⌈2c/γ⌉`) | `Hcola_layercake` §2(v)+§3bis | `γ` | `Ψ = 2+O(m^{−4γ})`; sólo pide `o(1)` | Probado |
| 19 | `ℓ/y` (potencia por nivel) | **≥ ½** (side-swap) | `Hcola_momentos` §2 | `w* = max(w,y−w)` | `C_cake(t)` ∝ `ℓ/y` | Probado |
| 20 | `t_free` (zona libre) | **0.2249** (γ=.01) | `C_cake(t) ≤ 0` | `c, γ, ℓ/y` | debe solapar con `t_boost` | Cuenta ✓ |
| 21 | `t_boost` | **0.0870** (δ*=.0249); 0.0628 a la vara | `K(½+t/2) ≥ ½+δ` | `K(p)` | ⚠ los docs dicen **0.134** (tabla `K` vieja) | **Corrección — §4.3** |
| 22 | `t_binding` | **0.624** | mín de `C_boost−C_cake` | todo | donde se decide `δ*` | Cuenta ✓ |
| 23 | `K_GNNW(p)` | 0.505 / 0.551 / 0.597 / 0.645 / 0.695 (p = ½,.6,.7,.8,.9) | Lema 11 + Teor. 1 de GNNW | `ℛ*`, `L₀`, `o(k)` | `C_boost = 2(K−½−δ)/K` | Cuenta (reproducida) |
| 24 | **`B̂_spec`** | ⚠ **DOS objetos distintos** | S1 vs C1-E | `q` | — | **⚠ INCOMPATIBLE — §4.1** |
| 25 | `μ₂ = E[β̃₂²]` | pide **`o(y^{−4})`** | (TD) + C1 §4 | `q` y la estructura | RES sólo entrega `o(1)` | **⚠ INCOMPATIBLE — §4.2 y §4.5** |
| 26 | `γ_FK` (Frieze–Kannan de RES) | `< F·t_boost²` = **7.6·10⁻³** | `residuo_bloques` §2 | `F, t_boost` | `log₂K_FK = O(1/γ_FK²)` ≈ **1.7·10⁴ bits** | Cuenta (entra en `−O(1)`) |
| 27 | `ρ = q²+(1−q)²` | ½ a `q=½` | W1 general, RES §2 | `q` | `c* < 1/log₂(1/ρ)` (mejora fuera de ½) | Cuenta |
| 28 | `n₀` | `log₂m ≳ 5.7·10⁴` | §3.3 | 15, 26 | asintótico, no explícito | Cuenta |
| 29 | banda rala: `d ≤ m/y` | Turán | `banda_rala` §1 | — | independencia gana | Probado |
| 30 | rendija `m/y<d<m·ln y/(2y)` | vacía para `y ≤ 7` | `rendija_poisson` §1 | — | 𝓗-conteo (MW1991, `r=o(√y)`) | **Pendiente — §5** |

---

## 2. TELESCOPIO: la pasada final de constantes — **Probado**

**El enunciado.** Masa inicial `C(m,y) = m^{y(1−o(1))}`; el telescopio recorre `≤ Ky/2`
niveles (todos pares); la pérdida por nivel con la cota **trivial** de subidas
(`Z ≤ y(m−y)`) y la ley de bajadas `avg-baj_t = Θ((t/y)²E[Z])`, `E[Z] = y²m^{ν'}`, es
`m^{−(1−ν')+o(1)}`. El pigeonhole cuesta `poly(y)` por paso. Entonces

```
masa final ≥ m^{y·[1 − (1−ν')·K/2] − o(y)} / y^{O(y)}        y  y^{O(y)} = m^{O(loglog m)} ,
```

y el objetivo es `m^{1−ν}`. **Cierra sii `K < 2/(1−ν')`**, con exponente sobrante
`y·[1 − (1−ν')K/2]`.

**El balance `ν / ν' / c*`, con números (`integrar_constantes.py`, bloque 3).**
Conservador `ν' = ν = 1 − c/c*` (el piso garantizado por el peso por testigo; el valor
**típico/medido** es `ν' = 1−c ≈ 0.475`, del teorema de umbral):

| δ | c | c* | ν | `K_max = 2c*/c` | K = 1.5 | margen | exponente sobrante |
|---|---|---|---|---|---|---|---|
| 0.0192 | 0.5192 | 0.600 | 0.1347 | 2.311 | ✓ | 1.54× | 0.351·y |
| 0.0192 | 0.5192 | 0.6309 | 0.1771 | 2.430 | ✓ | 1.62× | 0.383·y |
| 0.0249 | 0.5249 | 0.600 | 0.1252 | 2.286 | ✓ | 1.52× | 0.344·y |
| 0.0300 | 0.5300 | 0.600 | 0.1167 | 2.264 | ✓ | 1.51× | 0.337·y |
| 0.0300 | 0.5300 | 0.6309 | 0.1600 | 2.381 | ✓ | 1.59× | 0.370·y |

> **Resultado.** `K = 1.5` cierra en **toda** la ventana `δ ∈ (0.0192, 0.030)` y para
> todo `c* ∈ (c, 1/log₂3)`. **Margen mínimo sobre el peor punto de la ventana: 1.51×**
> (y 2.5× con el `ν'` típico, donde `K_max = 2/c = 3.81`). El exponente de masa
> sobrante nunca baja de **`0.337·y`** ⟹ margen `m^{0.34y} = m^{Θ(log m)}` contra el
> `m^{1−ν}` requerido: el telescopio no es, ni de lejos, la restricción activa.

**La elección de `K = 1.5` es casi óptima**: la ventana es `K ∈ (1, 2.26)` y
`√2.26 = 1.503` — `K = 1.5` es la media geométrica de las dos paredes, o sea reparte el
margen por igual entre la entrada blanda (`√K ≥ 1` punto del retículo por coordenada) y
el presupuesto del telescopio. **No hay nada que ajustar acá.**

**Lo que el telescopio NO cubre y hay que decir**: `ν' ≥ ν` es el piso; si alguna
plantilla diera `ν' < ν` (ningún régimen conocido lo hace) la pared se movería a
`K < 2/(1−ν')` con `ν'` real. Y la cola por nivel (tipo Warnke, `M1_bulk` §3) sigue en
plantilla — no toca `K`, toca el `o(1)` del exponente.

---

## 3. LA CONJUNTA, REPRODUCIDA EN FRÍO

### 3.1 `K(p)` — control

Recomputada desde cero (`integrar_constantes.py` bloque 0, malla `μ` 10× más fina y
`λ` 2.5× más fina que `K_p_gnnw.py`): **coincide con `perfil_capas` §5**
(0.5049 / 0.5509 / 0.5971 / 0.6447 / 0.6951 en `p = ½,.6,.7,.8,.9`). ⚠ La tabla de
`calco_GNNW` §3 (`K(0.567)=0.5220`, `K(0.625)=0.5448`) es **anterior al fix `λ>1`** y
debe considerarse muerta: los valores correctos son 0.5357 y 0.5624.

### 3.2 `δ*` por `(γ, ℓ/y)` — **CUMPLE, y `γ` tiene pared**

```
 ℓ/y   γ=0.0005  γ=0.005  γ=0.010  γ=0.020  γ=0.050     binding t
 0.50    0.0351    0.0302   0.0249   0.0142✗  0.0000✗      0.624
 0.75    0.0457    0.0408   0.0353   0.0244   0.0000✗      1.000
 1.00    0.0457    0.0408   0.0353   0.0244   0.0000✗      1.000
```

- **El escenario conservador (`ℓ/y = ½`, el que el side-swap garantiza) reproduce
  exactamente lo declarado**: `δ* = 0.0249` (γ=0.01) y `0.0302` (γ=0.005), binding
  `t = 0.624`. ✓ `perfil_capas` §5 confirmado por reimplementación independiente.
- **Nuevo (nadie lo había acotado): `γ ≤ 0.01522`.** A `γ = 0.02` la conjunta da
  `δ* = 0.0142`, **debajo de la vara**. La constante `γ` del layer-cake dejó de ser
  «ajustable a gusto»: es un parámetro con pared, y la declarada (`0.005–0.01`) vive a
  **1.5–3×** de ella.
- Zona libre `t ≤ t_free = 0.2249` y zona boost `t ≥ t_boost = 0.0870`: **solapamiento
  `[0.087, 0.225]`** ✓ (más ancho que el `[0.14, 0.25]` declarado, por el fix de `K`).

### 3.3 El precio: `n₀`

`γ` chico muerde **dos veces** (esto es nuevo de la integración): `w₃ = ⌈2c/γ⌉` sube
*y* la tasa de decaimiento del cake baja, porque **el perfil graduado deja exactamente
`4γ` de holgura** ⟹ `δ_cake = 4γ`. El layer-cake arrastra `(log₂m)^{w₃}` contra
`m^{−4γ}`:

```
γ = 1/8    → w₃ =   9 , δ_cake = 0.500 → log₂m ≳     125
γ = 1/16   → w₃ =  17 , δ_cake = 0.250 → log₂m ≳     633
γ = 0.010  → w₃ = 105 , δ_cake = 0.040 → log₂m ≳  40.144
γ = 0.005  → w₃ = 210 , δ_cake = 0.020 → log₂m ≳ 183.606
```

más `log₂K_FK ≈ 1.7·10⁴` bits del Lema RES (§1 fila 26). **La curva `δ* ↔ n₀` completa,
dentro de la ventana admisible `γ ≤ 0.0152`:**

```
 γ       δ*       w₃    δ_cake    log₂ n₀ (cake)   log₂ n₀ (+RES)
 0.0152  0.0193    69   0.0608        15.832           32.832
 0.0120  0.0227    88   0.0480        26.987           43.987
 0.0100  0.0249   105   0.0400        40.144           57.144
 0.0080  0.0270   132   0.0320        66.046           83.046
 0.0050  0.0302   213   0.0200       186.466          203.466
```

**Consecuencia que hay que decir: no existe la opción «δ chico, `n₀` razonable».** La
pared `γ ≤ 0.0152` es lo que hace publicable a `δ*`, y esa misma pared fuerza
`n₀ ≥ 2^{3.3·10⁴}` **aun apuntando exactamente a la vara**. `γ = 1/16` (que daría
`n₀ = 2^{633}`) tiene `δ* = 0` — subsumido por GNNW. Es un `O(1)` legítimo (no toca `δ`)
pero **va declarado en el enunciado**: el teorema es asintótico con umbral no explícito,
y el binomio `δ* ↔ n₀` es la carrera real de esta construcción.

---

## 4. ⚠ LAS TRES INCOMPATIBILIDADES

### 4.1 ⚠ INCOMPATIBLE — **`B̂_spec` no es un parámetro, son dos** — ✅ **RESUELTA**

> **Resuelta (`centrado_y_conjunta` §3):** los dos eran el mismo objeto mal normalizado.
> El parámetro único es `B̂_σ = ‖P^{−1/2}(A−p𝟙ᵀ)‖²_op/m ∈ [3.87,4.37]`, density-free,
> con sandwich probado `κ₀B̂_σ ≤ B̂_spec ≤ B̂_σ/4` (C3, 0/21). C1-E pasa a constante 1.
> ⚠ Queda vivo un **tercer** objeto con el mismo nombre: el `B_spec` de T2
> (`λ_max(codeg centrada)/(2s̄√m)`, `T2_B_codeg`), que sigue sin identificar.

`molienda_RAM` §2 cierra el ítem «λ ↔ B_spec» **por unificación**: *«el parámetro único
del programa es `B̂_spec := λ_max(Ĉ)/m = ‖A − p𝟙ᵀ‖²/m`»*, con ratio medido 1.000 en 4
hosts. Pero el **Lema C1-E** (`C1_energia_TD` §3) enuncia y prueba
`μ₂ ≤ 4·B̂_spec/m` con `B̂_spec = ‖A − ½J‖²_op/m` — **centrado en ½, no en `p`**.

Para `q ≠ ½` los dos difieren por `Θ(m(1−2q)²)`. Medido (`verificar_q_dependencia.py`,
criterio Q3 prefijado, CUMPLE):

```
 m=200 q=0.20 → B_half/B_p = 30.6   m=400 q=0.20 → 56.4
 m=200 q=0.30 →  9.9                m=400 q=0.30 → 18.8
 m=200 q=0.40 →  2.5                m=400 q=0.40 →  4.7      (crece como m(1−2q)²/4)
```

Y el **Lema C1-E es FALSO con la versión de S1** (criterio Q4, CUMPLE la predicción):

```
 q     μ₂        4·B_half/m   4·B_p/m     C1-E(half)  C1-E(p)
 0.20  0.14559   0.382        0.0124        OK         FALLA
 0.30  0.02960   0.166        0.0168        OK         FALLA
 0.40  0.00662   0.048        0.0196        OK         OK
 0.50  0.00507   0.019        0.0192        OK         OK
```

Los 4 hosts donde se midió «ratio = 1.000» tienen todos `q ≈ ½` — la unificación se
validó exactamente donde la diferencia se anula. **Corrección requerida**: mantener los
dos nombres (`B̂_op := ‖A−p𝟙ᵀ‖²/m` para S1; `B̂_½ := ‖A−½J‖²_op/m` para C1-E) o —
mejor — reescribir C1-E con caracteres centrados, que es el arreglo de §4.2.

### 4.2 ⚠⚠ INCOMPATIBLE (la grande) — **(TD) exige `q = ½ ± O(1/log m)`** — ✅ **RESUELTA**

> **Resuelta (`centrado_y_conjunta` §4):** en la base de Fourier `q`-sesgada
> `φ_J(v) = Π_{u∈J}σ_{vu}` se recupera `μ₂^c = Θ(1/m)` a toda densidad (medido
> `m·μ₂^c = 1.00–1.05`), y `ε_w = O(m^{−½})/w!` — margen `m/polylog`. ⚠ **Dos
> correcciones a lo que esta sección proponía**: (i) el centrado **no** es «restar
> `(1−2q)²`» a secas: hay que reescalar por `4q(1−q)`; (ii) la conversión sesgo→densidad
> del boost es **`p = q + t(1−q)`** (exacta, verificada 1e−16), **no** `1 − (1−t)/(4q)`
> — y con ella el boost **mejora** con `q`, de donde sale WLOG `q ≥ ½`. La conjunta
> re-corrida da el MISMO `δ* = 0.0249 / 0.0302`.

**El presupuesto de (TD).** De `C1_energia_TD` §1–§4: `ε_w ≈ (1/w!x)·m^{−½}√(1+mμ_w)`,
`μ₁ ≤ √μ₂` ⟹ `ε₁ ≈ μ₂^{1/4}`, y el telescopio de (TD) pide `y·ε = o(1)`. Luego

> **(TD) requiere `μ₂ = E_{v≠v'}[β̃₂²] = o(y^{−4}) = o((log₂m)^{−4})`.**

**Lo que da un host de densidad `q` con los caracteres NO centrados** (`β̃₂ = 1−2D/m`,
que es la definición usada en En-K, C1-E, `Hw_cuantificada` y el perfil `C_cake`):
`E[β̃₂] = 1−4q(1−q) = (1−2q)²` ⟹ `μ₂ → (1−2q)⁴`, **constante en `m`**. Medido
(criterios Q1/Q2 prefijados, CUMPLEN):

```
 q     μ₂(m=200)  μ₂(m=400)  (1−2q)⁴    presupuesto y^{−4} a log₂m=10³
 0.20   0.14559    0.13236    0.12960    1.3·10^{−11}   VIOLA por 10^{10}
 0.30   0.02960    0.02801    0.02560    1.3·10^{−11}   VIOLA por 10^{9}
 0.40   0.00662    0.00408    0.00160    1.3·10^{−11}   VIOLA
 0.50   0.00507    0.00249    0.00000    1.3·10^{−11}   ok  (μ₂ = 1/m exacto)
```

(`μ₂ = 1/m` clavado a `q = ½`: 0.00507 vs 1/200 y 0.00249 vs 1/400 — el mismo número
que `verificar_C1_energia.py` reportó para `G(200,½)`.) **Incluso `q = 0.49` viola el
presupuesto** (`(0.02)⁴ = 1.6·10⁻⁷` contra `1.3·10⁻¹¹`).

**Por qué esto es una incompatibilidad y no un descuido aislado — dos lemas piden cosas
opuestas del mismo `q`:**

1. La **reducción de host** (AKS Teor 1.2, `consolidacion` §1) entrega
   `(1+ε_reg)`-casi-**regular**, no de densidad ½; la rama densa se define como
   `q ∈ [η₁, ½]` — o sea, `q ≠ ½` es el caso genérico, no la excepción.
2. El **Lema RES** (`residuo_bloques` §2) **traslada densidad a propósito**: su prueba
   dice literalmente *«la componente estructurada es constante sobre `W×W`, o sea una
   traslación de densidad — absorbida por el parámetro `q` de la maquinaria»*, y
   presenta como caso 1 sub-hosts con `p = 0.65–0.75` (medidos). **RES le entrega a la
   rama de conteo exactamente lo que la rama de conteo, tal como está escrita, no
   tolera.**
3. Y la **banda rala** (`q = d/m ≈ 1/y → 0`) es el caso extremo: ahí `μ₂ → 1`.

**El arreglo (mecánico, con costo declarado).** Centrar: `β̃₂^cent = β̃₂ − (1−2q)²`.
Medido (criterio Q5, CUMPLE): `μ₂^cent = 0.00412 (m=200) → 0.00219 (m=400)` a `q = 0.2`
— vuelve al piso `Θ(1/m)`, en las dos densidades. Lo que hay que reescribir:

- **En-K** con `q`-Krawtchouk (base de decaimiento `1/ρ`, `ρ = q²+(1−q)²`, en vez de 2);
- **C1-E** con `S = (A − qJ)/√(q(1−q))` en vez de `2A − J` (y entonces `tr(SSᵀ) = m²`
  sigue exacto y el lema vale palabra por palabra);
- **W1 / el perfil `C_cake`**: la capa `t` contribuye `t^ℓ` sólo si `t` es el sesgo
  **centrado**; el exponente de la zona libre pasa de `(c/2)log₂(1/t) ≥ c` a
  `(c/2)log_{1/ρ}(1/t) ≥ c` — **favorable** (`ρ < ½` fuera de `q=½` ⟹ decae más rápido),
  igual que el `c* < 1/log₂(1/ρ)` que RES ya había señalado;
- **la conversión sesgo→densidad del boost** (`calco_GNNW` §2), que a densidad `q` da
  `dens(v→Z) = 1 − (1−t)/(4q)` en vez de `½+t/2` — **desfavorable para `q < ½`** y
  favorable para `q > ½`; cruza `½` en `q = (1−t)/2` (a `t = 0.624`: `q = 0.188`).

**El movimiento que salva las dos ramas a la vez**: toda la cadena es invariante por
complemento (verificado en `consolidacion` §2) ⟹ **WLOG `q ≥ ½`** en la rama densa (hoy
la normalización dice lo contrario, «WLOG `d ≤ m/2`», que es el lado malo del boost).
Con `q ≥ ½` el boost sólo mejora (`dens ≥ ½+t/2`) y el conteo también (`ρ < ½`):
**`q = ½` es el peor caso simultáneo de las dos ramas ⟹ `δ* = 0.0249` calculado a
`q = ½` sigue siendo el worst case** — pero eso hay que **escribirlo y re-correr la
conjunta con la `ρ`-parametrización**, no darlo por hecho.

**Severidad.** No mata (RAM): mata la redacción actual de (TD)/C1-E/En-K/`C_cake` y
obliga a una pasada de reescritura + una re-corrida de la conjunta. Es exactamente el
tipo de costura que el adversarial buscaba y no encontró.

### 4.3 ⚠ Corrección — `t_boost = 0.087`, no `0.134` — ✅ **CONFIRMADA y propagada**

> Verificada re-corriendo `K_p_gnnw.py` post-fix (2026-08-09):
> `t_boost = 0.0626` a la vara `δ = 0.01929`, `0.0871` a `δ* = 0.0249`, `0.1102` a
> `δ* = 0.0302`. Propagada a `calco_GNNW`, `C1_energia_TD`, `residuo_bloques`,
> `teorema_RAM`, `TD_reparacion`. Ver `consistencia_post_centrado` §4.

`calco_GNNW` §3 fija `t_b ≈ 0.134` desde el cruce `K(p) = 0.5193` en `p ≈ 0.567`. Con la
tabla `K` corregida el cruce está en `p ≈ 0.531` ⟹ **`t_boost = 0.0628` a la vara,
`0.0870` a `δ* = 0.0249`**. Consecuencias, en los dos sentidos:

- el solapamiento con la zona libre se **ensancha** a `[0.087, 0.225]` (bueno);
- pero el residuo que el Lema RES tiene que absorber baja a `t < 0.087`, y su
  granularidad `γ_FK < F·t²` cae de `1.8·10⁻²` a **`7.6·10⁻³`** ⟹
  `log₂K_FK = O(1/γ_FK²)` sube de ~3.1·10³ a **~1.7·10⁴ bits**. Sigue en el `−O(1)`,
  pero es el término dominante de `n₀`.

### 4.4 Nuevo presupuesto: `ε_reg ≤ 0.0172` — la casi-regularidad **no es gratis**
*(⚠ recalculado con la conversión centrada: `ε_reg ≤ 0.0229` (γ=0.01) / `0.0443`
(γ=0.005), +33 % — `centrado_y_conjunta` §6.3.)*

La identidad del calco (`acuerdo = 2|N(v)∩Z|`) usa `|N(v)| = |Z|`; con
`(1+ε_reg)`-casi-regularidad la densidad **garantizada** del candidato baja a
`½ + t/2 − O(ε_reg)`. Propagando por `dC_boost/dp = 2(½+δ)K'/K² ≈ 1.17` y comparando
contra el margen `δ* − vara`:

```
 γ = 0.010  (δ* = 0.0249)  →  ε_reg  ≤  0.0172
 γ = 0.005  (δ* = 0.0302)  →  ε_reg  ≤  0.0332
```

`teorema_RAM` §0.2 declaraba este ítem como molienda («la conversión sesgo→densidad con
constantes»); acá queda **cuantificado**: la normalización AKS debe correrse con
`ε_reg ≤ 1.7 %`, lo que sólo achica la constante `γ(ε_reg)` del tamaño del sub-host —
`−O(1)` ✓ compatible. Pero es una **restricción real que hay que fijar antes** de la
normalización, no después.

### 4.5 ⚠ INCOMPATIBLE (banda polilogarítmica) — **hueco de ancho `log³m`** — 🟡 **RE-EXPRESADA, SIGUE ABIERTA**

> En variables centradas el hueco no se cierra: se re-expresa como
> `B̂_σ ≥ m/log m`, o sea `≤ log m` direcciones espectrales = **exactamente la rama
> `B̂_σ`-grande ya declarada** (`centrado_y_conjunta` §4). Salida barata sin cambios:
> afinar el presupuesto `y^{−4}` de (TD), que sale de una C-S cruda `μ₁ ≤ √μ₂`.

Aun después de centrar (§4.2), queda la tensión estructural:

- **(TD) tolera** `μ₂ ≤ o(y^{−4}) ≈ (log₂m)^{−4}` (§4.2).
- **RES restaura** `μ₂ = o(1)` pagando `log₂K` bits. El costo mínimo: por
  `tr(SSᵀ) = m²` y `Σλ_i(SSᵀ)² = μ₂m⁴(1+o(1))` (la prueba misma de C1-E), el número de
  direcciones espectrales significativas es `≈ 1/μ₂`; restringir por su patrón de
  signos cuesta `≈ 1/μ₂` bits. Asequible sólo si `1/μ₂ ≤ ε·log₂m`, o sea
  **`μ₂ ≥ (ε log₂m)^{−1}`**.
- **La rama GNNW no llega**: la escala asociada es `t ≈ √μ₂ = o(1) < t_boost = 0.087`,
  donde `C_boost(t) < 0` — el Lema 11 no entrega `(½+δ)log₂m` con densidad `< 0.5437`.

> **Hueco: `μ₂ ∈ ( (c·log₂m)^{−4} , (ε·log₂m)^{−1} )` — ancho `Θ(log³m)`.** Un host con
> `≈ log m` direcciones espectrales débiles equidistribuidas cae ahí: demasiado
> estructurado para (TD), demasiado difuso para una restricción barata, y a escala
> demasiado chica para el boost.

Candidatos de cierre (ninguno escrito): (i) afinar el presupuesto de (TD) —el `y^{−4}`
sale de una C-S cruda `μ₁ ≤ √μ₂`; el objeto real es `E[β̃₂]` (con signo) y bien podría
ser `y^{−1}`, lo que **cerraría el hueco de un saque**; (ii) hacer la restricción
adaptativa (una dirección por ronda, `O(1)` rondas por el gap espectral); (iii) absorber
la banda en el perfil, que es donde vive todo lo demás. **La opción (i) es la barata y
es una cuenta, no una idea.**

---

## 5. BANDA RALA: el ítem «patrón-pesos del 𝓗-conteo en host determinístico»

**Lo que está.** (a) `|𝓗(y,r)|` asintótico: **CITADO** (McKay–Wormald 1991, válido para
`r = o(√y)`; en la banda `r ≈ λ_P = yd/m = O(ln y) ≪ √y` con margen enorme) — misma
cita que el paper ya usa. (b) El modelo aleatorio: validado fresco, ratio 1.014
(`rendija_poisson` §3, CR2′). (c) **El Lema S1 es dimension-free y la constante es la
misma**: `λ_S1 = ‖A−p𝟙ᵀ‖² = Θ(d)` y `κ₀ = min p_v(1−p_v) ≈ d/m` ⟹ la cota de outliers
es `λ/(κ₀t²) = Θ(m/t²)`, **idéntica al caso denso** — el parámetro operativo de la banda
es `B̂_ralo := ‖A−p𝟙ᵀ‖²/d = O(1)`. (d) La clausura **se relaja**: en la banda todo par es
cercano (`x ≤ 2(1+ε_reg)d/m ≪ x*`) y `c* < 1/log₂(1/ρ)` con `ρ = q²+(1−q)² → 1` cuando
`q = d/m → 0` ⟹ **la pared `c* < 1/log₂3` desaparece**; el único techo que queda es
`c < 1` (umbral de swaps). La banda tiene la ventana de `c` sobrada.

**Lo que falta, exactamente (Pendiente — enunciado, no constante).**

> **(Q)-ralo.** Para host determinístico en la banda, con `W_H(P) := N_H(P)/(m)_y` el
> peso del patrón `P` (`P` recorre `𝓗(y,r)`, `r = O(ln y)`), hace falta
> `W_{H[V∖D']}(P) / W_H(P) = 1 + o(1/y)` uniformemente en `P` — el análogo exacto de
> (TD)/(Q) con `q = d/m` en vez de `½`.

⚠ **Y hay que decir por qué la ruta obvia no sirve** (no lo dice ninguna nota): el lema
de conteo espectral (DISC ⟹ counting, Chung–Graham–Wilson) da error **aditivo**
`C(y,2)·‖A−pJ‖_op·m^{y−1}`, o sea error relativo `y²√(B̂/m) ≈ m^{−½}` **sobre un término
principal** `p^{yr/2}(1−p)^{…} = m^{−Θ((loglog m)²)}`. El término principal es
superpolinomialmente más chico que el error: **el lema de conteo está corto por
`m^{Θ((loglog m)²)}`** — no es una pasada de constantes, es el instrumento equivocado.
El instrumento correcto es el mismo de siempre: **no estimar el peso, estimar el
cociente** (el kernel (Q), donde el término principal se cancela entre numerador y
denominador), que es lo que R1 hace con el switching de gemelos-sobre-core — y el
switching **no usa densidad**, así que se transporta.

**Conclusión del ítem**: la banda rala **no necesita constantes nuevas** (S1 idéntica,
`c*` liberado, MW1991 citado con margen); necesita **un enunciado**: (Q)-ralo, que es
(TD) reescrita a densidad `q` — o sea **exactamente la misma reescritura que la
incompatibilidad §4.2 obliga a hacer en el caso denso**. Los dos ítems son uno solo.

---

## 6. ► VERIFICACIÓN DE COMPATIBILIDAD SIMULTÁNEA

**Criterios prefijados** (escritos en el docstring de `integrar_constantes.py` antes de
correr):

```
S1  existe asignacion simultanea con delta* > 0.0192      CUMPLE   delta* = 0.0249
S2  telescopio cierra con K = 1.5 en TODA la ventana      CUMPLE   peor K_max = 2.264
S3  margen en delta >= 0.005                              CUMPLE   margen = 0.0056
S4  presupuesto eps_reg no vacio                          CUMPLE   eps_reg <= 0.0172
```

**La asignación testigo (a `q = ½`)**

```
δ = 0.0249   c = 0.5249   c* = 0.600   x* = 0.6850   ν = 0.1252   ν' ≥ ν (típ. 0.475)
K = 1.5      η = Θ(1)     ε_reg ≤ 0.0172   ε_twin = 0.388   κ̃ = 2.152   γ₀ = 0.282
γ = 0.010    r = 2        w₃ = 105     C_r = 256    P₀ ≤ e²√y    δ_cake = 4γ = 0.040
ℓ/y = ½      t_free = 0.2249   t_boost = 0.0870   t_binding = 0.624
γ_FK < 7.6·10⁻³   log₂K_FK ≈ 1.7·10⁴   n₀ : log₂m ≳ 5.7·10⁴
```

**Todas las desigualdades del sistema, verificadas a la vez:**

```
c < c* < 1/log₂3         0.5249 < 0.600 < 0.6309         ✓
x* > 2/3                 0.6850 > 0.6667                 ✓
ν > 0                    0.1252                          ✓
1 < K < 2/(1−ν')         1 < 1.5 < 2.286                 ✓  margen 1.52×
γ ≤ γ_max                0.010 ≤ 0.0152                  ✓  margen 1.52×
γ·w₃ > c                 1.05 > 0.5249                   ✓  (w₃ = ⌈2c/γ⌉)
δ_cake = 4γ > 0          0.040                           ✓  (Ψ = 2+O(m^{−0.04}))
t_boost < t_free         0.087 < 0.225                   ✓  solapamiento
∀t: C_boost ≥ C_cake     mín en t = 0.624, slack ≥ 0     ✓  (4000 capas)
δ* > vara GNNW           0.0249 > 0.01929                ✓  margen 29 %
ε_reg admisible          ≤ 0.0172 > 0                    ✓
c < 1 (umbral swaps)     0.5249                          ✓  holgado
```

**Con los tres asteriscos, sin adornos:**

```
✅ 4.1  B̂_spec unificado    RESUELTA: un solo B̂_σ density-free ∈ [3.87,4.37]
✅ 4.2  (TD) pide q = ½     RESUELTA: base φ centrada; δ* no se mueve (0.0249/0.0302)
🟡 4.5  hueco μ₂ polilog    RE-EXPRESADA: = rama B̂_σ-grande; sigue ABIERTA
⚠ NUEVO (TD) no cierra     molienda_TD §3 + TD_reparacion §4: falta (TD-NA) agregada
```

**Lectura.** El sistema **cierra**, y cierra con margen medible en los dos parámetros
que la molienda tenía sin cuantificar (`K = 1.5` a 1.52× de su pared; `γ = 0.01` a 1.52×
de la suya — simetría casualmente exacta). La ventana `δ ∈ (0.02, 0.03)` sobrevive la
integración **a densidad ½**. Lo que la integración destapa es que **la densidad `q`
nunca fue integrada**: tres piezas (S1/C1-E, (TD), RES) la tratan de tres maneras
incompatibles, y la banda rala es el mismo problema en su forma extrema. El arreglo es
una reescritura `ρ`-parametrizada con signo ya determinado (favorable en las dos ramas
si se toma `WLOG q ≥ ½`), más una re-corrida de la conjunta.

**Prioridad que esto dicta**: (1) la reescritura `q`/centrada de (TD)+C1-E+En-K+`C_cake`
y la re-corrida de la conjunta — **antes del manuscrito**, porque puede mover `δ*`;
(2) afinar el presupuesto `y^{−4}` de (TD) (cierra §4.5 gratis si sale `y^{−1}`);
(3) separar los dos `B̂_spec` en la notación; (4) declarar `ε_reg ≤ 0.017` y `n₀` en el
enunciado. El telescopio y la banda rala **salen de la lista**: el primero probado con
margen, la segunda reducida al mismo ítem que (1).
