# Encargo 168 · Gate del informe 39 (recorte de `pattern_uniform`)

24/12/2026. Un agente (Opus 5.6), sin subagentes; 39 es de `claude-fable-5-2`. Dos sesiones: la primera se cortó por límite de uso.
Fuente: `~/howe82/Conjectures/Erdos/P82/` (existe; sólo lectura). Lean propio en `_gate168/`: `Gate168.lean`, `Ventana168.lean`
(los dos rc 0, sólo `propext`, `Classical.choice`, `Quot.sound`), más `mutar.py` con sus logs.

## Resultado

**La conclusión principal de 39 se sostiene:** conservando los enunciados de los lemas y `tol` (el 80), ninguna elección de
`senders` ni del 27 da un umbral logarítmico en `(u+1)/δ`. El Lean compila y dice lo que el informe afirma.
**Fallan dos frases del texto y una lleva una salvedad que 39 no pone:** el exponente 39 depende de `rowbound`, que los gates 17 y
59 dan por prescindible. Sin ese campo la conclusión sigue en pie, con raíz 79 (lema nuevo `obst_window`).

## Punto por punto (`X = (u+1)/δ`)

| # | Afirmación de 39 | Veredicto |
|---|---|---|
| 1 | `Obst39.lean` compila, seis teoremas, tres axiomas | **pasa**: recompilado, rc 0 |
| 2 | (O1) y las hipótesis que usa | **pasa**: `link_O1` las saca de `many_regular (δ+16A)` y `sender_log_small` reales, con `s = senders L` |
| 3 | Constante de (O1): `(log L)^25 ≥ 3200·A·X` | **pasa**: `const_O1`, en Lean |
| 4 | (O1') corte `w` libre | **pasa** (la disyunción `∨ w < 0` del Lean equivale al `w ≥ 0` del texto) |
| 5 | (O2), (O2') y `(log L)^79 ≳ 1200·A·X/η` | **pasa**; la constante, rehecha a mano: `6A·(u+1)·200/(ηδ)` |
| 6 | (O3) como desigualdad | **pasa**: `link_O3` saca `k(1+tol) ≤ s²` de `count_tolerance` con `k = 2AL` |
| 7 | «Lema de obstrucción»: `(log AL)^80 ≥ 2·10⁴·A²X²(log L)²` | **pasa**: `prose`, en Lean, con `A ≥ 1`, `L > 1`. En 39 estaba sólo en prosa |
| 8 | «En particular el umbral en `L` es al menos `exp(c·X^{1/39})`» | **falla como está escrito**: falta una hipótesis (§1) |
| 9 | «No depende del 27 ni de `many_regular`» | **pasa** |
| 10 | «Ganancia máxima: raíz 39» | **pasa sólo si se conserva `rowbound`** (§2) |
| 11 | «`w` sólo tiene techos lineales en `L`» | **falla** (§3); no cambia la conclusión |
| 12 | Origen de 24, 23 y 27 | **pasa**, con una precisión sobre el 24 (§4) |
| 13 | Ventana de `s` y mejor movimiento de `senders` solo (raíz 23 → 25) | **pasa**: rehecha a mano |
| 14 | Lugares donde aparece `(log L)^27` | **pasa**: coincide con mi búsqueda en las 37 partes |
| 15 | Mismo nivel `exp₄` en `n` | **condicional**: usa que `X` tiene altura 2 (informe 16). Si `X` baja, como propone 40, el nivel baja sin tocar `senders`; 39 no lo dice |
| 16 | `tol` más chico: ABIERTO | **no se pudo decidir**; tampoco lo leí en el banco |

## 1. La segunda parte del «Lema de obstrucción»

De `(log AL)^80 ≥ 2·10⁴·A²X²(log L)²` no sale una cota inferior para `L` en un punto: cerca de `L = 1` el lado derecho tiende a 0.
**REFUTADO (Lean, `prose_pointwise_false`):** con `A = e`, para todo `X ≥ 0` y `δ > 0` hay `L ∈ (1,2)`, `s = 10` y `k = AL/2` que
cumplen las dos hipótesis.
**Arreglo PROBADO (`prose_fixed`):** si además `A ≤ L`, entonces `2·10⁴·A²X² ≤ 2^80·(log L)^78`, o sea
`(log L)^39 ≥ 141·A·X/2^40`. En la prueba de Howe `A ≤ L` está disponible (`budget_strict` pide `L ≥ 32A`, Part003:1103).
Leyendo «umbral» como «vale para todo `L ≥ L₀`», la frase es cierta cuando `exp(c·X^{1/39}) ≥ A`. El `≳` de (O3) esconde ese `2^40`.

## 2. (O3) descansa en un campo prescindible

- La conclusión `k(1+tol) ≤ s²` pasa por `numeric` y llega a `Sample.rowbound` (Part001:395). Ahí la usa `to_ready` como argumento
  de `choose`. También alimenta `half_tolerance` (Part003:1079), cuya conclusión es mucho más débil.
- El gate 17 (§3) y el 59 (`Gate59.choose_sum`) prueban que en `Moment.choose` basta `|Σ_j(h_j − t/2)| ≤ t²`. Leí esos informes; no
  recompilé su Lean. No está probado que el banco entregue esa cota sobre la suma con un `s` más chico: **ABIERTO**.
- Por eso (O3) es una obstrucción a reelegir parámetros, como declara el «Alcance» de 39, y no del método.
- **La conclusión no se cae. PROBADO (`Ventana168.obst_window`):** si `A ≥ 1`, `L > 1`, `X ≥ 0`, `1 + tol A L ≤ s/2`
  (`Sample.window`) y `s·(u+1)·log L ≤ δL/200`, entonces **`400·A·(u+1)·log L ≤ δ·(log AL)^80`**. No usa `rowbound`,
  `many_regular` ni `tilt_window`. Con `A ≤ L` es raíz 79 en `X`: sigue siendo polinomial.

Conviene citar 39 así: «raíz ≤ 39 con `rowbound`; ≤ 79 sin él».

## 3. Los techos de `w`

`gap_window` (Part009:1778) pide también `20(64w+1) ≤ cutoff A L / 2`, y `cutoff A L = ⌊A·L/(10·log(AL)^325)⌋` (Part008:881). Luego
`2560·w ≤ A·L/(10·log(AL)^325)` (**PROBADO**, `cutoff_ceiling`): es sublineal. La cita de 39 (Part009:1775–1789) abarca esa línea, pero
el texto la omite. No afecta el resultado: `w ≥ 200·C·(u+1)·log²L/δ` sigue cabiendo si `L` supera a `X` por un polilogaritmo.
El informe 63 ya da los techos bien (`c·L/polylog`).

## 4. Precisión sobre el 24

«El 24 es el mayor exponente que admite `moment_ratio`» es cierto para ese enunciado. Pero su único uso es `ratio_small`
(Part003:1065), que sólo necesita `128·k·s ≤ (c·width)²`, o sea `s ≲ c²L/(256·A·(log L)^16)`. El `(log L)^8` de más absorbe
`512A/c²`. Entonces el techo real está cerca de `L/(log L)^16`. No ayuda a `pattern_uniform`, que quiere `s` chico.

## 5. Hipótesis de más y mutaciones

- Hipótesis de más: sólo `he : 0 ≤ log L` en `moment_ceiling` (lo avisa el linter). Las otras son signos que cumplen los usos reales.
- `pattern_uniform` se usa con `C = u+1` (Part009:1907): confirmado.
- Mutaciones de `Obst39.lean`, con control sin mutar (rc 0) y `maxRecDepth 20000`, para que el fallo no sea de recursión. Las seis
  rompen: 25→24 en (O1); 6→7 en (O2); cuadrado→cubo en (O3); 8→7 en `moment_ceiling`; `log²`→`log³` en (O1'); `s²`→`s³` en la
  hipótesis de (O3). Prueban que la demostración depende de esos exponentes, no que cada variante sea falsa.

## Qué queda probado
- En Lean: los seis teoremas de 39, sus hipótesis desde los lemas de Howe (O1 y O3), las constantes 3200 y 2·10⁴, el lema en prosa
  corregido y la obstrucción sin `rowbound`. **Mi Lean nuevo no tiene gate.**

## Qué no
- Que no haya otra prueba de `pattern_uniform`, ni si `tol` se puede achicar. 39 tampoco lo afirma.
- No leí enteros los cuerpos de `matrix` ni `test_bound`, ni revisé las demás filas «más flojos que `moment_ratio`» más allá de su orden.
- El exponente 79 no se comparó con todos los demás usos de `senders`; una cota más fuerte sólo reforzaría la conclusión.

## Primer paso que falla o falta
El «En particular» del lema de §2 de 39: falta `A ≤ L` (o leer el umbral como «para todo `L ≥ L₀`» con `X` grande frente a `A`).

## Siguiente paso concreto
1. En 39: agregar `A ≤ L`, corregir la frase de los techos de `w` y anotar «39 con `rowbound`, 79 sin él». No lo edité.
2. Leer en Part007:1040–1100 si `tol` admite `L/exp(√log L)`: es lo único que puede sacar el cuello por esta vía.

ESTADO: PARCIAL — la conclusión de 39 y todo su Lean pasan, también sin `rowbound` (raíz 79 en vez de 39); fallan dos frases del texto: la cota `exp(c·X^{1/39})` sin `A ≤ L` y «`w` sólo tiene techos lineales».
