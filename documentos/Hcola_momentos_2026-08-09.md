# H-cola, la redacción de momentos: dos simplificaciones, una corrección, y el bootstrap

**2026-08-09.** Redacción del Teorema H-cola (`Hw_cuantificada_2026-08-09.md` §2). La
pasada con cuantificadores encontró: dos **simplificaciones** que abaratan todo el
programa, y una **corrección** al esquema de anoche (no era plantilla pura — es un
bootstrap recursivo convergente). Como con S2 y el eslabón A1: la redacción es donde se
encuentran los errores; éste era de costo, no de verdad.
Etiquetas: **Probado / Esquema / Corrección**.

## 1. ★ Simplificación 1: `2^{−y} = m^{−c}` — las colas necesarias son POLINOMIALES

El esquema pedía `δ_w ≪ 2^{−y}` tratándolo como exponencial. Pero `2^y = m^c` con
`c < c* < 0.631`: **la unión sobre los `C(y,w) ≤ m^c` términos se gana con colas
polinomiales en `m`**. Chebyshev con el segundo momento —que está **probado** (el
colapso §1 de ayer)— ya da:

```
P( β_w > y²·√(E β_w²) ) ≤ y^{−4},   y   E β_w² ≤ poly·[1/m + (1−2ε₀)^w] .
```

Para el régimen `1/m` (que es donde viven los hosts reales — piso medido `√(2/πm)`):
`P(β > y²·m^{−1/2}·poly) ≤ E β²/(umbral)² ≾ m^{−1}·poly` contra `C(y,w) ≤ m^c`, `c < 1`:
**cierra con Chebyshev, sin momentos altos**, siempre que el término de correlación
`(1−2ε₀)^w` no domine — y para eso está la simplificación 2.

## 2. ★ Simplificación 2: el truco del lado grande (side-swap)

`e(c,T)` es simétrico en `(c,T)`. Para acotar `β_w` se condiciona **en el lado grande**
`R` (`|R| = w* = max(w, y−w) ≥ y/2`) y se promedia el chico `L` (`|L| = w° ≤ y/2`):

```
|β_w| ≤ E_R[ min(1, W1(β_{O_R}; w°)) ] ,      O_R = soporte de A·1_R .
```

El balance que se usa es siempre el del **nivel grande** `w* ≥ y/2`, donde el término de
correlación `(1−2ε₀)^{w*} ≤ (1−2ε₀)^{y/2} = m^{−cκ̃/2}` ya es una potencia negativa de
`m` (`κ̃ = log₂ 1/(1−2ε₀)`), y el exponente `w°` del lado chico sólo tiene que vencer a
`C(y,w) = C(y,w°)`. Los extremos son inmediatos:

- `w° ≤ O(1)`: `C(y,w°) = poly(y)` contra `E β_{O_R}^{pocas potencias}` — cierra con el
  segundo momento del nivel `w* ≈ y` (que es `1/m + m^{−cκ̃}` ≈ `1/m`). ✓
- `w° ≥ w₃` (constante): las potencias `β^{w°}` con `β_typ ≤ m^{−γ}` (γ = min(½, cκ̃/4))
  vencen a `m^{c}` apenas `w°·γ > c` — **constantes, no `y`**. ✓

## 3. ⚠ La corrección: el término de tuplas es un BOOTSTRAP, no una plantilla

En `E[(T−ET)^{2r}]`, los términos de tuplas distintas `J` pagan `W1(|D_J|; w*)`, y su
tamaño depende del balance **típico** de `|D_J| = wt(A·1_J)` para `|J| ≤ 2r` — que es
otra vez un objeto `β` (¡la jerarquía se llama a sí misma!). El esquema de anoche lo
etiquetó "plantilla estándar": **optimista, se corrige**. La estructura verdadera:

> **Bootstrap de niveles constantes.** Los momentos `2r` de `β` al nivel `w*` se acotan
> con el balance típico de tuplas de orden `≤ 2r` (constante), cuyo propio balance se
> acota con el colapso §1 (niveles 1–2) más una ronda anterior del mismo argumento.
> Cada ronda **gana potencias de `m^{−γ}`**, así que la recursión converge en
> `O(c/γ) = O(1)` rondas. Convergente, pero es una prueba inductiva real de varias
> páginas — no un calco.

Dos consecuencias buenas: (i) `B_spec` **no hace falta** para los términos apareados
(el bound crudo `|X| ≤ 2` alcanza contra colas polinomiales — se retira del enunciado,
queda sólo en S1); (ii) **(H̄) se debilita**: sólo hace falta a órdenes
`j ≤ 2r = O(1/(cκ̃))` — **constante, no `2y`** — y en su forma de fracción polinomial.
La hipótesis del programa se achicó de nuevo.

## 4. Estado de la redacción

```
Contabilidad corregida (colas polinomiales)     PROBADO    2^y = m^c; Chebyshev alcanza
Side-swap (condicionar el lado grande)          PROBADO    reduce todo al nivel w* ≥ y/2
Extremos w° = O(1) y w° ≥ w₃                    PROBADO    con el colapso §1 + Chebyshev
Régimen medio (bootstrap de momentos 2r)        ESQUEMA    recursión convergente en O(1)
                                                           rondas; inducción por escribir
(H̄) debilitada a orden constante                HIPÓTESIS  j ≤ O(1/cκ̃); medida ≈ 0 (j ≤ 6:
                                                           ya cubre el rango necesario ✓)
B_spec fuera de H-cola                           CORRECCIÓN queda sólo en S1/T2
```

**Lectura**: la redacción bajó el costo del cierre en tres frentes — colas polinomiales
en vez de exponenciales, hipótesis (H̄) a orden constante (el rango `j ≤ 6` **ya
medido** cubre lo que la prueba necesita para `c ≈ 0.55`, `ε₀ ≈ 0.3`), y un parámetro
menos en el enunciado. Lo que queda por escribir es UNA inducción de `O(1)` rondas
(el bootstrap del régimen medio) — acotada, con estructura clara, para la sesión
siguiente con la cabeza fresca. Y la lección de método se repitió: el "plantilla
estándar" de anoche no sobrevivió a la redacción — pero esta vez el error era de
precio, no de verdad.
