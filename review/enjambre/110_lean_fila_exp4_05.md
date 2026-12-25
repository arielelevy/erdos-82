# Encargo 110 · Lean: fila `exp₄` número 5 = `restoration_uniform` (Part008:1356)

24/12/2026. Un agente (Opus 5.6), sin subagentes. **Sin gate.** Dos sesiones: la primera se cortó por límite de uso con
el Lean ya compilado. Fuente: `~/howe82` (existe; sólo lectura). Rutas relativas a `Conjectures/Erdos/P82/`.
Lean propio: `_gate110/Fila.lean`, salida en `_gate110/Fila.log`. Compilación final: rc 0, sin `sorry`, sin errores ni avisos;
los seis teoremas principales dependen sólo de `propext`, `Classical.choice` y `Quot.sound`.

## Qué fila es la número 5

Filas con altura `exp₄` para algún lector de las tablas 20 a 33, por archivo y línea del `∀ᶠ`, sin repetir:

> 003:995 · 008:946 · 008:1033 · 008:1340 · **008:1356** · 009:653 · 009:1834 · 009:1890 · 009:1904 · 013:22 ·
> 013:236 · 013:249 · 013:266 · 013:274 · 013:399 · 013:414 · 014:1526

- 17 filas. La quinta es **008:1356**, `CBS.restoration_uniform` (enunciado en la línea 1355).
- 003:995 (`log_power_large`) entra porque el lector 21 la clasifica en `exp₄`; el 20 la llama paramétrica. Sin ella,
  la quinta sería 009:653.
- No conté 014:1200, 1865, 1931, 1933 ni 015:1540 («`≤ exp₄`» sólo sin el recorte 03). Van después de la quinta: no la
  cambian.
- Tampoco 001:1371, que los lectores dejan «sin decidir» (el 21 agrega «al menos `exp₄`»), ni 000:142.
  **`M_umbrales.md` (45) sí les asigna `exp₄` a las dos:** con esa tabla la quinta sería 008:1033, `tilt_window`, ya
  tratada en 49. Seguí las tablas 20 a 33, como pide el encargo.

## Qué queda probado

`Concl A δ N C L` es la conclusión del lema en un `L` fijo, copiada literalmente: para todos `v d n s k : ℕ` y
`M D : ℝ` con `v ≤ e^{δL/1000}`, `d ≤ L^C`, `n ≤ senders L`, `s ≤ 3`, `k ≤ 2AL`, `0 ≤ M ≤ e^{δL/100}`, `D > 0` y
`D⁻¹ ≤ e^{δL/100}`,

> `(n+1)·(e^{−δL}·M)/D · ( v·(d^n·v^s) · (1 + loss(senders L))^k ) ≤ 1/L^N`.

Control de la copia: `Gate110.original` prueba `∀ᶠ L, Concl A δ N C L` con `CBS.restoration_uniform hA hδ N C`, sin más.

1. **PROBADO (Lean), `restoration_uniform_explicit`.** Para todo `δ > 0`, todo `A` real, todos `N, C : ℕ` y todo `L`:
   > `L ≥ L₀ := max( exp(max(128, (400C/δ)^{1/23})), A, ((200+2N)/δ)² )  ⟹  Concl A δ N C L`.
2. **PROBADO (Lean), `restoration_uniform_nat`, la forma pedida.** Con `N₀ = ⌈exp L₀⌉`, vale `Concl A δ N C (log m)`
   para todo natural `m ≥ N₀`. (`N` es el exponente del lema; la variable del umbral es `m`.)
3. **PROBADO (Lean), `necessary` y `threshold_lower`: la dependencia en `C/δ` no se puede bajar de nivel.** Para `A ≥ 0`,
   `δ > 0`, `C ≥ 1`, `L ≥ 4` y todo `N`, si vale `Concl A δ N C L` entonces `C/(2δ) ≤ (log L)^23`. Por eso todo umbral
   válido `T ≥ 4` cumple `T ≥ exp((C/(2δ))^{1/23})`. Testigo: `v = 1`, `s = k = 0`, `M = D = 1`, `n = senders L`,
   `d = ⌊L^C⌋`.
4. **PROBADO (Lean)**, `restoration_uniform_height`. Para `δ > 0` y todo `Y ≥ 128` con `A ≤ Y`, `400C/δ ≤ Y` y
   `(200+2N)/δ ≤ Y`, vale `Concl A δ N C (log m)` para todo `m ≥ exp(exp Y)`.

`128`, `200`, `400` y `23` son absolutas; `L₀` depende sólo de `A, δ, N, C`. No queda ningún `∀ᶠ` escondido en la prueba:

| Filtro del original | Qué pide | Reemplazo puntual |
|---|---|---|
| `pattern_uniform δ C` | cuello: `log L ≥ 400C/δ` | `pattern_at`: `(log L)^23 ≥ 400C/δ` y `log L ≥ 128` (cuenta del frente 51) |
| `norm_power A N` | de él se usa sólo `(1+loss)^k ≤ 2` | `loss_pow`: `L ≥ A` y `log L ≥ 128`; **no depende de `N`** |
| `δL ≥ 200` | | sale de `(200+2N)·log L ≤ δL` |
| `exp_senders (δ/100)` | `senders + 1 ≤ e^{δL/100}` | ídem, con `senders_le` |
| `exp_linear (δ/2) N` | `e^{−δL/2} ≤ L^{−N}` | ídem |

