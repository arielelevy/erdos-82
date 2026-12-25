# Encargo 109 · Lean: la fila `exp₄` número 4 de las tablas de umbrales

24/12/2026. Un agente (Fable 5.2), sin subagentes. **Sin gate.** Dos sesiones: la primera se cortó por límite de uso
con el archivo Lean escrito y un teorema sin compilar; la segunda lo arregló y redactó.
Fuente: `~/howe82` (existe; sólo lectura; nada editado ni recompilado ahí). Rutas relativas a `Conjectures/Erdos/P82/`.

Lean propio: `review/enjambre/_gate109/Fila.lean` (154 líneas), compilado con `lean_suelto.sh` (Lean 4.36.0):
**rc 0, sin errores ni avisos, sin `sorry`**. Log: `_gate109/Fila.log`. `#print axioms` de los cinco teoremas
(`original`, `fila_N0`, `pattern_uniform_explicit`, `necessary`, `variante_sqrt`): `propext`, `Classical.choice`,
`Quot.sound`.

## La fila

Filas con altura `exp₄` para alguno de los dos lectores de las tablas 20 a 33, por archivo y línea, sin repetir:

| # | Fila | Tablas |
|---|---|---|
| 1 | Part003:995 `log_power_large` | 21 (el lector a, 20, la da como paramétrica) |
| 2 | Part008:946 `sender_log_small` | 22, 23 |
| 3 | Part008:1033 `tilt_window` | 22, 23 |
| **4** | **Part008:1340 `pattern_uniform`** | 22 (fila 20), 23 |
| 5–9 | Part008:1356; Part009:653, 1834, 1890, 1904 | 22, 23 |
| 10–16 | Part013:22, 236, 249, 266, 274, 399, 414 | 24, 25 |
| 17 | Part014:1526 `Post.parameters` | 26, 27 |

Las tablas 28 a 33 no tienen filas en `exp₄`. Las cinco filas «Howe `≤ exp₄`, fuera del camino con 03» de la
tabla 27 no las conté (son cotas, no altura asignada); van después de la cuarta y no cambian la elección.

**La número 4 es `CBS.pattern_uniform` (Part008:1339–1352).** Es la misma fila que ya trató el frente 51
(`51_lean_umbral_pattern_uniform.md`, `_gate51/`). Lo encontré después de elegirla. `Fila.lean` reusa de ahí, casi
literal, `raw_two` y la prueba de `necessary`; el resto está reescrito. No es una verificación independiente de 51:
es una segunda compilación con enunciados propios que llega a lo mismo.

## 1. El lema y la cuenta del umbral (leído en la fuente)

Enunciado (Part008:1339–1342): para `δ > 0` y `C : ℕ`, `∀ᶠ L` real, para todos `v d n s : ℕ` con
`v ≤ e^{δL/1000}`, `d ≤ L^C`, `n ≤ senders L`, `s ≤ 3`, vale `v·d^n·v^s ≤ e^{δL/100}`.

Filtros de la prueba (1343–1344): `L > 1` y `sender_log_small C (δ/200)` (Part008:945–958), que a su vez pide
`raw L 24 ≥ 2`, `L > 0` y `log L ≥ max(2C/ε, 1)` con `ε = δ/200`, o sea **`log L ≥ 400·C/δ`**. No hay más filtros:
`count_bound` (Part008:1201) es puntual.

La cuenta, rehecha: `senders L ≤ 2·raw L 24 = 2L/(log L)^24` (Part003:650), y hace falta
`senders L · C · log L ≤ δL/200`. Alcanza `2C/(log L)^23 ≤ δ/200`, es decir **`(log L)^23 ≥ 400·C/δ`**. Howe pide
`log L ≥ 400C/δ` y usa `x ≤ x^23`; lo que hace falta es la raíz 23. Eso cambia la constante adentro, no la altura:

- En los parámetros del lema: `L₀ = exp(max(120, (400C/δ)^{1/23}))`, `N₀ = exp(L₀)`. Exponencial doble de una
  potencia de `C/δ`.
- En la cadena: la única llamada es Part008:1361 (`restoration_uniform`), con `C = v = u+1`. Las tablas 22/23, el
  informe 16 y el gate 48 (l. 47 y 89) dan `400(u+1)/δ` de altura 2 en `X` (con los recortes 02 y 03). **Eso lo tomo
  de esos informes; no lo rehice ni está en Lean.** Con eso `log L ≥ exp₂(O(X))^{1/23} = exp₂(O(X))`, `n ≥ exp₄(O(X))`.

**Respuesta: es `exp₄`, no menos**, condicionado a la altura 2 de `(u+1)/δ`. La raíz 23 no baja de nivel, y la
recíproca de abajo dice que el lema, con este enunciado, no admite umbral mejor que esa raíz.

## 2. Qué queda probado (Lean, `_gate109/Fila.lean`)

`Concl δ C L` es la conclusión del lema en un `L` dado, copiada literalmente; `original` controla la copia:
`∀ᶠ L, Concl δ C L` se cierra con `CBS.pattern_uniform hδ C` sin más.

