# Encargo 63 · `many_regular`: el exponente 27

24/12/2026. Un agente (Opus 5.6), sin subagentes. **Sin gate.** Hubo dos sesiones: la primera se cortó por el
límite de uso de la cuenta y esta la continúa.
Fuente: `~/howe82/Conjectures/Erdos/P82/` (existe; sólo lectura; nada editado ni recompilado). Todo lo que sigue es
lectura del Lean más álgebra en papel. No hay cómputo ni Lean propio. Uso como base `39_recorte_pattern_uniform.md`
(Lean compilado, sin gate), que ya trata `senders` y menciona el 27 de pasada.

## Respuesta corta

1. **El 27 no es una constante de `many_regular`.** Es el exponente de una sola escala, `S(L) = (log L)^27`. Esa
   escala es a la vez el radio interior `R = 64·S` y el umbral «lejano» `γ = exp(−S)`, y aparece en 13 lugares que
   tienen que moverse juntos (§1).
2. **De dónde sale (leído):** `27 = 24 + 1 + 2`. El 24 cancela el de `senders`. El 1 es el `log L` que cuesta el
   factor `(5√senders)^k ≤ exp(4A·L·log L)` de `mid_uniform`. El 2 absorbe la constante (`log²L ≥ 2C`).
   **El 24** es el techo de `moment_ratio`, `24 = 2·8 + 8`, con `width = L/log⁸L` (lo dice 39 §1; lo recoté).
3. **¿Se puede mover? Sí: el 27 se puede subir.** Las cotas superiores de `S` son todas de la forma
   `S ≤ c·L/polylog`, con `c` de altura 2. Por eso `S = (log L)^p` con `p` fijo y grande no rompe nada y sólo agrega
   umbrales de altura 3 en `n`. **Bajarlo** sólo admite quitar uno de los dos `log` de sobra (26). Más abajo hay que
   subir `senders`, y eso empeora `pattern_uniform`.
4. **Subirlo abre margen, pero no cambia la altura (PARCIAL; la obstrucción es de 39).**
   - Entre las dos condiciones del encargo, el margen es `S ≥ 200·C·(u+1)·log²L/δ`.
   - Al subir el 27, `senders` puede bajar hasta el piso de `count_tolerance`, `≈ A·L/log⁴⁰L`, que depende del 80 de
     `tol` y no del 27.
   - Ahí `pattern_uniform` pasa de `log²³L ≥ 400(u+1)/δ` a `log^{39}L ≳ (u+1)/δ`. Cambia la raíz y el nivel sigue en
     `exp₄` (con 02 + 03).
   - Además `tilt_window` se mueve al revés (raíz `80 − q`). El mejor reparto es `q = 40`, con raíces 39 y 40.
5. **Después de 40 la pregunta pierde peso.** `Prior40` vuelve polinomial a `1/δ`, y con eso `pattern_uniform` baja
   de nivel sin tocar ni el 27 ni el 24 (informe 40, Lean, sin gate).

## 1. Dónde vive el 27 (todo leído en esta sesión o en la anterior)

| Lugar | Qué dice | Papel de `S = (log L)^27` |
|---|---|---|
| Part008:1947–1961 `many_regular C` | `senders ≤ n+3 ⇒ C·L·log L ≤ n·S` | piso de `n·S` |
| Part008:1985–2009 `near_uniform` | `R ≥ 64S`, `n ≤ senders` | usa sólo `S ≥ log L` (l. 2009) |
| Part008:2012–2040 `mid_uniform` | `γ = exp(−S)`, `R ≥ 64S`; `mid_bound` con `S` | piso de `n·S` (dos llamadas a `many_regular`) |
| Part008:2046–2051 `integrated_uniform` | mismos `R`, `γ` | pasa de largo |
| Part009:637, 653 `Total`, `total_uniform` | `R ≥ 64S`, `γ = exp(−S)` | pasa de largo |
| Part009:1756 `innerRadius := 64·S` | | definición |
| Part009:1775–1789 `gap_window` | `130S ≤ δL`, `64S ≤ σ_w·L`, `20(64S+1) ≤ cutoff/2` | techos: `S ≤ c·L/polylog` |
| Part012:782, 795, 1073 `FarCost`, `farChecks`, `far_global_cost` | `farBad` con umbral `exp(−S)/2` | |
| Part012:961 `budget` | `S + 1 ≤ σ_f·L` | techo; `S` entra sólo por `far_grid` (`hS`) |
| Part012:1440, Part013:951, Part010:1409 | `‖regular‖ ≤ exp(−S)`: lo que entrega `suite_far` y consume `hfar` | identidad: el `γ` de `mid_uniform` |

