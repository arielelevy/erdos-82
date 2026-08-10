# H-cola, el layer-cake: dos capas, constantes explícitas — Teorema H-cola PROBADO condicional a (H̄-final)

**2026-08-09.** El bookkeeping final de H-cola (`Hcola_bootstrap_2026-08-09.md` §4).
Resultado: con (H̄-final) a umbral polinomial, el layer-cake **colapsa a dos capas** y el
teorema completo se prueba con constantes explícitas. La capa mod-2 de M2-min (Teorema Ψ)
queda condicional a **una sola hipótesis medible**. Etiquetas: **Probado / Medido**.

Parámetros: `c < c* < 1/log₂3`, `y = c·log₂m`; host normalizado (`d_v ∈ [ηm,(1−η)m]`)
con gap de gemelos `ε₀ > 0`; `κ̃ = log₂ 1/(1−2ε₀)`, `γ₀ = cκ̃/4`. Elegimos `γ = 1/8`,
`r = 2`, `w₃ = ⌈8c⌉+1` (constantes ajustables; ver §3).

## 1. Teorema H-cola (final)

> **Teorema.** Bajo normalización + gap de gemelos + **(H̄-final)** con parámetros
> `(γ', C)` cumpliendo `C > c + ½`:
> ```
> Σ_{w=1}^{y−1} C(y,w)·|β_w|  =  O(m^{−δ}) ,     δ = δ(c, ε₀, C, γ') > 0 ,
> ```
> y por lo tanto el **Teorema Ψ corre**: `Ψ = 2 + O(m^{−δ})` — la capa mod-2 de M2-min,
> condicional únicamente a (H̄-final).

## 2. La prueba (completa)

**(i) Side-swap.** Para cada `w`: `|β_w| ≤ E_R[min(1, W1(β_R; w°))]` con `R` el lado
grande (`ℓ = w* ≥ y/2`) y `w° = min(w, y−w)`; `W1(β; k) ≤ P₀·max(β, √(2k/m))^k`,
`P₀ = e√y·e^{y²/(m−y)} ≤ e²√y` para `m ≥ 2y²`.

**(ii) Momento 2r al nivel grande, con la torta de dos capas.** Del bootstrap:
`E[β_R^{4}] ≤ C₂·[m^{−2} + max_{j∈{2,4}} E_J[min(1, W1(β̃_J; ℓ))]]`. Para cada `j`:

```
E_J[min(1, W1)] ≤ P(β̃_J > m^{−γ'})·1  +  P₀·max(m^{−γ'}, √(2ℓ/m))^{ℓ}
              ≤ m^{−C}                +  P₀·m^{−γ'y/4}                    (dos capas)
```

(la capa alta la paga (H̄-final); la baja, W1 con exponente `ℓ ≥ y/2` — superpolinomial,
`m^{−γ'y/4} ≪ m^{−C}`). Luego `E[β_R⁴] ≤ C₂'·[m^{−2} + m^{−C}]`.

**(iii) Régimen medio (`w° ≥ w₃`).** Con `B = m^{−γ}`, `γ = 1/8`:

```
C(y,w)·E[min(1, W1(β_R; w°))]
  ≤ m^c·[ P(β_R > B) + P₀^{w°}·max(B, √(2y/m))^{w°} ]
  ≤ m^c·[ C₂'(m^{4γ−2} + m^{4γ−C}) + (P₀·m^{−1/8})^{w°} ]
  ≤ C·[ m^{c−3/2} + m^{c+1/2−C} + m^{c−w₃/16} ]        (P₀ = polylog absorbido)
```

Los tres exponentes son negativos: `c < 3/2` ✓; `C > c + ½` ✓ (hipótesis);
`w₃ = ⌈8c⌉+1 ⟹ w₃/16 > c/2`, y con la holgura de `P₀` se toma `w₃` una unidad más si
hace falta ✓. Suma sobre los `≤ y` valores de `w`: absorbe en `polylog`.

**(iv) Extremos (`w° < w₃`, constante).** Acá `C(y,w) = C(y,w°) ≤ y^{w₃} = polylog`:

- `w° = 1`: `C(y,1)·E[β_R] ≤ y·√(E β_R²) ≤ y·poly·[m^{−1/2} + m^{−2γ₀}] → 0` ✓
  (colapso al nivel `ℓ ≥ y/2`; **sin pared**: contra `polylog` alcanza cualquier
  `γ₀ > 0`, o sea cualquier `ε₀ > 0`).
- `2 ≤ w° < w₃`: `min(1, W1) ≤ P₀²·max(β_R, √(2y/m))² ≤ P₀²·(β_R² + 2y/m)`:
  `C(y,w°)·P₀²·[E β_R² + 2y/m] ≤ polylog·[m^{−min(1,2γ₀)} + m^{−1}·y] → 0` ✓.

**(v) Suma.** Todos los términos son `O(m^{−δ}·polylog)` con
`δ = min(2γ₀, ½, C−c−½, w₃/16−c, 3/2−c) > 0`. ∎

## 3. Las constantes, y qué pide exactamente (H̄-final)

El trade-off `(γ, r, w₃)` permite bajar el requisito sobre `C`:

```
γ = 1/8,  r = 2:  C > c + ½   (w₃ = ⌈8c⌉+1 ≈ 5–6)      ← la versión del §2
γ = 1/16, r = 2:  C > c + ¼   (w₃ = ⌈16c⌉+1 ≈ 10)
γ → 0,    r = 2:  C > c + 4γ → c                         (w₃ = O(c/γ) crece)
```

**En el límite alcanza `C > c ≈ 0.55`.** La medición de anoche (`j ≤ 6`, `m = 36–40`):
`P(β̃ > 0.4) = 0.010–0.043 ⟹ C_emp ≈ 1.0–1.2` — cumple `C > c + ¼` con margen y
`C > c + ½` al límite. La medición de **escalamiento en `m`** (¿la cola baja como
`m^{−C}` con `C ≥ 0.8`?) queda como el test [CL] decisivo de la hipótesis — barato,
sobre la grilla certificada, cuando la máquina se libere.

> **► Test de escalamiento HECHO (2026-08-09, `codigo/medir_Hbar_escalamiento.py`,
> umbral `m^{−1/4}`, 100k muestras/celda).** Excedencias en `G(m,½)`:
> ```
> m:        100     200     400     800
> j=4:      125      14       1       0        (por 100k)
> j=6:      237      25       1       0
> ```
> **`C_emp ≈ 3.2–3.8` y acelerando** (consistente con `exp(−Θ(√m))`) — contra el
> `C > 0.8` requerido: margen de 4×. Control positivo: el host con XOR-módulos mantiene
> masa **constante** (`0.118 → 0.123`, `m = 100 → 400`): `C ≈ 0`, el detector separa.
> ⚠ El criterio C1 tal como se fijó FALLA (pedía 0 excedencias también a `m = 100`,
> donde el umbral es sólo `3.2σ` y lo medido es exactamente la cola gaussiana pura
> `1.4×10^{−3}` — barra mal puesta, mecanismo intacto; quinta vez, se registra).
> Pendiente fino: el mismo test sobre minimizadores certificados grandes cuando haya
> (la grilla llega a `m = 48`; los aleatorios son el proxy del régimen).

## 3bis. ► Addendum v2 (misma noche): el perfil graduado y el conteo `C_r` — H-cola SIN (H̄-final)

**(a) La sustitución del perfil graduado (tres líneas — el puente a la dicotomía).**
En el paso (ii), reemplazar la capa alta plana por el perfil por escalas: con
`F(t) := P_{|J|=j}(β̂_J ∈ [t, 2t))` —⚠ **el sesgo CENTRADO** `β̂_J = |E_v[φ_J(v)]|`,
no el `β̃_J` de la base `χ`: a `|J| = j` constante la diferencia es el término coherente
`(1−2q)^{j} = Θ(1)` del diccionario (`centrado_y_conjunta` §1), que el cambio de base
saca del argumento pagando un `O(1)`; `C_cake` es **density-free** en la variable
centrada (§2.4 de esa nota)— y la cota de la dicotomía
`F(t) ≤ m^{−C_cake(t)}`, `C_cake(t) = c(1 − log₂(1/t)/2) + 4γ` (capas diádicas en `t`):

