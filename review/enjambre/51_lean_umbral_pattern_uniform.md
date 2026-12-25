# Encargo 51 · Lean: umbral explícito para `pattern_uniform` (`Part008:1339`)

24/12/2026. Un agente (Opus 5.6), sin subagentes. **Sin gate.** Dos sesiones (la primera se cortó sin escribir nada).
Fuente: `~/howe82`, sólo lectura; nada editado ni recompilado ahí. Rutas relativas a `Conjectures/Erdos/P82/`.

Archivos, compilados con `lean_suelto.sh` (Lean 4.36.0), rc 0, sin `sorry`, sin errores ni avisos:
- `_gate51/Umbral.lean` (log `Umbral.log`): el umbral, la forma en `N` y la recíproca.
- `_gate51/Altura.lean` (log `Altura.log`): lo mismo más el corolario de altura `exp₄`. Contiene a `Umbral.lean`.

`#print axioms` de los seis teoremas principales: `propext`, `Classical.choice`, `Quot.sound`.

## Qué queda probado

`Concl δ C L` es la conclusión de `pattern_uniform` en un `L` dado, copiada literalmente:
para todos `v d n s : ℕ`, si `v ≤ e^{δL/1000}`, `d ≤ L^C`, `n ≤ senders L` y `s ≤ 3`, entonces
`v·(d^n·v^s) ≤ e^{δL/100}`. `Gate51.original` controla la copia: `∀ᶠ L, Concl δ C L` se cierra con
`CBS.pattern_uniform hδ C`, sin más.

1. **PROBADO, `pattern_uniform_explicit`.** Para todo `δ > 0`, todo `C : ℕ` y todo `L` real,
   > `L ≥ L₀(δ,C) := exp( max(120, (400·C/δ)^{1/23}) )  ⟹  Concl δ C L`.
2. **PROBADO, `pattern_uniform_nat` (la forma pedida, con `L = log N`).** Para todo `δ > 0` y `C : ℕ`,
   > `∃ N₀ : ℕ, N₀ ≤ exp(exp(max(120, (400·C/δ)^{1/23}))) + 1 ∧ ∀ N ≥ N₀, Concl δ C (log N)`.
3. **PROBADO, `necessary` y `threshold_lower` (el umbral no se puede bajar de nivel).** Si `δ > 0`, `C ≥ 1`, `L ≥ 4`
   y vale `Concl δ C L`, entonces `50·C/δ ≤ (log L)^23`. Por lo tanto todo umbral válido `T ≥ 4` cumple
   `T ≥ exp((50·C/δ)^{1/23})`. Testigo: `v = 1`, `s = 0`, `n = senders L`, `d = ⌊L^C⌋`.
   Cuando `(400C/δ)^{1/23} ≥ 120`, `log L₀` es óptimo salvo un factor `8^{1/23} < 1,1`.
4. **PROBADO, `pattern_uniform_height`.** Si `δ > 0`, `X ≥ 2` y `400·C/δ ≤ exp(exp X)`, entonces `Concl δ C (log N)`
   vale para todo `N ≥ exp₄(X)`.

Las constantes 120, 400, 50 y 23 son absolutas. No hay otro `∀ᶠ` escondido: el lema original junta `L > 1` y
`sender_log_small` (Part008:945), y éste, `raw L 24 ≥ 2` y `log L ≥ max(2C/ε, 1)` con `ε = δ/200`. Los cuatro quedaron
explícitos. `raw L 24 ≥ 2` es `raw_two`, con la condición suficiente `log L ≥ 120`.

**Diferencia con la lectura de 16, 22 y 23.** Anotaban `log L ≥ 400C/δ`, que es lo que usa la prueba de Howe. El
umbral probado acá es la raíz 23 de eso, y es del orden correcto. No cambia la altura.

## Altura en `C`

- **En los parámetros del lema (PROBADO):** `N₀` es una exponencial doble de `(C/δ)^{1/23}`, y por el punto 3 lo es de
  verdad: con `δ` fijo, la altura en el `C` del lema es exactamente 2 en `N` (1 en `L`).
- **En la constante `C` de Erdős 82 (PARCIAL, depende de lectura):** en la llamada el `C` del lema es `u+1`. Según la
  tabla de 16 §1, con los recortes 02 y 03, `1/δ` es de altura 2 y `u` de altura 1 en `X = C⁵ log⁶ C`. Si eso
  vale en la forma `400(u+1)/δ ≤ exp₂(K·X)`, el punto 4 da `N ≥ exp₄(K·X)`. La implicación es teorema; la hipótesis
  sobre `δ` y `u` no está en Lean y no la verifiqué.
- **Cota inferior en la cadena:** si además `(u+1)/δ` es realmente de altura 2, el punto 3 dice que este lema, tal
  como está enunciado, no baja de `exp₄`. También es condicional a esa lectura. No excluye otra elección de `δ`, `u`
  o `senders`, ni otra prueba que evite el lema (ver 39 y 40).

## Qué no

- No está en Lean ninguna cota de `1/δ` ni de `u` en función de la constante de Erdős 82.
- No propagué el umbral a los consumidores: `restoration_uniform` (Part008:1355) suma `norm_power`, `exp_senders`,
  `exp_linear` y `δL ≥ 200`, que siguen con `∀ᶠ`. Tampoco `total_uniform` ni `uniform` (Part009).
- No dice nada sobre los otros dos cuellos, `tilt_window` y `prior_density`.
- `120` no está optimizado; sólo importa cuando `400C/δ < 120^23`.

## Primer paso que falla o falta

Dentro del encargo, ninguno. Para que «`exp₄`» sea teorema en la constante de Erdős 82 falta primero la cota
`400(u+1)/δ ≤ exp₂(K·X)` para los `δ` y `u` que construyen Part009:1134–1196 y Part014:1540–1542.

## Siguiente paso concreto

Repetir esto para `restoration_uniform`: sustituir `pattern_uniform hδ C` por `pattern_uniform_explicit hδ C` y hacer
explícitos sus otros cuatro filtros, que en 22 figuran en `exp₃` (lectura). Después, acotar `1/δ` en Lean.

Sin cómputo numérico: no hay script. El código Lean está en los dos archivos citados.

ESTADO: PROBADO — `pattern_uniform` vale para todo `N ≥ N₀` con `N₀ ≤ exp(exp(max(120, (400·C/δ)^{1/23}))) + 1`, compilado con los tres axiomas habituales y con recíproca que muestra que la altura es exacta en `C/δ`; la altura `exp₄` en la constante de Erdős 82 sigue dependiendo de la lectura de `δ` y `u`.
