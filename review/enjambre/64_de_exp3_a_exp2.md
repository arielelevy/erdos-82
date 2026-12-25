# Encargo 64 · Después de los cuellos: ¿qué fija `exp₃`?

24/12/2026. Frente 64 (`claude-fable-5-2`), un agente, sin subagentes. **Sin gate.** La sesión se cortó una vez por
límite de uso y se reanudó con 23 minutos: el alcance es el que entra en ese tiempo.
Fuente: `~/howe82` (existe; sólo lectura; nada editado ni recompilado). Rutas relativas a `Conjectures/Erdos/P82/`.
Todo es lectura de umbrales escritos: nada de esto es un teorema sobre `F(n)`. Sin cómputo: no hay script.

## Respuesta corta

1. **«`Tiny`, `divisor`, el factorial» no son tres umbrales: son uno.** `Tiny` sola no pide `exp₃`. El umbral es
   `control_sizes` (Part029:607–611) aplicado a `H = (4b+2s)·D·b⁵`, y llega a `exp₃` sólo porque `D = divisor` es un
   producto de factoriales (Part034:481, Part035:1775). Sin el factorial ese bloque queda en `exp₂`.
2. **Qué queda en `exp₃` depende de cómo se hayan resuelto los cuellos de `exp₄`** (dos escenarios, §1):
   - *Sólo se tapan los cuatro cuellos* (02 + 03 y algo ad hoc): quedan en `exp₃` nueve filtros de la cadena de `ξ`
     más el factorial. **Dominante: la cadena de `ξ`**, con argumento `X = C⁵log⁶C` contra `C³log⁴C` del factorial.
   - *Se resuelven como en el informe 40* (`Todo40`: `1/ξ` polinomial): toda la cadena de `ξ` baja a `exp₂` y **el
     único umbral en `exp₃` es el factorial**. Ahí es el dominante.
3. **¿Evitables?** No encontré ninguno con obstrucción probada. La cadena de `ξ` se evita con 40 (compila, según su
   autor; no vi su gate). El factorial se evita en papel con el borrado exacto de 04 §5, que el gate 34 dejó **sin
   decidir**. Por eso no hay ni PROBADO ni REFUTADO: PARCIAL.

Notación de 16: «altura `k`» es `exp_k(C^{O(1)})`; `L = log n`; `senders L ≈ L/(log L)^{24}`.

## 1. Lista de umbrales en `exp₃`, con su línea

Columna «leído»: **sí** quiere decir que leí en esta sesión el enunciado y el `filter_upwards` de esa línea. La
altura de las constantes que entran (`1/ξ`, `m`, `g`, `δ`, `u`) **no** la rehice: es la de 16 §1 y 40.

### 1a. Cadena de `ξ` (rama `Post.parameters` y vecinos)

| Umbral | Condición escrita | Línea | Leído | 02+03 | `Todo40` (según 40) |
|---|---|---|---|---|---|
| `ratio_lean` | `log L ≥ 32/ξ`, `L ≥ 512/ξ` | Part012:1665–1668 | sí | 3 | 2 |
| `countWords_le` | `log L ≥ max(1, 64/ξ)` | Part012:1646–1649 | sí | 3 | 2 |
| `tuningA` | `log n ≥ 2 log 2/ξ`, `log log n ≥ 1/c` | Part014:1353–1357 | sí (filtro) | 3 | 2 |
| `eventually_poly` | `L ≥ e(2A+1)^u + 1` | Part009:1175–1178 | sí | 3 | 2 |
| `prior_depth` | `senders L ≥ 2^{d+1}+2` | Part013:249, 255 | sí | 3 | 2 |
| `sender_range` | `senders L ≥ 12+2g` | Part008:1187–1190 | sí | 3 | 2 |
| `arc_loss_small` | `senders L ≥ 2C/ε`, `C = 432·384³ + 13824(g+4)` | Part008:1964–1968 | sí | 3 | 2 |
| `prior_scalar_pow` | `L ≥ (4/δ)(log L)^{1099}` (vía `log_power 1099`) | Part013:215–218 | sí | 3 | 2 |
| `prior_window` | `L ≥ (100/δ)²` | Part008:1136–1138 | sí | 3 | 2 |
| `gap_window`, `far_global_cost`, `choose_budget` | 16 §1 | Part009:1775–1789; Part012:1068–1086; Part009:1189–1196 | **no** | 3 | 2 |
| `eventually_slack`, `eventually_room` | `log L ≥ O(A/ξ)` (40) | Part011:2045 (40) | **no** | 3 | 2 |

Dos tipos, que importan para saber qué los baja:
- **«`log L ≥ c/ξ`»** (`ratio_lean`, `countWords_le`, `tuningA`, `eventually_poly` con `u ≍ A/ξ`): están en `exp₃`
  porque `1/ξ` es de altura 1. Sólo bajan si `1/ξ` pasa a polinomial.
- **«`L ≥ poly(m, g, 1/δ)`»** (los de `senders` y los `prior_*`): están en `exp₃` porque `m`, `g`, `1/δ` son de
  altura 2. Bajan si `2^{d+1}` pasa a polinomial (`Prior40`) **y** `1/ξ` también.

### 1b. Rama `SplitLemma`: el factorial