1. **PROBADO, `fila_N0` (lo pedido).** Para todo `δ > 0` real y todo `C : ℕ`, para todo `N : ℕ` con
   > `N ≥ N₀(δ,C) := ⌈exp(exp(max(120, (400·C/δ)^{1/23})))⌉`,

   y todos `v d n s : ℕ`: si `v ≤ e^{δ·log N/1000}`, `d ≤ (log N)^C`, `n ≤ senders (log N)` y `s ≤ 3`, entonces
   `v·(d^n·v^s) ≤ e^{δ·log N/100}`. Es el `∀ᶠ` con `L = log N`. Constantes 120, 400, 23: absolutas.
2. **PROBADO, `pattern_uniform_explicit`.** Lo mismo en `L` real: `L ≥ exp(max(120, (400C/δ)^{1/23})) ⟹ Concl δ C L`.
3. **PROBADO, `necessary`.** Si `δ > 0`, `C ≥ 1`, `L ≥ 4` y `Concl δ C L`, entonces `50·C/δ ≤ (log L)^23`.
   Testigo `v = 1`, `s = 0`, `n = senders L`, `d = ⌊L^C⌋`. Con 1–2: el umbral en `log L` es óptimo salvo el factor
   `8^{1/23}` cuando `(400C/δ)^{1/23} ≥ 120`.
4. **PROBADO, `concl_of_bound`.** Lo único que la prueba usa de `senders` es una cota: para cualquier `S` real con
   `S·C·log L ≤ δL/200` y `L > 1`, la conclusión vale para todo `n ≤ S`.
5. **PROBADO, `variante_sqrt`.** Con la cota de emisores `S = L/exp(√(log L))` en lugar de `senders L`, basta
   `L > 1` y `200·(C/δ)·log L ≤ exp(√(log L))`. Es un enunciado **distinto** del de Howe (otra hipótesis sobre `n`).

## 3. ¿Se puede bajar a `exp₃` cambiando una constante o una definición?

- **Cambiando una constante: no.** PROBADO en el sentido de `necessary`: con `senders = 2⌈raw L p/2⌉` y cualquier
  `p` fijo en lugar de 24, la misma cuenta da `(log L)^{p−1} ≳ C/δ`: otra raíz, misma altura. (El caso `p = 24` está
  en Lean; para `p` general es la misma cuenta, **no compilada**.) Los 1000, 200 y 100 del enunciado sólo mueven el
  400. `exp₃` pediría `log L ≳ polylog((u+1)/δ)`, y ninguna potencia fija de `log L` lo da.
- **Cambiando la definición de `senders`: en este lema sí, en la prueba entera no.** `variante_sqrt` muestra que
  con `senders L ≈ L/exp(√(log L))` el umbral del lema sería `√(log L) ≳ log((u+1)/δ) + log log L`, o sea
  `log L ≈ log²((u+1)/δ)`, altura 1, y `n ≥ exp₃`. Pero `senders` (Part003:622) aparece 258 veces en el proyecto y
  tiene pisos. El frente 39 (`39_recorte_pattern_uniform.md`, ESTADO: REFUTADO, con `_gate39/Obst39.lean`; **lo leí,
  no lo recompilé**) dice que `many_regular` (Part008:1947) pide `senders·(log L)^27 ≳ L·log L` y `count_tolerance`
  (Part003:1028) pide `senders ≳ A·L/(log L)^40`; `L/exp(√log L)` viola los dos. Con `tol` (el 80) fijo, 39 deja
  como mucho una raíz 39. Mi variante es compatible con eso: baja este lema solo, no la cadena.
- **Lo que sí podría bajarlo (ABIERTO):** (a) cambiar a la vez `senders`, el 27 y `tol` (lo que 39 deja abierto);
  (b) bajar la altura de `(u+1)/δ` de 2 a 1 aguas arriba (`δ = ξ'/100/(m+1)`, Part009:1134, según el gate 48), que
  no es tocar esta fila. Ninguno de los dos es «una constante o una definición».

## Qué no

- No está en Lean ninguna cota de `1/δ` ni de `u` en la constante de Erdős 82: «`exp₄`» en `X` depende de la
  lectura de 16/22/23/48.
- No propagué el umbral a `restoration_uniform` (fila 5; hay un frente 110 para eso).
- No verifiqué en Lean que `L/exp(√log L)` viole `many_regular` y `count_tolerance`; lo tomo de 39 y de la cuenta
  a mano (`exp(√log L)` supera toda potencia de `log L`).
- El 120 no está optimizado; sólo pesa si `400C/δ < 120^23`.
- La lista de filas la armé con `grep` de `exp₄` sobre las tablas y lectura de los resúmenes; no releí las 14
  tablas fila por fila.

## Primer paso que falla o falta

Dentro del encargo, ninguno. Para que la altura sea teorema falta la cota `400(u+1)/δ ≤ exp₂(K·X)` en Lean.

## Siguiente paso concreto

Formalizar la altura de `δ` y `u` (Part009:1134–1196, Part014:1540–1542) y componer con `fila_N0`; para bajar a
`exp₃`, el intento con `senders`, 27 y `tol` libres a la vez que 39 dejó abierto.

ESTADO: PROBADO — `_gate109/Fila.lean` compila (rc 0, tres axiomas) con `pattern_uniform` para todo `N ≥ ⌈exp(exp(max(120,(400C/δ)^{1/23})))⌉`; el umbral es `exp₄` dada la altura 2 de `(u+1)/δ` (leída en 16/48, no en Lean) y no baja a `exp₃` tocando una sola constante o definición.