- **Por qué hay un solo parámetro.** `suite_far` (Part013:951) entrega `‖regular‖ ≤ exp(−(log L)^27)`, que viene del
  umbral `exp(−S)/2` de `farChecks`. `suite_estimate` (Part010:1409) lo consume como `hfar`, y es el `γ` de
  `radiusY` en `Total`/`mid_uniform`. Cambiar el 27 en un solo lugar rompe esa cadena; hay que cambiarlo en los 13.
- **`mid_uniform` en detalle** (Part008:2018–2040):
  - `mid_bound` (Part008:1301) pide `4(1 + D·L + δL/50) ≤ n·S`. Esa condición la da `many_regular(4 + 4D + δ)`.
  - Después hay que pagar `(5√senders)^k ≤ exp(2k·log L) ≤ exp(4A·L·log L)` contra `exp(−n·S/4)`. Eso lo da
    `many_regular(δ + 16A)`.
  - De ahí sale el `log L` de la cota `C·L·log L`, y es necesario. El factor sale de `5√senders ≤ L²`: aunque
    `senders` sea más chico, sigue siendo `≥ L^{1/2}`, así que el `log L` se mantiene.
- **Holgura del 27** (Part008:1951–1960): de `log_power_large 2 … (2C)` se obtiene `log²L ≥ 2C`, y
  `raw L 24 · log²⁷L / 2 = L·log³L/2 ≥ C·L·log L`. Con 26 basta `log L ≥ 2C`. Con 25 la cuenta ya no cierra
  sin subir la constante de `senders`.

## 2. La ventana entre las dos condiciones

Sea `s = senders L` y `C ≥ 16A`.

- `many_regular`, en sus dos llamadas: `s·S ≳ C·L·log L`, salvo un `+3` en `n` (l. 1952).
- `pattern_uniform`, vía `sender_log_small` con `C' = u+1` y `ε = δ/200` (Part008:945–958, 1339–1352):
  `s·(u+1)·log L ≤ δL/200`.

**PROBADO (álgebra de dos líneas).** Si las dos valen en un mismo `L > 1`, entonces
`S ≥ 200·C·(u+1)·log²L/δ`. Prueba: se multiplica la segunda por `S` y se usa la primera. Para `S = log²⁷L` y
`C = 16A` es la (O1) de 39, que está compilada: `log²⁵L ≥ 3200·A(u+1)/δ`.

**Consecuencia.** Con `S = (log L)^p` el umbral es `log^{p−2}L ≳ C(u+1)/δ`. Para todo `p` fijo eso queda en
`exp₂` de una cantidad de altura 2 (`(u+1)/δ`, con 02 + 03), o sea en `exp₄` en `n`. **Subir el 27 sólo cambia la
raíz.**

**¿Y con `S` superpolilogarítmica?** Por ejemplo `S = L/exp(√log L)`, que cumple los techos de §1 para
`log L ≥ O(log²(1/δ))`, o sea en altura 3:
- (O1) deja de obstruir.
- Pero `s` no puede bajar de `√(k·(1 + tol)) ≳ A·L/(log(AL))^{40}` (`count_tolerance`, Part003:1028–1045, usado
  en `budget_strict`).
- Con eso, `pattern_uniform` exige `log^{39}L ≳ A(u+1)/δ`. Es la (O3) de 39, compilada en `_gate39/Obst39.lean`.
  **No la recompilé.**
