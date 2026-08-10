# El centrado de la cadena de conteo, los dos `B̂_spec` unificados, y la conjunta re-corrida

**2026-08-09 (cierre).** Resuelve las incompatibilidades **1** y **2** de
`integracion_constantes_2026-08-09.md` §4 (y mueve parcialmente la **3**), reescribe las
cuatro piezas afectadas con la normalización centrada, y **re-corre la optimización
conjunta `(w,t)`** con `K(p)` post-fix, `t_boost` corregido y `C_cake` centrado.

Código nuevo: `codigo/verificar_centrado.py` (criterios **C1–C8** prefijados en el
docstring, salida `resultados_funsearch/centrado.json`) y
`codigo/conjunta_centrada.py` (criterios **D1–D4** prefijados, salida
`resultados_funsearch/conjunta_centrada.json`).

Etiquetas: **Probado / Cuenta / Pendiente / ⚠**.

---

## 0. ► VEREDICTO EN DOS LÍNEAS

> **El centrado resuelve la incompatibilidad 2 y disuelve la 1.** La base de Fourier
> `q`-sesgada devuelve `μ₂ = Θ(1/m)` a TODA densidad (medido `m·μ₂^c = 1.00–1.05` en
> `q ∈ [0.2, 0.8]`, `m ∈ {200,400,800}`, contra `m·μ₂^{nc} = 26 → 54 → 103` a `q = 0.2`),
> y los dos `B̂_spec` colapsan en **un solo parámetro density-free**
> `B̂_σ = ‖Σ‖²_op/m ≈ 4` para todo `q` (contra `B̂_½ = 18 → 37 → 72`). Las cuatro piezas
> (En-K, C1-E, W1, `C_cake`) se reescriben **sin perder ninguna constante**: En-K pasa a
> ser el `q`-Krawtchouk de 4 valores (identidad **exacta**, 0/13 fallas), C1-E vale
> palabra por palabra con la constante `1` en vez de `4`, y `C_cake` queda **density-free**.
>
> **La conjunta re-corrida da EXACTAMENTE el mismo `δ*`**: `0.0249` (γ = 0.01) /
> `0.0302` (γ = 0.005), binding `t = 0.624`, contra la vara `0.01929`.
> **La ventana `δ ∈ (0.02, ~0.03)` SOBREVIVE sin cambios**, y además **se agranda por
> dos lados**: `q = ½` queda probado peor caso (monotonía en `q`, D2) y el rango de
> densidades que necesita la maquinaria se reduce a **`q ∈ [½, 0.544]`** (D4) — arriba de
> `0.544` el Lema 11 cierra directo. Bonus: el presupuesto `ε_reg` sube de `0.0172` a
> **`0.0229`**.

---

## 1. La normalización centrada: definiciones y el diccionario

Host `H` de orden `m`, `A ∈ {0,1}^{m×m}` sin lazos, `p_v = d_v/m`, densidad `q = p̄`.

```
 σ_{vu}  =  (A_{vu} − p_v) / √(p_v(1−p_v))            (fila centrada y normalizada)
 φ_J(v)  =  Π_{u∈J} σ_{vu}                            (base de Fourier q-sesgada)
 Σ       =  P^{−1/2}(A − p𝟙ᵀ),   P = diag(p_v(1−p_v))
 β₂^c(v,v') = ⟨σ_v, σ_{v'}⟩/m
            = [cod(v,v')/m − p_v p_{v'}] / √(p_v(1−p_v)p_{v'}(1−p_{v'}))
 B̂_σ     =  ‖Σ‖²_op / m
```

**Cuatro hechos que hacen que todo funcione — Probado (álgebra de una línea cada uno):**

1. **`‖σ_v‖² = m` EXACTO, sin hipótesis de regularidad**:
   `Σ_u(A_{vu}−p_v)² = d_v(1−p_v)² + (m−d_v)p_v² = m p_v(1−p_v)`. ⟹ **`tr(ΣΣᵀ) = m²`
   exacto**, que es la identidad de la que vive C1-E.
2. **A `q = ½`, `σ = 2A − J` y `β₂^c = 1 − 2D/m`**: el centrado **coincide** con la
   parametrización vieja. Todo lo probado a `q = ½` sigue literalmente en pie.
3. **`β₂^c` es un coeficiente de correlación**: vive en `[−1,1]`, `= 1` ⟺ gemelos,
   `= 0` ⟺ independencia. Es la variable en la que `C_cake(t)` estaba escrita sin
   saberlo.
