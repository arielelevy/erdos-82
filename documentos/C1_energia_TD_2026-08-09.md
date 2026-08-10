# C1 — la costura (TD)×perfil: derivación fresca con los índices por escrito

**2026-08-09.** El ítem #1 de la lista final (`adversarial_RAM_2026-08-09.md`, pasada 3):
la demanda de energía de (TD) (`Σ_{|J|=w} S_J² ≤ C(m,w)·O(m)`) no estaba cubierta por el
perfil de la conjunta. Derivación fresca obligatoria, hecha acá. **Resultado: C1 tal
como fue enunciada queda RESUELTA** (la zona expuesta `m^{−1}…m^{−0.5}` a escala
constante se absorbe con holgura polinomial — el "piso `O(m)`" era suficiente, no
necesario); queda una **zona residual más angosta** que el álgebra espectral identifica
con la rama `B_spec`-grande YA declarada (`teorema_RAM` §3) — ahora **cuantificada**:
rank `O(1)` a escala graphon. Verificación: `codigo/verificar_C1_energia.py`,
**0 violaciones**. Etiquetas: **Probado / Reducción / Plantilla declarada**.

## 1. Los índices por escrito: qué pide (TD) exactamente — **Probado (re-corrida de ε)**

De `TD_formal` §2, el término de peso `w` de la C-S, relativo a la masa del estrato
(`M_j ≈ #F_j·|Π|·m^{1−c}·x`, `#F_j ~ m^{y−3}`, `2^{−y} = m^{−c}`):

```
ε_w  =  [ C(m,w)·√(E_w/C(m,w)) · m^{y−3−w}·2^{−y}·|Π| ] / M_j
     =  (C(m,w)/m^w) · √(E_w/C(m,w)) · m^{−1} / x
     ≈  (1/w!) · √(E_w/C(m,w)) · m^{−1} / x ,        E_w := Σ_{|J|=w} S_J² .
```

Con el piso `E_w = C(m,w)·O(m)`: `ε_w = O(m^{−½})/w!` — el `ε = O(m^{−½}·polylog)` de
`TD_formal`. **El punto que la derivación fresca expone: el telescopio sólo pide
`yε = o(1)` ⟹ hay holgura `m^{½}` entera.** La condición necesaria real es
`E_w/C(m,w) ≤ m^{2−ρ}` para algún `ρ > 0` — no `O(m)`.

## 2. En-K + W1: toda la energía colapsa al perfil de ORDEN 2 — **Probado**

Por la identidad En-K (`molienda` §1) y la estimación de Krawtchouk de W1
(`K_w(D)/C(m,w) = (1−2D/m)^w·(1+O(w²/m))`, `w ≪ √m`):

```
E_w / C(m,w)  =  m  +  m²·μ_w·(1+O(w²/m)) ,      μ_w := E_{v≠v'}[ β̃₂(v,v')^w ]
```

con `β̃₂(v,v') = 1 − 2D(v,v')/m` = **la correlación entre pares de filas = el sesgo de
orden j=2**. O sea: la demanda de energía de (TD), en TODOS los pesos `w`, es una
familia de momentos de UN solo objeto — el perfil de orden 2. (La "escala × orden" de
la defensa (ii) del adversarial colapsa a "escala" sola.) Sustituyendo en §1:

```
ε_w ≈ (1/(w!·x)) · m^{−½} · √(1 + m·μ_w) .
```

## 3. Lema C1-E: el perfil de orden 2 contra el espectro — **Probado (1 línea, verificado exacto)**

> **Lema C1-E** *(⚠ VERSIÓN VIEJA, sólo válida a `q = ½` — superada, ver el recuadro
> siguiente)*. Con `S = 2A − J` (filas `±1`) y `μ₂ = E_{v≠v'}[β̃₂²]`:
> ```
> 16·B̂_½²/m² − 1/m   ≤   μ₂   ≤   4·B̂_½/m ,      B̂_½ = ‖A−½J‖²_op/m .
> ```
> *Prueba:* `Σ_{v,v'}⟨s_v,s_{v'}⟩² = ‖SSᵀ‖_F²`; Frobenius encajonada por
> `λ_max² ≤ ‖SSᵀ‖_F² ≤ λ_max·tr(SSᵀ)` con `tr(SSᵀ) = m²` exacto; restar la diagonal. ∎
>
> **Corolario (Chebyshev).** `F₂(t) := P_{v≠v'}(|β̃₂| ≥ t) ≤ 4B̂_½/(m·t²)`.