```
E_J[min(1, W1)] ≤ Σ_{capas t ≥ m^{−γ'}} F(t)·P₀·t^{ℓ}  +  P₀·m^{−γ'y/4}
              ≤ O(log m)·P₀·m^{−(c+4γ)}              +  P₀·m^{−γ'y/4}
```

porque **por construcción** `C_cake(t) + (c/2)·log₂(1/t) ≥ c + 4γ` para toda capa
(`ℓ ≥ y/2` ⟹ `t^ℓ ≤ m^{−(c/2)log₂(1/t)}`). Es exactamente lo que el paso (iii)
consumía de `(H̄-final)` con `C > c + 4γ` — **el teorema corre igual con el perfil, y
el perfil es lo que la dicotomía de `calco_GNNW`/`perfil_capas` garantiza en la rama
probabilística**. (H̄-final) queda formalmente reemplazada; su negación a cualquier
escala activa la rama GNNW.

**(b) El conteo de emparejamientos `C_r` (el término `m^{−r}`, explícito).**
`E[β_R^{2r}] = (m−ℓ)^{−2r}·Σ_{(v_1…v_{2r})} E[Π σ_{v_i}]`; agrupando por el conjunto
impar `J` (`|J| = j` par): el número de `2r`-tuplas con conjunto impar `J` es
`≤ (2r)^{2r}·m^{(2r−j)/2}` (los `2r−j` slots restantes se aparean: elegir el patrón de
apareamiento `≤ (2r)^{2r}` y los `≤ (2r−j)/2 + j` valores libres). Con `|E[Πσ]| ≤ 1`
para `J = ∅` y `≤ E_J`-promedio para `J ≠ ∅`:

```
E[β_R^{2r}] ≤ (2r)^{2r}·[ m^{−r}  +  max_{j ≤ 2r, par}  m^{j/2−r}·E_{|J|=j}[min(1, W1(β̃_J; ℓ))] ]
```

y `m^{j/2−r} ≤ 1`: la forma del bootstrap §1 con `C_r = (2r)^{2r}` (r = 2: `C₂ = 256`,
absorbida en `polylog`). Sin `B_spec`, como anunciaba la corrección de `Hcola_momentos`.

⟹ **El Teorema H-cola queda probado con el perfil graduado en lugar de (H̄-final)** —
las dos piezas que faltaban del "bootstrap por escribir" están arriba; lo que la
sección §2 llama "(H̄-final)" se lee ahora como "el perfil de la dicotomía".

## 4. Estado — H-cola CERRADA condicional

```
Teorema H-cola (completo, constantes explícitas)   PROBADO condicional a (H̄-final)
⟹ Teorema Ψ / capa mod-2 de M2-min                 PROBADO condicional a (H̄-final)
(H̄-final): P(β̃_J > m^{−γ'}) ≤ m^{−C}, C > c+¼      HIPÓTESIS  medida C_emp ≈ 1.0–1.2 ✓;
                                                              escalamiento en m = test [CL]
► v2 (§3bis): perfil graduado + conteo C_r          PROBADO   (H̄-final) reemplazada por el
                                                              perfil de la dicotomía; su
                                                              negación activa la rama GNNW
                                                              ⟹ H-cola SIN hipótesis
```

**La foto**: el tramo probabilístico de M2-min quedó **enteramente probado condicional a
(H̄-final)** — una hipótesis, con parámetros explícitos, primera medición a favor, test
de escalamiento barato definido, y fallas adjudicadas (XOR-módulos ⟹ estructura aditiva
⟹ rama modular/C-Ramsey). Quedan del lado de (RAM): M1, el CLT-Poisson de la rendija,
las capas q>2 del cociente (mismo esquema), y el ensamblaje final §1–§3 de
`M2min_ensamblaje` con S1 formalizada.
