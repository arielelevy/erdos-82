# `δ*` estaba subvaluado 18 %, y el `λ` que ata no es 3,6 sino 2,56

**2026-08-13.** Dos correcciones a números que circulan por todo el repo (`CLAUDE.md`,
`MAPA.md`, `README.md`, `estado_2026-08-09` §0, `teorema_RAM` §0.16). Las dos salen de
**barrer algo que el repo autorizó por escrito y nunca barrió**. Etiquetas: **Calculado /
Corrección**. Estado global: `estado_2026-08-09.md`.

## 0. Cómo se llegó, para el registro

La pregunta fue *"¿se puede abrir `δ*` con una herramienta diagonal?"*. Para contestarla
hubo que mirar **dónde ata realmente la región `ℛ`**, y ahí aparecieron las dos cosas.
Antes se probó y **se descartó** una hipótesis propia: cubrir la franja de `t` chico con
otro mecanismo (criterio prefijado: *"si `δ*(t₀)` se queda debajo de ~0,035 para todo `t₀`
alcanzable, la ruta se descarta"*). Medido: `δ*` **idéntico** (0,02489) para todo
`t₀ ≤ 0,6`. **Ruta descartada** — el binding está arriba, no abajo.

## 1. ★★ `δ*` es una CURVA en `γ`, y su supremo es 0,0356 — **Calculado**

`Hcola_layercake` §3 dice textual:

> `γ = 1/8, r = 2: C > c + ½ (w₃ = ⌈8c⌉+1 ≈ 5–6)`
> `γ = 1/16, r = 2: C > c + ¼ (w₃ = ⌈16c⌉+1 ≈ 10)`
> **`γ → 0, r = 2: C > c + 4γ → c` (`w₃ = O(c/γ)` crece)**

y `perfil_capas` §5 lo repite: *"`γ` arbitrariamente chico pagando `w₃ = O(c/γ)`
constante"*. Pero **`δ*` sólo se evaluó en `γ ∈ {0,02, 0,01, 0,005}`**, y el par
`0,0249 / 0,0302` que circula son **dos elecciones arbitrarias** de esa curva.

```
gamma      delta*      vs vara GNNW 0,01929   w3 ~ c/gamma   binding (s,t)      lambda*
0,02      0,014172          0,73x  ✗              26         s=0,5 t=0,6225      2,56
0,01      0,024884          1,29x                 52         s=0,5 t=0,6225      2,56
0,005     0,030240          1,57x                106         s=0,5 t=0,6225      2,56
0,002     0,033454          1,73x                267         s=0,5 t=0,6225      2,56
0,001     0,034525          1,79x                535         s=0,5 t=0,6225      2,56
0,0005    0,035061          1,82x               1070         s=0,5 t=0,6225      2,56
0,0001    0,035489          1,84x               5355         s=0,5 t=0,6225      2,56
0  (lím)  0,035596        **1,85x**              inf         s=0,5 t=0,6225      2,56
```

> **`sup_γ δ* = 0,035596`, un +18 % sobre el mejor valor publicado internamente (0,03024),
> y +43 % sobre el que usa el break-even (0,02489).** El margen sobre el piso GNNW pasa de
> **1,29–1,57×** a **1,85×**.

**Controles (todos pasados):**
- `conjunta.jl gamma` corre los controles obligatorios del propio módulo:
  `K(0,614) = 0,557317` **exacto** contra numpy, y `δ*(0,01) = 0,024884`,
  `δ*(0,005) = 0,030240` contra los publicados `0,02489 / 0,03024`.
- **Dos implementaciones independientes** (el `conjunta.jl` validado del proyecto y una
  reimplementación en Python) coinciden a 6 decimales en las cuatro `γ`.
- **Grilla: `spread = 0,0` exacto** entre `ns/nt` = 400/2000, 800/4000 y 1200/6000; y en
  Python entre 200/1200, 400/2000 y 600/3000.
- **El binding no se mueve**: `s = 0,500`, `t = 0,6225` en las nueve filas ⟹ no es
  artefacto de que el peor punto salte.

⚠ **El precio, dicho completo.** `w₃` entra en `Hcola_layercake` §2(iv) como
`C(y,w) ≤ y^{w₃} = polylog`, y en el `min` de §2(v) como `w₃/16 − c`, que **mejora** al
crecer `w₃`. Ningún término se degrada. Lo que sí crece es el `m₀` a partir del cual
`(c log₂m)^{w₃} < m^{δ}`: con `w₃ = 535` eso pide `log m ≳ 1,5·10⁴ · log log m`. Es
finito y el teorema es asintótico, pero **el repo ya había aceptado `w₃ ≈ 52–106`** con
`γ = 0,01/0,005`, así que esto no cambia de naturaleza, sólo de magnitud.

⚠ **Trampa de símbolos, para que no se repita.** En `δ = min(2γ₀, ½, C−c−½, w₃/16−c, 3/2−c)`
de §2(v), el **`γ₀ = c·κ̃/4` es el GAP DE GEMELOS** (sale de `ε₀`), **no** la `γ` de la
torta. Leerlo como el mismo símbolo hace creer que `δ ≤ 2γ` y que bajar `γ` mata `δ` —
exactamente al revés de lo que pasa.

## 2. ★★ El `λ` que ata es **2,56**, no 3,60 — **Corrección**

`CLAUDE.md` (y `MAPA` §4undecies, `estado` §0) dicen:

> *"El binding queda clavado en el borde de la zona libre (`p = 0,6125`) y ahí el `λ` que
> ata la región `ℛ` es **3,60** ⟹ todo cuelga de `R(k, 3,6k) ≤ 9,304^k`."*

**Son dos objetos distintos y quedaron mezclados:**

| | `p` | `t` | `λ*` | base pedida |
|---|---|---|---|---|
| **binding de la conjunta** (lo que fija `δ*` HOY) | **0,8112** | **0,6225** | **2,56** | **7,106** |
| borde de la zona libre (donde SATURA la mejora) | 0,6125 | 0,225 | 3,60 | 9,43 |

El `t ≈ 0,624` del binding ya estaba escrito en `perfil_capas` §5 y en `teorema_RAM`
("binding `t = 0,624`"): lo que se coló es que `p = 0,6125` es el **borde de la zona
libre**, y el `λ = 3,60` se calculó **ahí**. El estudio de techo (`techo_Kp_v2.py`)
preguntaba *"si `K(p)` mejorara, ¿hasta dónde sube `δ*`?"*, y su respuesta —la mejora se
satura cuando el binding migra al borde— es correcta **como techo**, no como la cota de la
que cuelga el valor actual.

⟹ **Lo que hay que pedirle a la literatura es `R(k, 2,56k) ≤ 7,106^k`**, no
`R(k, 3,6k) ≤ 9,304^k`. Es un `λ` **más cerca de la diagonal**, que es donde el book
algorithm de CGMS/GNNW es más fuerte.

> **★ La mitad "es el techo" quedó VERIFICADA, no deducida** (`conjunta.jl techo`,
> `resultados_funsearch/conjunta_techo.log`). Permitiendo que `K(p)` mejore sólo desde `p₀`
> (con `θ = 1`, o sea empujándola hasta 1):
>
> ```
> p0     d*(theta=1)   binding p
> 0.70     0.03141       0.70      <- sigue al BORDE ARTIFICIAL p0
> 0.65     0.04199       0.65         idem
> 0.62     0.05345       0.62         idem
> 0.60     0.07199       0.6135    <- SE DESPEGA y se clava
> 0.58     0.09298       0.614
> 0.55     0.12072       0.6143
> ```
>
> Mientras `p₀ ≥ 0,62` el binding **sigue a `p₀`** — que es exactamente el artefacto
> registrado como autocorrección (el "+26 % de saturación" del primer estudio, con
> `p₀ = 0,70` fijo). Apenas `p₀` baja de ~0,61, **se despega y se clava en
> `p ≈ 0,6135–0,6143`**. Y ese valor no es casual: el borde de la zona libre es
> `t_free = 2^{−2−8γ/c}`, que con `γ = 0,01` y `c = ½ + 0,072` da **`p = 0,6134`** — clava.
>
> ⟹ **`p = 0,6125` con `λ = 3,60` es, medido, el punto donde SATURA la mejora**, y por eso
> `R(k, 3,6k) ≤ 9,304^k` es el **techo** y no la restricción activa de hoy.

## 3. La diagonal NO abre esto — **Calculado, cerrado**

Holgura de cada `λ` sobre el mínimo, en los dos puntos:

```
                     lam:   1,0     1,5     2,0     2,5     3,0     3,6     4,0     5,0
binding (p=0,8112)         +17,9%  +4,42%  +0,82%  +0,01%  +0,25%  +1,07%  +1,76%  +3,59%
borde zona libre (0,6125)  +35,9%  +12,2%  +4,55%  +1,54%  +0,36%   0,00%  +0,09%  +0,82%
```

- **`λ = 1` tiene +17,9 % de holgura** en el binding, y `λ_bind(p)` **nunca baja de ~2,16**
  para ningún punto de operación (`p` de 0,505 a 0,97 da `λ_bind` de 4,58 a 2,16). Esta
  arquitectura vive **estructuralmente off-diagonal**. Ninguna mejora de `R(k,k)` la toca.
  Peor: mejorar la diagonal **sube el piso heredado** `1/log₂B`, o sea juega en contra.
- **El mínimo es PLANO**: `λ = 2,5` y `λ = 3,0` están a 0,01 % y 0,25 %. ⟹ la restricción
  **no es una cota puntual, es una ENVOLVENTE sobre `λ ∈ [2, 3]`**: mejorar un solo `λ` no
  compra nada porque el vecino toma el relevo. Para ganar 1 % en `ymax` hay que mejorar
  `h(λ)` un ~2,6 % **en toda la banda**. ⚠ **Esto endurece el cierre**: "cuelga de UNA
  cota" es optimista.

## 4. Qué cambia, y qué no

**Cambia**: `δ ∈ (0,02, ~0,03)` pasa a `δ ∈ (0,02, ~0,0356)`; el margen sobre el piso
heredado pasa de 1,57× a **1,85×**; y el break-even (calculado con `γ = 0,01`, el `δ*` más
bajo) se corre **hacia afuera** ⟹ **más vida útil** (`robustez_gamma.jl`).

**No cambia**: la conjunta sigue **cerrada sin margen interno** — las tres rutas
(`ℓ/y`, `K(p)` alto, lado azul) siguen con veredicto, el binding sigue en `s = ½`
(peso binomial máximo y nivel de cake mínimo picando juntos) y el cuello sigue siendo
**externo**. Lo que cambió es **cuál** es el pedido externo y **cuánto** vale hoy el
teorema, no que deje de depender de Ramsey.