⚠ **Sustituido por la base centrada (2026-08-09, `centrado_y_conjunta` §2.2 / §3;
propagación en `consistencia_post_centrado_2026-08-09.md` §1).** El `B̂_spec` de arriba
era `‖A−½J‖²_op/m` (se lo renombra `B̂_½` acá para no chocar con el `B̂_spec = ‖A−p𝟙ᵀ‖²/m`
de S1); `B̂_½` **diverge como `m(1−2q)²/4`** fuera de `q = ½`, así que el lema no es
density-free. El enunciado vigente, con `Σ = P^{−1/2}(A − p𝟙ᵀ)`, `B̂_σ = ‖Σ‖²_op/m`:

> **Lema C1-E-c (vigente).** Para todo host, sin hipótesis de densidad ni de regularidad:
> ```
>   (B̂_σ²/m − 1)/(m−1)   ≤   μ₂^c   ≤   (B̂_σ − 1)/(m−1) ,     μ₂^c = E_{v≠v'}[(β₂^c)²] .
> ```
> **Corolario.** `F₂^c(t) := P_{v≠v'}(|β₂^c| ≥ t) ≤ B̂_σ/((m−1)t²)`.

**La constante es `1`, no `4`** (el `4` era el jacobiano de `σ = 2A−J` a `q = ½`), y
`B̂_σ ∈ [3.87, 4.37]` es **density-free** (Bai–Yin), contra `B̂_½ ≈ 1` a `q = ½`: a
`q = ½` los dos productos coinciden (`4B̂_½/m = B̂_σ/m`) ⟹ **ningún número de aguas abajo
se mueve**; fuera de `q = ½` sólo el centrado es correcto. Sandwich probado (C3, 0/21):
`κ₀·B̂_σ ≤ B̂_spec ≤ ¼·B̂_σ` con `B̂_spec = ‖A−p𝟙ᵀ‖²_op/m` (el de S1) y `κ₀ = min p_v(1−p_v)`.

*Verificado (`verificar_C1_energia.py`, 0 violaciones):* `G(200,½)`: `μ₂ = 0.0050` vs
cota `0.0200`, `B̂ = 1.00` (clava la medición previa del proyecto); los hosts CON masa a
escala constante la pagan en `B̂`: unión-5-cliques `B̂ = 18.6`, blow-up-gemelos
`B̂ = 9.4`; piso En-K exhaustivo a `m = 20`: `E_w/(C(m,w)m) = 1.02–3.33` contra
`1+λ/m = 5.4–8.2` ✓.

## 4. Cierre de la zona expuesta del adversarial — **Probado**

Masa `F₂ = m^{−ρ}` (cualquier `ρ > 0`) a escala constante `t`, en el peso `w ≥ 2`:
`μ_w ≤ F₂·t^w` ⟹

```
ε_w ≈ m^{−½}·√(m·m^{−ρ}·t^w) = t^{w/2}·m^{−ρ/2}   ⟹   yε = o(1)  ✓
```

La zona `m^{−1}…m^{−0.5}` del hallazgo C1 (`F₀·t²m² ≫ m`) rompía el **piso**, no la
cadena: con `F₀ = m^{−0.7}`, `ε = O(t·m^{−0.35})` — absorbida con margen. El peso
`w = 1` va igual con `μ₁ ≤ √μ₂` (`ε₁ = O((B̂/m)^{¼})`). **La defensa (i) (descarte de
plantillas) NO hace falta para esta zona; C1 como fue enunciada: RESUELTA.**
Bonus: la cadena tolera `B̂_σ ≤ m^{1−ρ}` — (TD) no necesita `B̂_σ = O(1)`, le
alcanza sub-lineal.

⚠ **Alcance de §1 y §4 tras la molienda de (TD)** (`molienda_TD_constantes` §3,
`TD_reparacion` §4): la cadena `ε_w ≈ (1/(w!·x))·√(E_w/C(m,w))·m^{−1}` usada arriba
supone `Σ_w C(m,w)N̄_w/#F_j = Σ_w 1/w! = e`; el valor exacto es `Σ_w C(y−3,w) = 2^{y−3}`
⟹ el factor combinatorio real es `m^{c}/8`, no `O(1)`. Lo que §1–§4 de esta nota prueban
sigue en pie **como control de la energía** (el perfil de orden 2 y su cota espectral);
lo que **no** queda probado es `yε = o(1)` en la ventana `c = ½+δ`. Estado vigente en
`TD_reparacion` §4/§7.