4. **⚠ El centrado NO es "restar `(1−2q)²`" a secas** (que es lo que sugería
   `integracion_constantes` §4.2): hay que **reescalar** por `4q(1−q)`,
   `β₂^c = (β̃₂ − (1−2q)²)/(4q(1−q))`, o el rango de `t` se encoge y el bookkeeping del
   exponente `t^ℓ` se corre. Con el reescalado, `t = 1` sigue siendo "gemelos" a toda
   densidad.

**El diccionario de traducción entre bases — Probado (exacto).** Con
`(−1)^{A_{vu}} = (1−2q) − 2√(q(1−q))·σ_{vu}`:

```
 χ_J(v) = Σ_{I⊆J} (1−2q)^{|J|−|I|} · (−2√(q(1−q)))^{|I|} · φ_I(v)          (†)
```

triangular, invertible, y **no aumenta el orden**. Consecuencias inmediatas:

- **El término `I = ∅` de (†) es `(1−2q)^{|J|}`: constante, independiente de `J`.**
  Ése — y sólo ése — es el origen de la incompatibilidad 2. Es un término **coherente**,
  del mismo género que la paridad y las "malas" de Mod-2.
- Los sesgos no centrados `β̃_J = |S_J|/m` cumplen `β̃_J = (1−2q)^{|J|} + (centrado)`;
  a `|J| = j` constante el corrimiento es `Θ(1)`, y ahí es donde (TD) se rompía.
- `1_{D'} = (1−χ_{ac})/2` (Lema TD-X, exacto) se expande en la base `φ` en **4 términos**
  con coeficientes `≤ f(q)² ≤ 2`, `f(q) = |1−2q| + 2√(q(1−q)) ≤ √2`. **La C-S de
  `TD_formal` §2 se rehace en la base `φ` pagando un `O(1)`.**

---

## 2. Las cuatro piezas, centradas

### 2.1 (a) En-K centrada: el `q`-Krawtchouk de cuatro valores — **Probado (exacta, 0/13)**

> **Lema En-K-c.** Con `Ŝ_J = Σ_v φ_J(v)`:
> ```
> Σ_{|J|=w} Ŝ_J²  =  Σ_{v,v'} e_w( σ_v ⊙ σ_{v'} )  =  Σ_{v,v'} [z^w] Π_u (1 + z σ_{vu}σ_{v'u}) ,
> ```
> y en host exactamente regular de densidad `q`, con `a = cod(v,v')`, `D = |N(v)ΔN(v')|`,
> `b = m − a − D`:
> ```
> [z^w] (1 + z(1−q)/q)^a · (1 + z q/(1−q))^b · (1 − z)^D  =:  K_w^{(q)}(a,b,D) .
> ```

*Prueba:* definición de `e_w` y función generatriz; los `σ_{vu}σ_{v'u}` toman los tres
valores `(1−q)/q` (ambos vecinos), `q/(1−q)` (ambos no-vecinos) y `−1` (difieren). ∎

**`K_w^{(q)}` es lo que reemplaza a `K_w`**, y a `q = ½` se reduce a
`[z^w](1+z)^{a+b}(1−z)^D = K_w(D)` — Krawtchouk clásico. La estimación conserva la forma:
`Σ_u σ_{vu}σ_{v'u}/m = β₂^c` ⟹

```
 E_w^φ / C(m,w)  =  m  +  m²·μ_w^c·(1 + O(w²/m)) ,      μ_w^c := E_{v≠v'}[(β₂^c)^w] ,
```

**idéntica en forma a En-K, con `β̃₂ → β₂^c`.** El "piso `m`" viene del término diagonal
(`‖σ_v‖² = m`, hecho 1) y ahora **no depende de la densidad**.

*Verificado (C4):* identidad exacta para `w = 1,2,3` sobre `G(14,0.30)`, `G(14,0.50)`,
`G(16,0.75)` y un circulante 6-regular — **error relativo ≤ 4.8·10⁻¹⁴, 0/13**; la forma
cerrada de 4 valores coincide coeficiente a coeficiente en `1.1·10⁻¹²`.
⚠ Registrado (sexta vez): la barra original del criterio (`err.rel < 1e-9` con piso
`1e-12`) daba una falsa falla en el circulante, donde LHS = RHS = 0 **exacto** por
vértice-transitividad. Piso corregido a `1.0`; mecanismo intacto.

