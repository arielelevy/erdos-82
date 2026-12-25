# Encargo 114 · Lean: la fila `exp₄` número 9 (Part009:1904, `ScaleCB.choose`)

24/12/2026. Un agente (`claude-opus-5-6`), sin subagentes, en tres sesiones por cortes de cuota. **Sin gate.**
Fuente: `~/howe82/Conjectures/Erdos/P82/` (existe; sólo lectura). Lean propio: `_gate114/Fila.lean`, que importa sólo
`Conjectures.Erdos.P82.Part036`. Compila con `lean_suelto.sh`: rc 0, sin `sorry`, y los siete `#print axioms` dan
`propext`, `Classical.choice`, `Quot.sound`.

## Respuesta corta

1. **La fila es `exp₄` con el recorte 02, y `exp₅` sin él.** Las tablas ya lo decían; la cuenta rehecha coincide.
2. **PROBADO (Lean).** El segundo `∀ᶠ` de `choose` vale para todo `n ≥ N₀`, con `N₀` dado por una fórmula cerrada.
3. **No baja a `exp₃` tocando `δ, α, u, W` ni `η₀`.** PROBADO (Lean): cualquier elección obliga a
   `600·A·m ≤ ξ²·(log L)^23`. Hay que bajar `m` o cambiar la escala de `senders`.

## Qué fila es

Criterio: la celda de altura dice `exp₄` para alguno de los dos lectores (tablas 20 a 33). Orden por archivo y línea:

| 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | **9** | 10 a 16 | 17 |
|---|---|---|---|---|---|---|---|---|---|---|
| 003:995 | 008:946 | 008:1033 | 008:1340 | 008:1356 | 009:653 | 009:1834 | 009:1890 | **009:1904** | 013:22, 236, 249, 266, 274, 399, 414 | 014:1526 |

- No conté Part000:142 ni Part001:1371: los dos lectores las dejan SIN DECIDIR y el `exp₄` se lo puso después el
  informe 45. **Con la lista de 45, la novena sería 009:1834** (`parameter_window`), cuya cuenta va incluida en ésta.
- Tampoco las cinco filas «Howe `≤ exp₄`» de 27: caen después de la 9 y no cambian el número.

Enunciado de la fila, para `A ≥ 1`, `ξ > 0`, `B ≥ 0`, `m, N` naturales y los `δ, α, u` que da `choose`:
`∀ g > 0, ∃ W η₀, 0 < η₀ ∧ ∀ᶠ L, Ready A δ α B W η₀ L g (u+1) N`.

## 1. La cuenta

Leí `choose`, `uniform`, `parameter_window`, `total_uniform` y los lemas con `∀ᶠ` de los que dependen. Con `v = u+1`,
`W = 2δ/α`, `y = δ/(200(e^W+g))`, `η₀ = y²/(8A)`, `η = y/(4A)` y
`S = 1+A+δ+1/δ+B+1/η₀+g+v+N`, alcanza con `log L ≥ X₀`, el máximo de:

| Término de `X₀` | De dónde sale | Altura en `n` (lectura, con 02) |
|---|---|---|
| `10⁴` | las potencias de `log L`, hasta la 400 | absoluta |
| `12·log S` | todas las dominaciones `C·(log L)^p ≤ L` juntas | `exp₃` |
| **`(6A/η)^{1/56}`** | `tilt_window` en `parameter_window` | **`exp₄`** |
| `(46080·A)^{1/56}` | `moment_window`, en `counts` | `≤ exp₂` |
| **`(400v/δ)^{1/23}`** | `sender_log_small`, vía `pattern_uniform` | **`exp₄`** |
| `√(2(4+4B+δ))`, `√(2(δ+16A))` | las dos llamadas a `many_regular` | `≤ exp₂` |

- `A/η` y `v/δ` son de altura 2 (gate 48). Las raíces 56 y 23 cambian la constante de arriba, no la altura.
- **Sin 02**, `α = δ²/(8·10⁷A)` hace que `e^W` sea de altura 3, y la fila sube a `exp₅`.
- **Dato nuevo:** sólo esos dos términos llegan a `exp₄`. Los demás filtros entran por `log S`.

## 2. Lo que compila

- **`ready_at`** (PROBADO). Para todo `A ≥ 1`, `δ, α > 0`, `B ≥ 0`, `g > 0`, `v, N` y todo `L > 0` con
  `log L ≥ X₀ A δ α B g v N`, vale `Ready` con los `W, η₀` de arriba. Sirve para **cualquier** `α`, también el de 02.
- **`choose_explicit`** (PROBADO). El enunciado de `choose` con el segundo filtro reemplazado por
  `∀ n ≥ N₀ A δ α B g (u+1) N`, `L = log n`, donde `N₀ = ⌈exp(exp X₀)⌉`. También en `L` real. El primer filtro
  (`Budget`, línea 1902) queda como `∀ᶠ`: es otra fila.
