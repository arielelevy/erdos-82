# Encargo 112 · Fila `exp₄` número 7: `CBS.restoration_uniform` (Part008:1355–1356)

24/12/2026. Frente 112 (Opus 5.6), un agente, sin subagentes. **Sin gate.** La sesión se cortó una vez y se retomó.
Fuente: `~/howe82` (existe; sólo lectura). Rutas relativas a `Conjectures/Erdos/P82/`.
Lean propio: `_gate112/Fila.lean`, log en `_gate112/Fila.log`.

## Qué fila es la 7

Lista por archivo y línea, sin repetir, según la conciliación 45 §3 de las tablas 20 a 33 (19 filas):
1. Part000:142 · 2. Part001:1371 · 3. Part003:995 · 4. Part008:946 · 5. Part008:1033 · 6. Part008:1340 ·
**7. Part008:1356** · 8. Part009:653 · 9. 009:1834 · 10. 009:1890 · 11. 009:1904 · 12. Part013:22 · 13. 013:236 ·
14. 013:249 · 15. 013:266 · 16. 013:274 · 17. 013:399 · 18. 013:414 · 19. Part014:1526.

**El número depende de cómo se cuenten las dos primeras.** Son definiciones que los lectores dejaron SIN DECIDIR y que
45 pasó a `exp₄`. Sin Part000:142, la 7 es Part009:653 (`total_uniform`); sin ninguna de las dos, es Part009:1834
(`parameter_window`). Usé la lista de 45 porque es la única ya conciliada. Otro frente pudo contar distinto.

## 1. La cuenta del umbral

`restoration_uniform hA hδ N C` acota por `1/L^N` el término de restauración, para todo `L` grande. Su única llamada es
Part009:655, con `N = 8` (`N+1`, `N = 7` en Part014:1541) y `C = u+1`. Tiene cinco filtros:

| Filtro | Qué basta (probado en `Fila.lean`) | Altura en `n` con 02 + 03 |
|---|---|---|
| `pattern_uniform δ C` | `log L ≥ 120` y `(log L)^23 ≥ 400·C/δ` | **`exp₄`** |
| `norm_power A N` | `log L ≥ 480`, `log L ≥ 2 log(5N+28)`, `L ≥ 2A` | `≤ exp₂` (`N = 8`; `A` polinomial en la constante `C` de #82) |
| `δL ≥ 200`, `exp_senders (δ/100)`, `exp_linear (δ/2) N` | juntos: `log L ≥ 480` y `log L ≥ 2 log((200+2N)/δ)` | `exp₃` |

**Es `exp₄`, y sólo por el primer filtro.** Los demás dependen de `1/δ` a través de un logaritmo.

Por qué `(u+1)/δ` tiene altura 2 (lectura propia de Part009:1134–1194, 1904–1907 y Part014:1540–1541; la altura de
`1/ξ` y la de `m` las tomo de 16, 40 y 62):
- `choose_delta` toma `δ = ξ'/(100(m+1))`, con `ξ' = ξ/8`; así `1/δ = 800(m+1)/ξ`.
- `u` es un natural `≥ (12A+2ξ')/ξ'`, de orden `A/ξ`: altura 1.
- `m = 2^{d+1}`, con `d` de orden `(H/l)·log(D/ξ)` y `1/l` de orden `D/min(ξ,σ)` por lo menos: altura 2.

## 2. Lean

Compila con `lean_suelto.sh` (rc 0). Los seis `#print axioms` dan sólo `propext`, `Classical.choice` y `Quot.sound`. No
hay `sorry`, `axiom` ni `native_decide`, y queda un aviso de linter (hipótesis `hA` sin usar en `rest_of_log`).

`Rest A δ N C L` es la conclusión del original en un `L`, copiada literalmente. El teorema `original` lo controla: prueba
`∀ᶠ L, Rest A δ N C L` con `CBS.restoration_uniform hA hδ N C` como término directo.

    Y0 A δ N C = max( (400·C/δ)^(1/23), 480, 2·log(5N+28), log(2A), 2·log((200+2N)/δ) )

| Teorema (para todo `A ≥ 1`, `δ > 0`, `N C : ℕ`) | Enunciado |
|---|---|
| `restoration_uniform_explicit` | `∀ L ≥ exp(Y0)`, `Rest A δ N C L` |
| **`restoration_uniform_nat`** (lo pedido) | `∀ n : ℕ, n ≥ N₀ → Rest A δ N C (log n)`, con `N₀ = ⌈exp(exp(Y0 A δ N C))⌉₊` |
| `necessary` (`C ≥ 1`, `L ≥ 4`) | `Rest A δ N C L ⟹ C/(2δ) ≤ (log L)^23` |
| `threshold_lower` (`C ≥ 1`) | todo umbral natural válido `n₀ ≥ e⁴` cumple `n₀ ≥ exp(exp((C/(2δ))^(1/23)))` |
| `height` (`H ≥ 480`) | si `400C/δ`, `2(5N+28)`, `2A` y `2(200+2N)/δ` son `≤ H`, basta `n ≥ exp(exp H)` |

`H = exp(exp X)` da `exp₄(X)`, y `H = exp X` da `exp₃(X)`. La recíproca usa el testigo `v = 1`, `s = k = 0`,
`M = D = 1`, `n = senders L`, `d = ⌊L^C⌋`. Como `N₀` y la cota inferior tienen la misma forma en `C/δ`, **el umbral no
se puede mejorar de altura sin tocar el enunciado o los parámetros**.
`Concl`, `raw_two`, `sender_log_small_at` y `concl_of_log` están copiados de `_gate51/Umbral.lean`.

## 3. ¿Se puede bajar a `exp₃`?

- **No cambiando la prueba del lema.** PROBADO: con `C/δ` de altura 2, `threshold_lower` obliga a `exp₄`.
- **No cambiando `senders` (el 24) por otra potencia fija de `log L`.** Cambia la raíz 23, no la altura. Según 39, con
  `tol` fijo tampoco sirve ninguna otra elección de `senders`. No lo rehíce.
- **Sí, cambiando `δ`, a través de `m`.** La constante es la profundidad `d` de `Ent.choose_depth` (Part008:417), que
  entra como `m = 2^{d+1}` en `δ = ξ'/(100(m+1))`. El recorte de 40 (`_gate40/Prior40.lean`, `fastDepth`) hace `m`
  polinomial en `D/(lξ)`. Entonces `1/δ` y `(u+1)/δ` pasan a altura 1, y `height` con `H = exp(K·X)` da `exp₃(K·X)`.
  - `restoration_uniform` **no se toca**: sólo recibe un `δ` más grande.
  - El log de `Prior40.lean` termina en `target_fast` con los tres axiomas habituales. No lo recompilé, y su gate (169)
    estaba recién empezado en mi copia.
  - La implicación es teorema (`height`). Que la hipótesis valga con altura 1 es **lectura: PARCIAL**.
- Con `Todo40` (`1/ξ` también polinomial), la misma cuenta daría `exp₂` para esta fila. Es la lectura de 40.

## Qué queda probado
- **PROBADO (Lean):** la versión de `restoration_uniform` con `N₀ = ⌈exp(exp(Y0 A δ N C))⌉₊`, para todo `A ≥ 1`, `δ > 0` y
  `N, C : ℕ`; la cota inferior de todo umbral válido, con la misma forma en `C/δ` si `C ≥ 1`; y `height`.
- **PROBADO (Lean):** fuera de `pattern_uniform`, `1/δ` entra en este umbral sólo por `2·log((200+2N)/δ)`.

## Qué no
- La altura en la constante `C` de Erdős 82: `1/ξ`, `m`, `u` y `δ` no están acotados en mi Lean. PARCIAL.
- Que la fila 7 sea ésta en cualquier numeración (ver arriba).
- Nada de esto dice algo nuevo sobre `F(n)`. Sin cómputo numérico: no hay script.

## Primer paso que falla o falta
Una cota en Lean de `(u+1)/δ` para los parámetros que construye `Post.parameters`: los `∃` de `eventually_row_bound` y
`ScaleCB.choose` no exponen cotas de `m`, `δ` ni `u`.

## Siguiente paso concreto
Usar `eventually_row_bound_fast` (40, con cota de `g`) y `choose_fast` (`Todo40.lean`, con `δ` y `u` a la vista) para
probar `400(u+1)/δ ≤ H` con `H` explícito en `ξ, σ, D, A`, y pasarlo por `Gate112.height`.

ESTADO: PROBADO — `restoration_uniform` (Part008:1355) vale para todo `n ≥ ⌈exp(exp(Y0))⌉₊`, compilado con los tres axiomas habituales y con cota inferior de la misma forma en `C/δ`; la altura `exp₄` en la constante de #82 y su baja a `exp₃` con el recorte 40 son lectura.