*Verificado (C5), el piso:* `E_w^φ/C(m,w) = 52–127` para `m = 60,120` (o sea `≈ m`),
contra la cota `m(1+B̂_σ) ≈ 5m`, **0/18**; y el control positivo:
`E_w^{nc}/C(m,w) = 5543` a `m = 120, q = 0.2, w = 1` contra la predicción
`m²(1−2q)^{2w} = 5184` — el no centrado es `Θ(m²)`, o sea `m` veces el piso. **La
incompatibilidad 2 medida en su fuente.**

### 2.2 (b) C1-E centrada: la constante correcta a densidad `q` — **Probado (0/8)**

> **Lema C1-E-c.** Para todo host, sin hipótesis de densidad ni de regularidad:
> ```
>   (B̂_σ²/m − 1)/(m−1)   ≤   μ₂^c   ≤   (B̂_σ − 1)/(m−1) ,        B̂_σ = ‖Σ‖²_op/m .
> ```
> **Corolario (Chebyshev).** `F₂^c(t) := P_{v≠v'}(|β₂^c| ≥ t) ≤ B̂_σ/((m−1)t²)`.

*Prueba (la misma línea, con `Σ` en vez de `2A−J`):* `Σ_{v,v'}⟨σ_v,σ_{v'}⟩² = ‖ΣΣᵀ‖_F²`,
encajonada por `λ_max² ≤ ‖ΣΣᵀ‖_F² ≤ λ_max·tr(ΣΣᵀ)` con `tr(ΣΣᵀ) = m²` **exacto** (hecho
1); restar la diagonal (`⟨σ_v,σ_v⟩ = m`, que aporta `m³`). ∎

**La constante correcta a densidad `q` es `1`, no `4`**: el `4` de la versión vieja era
`B̂_σ = 4·‖A−½J‖²_op/m`, es decir el jacobiano del cambio `σ = 2A−J` a `q = ½`. Con la
normalización `Σ` la constante se absorbe y el enunciado queda limpio.

*Verificado (C2), 0/8 violaciones* (`m = 300`), incluidos los hosts duros:

```
 host                    q      μ₂^c       cota sup    B̂_σ
 G(m,q) q=0.20          0.20   0.003363    0.010360     4.10
 G(m,q) q=0.50          0.50   0.003369    0.010517     4.14
 G(m,q) q=0.80          0.80   0.003472    0.011100     4.32
 union-cliques k=5      0.01   0.007638    0.010214     4.05
 union-cliques k=25     0.08   0.080116    0.083903    26.09
 blow-up gemelos 20cl   0.46   0.109626    0.197357    60.01
 circulante 100-reg     0.33   0.240142    0.335597   101.34
```

Nótese: los hosts estructurados **siguen pagando en `B̂_σ`** (26 / 60 / 101 contra 4) —
el detector separa exactamente igual que antes, ahora a toda densidad. Y
`union-cliques k=5`, que a `q = 0.01` es rala, ya **no** dispara falsamente.

### 2.3 (c) W1 a densidad `q` — **Probado (0/20), y `q = ½` es su MEJOR caso**

W1 se aplica al átomo de paridad `E_S[(−1)^{deg_S(v)}]`, donde el carácter `±1` es el
objeto genuino (no hay nada que centrar: queremos la paridad). Lo único que cambia es el
parámetro:

> **Corolario W1-q.** `deg_S(v) ~ Hyp(m, d_v, y)` con `β = |1−2p_v| → |1−2q|`:
> ```
> |E_S[(−1)^{deg_S(v)}]|  ≤  e√y · e^{y²/(m−y)} · max(|1−2q|, √(2y/m))^y  =  m^{−cκ(q)+o(1)} ,
>       κ(q) = log₂ 1/|1−2q| ,      y = c log₂ m .
> ```

y la constante de swaps del docstring de `medir_swaps.py`:

```
 ρ(q) = q² + (1−q)²  =  (1 + E[β̃₂])/2 ,        β̃₂^{típ} = (1−2q)² = 2ρ−1 ,
 umbral de swaps:  c < 1/log₂(1/ρ)  ≥ 1        (ρ ≥ ½ ⟹ el techo SUBE fuera de q=½)
```

*Verificado (C7):* `0/20` violaciones (`m ∈ {200,400}`, `q ∈ {0.2,…,0.8}`, `y ∈ {8,12}`),
peor cociente `|E|/cota = 0.104`; e identidad `ρ = (1+E[β̃₂])/2` con error `≤ 3·10⁻⁵`.