| Pieza | Qué es | Línea | Leído |
|---|---|---|---|
| `Tiny f` | `∀ a > 0, ∀ᶠ x, 0 ≤ f x ≤ x^a` | Part028:1507–1508 | sí |
| `control_sizes` | `3F ≤ k^{1/128}` y `Q·T + 2 ≤ k^{1/128}`, `k = original A L` | Part029:607–611 | sí |
| `copies`, `length` | `copies = D·d⁵`, `H = length = (4d+2s)·D·d⁵` | Part029:342, 345 | sí |
| `fixedUnit` | `∏_{i:T} (2·d(some i))!` | Part034:481 | sí |
| `divisor` | `fixedUnit (splice d 1)`; no depende de `b` (`divisor_eq`, `rfl`) | Part035:1775–1779 | sí |
| `layout_fits` | único uso de divisibilidad: `fixedUnit d ∣ D` con `d_i ≤ |J| ≤ 2d_i` | Part034:503–504, 521 | sí (enunciado) |
| `large_binary` | `∀ i, d i ≤ b` (`hdom`) | Part035:1786–1796 | sí |
| `H` es `Small` | `length_tiny … (divisor d) …` | Part035:1887–1891 | sí (dos líneas) |

Cuenta (de 04 §1–2, con las correcciones del gate 34, que no rehice): `L ≥ H^{2048}` salvo polilogaritmos, y
`log H ≥ log D ≍ d_max·log d_max`. Si `log d_max = Θ(C³log⁴C)`, sale `n ≥ exp₃(Θ(C³log⁴C))`.

**PROBADO (lectura de las líneas de arriba):** la altura 3 de este bloque viene *sólo* del factorial. Sin `D`,
`H ≥ b⁶` con `b ≥ d_max` da `log L ≳ log d_max`, altura 2. `Tiny` no agrega altura: sus clausuras cuestan potencias.

## 2. Cuál es el dominante

- **Escenario «02 + 03 + cuellos tapados sin tocar `ξ`»:** cadena de `ξ` en `exp₃(Θ(X))`, factorial en
  `exp₃(Θ(C³log⁴C))`. Domina `1/ξ` (lo mismo que dice 04 §4). **PARCIAL**: usa `D/σ ≍ C⁵log⁶C` (L, sin rehacer) y
  `log d_q ≍ q³ log C` (gate 34: **no decidido**).
- **Escenario `Todo40`:** domina el factorial, único en `exp₃`. **PARCIAL**: es la lectura de 40, que no cotejé.
- En los dos, falta la cota **superior** de la escala binaria `b` (`choose_binary`, Part035:1833–1860;
  `eventual_binary_bound`, Part034:316). Si el `b` mínimo fuera de altura 2, `H ≥ b⁶` pondría a `control_sizes` en
  `exp₃` aunque se saque el factorial. Ni 04, ni 34, ni yo lo leímos. **Es el hueco que decide «`exp₃` → `exp₂`».**

## 3. ¿Alguno es evitable?

| Umbral | ¿Evitable? | Etiqueta | Fuente |
|---|---|---|---|
| Cadena de `ξ` entera | sí, con `1/ξ` y `2^{d+1}` polinomiales | PARCIAL (40 dice que compila; lectura de alturas sin gate que yo haya visto) | 40 §efecto |
| Factorial | sí en papel: borrar exactamente `p` coordenadas, `D* = ∏ mcm(Λ_i) = exp(O(C⁸log⁸C))` | PARCIAL (lema local cierra; encaje **no decidido** por 34) | 04 §5, 34 |
| Factorial → mcm de `[d,2d]` | **no ayuda**: `mcm(d..2d) ≥ 4^{d−1}`, misma altura | PROBADO en 04 (no rehecho) | 04 §5 |
| `control_sizes` con `H ≥ b⁶` | no evitable con esta interfaz; queda en `exp₂` si `b` es de altura 1 | ABIERTO (falta `b`) | §2 |

Si todo lo PARCIAL cerrara, el máximo leído sería `exp₂(C^{O(1)})`. No lo afirmo.

## Qué queda probado
- Las condiciones escritas de las líneas marcadas «sí» en §1 (un agente, una lectura).
- Que en la rama `SplitLemma` la altura 3 entra únicamente por `fixedUnit` (el factorial), no por `Tiny` ni por `b ≥ d_i`.

## Qué no
- **PARCIAL:** las alturas de las constantes (tomadas de 16 y 40) y los tamaños `X`, `C³log⁴C` (L y 04; 34 no los decidió).
- **ABIERTO:** el tamaño de la escala binaria `b` por arriba.
- **Sin leer por mí:** `gap_window`, `far_global_cost`, `choose_budget`, `eventually_slack`, `eventually_room`; los
  informes 38, 39 (salvo su resumen), 41, 45; los `∀ᶠ` de Part016–036 fuera de las líneas de §1b.
- No hay «cuenta completa cotejada línea por línea»: el criterio de PROBADO del encargo no se cumple.

## Primer paso que falla o falta
Falta leer `choose_binary`/`eventual_binary_bound` para acotar `b` por arriba. Sin eso no se sabe si sacar el
factorial baja `control_sizes` a `exp₂`.

## Siguiente paso concreto
1. Leer Part035:1833–1860 y Part034:316 y dar `log b` en función de `C`.
2. Gate del encaje del borrado exacto (04 §5): seguir `hI : card I = 2*d` en Part035:144–212 (lo pide 34).
3. Gate de la tabla de alturas de 40 (`Todo40`), que es la que convierte al factorial en cuello.

ESTADO: PARCIAL — en `exp₃` quedan la cadena de `ξ` (nueve filtros leídos, dominante si `1/ξ` sigue exponencial) y un solo umbral de la otra rama, `control_sizes` con el factorial de `divisor`; ninguno tiene obstrucción probada, y falta acotar la escala binaria `b` para saber si se llega a `exp₂`.