- **`choose_closed`** (PROBADO). Lo mismo con `δ = ξ/(100(m+1))`, `α = δ²/(8·10⁷A)` y `u = ⌈(12A+2ξ)/ξ⌉`: así `N₀`
  es función sólo de `A, ξ, B, m, g, N`. Usa el `α` de Howe, o sea la versión `exp₅`.
- **`choose_again`** (PROBADO, control). Recupera el enunciado literal de `ScaleCB.choose`.
- **`X₀_le` y `N₀_le_exp4`** (PROBADO). Si `S ≤ Z` y `1/η ≤ Z`, entonces `X₀ ≤ 10⁵·Z`. Si además `Z = exp₂(x)` con
  `x ≥ 0`, entonces `N₀ ≤ ⌈exp₄(x+3)⌉`.
- **`ready_forces`** (PROBADO). Si `L ≥ 4`, `v ≥ 1`, `δ > 0`, `A ≥ 0` y vale `Ready A δ α B W η₀ L g v N`, entonces
  `v ≤ 2δ·(log L)^23`, para cualesquiera `α, B, W, η₀, g, N`.
- **`choose_forces`** (PROBADO). Si en el mismo `L ≥ 4` valen `Budget A ξ δ L m u r` y `Ready … g (u+1) N`, entonces
  `600·A·m ≤ ξ²·(log L)^23`, para cualesquiera `δ, α, u, r, W, η₀, g, N, B`.

**Idea de `ready_forces`.** Se evalúa el campo `total` en `k = b = j = z = e = 0`, `w = 1`, `P = 1`, `n = senders L` y
`d = ⌊L^v⌋`. Queda `d^n·e^{−0,99·δL} ≤ 1`, o sea `senders·log d ≤ δL`. Se cierra con `senders ≥ L/(log L)^24` y
`2 log d ≥ v log L`.

**Idea de `choose_forces`.** `Budget` da `uξ ≥ 12A` y `mδ ≤ ξ/100`; se combina con lo anterior.

## 3. ¿Se puede bajar a `exp₃`?

- **No con las constantes de `choose`** (PROBADO, por `choose_forces`): el umbral en `L` de las dos partes juntas es
  por lo menos `exp((600·A·m/ξ²)^{1/23})`. Con `m` de altura 2 eso es `n ≥ exp₄`. Que `m` tenga altura 2 es
  **lectura** (16 y 48), no Lean: `m` sale de un existencial.
- **El recorte de `tilt_window` solo no alcanza** para esta fila: `ready_forces` no usa la ventana de inclinación.
- **Lo que sí la bajaría, por lectura (PARCIAL):** cambiar la definición de la profundidad `d`, de la que sale
  `m = 2^{d+1}`, por la `fastDepth` del informe 40. Ahí `m`, `1/δ`, `g` y `u` pasan a altura 1, `S` y `1/η` también si
  está 02, y `X₀_le` da `log L ≥ 10⁵·Z` con `Z` de altura 1: `n ≥ exp₃`. Con `Todo40`, `Z` es polinomial y queda `exp₂`.
  No compilé la composición con `Prior40`.
- **La otra definición posible es `senders`** (`L/(log L)^24`, Part003:622). Cambiar el 24 por otro exponente fijo sólo
  cambia la raíz. Haría falta `senders ≤ L^{1−c}`, y no revisé si el resto de la prueba lo tolera. ABIERTO.

## Qué queda probado

Los enunciados de §2, en Lean, con los cuantificadores escritos ahí.

## Qué no

- Las alturas de `m, δ, g, u, α`: son lectura de otros informes. En Lean la altura es condicional (`N₀_le_exp4`).
- Un umbral explícito para `Budget` (línea 1902), que es otra fila.
- Optimalidad del término `(6A/η)^{1/56}`: `Ready` permite otros `W, η₀`, y sólo probé necesario el de `v/δ`.
- Nada sobre el umbral total de `target` ni sobre la tasa.
- `10⁴`, `12`, `10⁵` y `600` no están optimizadas.

## Primer paso que falla o falta

Ninguno para lo pedido. Para llevar la fila a `exp₃` falta instanciar `ready_at` con los parámetros de `Prior40` y 02.

## Siguiente paso concreto

En un archivo que incluya `_gate40/Todo40.lean`, aplicar `ready_at` y `X₀_le` a su `choose_fast` y acotar `S` y `1/η`
por un polinomio en `D/σ`. Eso daría en Lean la altura de `Ready` en esa versión, sin lectura.

## Cómo reproducir

`bash review/factory/enjambre-vm-2026-12-23/lean_suelto.sh review/enjambre/_gate114/Fila.lean` (segundos). El script
no va pegado acá por su largo: está entero en esa ruta.

ESTADO: PROBADO — `_gate114/Fila.lean` compila con los tres axiomas habituales y da la fila Part009:1904 con `N₀` explícito; además prueba que ninguna elección de `δ, α, u, W, η₀` evita `600·A·m ≤ ξ²(log L)^23`.