**Lectura de signo, y es la que importa:** `κ(q)` es **máximo en `q = ½`** (`κ = ∞`,
`|1−2q| = 0`, y el átomo cae al piso de fluctuación `√(2y/m)^y`) y **degrada hacia
`q → 0,1`**. Pero `κ` entra sólo por `γ₀ = cκ̃/4 > 0` y `Hcola_layercake` §2(iv) ya
registró que **ahí no hay pared** ("contra polylog alcanza cualquier `γ₀ > 0`"). Y `ρ`
entra por el techo de `c*`, que fuera de `q = ½` **sube**. ⟹ ninguno de los dos es
binding, y sus signos son opuestos: no hay un `q` que rompa por este lado.

### 2.4 (d) `C_cake(t)` a densidad `q`: **density-free** — **Cuenta**

`C_cake(t) = c(1 − (ℓ/y)·log₂(1/t)) + 4γ` sale de `t^ℓ ≤ m^{−(c/2)log₂(1/t)}` con
`ℓ ≥ y/2`. Tres observaciones, en orden:

1. **En variables centradas `t = β₂^c ∈ [−1,1]` con `t = 1` ⟺ gemelos, exactamente igual
   que a `q = ½`** (hecho 3 + hecho 4). El exponente `t^ℓ` y la zona libre no se mueven:
   `C_cake` es **density-free**.
2. **El perfil se invoca sólo a orden constante.** `Hcola_layercake` §3bis(a) usa
   `F(t) = P_{|J|=j}(β̃_J ∈ [t,2t))` con `j ∈ {2,4}` (del bootstrap de momentos,
   `j ≤ 2r = 4`). Ahí el corrimiento `(1−2q)^j` de (†) es una **constante**, y el cambio
   de base lo saca del argumento: el perfil se enuncia sobre `β̂_J = |E_v[φ_J(v)]|`.
3. **A `|R| = ℓ ≥ y/2` el no centrado ya es inofensivo**: el corrimiento vale
   `|1−2q|^{ℓ} = m^{−cκ/2}`, y elevado a `ℓ` da `m^{−Θ(log m)}` — superpolinomialmente
   chico. Fuera de `q = ½` el cake recibe un **regalo**, no una deuda.

⟹ `C_cake` no cambia, y `q = ½` es su peor caso. **Pendiente (bookkeeping):** reescribir
`Hcola_layercake` §3bis(a) con `β̂_J` en lugar de `β̃_J` y el `O(1)` de (†) explícito.

### 2.5 (e) BONUS: la conversión sesgo→densidad del boost, centrada — **Probado (exacta)**

Ésta no estaba en la lista pero es la que decide `δ*`. Pivote `u₀`, `Z = N(u₀)`,
`|Z| = p_{u₀}m`; para `v` con sesgo centrado `t = β₂^c(v,u₀)`:

```
 dens(v → Z)  =  cod(v,u₀)/|Z|  =  p_v + t·√( p_v(1−p_v)(1−p_{u₀})/p_{u₀} )     (exacta)
              =  q + t(1−q)                        en host regular de densidad q .
```

A `q = ½` da `½ + t/2` — **la fórmula del calco, recuperada**. ⚠ Corrige la de
`integracion_constantes` §4.2 (`1 − (1−t)/(4q)`), que venía del sesgo no centrado.
`∂p/∂q = 1−t > 0`: **la densidad del candidato CRECE con `q`** ⟹ el boost mejora, y
`q = ½` es su peor caso. En `t = 1` da `p = 1` (gemelos ⟹ clique) a toda densidad ✓.

*Verificado (C6):* la identidad por fila es exacta a `10⁻¹⁶` (0/8); la forma simplificada
`q + t(1−q)` se desvía `≤ 0.070` contra `1.5·max_v|p_v−q| = 0.095–0.100` — o sea la
erosión es **lineal en el desbalance de grados**, con constante `1.5`. Es de ahí que sale
el presupuesto `ε_reg` re-calculado del §5.

---

## 3. Incompatibilidad 1 resuelta: **UN** parámetro, y es density-free — **Probado (0/21)**

> **Decisión: el parámetro único del programa es `B̂_σ := ‖Σ‖²_op/m`,
> `Σ = P^{−1/2}(A − p𝟙ᵀ)`.**

**Las dos aplicaciones lo soportan, y con mejor constante que antes:**

- **C1-E** (§2.2): `μ₂^c ≤ (B̂_σ−1)/(m−1)` — enunciado en `B̂_σ` por construcción.
- **S1** (`M1_bulk` §5: `Σdev² ≤ λ/κ₀`, `λ = ‖A−p𝟙ᵀ‖²`, `κ₀ = min_v p_v(1−p_v)`): como
  `‖Σ‖²_op ≤ ‖P^{−1/2}‖²_op·‖A−p𝟙ᵀ‖²_op = λ/κ₀`, la cota de S1 **es** `≥ m·B̂_σ`. O sea
  **S1 ya usaba el parámetro centrado sin nombrarlo** (el `1/κ₀` es exactamente el
  jacobiano del centrado), y reescribirla como `Σdev² ≤ m·B̂_σ` la **afila**.