La condición lineal `(200+2N)·log L ≤ δL` sale de `L ≥ ((200+2N)/δ)²` y `log L ≤ √L`.

## 1. ¿Es `exp₄`, o menos?

- **En los parámetros del lema (PROBADO):** exponencial doble en `m` de `(C/δ)^{1/23}`, por arriba y por abajo. Los
  exponentes de `log L₀` difieren a lo sumo en `800^{1/23} < 1,34` cuando `(400C/δ)^{1/23} ≥ 128` y domina ese término.
  `A` y `(200+2N)/δ` entran un nivel más abajo: `exp(A)` y `exp(((200+2N)/δ)²)`.
- **En la constante de Erdős 82 (PARCIAL, lectura): sí, `exp₄`.** La llamada es Part009:655, dentro de
  `total_uniform`, con `C = u+1` y `N = 8` (`choose … m 7` en Part014:1541, y `total_uniform` pasa `N+1`). Según 16 y 48,
  con 02 y 03, `1/δ` tiene altura 2, `u` altura 1 y `A ≍ C` altura 0. El punto 4 con `Y = exp₂(K·X)` da `m ≥ exp₄(K·X)`.
  La implicación es teorema; que los parámetros cumplan esas cotas no está en Lean, y tomé las alturas de esos informes.
- **Corrección menor a 22 y 23:** anotan `log L ≥ 400(u+1)/δ`, que es lo que pide la prueba de Howe. Alcanza la raíz 23.
  No cambia la altura.

## 3. ¿Se puede bajar a `exp₃` cambiando una constante o una definición?

**Sí según la lectura, y lo que hay que cambiar es la profundidad `d` de `choose_depth`, no este lema (PARCIAL).**

- **Lo que no sirve, dejando `senders` igual (PROBADO, punto 3).** Las constantes `1/1000`, `1/100` y el exponente `N`
  no intervienen: el testigo usa `v = M = D = 1` y sólo pide `d^n ≤ e^{δL}`.
- **`senders` (el 24) tampoco (en papel).** Con `s ≥ L/(log L)^p` la misma cuenta da `(log L)^{p−1} ≥ C/(2δ)`: con `p`
  fijo cambia la raíz y no el nivel. El informe 39 prueba en Lean, sin gate, que otros lemas acotan `s` por abajo.
- **Lo que sirve: que `1/δ` baje de altura 2 a 1.** `δ = ξ'/100/(m+1)` (`choose_delta`, Part009:1134) y no se puede
  soltar `m`, porque ese lema debe dar `m·δ ≤ ξ'/100`. Toda la altura viene de `m = 2^{j+1}`, con `j ≍ (H/l)·log(D/ξ')`.
  - El informe 40 cambia esa profundidad por `≍ H·log(D/(lξ'))`, con `cap_decay_fast` en lugar de `cap_decay`. Así `m`
    es polinomial en `D/(lξ')`, y por lectura `1/δ` tiene altura 1.
  - Entonces `400(u+1)/δ`, `(200+2N)/δ` y `A` quedan bajo `Y = exp(K·X)`, y el punto 4 da **`m ≥ exp₃(K·X)`**.
  - Con `Todo40` (también `1/ξ` polinomial), `Y` es polinomial en `C` y el mismo punto da `exp₂`.
- **Alcance.** Baja sólo esta fila. Que baje el umbral total depende de las demás. Los archivos de 40 compilan según su
  autor; no los recompilé, y el gate 169 que hay en mi carpeta es un borrador sin puntos decididos.

## Qué no

- No están en Lean las cotas de `1/δ`, `u` y `A` en función de la constante de Erdős 82.
- La recíproca es sobre el enunciado, con sus cuantificadores sobre `v, d, n, s, k, M, D`. No excluye que la llamada
  real, con valores concretos, admita un umbral menor.
- No propagué el umbral a `total_uniform` (009:653) ni a `uniform`, que suman otros filtros.
- `128` y `((200+2N)/δ)²` no están optimizados.

## Primer paso que falla o falta

Dentro del encargo, ninguno. Para que `exp₄` (o `exp₃` con 40) sea teorema en la constante de Erdős 82, falta primero una
cota en Lean de `400(u+1)/δ` para los `δ` y `u` de `ScaleCB.choose`.

## Siguiente paso concreto

Hacer explícito `total_uniform` (009:651): reemplazar `restoration_uniform hA hδ (N+1) v` por
`restoration_uniform_explicit`, y hacer lo mismo con `prior_window`, `integrated_uniform`, `tail_uniform` y `row_uniform`.

Sin cómputo numérico. El código completo está en `_gate110/Fila.lean`.

ESTADO: PROBADO — `restoration_uniform` (Part008:1356) vale para todo `m ≥ ⌈exp L₀⌉` con `L₀ = max(exp(max(128, (400C/δ)^{1/23})), A, ((200+2N)/δ)²)`, compilado con los tres axiomas habituales y con recíproca en `C/δ`; que eso sea `exp₄` en la constante de Erdős 82, y `exp₃` con el recorte 40, es lectura.
