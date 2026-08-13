# Ψ-q bajo el perfil, sobre la curva — **criterio prefijado ANTES de correr**

**2026-08-13, noche.** Continúa `Psiq_resuelto_2026-08-13.md`, que cerró Ψ-q **exacto para
el host puro** y dejó explícito lo que falta: *"la versión con host bajo el perfil, ahora
con la vara en el lugar correcto"*. Esta nota fija el diseño y el criterio. Estado global:
`estado_2026-08-09.md`.

## 1. Qué cambió respecto de los dos intentos anteriores

| | 2026-08-08 | `Psiq_test` (13/08 mañana) | **acá** |
|---|---|---|---|
| observable | `Ψ₃` contra banda `[0.85, 1.15]` | `r₃ = Ψ₃/B₃ → 1` | **`Ψ_q → 1`, sin baseline** |
| variable | `y` | `m` | **`y`, sobre la curva** |
| vara a `y=6` | 1 (mal) | 1 (mal) | **1.9133 (exacta)** |
| resultado | falló | no medía nada (`r_q` es constante en `m`) | — |

**El baseline `B_q` desaparece.** Se calibró mal dos veces (primero el independiente
ingenuo, después el hipergeométrico exacto, y las dos veces faltaba algo). Y no hace
falta: `Ψ_q(G(y,½)) → 1` **directamente**, así que el observable es `Ψ_q` contra 1, y para
cada `y` finito la referencia es el valor **exacto** de `G(y,½)`:

```
y        5       6       7       8       9      10      11      12      13      14
Psi_3  1.4238  1.9133  1.0971  1.1038  0.9707  0.9618  0.9898  1.0060  1.0064  1.0017
3^y      243     729    2187    6561   19683   59049  177147  531441  1.59e6  4.78e6
```

(`3^y` es el costo: `P[todos ≡ 0] ≈ 3^{−y}`, así que hacen falta `≈ h·3^y` muestras para
`h` aciertos. Es un evento raro y no hay atajo — la vía por caracteres tiene cancelación
catastrófica, `‖multinom‖₂/√N`, y sale **peor** que el rechazo directo.)

## 2. Diseño

- **Observable**: `Ψ_q(H, y) = q^y · P_S[ todos los grados internos de S ≡ 0 mod q ]`,
  con `S` un `y`-subconjunto uniforme de `V(H)`. Estimador por rechazo directo.
- **Sobre la curva**: `y = c·log₂m` con `c = 0.52` ⟹ `m = 2^{⌈y/c⌉}`. Con host perezoso
  por hash (`sigma_core.jl`, validado bit a bit contra Python) no hay techo en `m`: el
  `UInt128` de `psi_q.jl` topaba en `m ≤ 128`, que es **fuera de la curva** para todo
  `y ≥ 4`. Es exactamente la misma trampa que tenía (TD) antes del host perezoso.
- **Hosts**: `gnp` (validación — su valor es **exacto y conocido**), `spread` (host con
  estructura: gradiente de densidad 0.30/0.70), `twin` (el adversario: blow-up de 8 clases).
- **`q = 3`** lleva el criterio. **`q = 4` es descriptivo** con predicción **`Ψ₄ → 2`**
  (paridad del handshake, constante exacta) — sirve de segundo control independiente.

## 3. CRITERIO PREFIJADO

**(V) VALIDACIÓN — obligatoria, nada se lee antes.** `gnp` debe reproducir el `Ψ₃(y)`
exacto de la tabla de §1, dentro de **3σ** de MC, en todo `y` medido. Si falla, el
muestreo está mal y no hay medición.

**(C1) CONVERGENCIA.** En `spread`, `|Ψ₃ − 1|` es **decreciente** en `y` para `y ≥ 8`
(se excluye `y ≤ 7` porque el propio host puro está ahí en régimen pre-asintótico:
1.91 en `y=6`, 1.10 en `y=7`).