**El sandwich, probado y verificado (C3, 0/21):**

```
 κ₀·B̂_σ  ≤  B̂_spec  ≤  ¼·B̂_σ ,        B̂_spec := ‖A−p𝟙ᵀ‖²_op/m  (el de S1) .
```

*Medido, `q ∈ {0.2,…,0.8}`, `m ∈ {200,400,800}`:*

```
  m     q    m·μ₂^c   m·μ₂^{nc}   B̂_σ    B̂_spec   B̂_½ = ‖A−½J‖²/m
 200  0.20    1.003      25.96     3.87    0.625      18.03
 400  0.20    1.008      54.10     3.95    0.631      36.80
 800  0.20    1.000     103.40     4.04    0.651      71.92
 800  0.50    1.005       1.00     4.04    1.009       1.01
 800  0.80    1.017     104.47     4.28    0.688      72.29
```

**`B̂_σ ∈ [3.87, 4.37]` en TODAS las densidades y todos los `m`** (es el `4` de Bai–Yin:
`Σ` tiene entradas de varianza 1). `B̂_½` diverge como `m(1−2q)²/4`; `B̂_spec` se hunde
como `4q(1−q)`. **Los "dos objetos distintos" de la incompatibilidad 1 eran el mismo
objeto mal normalizado.** El "ratio = 1.000 medido en 4 hosts" de `molienda_RAM` §2 era
correcto — se midió a `q ≈ ½`, donde `κ₀ = ¼` y el sandwich se cierra.

⚠ **Bookkeeping**: en `molienda_RAM` §2, `C1_energia_TD` §3, `M1_bulk` §5 y
`molienda_C2` §1.3 hay que sustituir `B̂_spec → B̂_σ` y `4B̂_spec/m → B̂_σ/(m−1)`; el
`ε ≤ (e/ε₀)√(1+4B̂_spec)·m^{−½}` de C2 pasa a `(e/ε₀)√(1+B̂_σ)·m^{−½}` — con `B̂_σ ≈ 4`
da el mismo número (`√5` vs `√5`), o sea **ninguna constante del proyecto se mueve**.

---

## 4. Incompatibilidad 2 resuelta: (TD) ya no pide `q = ½` — **Reducción**

La cadena era: `ε_w ≈ (1/(w!x))·√(E_w/C(m,w))·m^{−1}`, y el telescopio pide `yε = o(1)`.

- **No centrada**: `E_w/C(m,w) ≈ m²(1−2q)^{2w}` ⟹ `ε_w ≈ (1−2q)^w/(w!x)` ⟹
  `Σ_w ε_w = Θ(1)`, no `o(1/y)`. Y la exigencia sobre `μ₂` era `o(y^{−4})`, violada por
  `10⁹–10¹⁰` para todo `q` fijo `≠ ½`.
- **Centrada**: `E_w^φ/C(m,w) = m + m²μ_w^c` con `μ_2^c ≤ B̂_σ/(m−1)` (C1-E-c) y
  `μ_w^c ≤ (μ_2^c)^{w/2}` ⟹ `m·μ_w^c ≤ B̂_σ^{w/2}` ⟹ **`ε_w = O(m^{−½})/w!` a toda
  densidad**, `Σ_w ε_w = O(m^{−½})`, `yε = O(m^{−½}log m) = o(1)` ✓ con holgura `m^{½}`.

El precio del cambio de base es (†): la C-S de `TD_formal` §2 se rehace contra el
espectro `φ` en vez del `χ`, y el lado de los coeficientes (`1_{D'} = (1−χ_{ac})/2`) paga
**4 términos con constante `≤ f(q)² ≤ 2`**. Y el término `I = ∅` de (†) —
`(1−2q)^{|J|}`, el culpable — es **coherente** (independiente de `J` dado `|J|`), o sea
del mismo género que la paridad y las "malas": cancela en el cociente (Q) por el mecanismo
Mod-2 ya probado (`R2_Rmodulacion`, `ensamblaje` §2).

```
 (TD) centrada:   μ₂^c = O(1/m)  ≪  o(y^{−4}) = o((log₂m)^{−4})     margen  m/polylog
```

