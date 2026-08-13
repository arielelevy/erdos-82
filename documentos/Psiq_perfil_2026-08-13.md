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

## 4. Límite declarado por adelantado

Los **minimizadores certificados** de la grilla viven en `m ≤ 48`, donde la curva da
`y = 0.52·log₂48 ≈ 2.9`. **No son testeables sobre la curva**, y a `y` chico el observable
no dice nada (el host puro mismo vale 1.91 en `y=6`). Se los reporta **descriptivos** a su
propio `m`, contra el `Ψ₃(y)` exacto del mismo `y`, y **no cuentan** para el criterio.
`spread` es el sustituto: host con estructura genuina y sin techo en `m`.