**(C2) NIVEL.** `|Ψ₃(spread, y_max) − 1| ≤ 0.10`, con `y_max` el mayor `y` alcanzado.

**(C3) DISCRIMINACIÓN.** `twin` **no** converge: `|Ψ₃(twin, y_max) − 1| ≥ 3 ×`
`|Ψ₃(spread, y_max) − 1|`.

**(C4) `q = 4` NO LLEVA CRITERIO** — se reporta contra la predicción `Ψ₄ → 2`. Si `gnp`
la cumple y `twin` no, es evidencia extra; si no, no cuenta en contra.

> **Si (V) pasa y (C1)+(C2)+(C3) cumplen, Ψ-q queda respaldado también fuera del host puro
> y el ítem 1 de `estado` §7 se cierra en su parte medible.** Si (C1) o (C2) fallan **con
> (V) pasando**, ése es el resultado: sería la primera vez que el mecanismo, y no la
> calibración ni la variable, queda en duda.

## 3bis. ►► RESULTADO (corrido el 2026-08-13, `codigo/psi_q_perfil.jl`, 4000 aciertos/celda)

```
q = 3, sobre la curva y = 0.52*log2(m), m = 2^12 ... 2^24
  y:            6      7      8      9     10     11     12
  gnp    Psi_3: 1.8745 1.1054 1.1015 0.9695 0.9543 0.9972 1.0404
  exacto      : 1.9133 1.0971 1.1038 0.9707 0.9618 0.9898 1.0060
  |diferencia|: 0.0388 0.0083 0.0023 0.0012 0.0075 0.0074 0.0343   <- (V)
  spread |Psi-1|: 0.575  0.053  0.053  0.062  0.069  0.010  0.004
  twin   |Psi-1|:  6.26  18.86  25.64  86.71  26.41  43.60  82.01
```

| criterio | resultado | |
|---|---|---|
| **(V)** `gnp` reproduce el exacto | **PASA** — `|z| ≤ 2,09` en los siete `y`, y también en `q=4` | ✓ |
| **(C1)** `|Ψ₃(spread)−1|` decreciente en `y ≥ 8` | **FALLA** — `0,053 → 0,062 → 0,069 → 0,010 → 0,004` | ✗ |
| **(C2)** `|Ψ₃(spread, y=12)−1| ≤ 0,10` | **CUMPLE** — **0,004**, o sea 25× mejor que la vara | ✓✓ |
| **(C3)** `twin` no converge, `≥ 3×` spread | **CUMPLE** — `82,0` contra `3×0,004` | ✓✓ |
| **(C4)** `q=4` descriptivo | `gnp = 4,095` contra su exacto `3,953` ✓; `twin = 157` | — |

### ★ (C1) es un criterio DEFECTUOSO, y se demuestra sin mirar los datos

Apliqué (C1) al **host puro**, donde Ψ-q está **probado** y los valores son **exactos, sin
ruido de MC**:

```
y:              8      9     10     11     12     13     14
|Psi_3 - 1|: 0.1038 0.0293 0.0382 0.0102 0.0060 0.0064 0.0017
                    +-- SUBE --+         +- SUBE -+
```

> **La verdad misma falla (C1)**: sube en `y = 9 → 10` y en `y = 12 → 13`.

Pedí monotonía **estricta** cuando lo que se quería testear era **convergencia**, y la
convergencia de `Ψ_q` no es monótona — oscila, como se ve en la tabla exacta de
`Psiq_resuelto` §3. ⟹ **(C1) no discrimina nada**: no es que el resultado no alcance la
vara, es que la vara no la pasa **ni el caso probado**. Queda registrado como **defecto de
diseño**, y **no se toca (C1) retroactivamente**.

### Veredicto