**Pendiente (pasada de reescritura, sin ideas nuevas):** `TD_formal` §2 y `C1_energia_TD`
§1–§4 en la base `φ`, con el `O(1)` de (†) explícito y el término coherente adjudicado a
Mod-2.

**⚠ Lo que el centrado NO hace**: el Lema RES (`residuo_bloques` §2) ya no tiene que
"pagar" su traslación de densidad — la maquinaria es density-free y la absorbe gratis.
Pero el **hueco polilogarítmico de `integracion_constantes` §4.5** no se cierra: se
**re-expresa**. En variables centradas, `μ₂^c ≥ (ε log₂m)^{−1}` exige
`B̂_σ ≥ m/log m`, y con `tr(ΣΣᵀ) = m²` eso son a lo sumo `log m` direcciones espectrales:
es **exactamente la rama `B_spec`-grande ya declarada** (`teorema_RAM` §3, `C1_energia_TD`
§5), ahora sin la componente de densidad. El hueco se angosta pero sigue abierto —
la salida barata sigue siendo la (i) de §4.5 (afinar el presupuesto `y^{−4}`, que sale de
una C-S cruda `μ₁ ≤ √μ₂`). **Pendiente.**

---

## 5. ★ La salida limpia: **WLOG `q ≥ ½`** y el rango reducido a `[½, 0.544]`

### 5.1 WLOG `q ≥ ½` — **Probado (modulo una línea)**

`F(G) = F(Ḡ)` está probado en el repo (`G[U]` es `d`-regular ⟺ `Ḡ[U]` es
`(|U|−1−d)`-regular; `molienda_C2` §1.3). Todo lo que hace falta es que el
**perfil no se mueva** al complementar, y eso es un hecho del centrado:

> **Lema COMP.** `σ_{vu}(Ḡ) = −σ_{vu}(G) + O(1/m)` ⟹ `β₂^c` es
> **complemento-invariante salvo `O(1/m)`** (los dos coeficientes diagonales).

*Verificado (C8), 0/12:* `m·max|β₂^c(G) − β₂^c(Ḡ)| = 4.4 – 8.8` para
`m ∈ {200,400,800,1600}`, `q ∈ {0.3,0.5,0.7}` — o sea `Θ(1/m) = o(m^{−½}) =
o(β_típico)`. **El perfil, el cake y (H_w) son complemento-invariantes; el boost no lo
es** (`K(p)` es monótona en la densidad roja). ⟹ se elige la orientación que pone la
densidad del lado alto, gratis:

```
 dens del candidato en G   =  q + t(1−q)
 dens del candidato en Ḡ   =  (1−q) + t·q          (mismo t, por Lema COMP)
 diferencia = (2q−1)(1−t)  ≥ 0  ⟺  q ≥ ½ .
```

⚠ **Conflicto de convenciones a arreglar (bookkeeping, una línea)**: `molienda_C2` §1.3
declara "WLOG `p̄ ≤ ½`" para que existan **no-vecinos comunes** `a₀` (`#{a₀}/m ≥ ε₀/2`).
Esa WLOG es **cosmética**: con `q ≥ ½` la misma identidad exacta sobre **vecinos**
comunes da `cod(b,b')/m ≥ ¼ − (1−2ε₀)/4 = ε₀/2 > 0`, y la cadena de tres pasos corre con
`a₀ ~ b, a₀ ~ b'`. La WLOG del boost es la binding; la de C2 se da vuelta cambiando
"vecino" por "no vecino".

### 5.2 El rango de `q` que necesita la maquinaria: `[½, p_δ]` — **Cuenta**

Si el host tiene densidad `q` alta, el Lema 11 cierra **sin la cadena de conteo**: una
bipartición balanceada aleatoria `(X,Y)` tiene `|X||Y| = m²/4 = m^{2−o(1)}` y densidad
roja `q − o(1)` (concentración), luego `hom ≥ K(q)·log₂m·(1−o(1))`. Entonces

```
 δ = 0.0192  →  p_δ = 0.532        δ = 0.025  →  p_δ = 0.544
 δ = 0.0200  →  p_δ = 0.534        δ = 0.030  →  p_δ = 0.556          (K(p_δ) = ½+δ)
```

> **Con WLOG `q ≥ ½` (§5.1) y esto, la cadena (RAM) sólo se necesita en
> `q ∈ [0.500, 0.544]` — una banda de densidad de ancho 4.4 %.** Fuera de ella:
> `q < ½` ⟹ complementar; `q > 0.544` ⟹ Lema 11 directo.