- Esa cota no depende ni del 27 ni del 24, sólo del 80 de `tol`.

**El 80 de `tol` (leído ahora).** Entra como `distance M n ≤ (log AL)^{−80}·AL` en `ordinary_counts`
(Part007:1054–1080) y como `δ = (log K)^{−80}` en Part012:148–247. Ahí está atado al `325 = 4·80 + 5` de `cutoff`
(Part012:224, 237) y al `840 = 10·80 + 20` de `qeBound` (Part012:1735). No seguí de dónde sale el 80 en el
banco. **ABIERTO**, igual que en 39 §3.

## 3. Respuesta al encargo: ¿subir o bajar el 27 (y el 24)?

| Movimiento | Qué pasa | Etiqueta |
|---|---|---|
| Bajar 27 a 26 | Cierra igual, con `log L ≥ 2C` en lugar de `log²L ≥ 2C`. No cambia nada. | PARCIAL (lectura de la cuenta de l. 1951–1960) |
| Bajar 27 a 25 o menos | Hay que subir `senders` (bajar el 24), y por `moment_ratio` no se puede: el 24 está en su techo | REFUTADO como mejora (39 §1, `moment_ceiling`) |
| Subir 27 a `p` fijo | Se cambian los 13 lugares de §1. Los techos nuevos (`gap_window`, `far_global_cost.budget`) quedan en altura 3. `senders` baja a `L/log^{p−3}L`, hasta `q ≤ 40` | PARCIAL: no leí `net_estimate` ni `far_exponents` completos |
| Ganancia de subirlo | Raíz de `pattern_uniform` de 23 a `q − 1 ≤ 39`. La de `tilt_window` baja de 56 a `80 − q`. Mismo nivel `exp₄` | PARCIAL (lectura); la obstrucción de nivel es (O3) de 39 |
| `S` superpolilogarítmica | La traba pasa a `count_tolerance` (el 80) | REFUTADO como vía para bajar de nivel con el 80 fijo (39, compilado) |

## Qué queda probado
- La desigualdad de §2, `S ≥ 200C(u+1)log²L/δ`, como consecuencia de las dos condiciones (álgebra; coincide con la
  (O1) de 39, que está compilada).
- La lectura de dónde sale el 27 (`24 + 1 + 2`) y de que hay un solo parámetro `S` en los 13 lugares de §1.
  Es lectura de un agente.

## Qué no
- No escribí ni compilé la variante con `S` libre. «Subir el 27 no rompe nada» es lectura: de `far_global_cost`
  leí que `S` entra por `budget`/`far_grid` (`hS : S+1 ≤ X`), pero no leí `net_estimate` (Part012) entero.
- De dónde sale el 80 de `tol`: no lo seguí.
- Las raíces (39, 40) son cuentas a mano, no constantes de Lean.

## Primer paso que falla o falta
Al subir el 27, lo primero que traba es `count_tolerance` (Part003:1028), en `senders ≈ A·L/log⁴⁰L`. Lo traba el
80 de `tol`, no el 27. Para bajar de nivel moviendo sólo el 27 y el 24 no hay margen.

## Siguiente paso concreto
1. Si igual se quiere la raíz 39: hacer una variante local parametrizada por `S` de `many_regular`, `near_uniform`,
   `mid_uniform`, `gap_window` y `far_global_cost`, en el estilo de `_gate39/Obst39.lean`, y compilarla.
2. Para bajar de nivel por esta vía hay que achicar `tol`: seguir el 80 en Part007:1390–1471 y Part012:100–250.
3. Lo más barato: tomar el recorte de 40, que ya baja `pattern_uniform` de nivel sin tocar estas escalas, y darle gate.

ESTADO: PARCIAL — el 27 es `24 + 1 + 2`, una sola escala `S` repartida en 13 lugares; se puede subir y abre margen hasta la raíz 39 (piso de `count_tolerance`), pero no baja el nivel `exp₄`; la variante con `S` libre no está compilada.