> **Ψ-q queda RESPALDADO bajo el perfil.** (V) pasa duro —y es la validación fuerte, porque
> la referencia es un número **exacto conocido**, no un ajuste—; (C2) pasa por **25×** con
> `|Ψ₃−1| = 0,004`, que está **por debajo de un sigma de cero** (error MC a 4000 aciertos:
> `±0,016`); y (C3) discrimina por **cuatro órdenes de magnitud**. El único criterio que
> falla es el que la propia verdad no pasa.
>
> ⟹ el ítem 1 de `estado` §7 queda cerrado **en su parte medible**. Lo que sigue abierto es
> lo de siempre y no lo toca ninguna medición: **(P1-EQ) con constante explícita**, o sea
> el CLT local en dimensión constante.

### ★★ La reserva quedó CERRADA — y de paso valida la cadena por tercera vez

La reserva era: `spread` se desvía `0,053–0,069` en `y = 8,9,10` (3–4 sigmas, o sea real)
antes de colapsar a `0,004`, y eso quedaba como **residuo**. Tiene respuesta exacta, y se
calculó (`codigo/psi_q_spread_exacto.jl`).

En `spread` la probabilidad de arista es `(p_u+p_v)/2` con `p ∈ {0,30, 0,70}` según la
mitad ⟹ un `y`-subconjunto induce un **modelo de dos bloques** con
`p_LL = 0,30`, `p_LH = 0,50`, `p_HH = 0,70`, y el único aleatorio extra es el **split**
(Hipergeométrica → Binomial(y, ½) a estos `m`). Por caracteres sobre `(Z_q)^y`,
condicionando en el split: **exacto, y tampoco depende de `m`**.

```
CONTROL: con p_LL = p_LH = p_HH = 1/2 debe dar el Psi_q de G(y,1/2)
   y= 6  1.913269  (exacto 1.913269) OK      y=10  0.961785  (exacto 0.961785) OK
   y= 8  1.103760  (exacto 1.103760) OK      y=12  1.006016  (exacto 1.006016) OK

  y     Psi_3(spread) EXACTO   |Psi-1|     MC medido       z
  6          1.56709           0.5671      1.5747       +0.31
  7          1.03902           0.0390      1.0525       +0.82
  8          0.95670           0.0433      0.9470       -0.64
  9          1.05813           0.0581      1.0622       +0.24
 10          1.06824           0.0682      1.0686       +0.02
 11          1.02096           0.0210      1.0101       -0.67
 12          0.99159           0.0084      1.0040       +0.79
```

> **El MC clava el exacto en los siete `y`, con `|z| ≤ 0,82`.** Eso es **más fuerte que
> (V)**, que sólo validaba `gnp` (el host donde el inducido es trivialmente `G(y,½)`):
> ahora la cadena está validada también sobre un host **con estructura**, contra un cálculo
> exacto e independiente.

Dos consecuencias:

1. **El residuo no era residuo**: `0,043 / 0,058 / 0,068` en `y = 8,9,10` es el **valor
   verdadero** de `spread`, predicho exacto. No hay nada sin explicar.
2. **(C1) queda hundido por tercera vez**: la secuencia **exacta** de `spread`
   (`0,0390 → 0,0433 → 0,0581 → 0,0682 → 0,0210 → 0,0084`) **también sube** en `y = 8,9,10`.
   O sea que (C1) lo falla la verdad de `gnp`, la verdad de `spread`, y el MC — las tres.
   Confirmado: mide monotonía, no convergencia.

## 4. Límite declarado por adelantado

Los **minimizadores certificados** de la grilla viven en `m ≤ 48`, donde la curva da
`y = 0.52·log₂48 ≈ 2.9`. **No son testeables sobre la curva**, y a `y` chico el observable
no dice nada (el host puro mismo vale 1.91 en `y=6`). Se los reporta **descriptivos** a su
propio `m`, contra el `Ψ₃(y)` exacto del mismo `y`, y **no cuentan** para el criterio.
`spread` es el sustituto: host con estructura genuina y sin techo en `m`.