*(Pendiente: escribir la línea de concentración y la disjunción de la bipartición — es
el mismo ítem H1/(B) del blindaje del Lema 11.)*

---

## 6. ★★ LA CONJUNTA RE-CORRIDA — criterio prefijado **D1: `δ* > 0.0192`**

`codigo/conjunta_centrada.py`, con: `K(p)` post-fix (fix `λ>1 ⟹ λ·G(1/λ)`, grilla
propia, control contra `perfil_capas` §5 ✓), `p = q + t(1−q) − 1.5·q·ε_reg` (§2.5,
medido), `C_cake` density-free (§2.4), `t_boost` recomputado.

### 6.1 `δ*(γ)`, escenario conservador `ℓ/y = ½`, `q = ½`

```
  γ        δ*        binding t   t_free    t_boost   solapa   vs vara 0.01929
 0.020   0.01417       0.624      0.2015    0.0403     sí      ✗ BAJO LA VARA
 0.015   0.01953       0.624      0.2130    0.0636     sí      ✓
 0.010   0.02489       0.624      0.2249    0.0869     sí      ✓
 0.005   0.03024       0.624      0.2373    0.1102     sí      ✓
```

y con `ℓ/y = 1` (la estructura real `ℓ = y−w` para los `w` chicos, que son los de peso
binomial dominante): `0.0244 / 0.0299 / 0.0353 / 0.0408`, binding `t = 1.000`.

**Lectura:**

- **`δ* = 0.0249` (γ=0.01) y `0.0302` (γ=0.005), binding `t = 0.624`: los MISMOS números
  que antes del centrado**, dígito por dígito (`perfil_capas` §5:
  `0.025 / 0.030`, binding `0.63`; `integracion_constantes` §3.2: `0.0249 / 0.0302`,
  binding `0.624`). **El centrado no mueve `δ*`.** Era lo esperable —y ahora está
  probado, no supuesto—: `q = ½` es el peor caso simultáneo, y ahí centrado y no centrado
  coinciden (hecho 2).
- **D1 falla literalmente en `γ = 0.020`** — pero eso es la **pared `γ ≤ 0.0152` ya
  registrada** (`integracion_constantes` §3.2), no un efecto del centrado: el criterio
  D1 se fijó sobre los cuatro `γ` pedidos, y `γ = 0.02` está **fuera** de la ventana
  admisible. Interpolando, `γ_max = 0.01522` — idéntico al de antes. En todo el rango
  admisible `γ ≤ 0.0152`, `δ* > vara`. Se registra la falla del criterio tal como se
  fijó, y se declara el resultado operativo: **`δ* > 0.0192 ⟺ γ ≤ 0.0152`**.
- `t_boost` post-fix: **`0.0403 – 0.1102`** según `δ`, contra el `0.134` de
  `calco_GNNW` (tabla pre-fix). Solapamiento `[t_boost, t_free] = [0.087, 0.225]` a
  `γ = 0.01` — confirma `integracion_constantes` §4.3 y el blindaje §5(A). ✓ **D3 CUMPLE.**

### 6.2 Monotonía en `q` — **D2 CUMPLE**: `q = ½` es el peor caso

```
   q       δ*(γ=.01)   δ*(γ=.005)   binding t
 0.500      0.02489      0.03024       0.624
 0.520      0.02719      0.03257       0.663
 0.544      0.02957      0.03497       0.715      ← tope del rango útil (§5.2)
 0.600      0.03353      0.03898       0.835
 0.700+     0.03533      0.04079       1.000      (saturado)
```

`δ*(q)` es **no decreciente** ⟹ con WLOG `q ≥ ½` el peor caso es `q = ½`, y **el
`δ* = 0.0249` calculado a densidad ½ es el worst case de toda la ventana** — que es
exactamente lo que `integracion_constantes` §4.2 pedía "escribir y re-correr, no dar por
hecho". Hecho.

### 6.3 Presupuesto `ε_reg` re-calculado con la conversión centrada

```
 γ = 0.010  →  ε_reg ≤ 0.0229      (antes 0.0172,  +33 %)
 γ = 0.005  →  ε_reg ≤ 0.0443      (antes 0.0332,  +33 %)
```

La mejora es exactamente el factor `1.5·q = 0.75` de la erosión centrada (§2.5) contra el
`1` que asumía `integrar_constantes.py`. **La normalización AKS puede correrse con
`ε_reg ≤ 2.3 %`.**

### 6.4 Veredicto de la conjunta

