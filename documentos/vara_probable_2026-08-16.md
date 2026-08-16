# ¿La vara se puede probar? — ⚠ §1 RETIRADA (ver corrección); §2 en pie: el margen de T1 no era 2,8 %

> ⚠⚠ **§1 de esta nota está RETIRADA el mismo día** — ver
> `vara_probable_CORRECCION_2026-08-16.md`. La reducción por layer-cake que cito abajo es
> de `TD_cierre` (09/08) y **el repo la retiró el 13/08**: la DFT hasta `k = 80` mostró que
> la tasa por vértice **→ 1** y cruza `0,947` en `k ≈ 80`, así que la "zona libre" se vacía.
> La ruta viva es **agregada** (género P1-frac: barra constante, margen creciente en `k`).
> **§2 —la dependencia en `δ` y los márgenes— NO está afectada y sigue valiendo.**

**2026-08-16 (noche).** Dos cosas, y la segunda es una corrección. Estado global:
`estado_2026-08-09.md`. Verificación: `codigo/vara_por_delta.py`.

---

## 1. Sí: la vara ya está reducida a dos condiciones, y una es gratis

La vara no es una afirmación empírica sin estructura. `TD_cierre` §§294–313 la reduce, **por
definición y con álgebra exacta**, a un problema de cola. El objeto es

```
Λ_w = E_{ν_w}[ ϱ^{2(k−w)} ] ,        Σ = Σ_w C(k,w)·√Λ_w
```

y partiendo `ϱ ∈ [0,1]` en capas diádicas con `q_w(u) := ν_w(ϱ ≥ u)`:

```
Σ  ≤  (1+ϱ₀)^k  +  Σ_{capas u ≥ ϱ₀} √(q_w(u))·(1+u)^k · O(log m)
```

⟹ **dos condiciones y ninguna más:**

> **(a) Zona libre — SIN hipótesis.** `ϱ₀ ≤ 2^{1−δ/c} − 1`. Todas las capas por debajo de
> `ϱ₀` **se pagan solas**: sale de la potencia `u^{k−w}`, no hay nada que probar.
>
> **(b) Zona alta — la única demanda.** Para `u ∈ (ϱ₀, 1]`:
> `q_w(u) ≤ m^{−C_TD(u)}` con `C_TD(u) = 2δ + 2c·log₂((1+u)/2)`, `C_TD(ϱ₀) = 0` y
> **`C_TD(1) = 2δ ≈ 0,04`**.

**Y el propio documento observa lo que importa**: esa demanda, `2δ ≈ 0,04`, es **la más
barata de todo el programa** — comparar con `C_cake`, que pide `c + 4γ ≈ 0,56`, catorce
veces más.

**Lo que está probado del lado (b)**: en el host **puro**, por cómputo exacto hasta `k = 8`,
la tasa converge a `≈ 0,68` contra el `0,947` que la zona libre permite —**margen 28 %**— y
el ratio decae **geométrico** (cocientes `×0,739`, `×0,708`). El escenario malo
(`ratio → const`, cruce en `k ≈ 38`) queda **refutado por cómputo exacto** en ese rango.

⟹ **Lo que falta no es una idea: es la cota de cola (b) para el host general**, con un
exponente de `0,04`. Es el ítem más barato que queda en el programa, y tiene una prueba
completa en el caso puro que sirve de plantilla.

## 2. ⚠ Corrección: **la vara depende de `δ`**, y el margen de T1 es `0,79 %`, no `2,8 %`

La vara **no es el número fijo `1,94739`**. La condición es `Σ^{1/k} ≤ 2^{1−δ/c}` con
`c = ½+δ`, así que **cada `δ` tiene su vara**, y a mayor `δ` la vara es **más exigente**:

```
   δ            quién lo pide          vara = 2^{1−δ/c}
0,0202    la vara que el repo cita           1,94689
0,0224    T2 (δ′)                            1,94143
0,0356    T1 (δ*)                            1,90995
```

**El `1,94739` que se viene citando es la vara de `δ = 0,0202`** — un `δ` que **no alcanza
para ninguno de los dos teoremas**. Con la vara que cada uno necesita:

```
                      medido    vs vara de T2    vs vara de T1
S2 certificado         1,895            2,45 %           0,79 %
S1                     1,880            3,27 %           1,59 %
puntual peor (k=4)     1,724           12,61 %          10,79 %
```

⟹ **los dos teoremas PASAN** (`1,895 < 1,90995 < 1,94143`), pero **el margen de T1 es
`0,79 %`, no `2,8 %`** — tres veces y media más chico que lo que se venía escribiendo. El de
T2 es `2,45 %`, cercano al citado.

**Y la lectura tranquilizadora, que es la misma cuenta en las unidades correctas.** `Σ` entra
por un **logaritmo**, así que un margen chico en `Σ` es uno grande en `δ`, que es lo que el
teorema realmente pide:

```
medido                 δ que soporta    vs δ* = 0,0356
S2 certificado 1,895          0,0422            1,18×
S1             1,880          0,0490            1,38×
puntual peor   1,724          0,1363            3,83×
```

**Las dos lecturas son el mismo hecho** y hay que dar las dos, porque `0,79 %` suena fatal y
`1,18×` suena cómodo, y ninguna de las dos sola es una descripción fiel.

## 3. Qué hacer con esto

```
citar la vara       ⚠ NUNCA como "1,947" a secas: decir de qué δ es.
                      T1 pide 1,90995 · T2 pide 1,94143
citar el margen     dar las DOS unidades: 0,79 % en Σ y 1,18× en δ (T1)
                                          2,45 % en Σ y 1,88× en δ (T2)
resolver las celdas ⟹ el peor pasa a 1,724 y los márgenes saltan a 10,8 % / 3,83×.
                      Es la corrida que está en la VM, y ahora se ve por qué importa:
                      con el margen de T1 en 0,79 %, dejar de reemplazar Λ:=1 no es
                      cosmética.
probar la vara      atacar (b): q_w(u) ≤ m^{−2δ} en el host general.
                      Plantilla: la prueba exacta del host puro (k ≤ 8, tasa → 0,68).
```