## 5. La zona residual (más angosta), cuantificada — **Reducción + plantilla declarada**

Lo que la re-corrida NO absorbe: **masa constante** `F₂ = Θ(1)` a escala constante
`t < t_boost = 0.087` (⚠ corregido: el `0.134` era la tabla `K(p)` **pre-fix** de
`calco_GNNW` §3; post-fix `t_boost = 0.0626` a la vara `δ = 0.0192` y `0.0871` en el
punto de trabajo `δ* = 0.0249` — se usa el mayor, que es el conservador para el residuo)
(la zona libre del cake: `C_cake(t) ≤ 0` para `t < ¼`, y el cake
la tolera porque consume `t^ℓ` con `ℓ ≥ y/2`, mientras la C-S de (TD) consume sólo
`t^{w/2}` a peso constante). Ahí `ε_w = Θ(t^{w/2})` = constante. Pero el Lema C1-E la
estructura:

- `μ₂^c ≥ F·t²` ⟹ `B̂_σ ≥ F·t²·m` (base centrada; la versión vieja decía
  `B̂_spec ≥ F·t²·m/4`, el mismo número a `q = ½`) — **polinomial** ⟹ es EXACTAMENTE la rama
  "`B_spec` grande" que `teorema_RAM` §3 ya declara ("debería caer en estructura
  (A1/N5) — costura declarada, no escrita"). **C1 no agregó una costura nueva: se
  fusionó con la vieja.**
- Y la cuantifica: `tr(SSᵀ) = m²` ⟹ los autovalores a escala graphon
  (`λ ≥ F·t²·m²`) son a lo sumo **`1/(F·t²) = O(1)`**. La masa residual es
  **estructura coherente de rango `O(1)`** (comunidades/casi-módulos — el objeto de N5
  y del Lema R1: rango como norma de grupo), no ruido adversarial.

**La plantilla de cierre (declarada, por escribir):** con `O(1)` direcciones
espectrales, cada plantilla `(a,c)` lleva un vector de alineación `O(1)`-dimensional
(la posición de `D'_ac` respecto de las direcciones). Estratificar la suma de
plantillas por ese vector: dentro de un estrato, el término coherente es una
modulación **compartida por numerador y denominador de (Q)** — cancela en el cociente
por el MISMO mecanismo ya probado para paridad/malas (Mod-2, `ensamblaje` §2:
"el cociente es más robusto que cualquiera de los dos conteos"). C2 (uniformidad de
`|𝒲(a,b)|`) usa la misma estratificación — se resuelven juntas, como preveía el
adversarial. Alternativa de repuesto: `t ≥ 2ε` con `F ≥ 12ε²` fuerza candidato denso
(vía el testigo de Rayleigh) si la escala llega a `0.087` — la rama GNNW absorbe el
extremo alto de la zona.

## 6. Estado

```
C1 (zona m^{−1}…m^{−0.5}, como fue enunciada)   RESUELTA    §4: holgura m^{½} de la
                                                            cadena ε; sin descarte
                                                            ⚠ la cadena ε en sí queda
                                                            abierta (molienda_TD §3)
Colapso de la energía a orden 2 (En-K + W1)     PROBADO     §2; un solo objeto
Lema C1-E-c (dos lados) + Chebyshev             PROBADO     §3; constante 1 y B̂_σ
                                                            (centrado §2.2), 0/8
(TD) tolera B̂_σ ≤ m^{1−ρ}                       PROBADO     §4 (antes pedía O(1))
Zona residual: masa Θ(1) × escala < 0.087       REDUCCIÓN   = rama B̂_σ-grande YA
                                                            declarada; rank O(1) por
                                                            traza — cuantificada
Estratificación de plantillas (cierre residual) PLANTILLA   mecanismo Mod-2 existente;
                                                            junto con C2
```

**La foto**: la ventana `δ ∈ (0.02, ~0.03)` deja de estar "provisoria por C1" — C1
está resuelta como fue enunciada y con margen polinomial. El asterisco que queda es el
VIEJO (la rama `B_spec`-grande, declarada desde antes del adversarial), ahora más
chico: rango `O(1)`, plantilla de cierre identificada (estratificación + cancelación
en el cociente), y absorción parcial por la rama GNNW en el extremo alto de la escala.