```
 D1  δ* > vara para γ ∈ {0.02,0.015,0.01,0.005}    FALLA en γ=0.02 (pared γ≤0.0152, ya conocida)
                                                   CUMPLE en todo el rango admisible
 D2  δ*(q) no decreciente ⟹ q = ½ peor caso        CUMPLE
 D3  t_boost < t_free (la dicotomía solapa)        CUMPLE   [0.087, 0.225] a γ=0.01
 D4  rango de q reducido a [½, p_δ]                CUMPLE   p_δ = 0.544 a δ = 0.025
```

> **`δ* = 0.0249` (γ = 0.01) / `0.0302` (γ = 0.005) — sin cambios. La ventana
> `δ ∈ (0.02, ~0.03)` SOBREVIVE la resolución de la incompatibilidad de densidad, con
> `q = ½` ahora PROBADO peor caso y no supuesto.** No se agranda en `δ` (la conjunta es
> la misma en su peor punto), pero se agranda en **alcance**: el teorema ya no depende de
> que la reducción de host entregue `q = ½`.

---

## 7. Estado

```
 Pieza                                     Etiqueta      Verificación
 ─────────────────────────────────────────────────────────────────────────────────────
 (a) En-K centrada = q-Krawtchouk 4-val    PROBADO       C4: 0/13 exacta (≤4.8e−14)
     piso E_w^φ/C(m,w) = m + m²μ_w^c       PROBADO       C5: 0/18; control nc = Θ(m²)
 (b) C1-E centrada, constante 1 (no 4)     PROBADO       C2: 0/8 incl. hosts duros
 (c) W1-q, κ(q)=log₂1/|1−2q|, ρ=q²+(1−q)²  PROBADO       C7: 0/20, peor ratio 0.104
 (d) C_cake(t) density-free                CUENTA        §2.4 (3 obs.); reescritura pend.
 (e) boost: p = q + t(1−q)                 PROBADO       C6: identidad exacta 1e−16
 ─────────────────────────────────────────────────────────────────────────────────────
 Incomp. 1: UN parámetro B̂_σ = ‖Σ‖²_op/m   RESUELTA      C3: 0/21; B̂_σ≈4 density-free
 Incomp. 2: (TD) sin exigir q = ½          RESUELTA      C1: m·μ₂^c = 1.00–1.05 ∀q
 Incomp. 3: hueco polilog (TD)↔RES         RE-EXPRESADA  = rama B_spec-grande, sin la
                                                          componente de densidad; ABIERTA
 ─────────────────────────────────────────────────────────────────────────────────────
 Lema COMP (β₂^c complemento-invariante)   PROBADO       C8: 0/12, m·dif = 4.4–8.8
 WLOG q ≥ ½                                PROBADO       §5.1 (+ flip cosmético en C2)
 Rango útil q ∈ [½, 0.544]                 CUENTA        D4; falta la línea de concentr.
 CONJUNTA: δ* = 0.0249 / 0.0302            CUENTA        D1–D3; binding t = 0.624
 q = ½ peor caso (monotonía en q)          CUENTA        D2, 7 puntos
 ε_reg ≤ 0.0229 (γ=0.01)                   CUENTA        §6.3
```

**Lo que queda de esta pasada (todo bookkeeping, sin ideas):**

1. Reescribir `TD_formal` §2 + `C1_energia_TD` §1–§4 en la base `φ` (el `O(1)` de (†)
   explícito; el término coherente `I=∅` adjudicado a Mod-2).
2. Sustituir `B̂_spec → B̂_σ` y `4B̂_spec/m → B̂_σ/(m−1)` en `molienda_RAM` §2,
   `C1_energia_TD` §3, `M1_bulk` §5, `molienda_C2` §1.3 (ninguna constante final cambia).
3. `Hcola_layercake` §3bis(a): `β̃_J → β̂_J`.
4. Dar vuelta la WLOG de `molienda_C2` §1.3 (vecinos ↔ no-vecinos) y declarar
   **WLOG `q ≥ ½`** en la normalización, en lugar de "WLOG `d ≤ m/2`".
5. Corregir `integracion_constantes` §4.2: la conversión es `p = q + t(1−q)`, no
   `1 − (1−t)/(4q)`; y el centrado incluye el reescalado por `4q(1−q)`.
6. Escribir la línea de concentración de §5.2 (rango `q ∈ [½, p_δ]`).

**Sigue abierto (no lo toca esta pasada):** el hueco polilogarítmico §4.5 /
rama `B̂_σ`-grande (afinar el presupuesto `y^{−4}` de (TD) es la salida barata), la
entrada blanda bajo el perfil, y el resto del bookkeeping de `teorema_RAM` §3.
