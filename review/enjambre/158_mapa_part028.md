# 158 · Mapa de `Part028.lean`

Fuente leída: `~/howe82/Conjectures/Erdos/P82/Part028.lean` (2137 líneas; el proyecto existe, sólo lectura, nada
recompilado). Un agente (Fable 5.2), sin gate. Sesión retomada tras un corte; la anterior no había dejado archivo.

**Alcance de la lectura.** Leídas línea por línea: 1501–2137 (las seis secciones `DirectScale`, 60 lemas) y
388–700 (colas exponenciales y `TagBound.original`). Del resto (1–387, 700–1500) leí los **enunciados** de las
declaraciones citadas abajo, no las pruebas. El archivo tiene 123 `theorem` y 53 `def/abbrev/structure`.
Todo lo de abajo es «leído en la fuente» salvo lo marcado como *inferencia*.

## 1. Qué hace el archivo

1. Es un archivo de **plomería probabilística y de escalas**, sin ningún teorema de grafos de fondo: veinte secciones
   `Source…` en cuatro espacios de nombres (`Selection.Law/Spec`, `Schedule`, `TagBound`, `DirectScale`).
2. `Selection.Law/Spec` (1–387, 950–1101, 1402–1500): leyes finitas por «paquetes» (`packets`, `jointSigma`),
   especificaciones `Fixed`, etiquetas limpias (`Clean`, `rare_tags`) y el paso de `OnePacket` (Part027) a una
   especificación `Single`/`Encoded` con densidad `≤ 2·C^{|Z|}` contra el producto.
3. `Schedule` + `TagBound` (388–949, 1102–1401): Chernoff casero (`exp(t f) ≤ exp(t²)`), cola `2·exp(k t² − t u)`
   para puntajes de adyacencia, y la cota de unión `cost` que da un muestreo `GoodOriginal` (inyectivo, grados
   en ventana, pocas filas malas) a partir de pozos `TagPools`/`Sampler`.
4. `DirectScale` (1501–2137): el **cálculo asintótico**. Define `Tiny f` (`f ≤ x^a` eventualmente, para todo
   `a > 0`), `Small`, `original A L = ⌈A·L⌉` (el tamaño `k` del objeto, **lineal en `L = log n`**), `cycles`,
   `score`, `error`, y junta todas las desigualdades de holgura en la estructura `Ready` (`ready_eventually`).
5. Cierra con `message_bound`: el número de mensajes `(1+H·k)^{T·J·J} ≤ exp(L/Z)`, es decir `n^{1/Z}`, y
   `tiny_cost`. Lo consumen Part029 (programación), Part030 (constantes), Part032 y Part035.

## 2. Definiciones y lemas principales (20)

| # | Línea | Nombre | Enunciado en una frase |
|---|---|---|---|
| 1 | 84 | `Law.packets` | Ley sobre `Z → P` que es producto de leyes por paquete vía una biyección `Z ≃ Σ i, J i`. |
| 2 | 143 | `Spec.Fixed` | Todos los puntos del soporte de `ν` tienen igual conteo, igual puntaje por bloque y igual etiqueta en cada coordenada. |
| 3 | 227 | `Spec.rare_tags` | Si repetir etiqueta dentro de un paquete tiene prob. `≤ a` y acertar una etiqueta dada `≤ b`, y `|I|·a + |I|²·L·b ≤ ε/4`, entonces la muestra no es `Clean` con prob. `≤ ε/4`. |
| 4 | 256 | `Spec.Margin` | Paquete de hipótesis numéricas: `1 ≤ C`, `0 ≤ ε ≤ 2`, `3κ + η ≤ ε/2`, y `need → H·rep + H³·hit ≤ ε/4`. |
| 5 | 329 | `Spec.score_lengths` | La media del puntaje total bajo la ley por paquetes dista de `p·|Z|` a lo sumo `(ε/2)·|Z|`. |
| 6 | 423 | `Schedule.exponential_coordinate` | Si `|f| ≤ 1`, media cero y `|t| ≤ 1`, entonces `E exp(t f) ≤ exp(t²)`. |
| 7 | 457 / 487 | `centered_tail` / `score_tail` | Para suma de `|I|` coordenadas independientes en `[0,1]` con medias a `δ` de `p`: `P(|Σ − |I|p| ≥ u + |I|δ) ≤ 2·exp(|I|t² − tu)`, todo `t ∈ [0,1]`. |
| 8 | 407 | `Schedule.small_potential` | Markov: si `E f_i ≤ 13 b_i`, entonces `Σ f_i ≤ 1000 Σ b_i` con prob. `≥ 1 − 13/1000`. |
| 9 | 535 / 600 | `TagBound.tail` / `degree_tail` | `tail k t u := 2·exp(k t² − t u)`; el grado de `x_i` dentro de la muestra se desvía más de `u + |I|δ + 1` con prob. `≤ tail`. |
| 10 | 636 | `TagBound.GoodOriginal` | Muestra `x : I → V` inyectiva, con todos los grados internos a `U+1` de `p|I|` y, para cada emisor `s`, prob. `≤ η` de fila mala. |
| 11 | 661 / 665 | `TagBound.cost` / `original` | `cost = k²M + k·tail + N·J·2·tail/η`; con pesos `≤ M` y tipicidad, `P(GoodOriginal) ≥ 1 − cost`. |
| 12 | 925 | `GoodOriginal.specifications` | Si la especificación tiene densidad `≤ C` contra el producto, falla con prob. `≤ |S|·C·|Z|·η` (enunciado leído hasta la cota; conclusión no leída entera). |
| 13 | 959 / 974 | `Spec.Encoded` / `Single` | Especificaciones registradas con densidad `≤ F`·producto, conteos en `[0,|Z|]` y media de conteos a `δ` de `p|Z|`. |
| 14 | 1075 | `Spec.encode` | De una familia de `Single` por emisor se arma un `Encoded` (códigos locales, `mask` fuera del bloque dueño). |
| 15 | 1277 / 1302 / 1321 | `Control.TagPools` / `Sampler` / `from_pools` | Pozos `Q_t ⊆ R` disjuntos, de igual tamaño `≥ size`, con traza prescrita sobre un `H` incrustado y enlaces a `error·|Q|` de `p|Q|`, `p ∈ [ρ/2, 1−ρ/2]`; `Sampler` es lo mismo como estructura. |
| 16 | 1385 | `Sampler.concentration` | `original` instanciado en pozos: `M = m⁻¹`, `P(GoodOriginal) ≥ 1 − cost(|I|,|J|,|S|,m⁻¹,t,u,η)`. |
| 17 | 1461 | `Spec.draw_single` | De `OnePacket` + `Fits` + `Margin` sale una ley `ψ` con `Single … (2·C^{|Z|}) (ε·|Z|)` y etiquetas inyectivas bajo `need`. |
| 18 | 1507 / 1616 / 1579 | `Tiny` / `Small` / `original` | `Tiny f`: `∀ a>0, ∀ᶠ x, 0 ≤ f x ≤ x^a`; `Small` lo mismo para `ℝ → ℕ`; `original A x = ⌈A x⌉`. |
| 19 | 1962 / 1977 | `Ready` / `ready_eventually` | Once desigualdades de holgura entre `k, J, H, R, T, f, θ, C`; valen eventualmente con `k = ⌈AL⌉`, `T = cycles k J H`, si `J, H, F, R` son `Small` y `100 ≤ θ·H`. |
| 20 | 2102 | `DirectScale.message_bound` | Eventualmente `(1 + H·k)^{T·J·J} ≤ exp(L/Z(L))` para toda `Z` `Tiny` positiva. |

Otros que conviene conocer: `control_power` (1653), `cycles_bounds/large/small/error` (1680–1745),
`potential_window` (1768), `row_window` (1788), `local_window` (1903), `Ready.split_point` (2022),
`Ready.by_block` (2038), `tiny_cost` (2129).

## 3. Constantes numéricas y parámetros

| Línea | Constante | Dónde |
|---|---|---|
| 1579 | `k = original A L = ⌈A·L⌉` | tamaño del objeto: **lineal en `L`** |
| 1670 | `cycles k J H = ⌈k^{99/100}/(J·H)⌉` | número de ciclos `T`; entonces `T·J·H ≈ k^{99/100}` |
| 1673 | `score C k = C·k^{31/32}` | ventana de desvío de puntaje |
| 1676 | `error C k H f = 1 + f + H + C·k^{31/32}` | error total admitido |
| 1727 | `1 + 31/32 < (99/100)·2` | la desigualdad que hace cerrar `10·k·error ≤ T²` (holgura de exponente `1,98 − 1,96875 = 0,01125`) |
| 1655–1656 | `max 128 (2/ρ) (1/σ) ≤ k^{1/128}` y `(k^{1/128})^{80} ≤ L` | `control_power`; usa `80/128 < 1` |
| 1755 | `rate θ J H = θ/(1000·J·H)` | tasa del potencial |
| 1758 | `tolerance θ J = θ/(1000·J)` | |
| 1761 | `triangles θ = ⌈2/θ⌉` | |
| 1764 | `budget H β = 2H/β + √H` | |
| 1771–1774 | `θH/8`, `/6`, `/30`, `θH/4` | `potential_window` |
| 1789–1793 | `ρ/100·H ≥ 100`, `ρ/10`, `5·(ρ/100)`, `73`, `/8`, `+4` | `row_window` |
| 1965, 1971–1973 | `10 ≤ T`, `100 ≤ θH`, `8·J·(T·J·H) ≤ θk`, `10·k·error ≤ T²` | campos de `Ready` |
| 2039 | `4k ≤ J·cL` | hipótesis de `by_block` |
| 407–409 | `13`, `1000`, `1 − 13/1000` | `small_potential` |
| 425 | `exp(t²)` (no `exp(t²/2)`) | `exponential_coordinate` |
| 535 | `tail = 2·exp(k t² − t u)` | |
| 256–264 | `3κ + η ≤ ε/2`, `ε ≤ 2`, `H·rep + H³·hit ≤ ε/4` | `Margin` |
| 1461 | densidad `2·C^{|Z|}`, error de media `ε·|Z|` | `draw_single` |

Parámetros libres que el archivo no fija (los fija quien llama): `A, θ, C, β, ρ`, las funciones `J, H, F, R, Z`
(sólo se pide `Small`/`Tiny`), y `t, u, η, M` del `cost`.

## 4. Cada `∀ᶠ` (todos en `atTop`, variable real `x` o `L`)

Hay 17 enunciados con `∀ᶠ` (más su uso interno en `filter_upwards`). **Ninguno tiene umbral explícito**: todos
descansan en `Tiny`, que es existencial en el umbral.

| Línea | Lema | Condición |
|---|---|---|
| 1508 | `Tiny` (def.) | `0 ≤ f x ≤ x^a`, para cada `a > 0` |
| 1528 | `Tiny.mono` (hip.) | `0 ≤ g x ≤ f x` |
| 1573 | `Tiny.absorb` | `f x · x^a ≤ x^b` si `a < b` |
| 1582 | `original_bounds` | `A x ≤ ⌈A x⌉ ≤ (A+1)x`, `1 ≤ ⌈Ax⌉`; umbral explícito en la prueba: `x ≥ max(1, 1/A)` |
| 1592 | `Tiny.original_le` | `f x ≤ k^a` |
| 1601 | `Tiny.original_absorb` | `f x · k^a ≤ k^b` |
| 1645 | `Small.scale` (hip.) | `0 < τ L` |
| 1654 | `control_power` | `max 128 (2/ρ) (1/σ) ≤ k^{1/128}` y `k^{80/128} ≤ L` |
| 1694–1695 | `cycles_large` | hip. `0 < J L`, `0 < H L`; concl. `f L ≤ cycles` |
| 1705–1707 | `cycles_small` | `z L · (T·J·H) ≤ k` para `z` `Tiny` |
| 1720–1721 | `cycles_error` | `10·k·error C k H f ≤ T²` |
| 1979–1981 | `ready_eventually` | hip. `0 < J`, `0 < H`, `100 ≤ θ·H L`; concl. `Ready …` |
| 2103–2105 | `message_bound` | hip. `0 < J`, `0 < H`, `0 < Z`; concl. `(1+Hk)^{T J J} ≤ exp(L/Z)` |
| 2130–2131 | `tiny_cost` | hip. `0 < Z`; concl. `B L ≤ L/Z L` |

Umbrales (*inferencia mía, no calculada en Lean*): `control_power` pide `k^{1/128} ≥ 128`, o sea
`k ≥ 128^{128} = 2^{896}` y por lo tanto `L ≳ 2^{896}/A`: es `exp₂` de una constante, muy por debajo de `exp₄`.
`cycles_error` pide `10·(1+f+H+C)·(J·H)² ≤ k^{0,01125}`: con `J, H` polilogarítmicas en `L` el umbral es
`L ≥ (polilog)^{89}`, no agrega un piso de exponencial; con `J` o `H` iguales a `L^{o(1)}` de crecimiento lento
el umbral lo dicta la función concreta que se enchufe, **y eso se decide en Part029–Part035, no acá**.

## 5. Dependencias

**Hacia atrás.** Importa sólo `Part027` (y por él la cadena). Usa de Part027: `OnePacket`, `Fits`, `mean_lengths`,
`Law.tag_collision`, `lengths`; de Part000: `Law` (y `Law.resample_one`, `mean_comm`, `prob_or`,
`prob_exists_le`, `product`, `bind`, `map`); además `Record.count/score`, `Update.count`, `links`, `Law.cross`,
`Lengths/Index/Slot/Draw/chosen` (no ubiqué su archivo de definición; `grep` de `def count` da varios).

**Hacia adelante** (`grep` en `Part0*.lean`, excluido el 028; Part029 lo importa directamente):

| Lema | Usado en |
|---|---|
| `ready_eventually` | Part029:674 (único uso) |
| `DirectScale.message_bound` | Part029:676. (Los `message_bound` de Part030:146 y Part035:1117 son **otro lema homónimo**, `Controller.message_bound`.) |
| `TagBound.cost` | Part030:351, 367, 510 (`budget_cost`), 588; Part032:1131 |
| `Sampler.concentration` | Part032:1135; Part035:1617 (vía `a.concentration`, no verifiqué que sea el mismo) |
| `from_pools` | Part032:1020 |
| `Ready.by_block`, `Ready.split_point` | Part032:853, 929 y 883 |
| `control_power` | Part030:79, 460 |
| `tiny_cost` | Part030:179, 191; Part032:1989 |
| `draw_single` | Part035:599 |
| `GoodOriginal.specifications` | Part031 |
| `TagPools` | Part029, Part030 |
| `Margin` | Part030, Part032, Part035 (también aparece la palabra en Part007) |
| `Tiny`/`Small` | Part029, 030, 032, 034, 035 |
| `cycles_error`, `rare_tags`, `score_tail`, `degree_tail` | sin uso fuera del 028 (sólo internos) |

## 6. Dónde se pierde cuantitativamente

1. **`Tiny` (1508) borra toda la información de tasa.** Es «`≤ x^a` para todo `a`, eventualmente», sin umbral ni
   módulo. Todo lo que pasa por `Small J`, `Small H`, `Tiny Z` (o sea `ready_eventually`, `message_bound`,
   `tiny_cost`) sale con un `∀ᶠ` no efectivo. Para leer una tasa hay que reabrir cada uso con las funciones
   concretas. Es la pérdida estructural principal del archivo. PROBADO que es así (definición leída).
2. **`draw_single` (1461): densidad `2·C^{|Z|}`**, exponencial en el número de ranuras `|Z|`. Entra en
   `specifications` (925) como `|S|·C·|Z|·η`, de modo que `η` tiene que ser `≲ C^{−|Z|}/(|S||Z|)`. *Inferencia:*
   esto obliga a `tail ≤ 2η²` (Part030:507) con `η` exponencialmente chico en `|Z|`, y por ahí fija el tamaño de `u`.
3. **`message_bound` (2105–2106): `(1+H·k)^{T·J·J}`** con `T·J·H ≈ k^{0,99}`. El exponente es
   `≈ k^{0,99}·J/H`, el logaritmo `≈ k^{0,99}·(J/H)·log L`, y se pide `≤ L/Z`. Como `k = Θ(L)`, queda
   `Z ≲ L^{0,01}·H/(J·log L)`. *Inferencia:* el `1/Z` es la fracción del exponente de `n` que se gasta en
   mensajes; el `99/100` deja sólo `L^{0,01}` de margen para `Z`. La prueba además tira un factor `H` (2126).
4. **`score = C·k^{31/32}` y `cycles ∝ k^{99/100}` (1670–1673, 1727).** El desvío admitido es `k^{31/32}` cuando
   la cola `2exp(kt² − tu)` ya da algo no trivial para `u ≫ √k`. La holgura de exponente que queda,
   `0,01125`, es lo que absorbe `(J·H)²·(1+f+H+C)`: cualquier potencia de `log` en `J, H` cabe, pero no una
   potencia de `L`.
5. **`exponential_coordinate` (425): `exp(t²)`** en vez de `exp(t²/2)` (Hoeffding da `t²/2` para `|f| ≤ 1`),
   y restringido a `|t| ≤ 1`. Pierde factor 2 en el exponente de la cola, o sea `√2` en `u`. Sólo constante.
6. **`cost` (661): cota de unión con Markov**, `N·J·2·tail/η` (el `1/η` viene de Markov en 688) y `k²M` de
   colisiones. Con `tail ≤ 2η²` queda lineal en `η`. Pérdida polinomial en `k`, no exponencial.
7. **`Margin.reject` (264): `H³·hit`** y `rare_tags` (233) con `|I|²·L·b`: potencias cúbicas del número de
   ranuras contra la probabilidad de acierto. Polinomial.
8. **`control_power` (1655): `k^{1/128} ≥ 128`**, umbral `k ≥ 2^{896}`. Constante enorme pero fija; no sube el
   nivel de `exp_k`.
9. No hay factoriales en el archivo (`grep` de `factorial` y `!`: sólo `by_contra!`). No hay exponenciales
   iteradas ni `log log`. **Este archivo no es un cuello de nivel `exp₄`**: los cuellos conocidos
   (`tilt_window`, `prior_density` Part013:235, `pattern_uniform` Part008:1339) están en otra parte.

## 7. Hasta tres cambios baratos

1. **Hacer `Tiny` efectivo** (ABIERTO, no intentado). Reemplazar `Tiny f` por una versión con módulo explícito,
   por ejemplo `∀ a > 0, ∀ x ≥ X₀(a), 0 ≤ f x ≤ x^a` con `X₀` dado, o directamente la clase
   «`f ≤ (log x)^c` para `x ≥ x₀`». Todas las reglas de clausura (1512–1605) se prueban igual con
   `X₀` compuesto (`mul`: `max` de los dos en `a/2`; `rpow`: `X₀(b/a)`). Es mecánico y es lo único que permitiría
   leer un umbral de `ready_eventually` y `message_bound` sin reabrir Part029–035. No baja ninguna cota por sí
   solo: convierte en tabla lo que hoy es existencial. Es el cambio más útil para el objetivo «que ningún `∀ᶠ`
   supere `exp₄`».
2. **Exponentes `99/100` y `31/32`** (PARCIAL, cuenta no verificada punta a punta). La única restricción que
   los liga *en este archivo* es `1 + 31/32 < 2·(99/100)` (1727) y `99/100 < 1` (1711). Bajar `31/32` (el
   desvío real es `~√(k·|Z|·log C)` por la cola) dejaría bajar `99/100` hacia `(1+s)/2`, y con eso el
   `message_bound` tendría margen `L^{1−c}` en vez de `L^{0,01}` para `Z`. **Aviso:** `score C k` se usa río
   abajo (Part030 `budget_cost`, Part032) y ahí puede haber otra restricción que fije el `31/32`; no lo leí.
   Sin esa lectura esto no pasa de candidato. Y aun si cierra, mejora una constante en el exponente de `n`
   que gastan los mensajes, no el nivel de la torre.
3. **`exp(t²)` → `exp(t²/2)`** en `exponential_coordinate` (425), con Hoeffding. Baja `u` en `√2` para la
   misma cola. Cambio local de un lema; ganancia sólo de constante, y no toca la tasa. Lo anoto como el más
   barato y el menos rentable.

Lo que **no** encontré: un lugar de este archivo donde un cambio barato baje un nivel de exponencial iterada.

## Qué queda probado

- PROBADO (por lectura, sin recompilar): el inventario de las secciones 2–5 corresponde al texto de
  `Part028.lean`; los usos de la sección 5 son resultados de `grep`.
- PROBADO (lectura): el archivo no contiene factoriales ni logaritmos iterados, y todos sus `∀ᶠ` pasan por `Tiny`.

## Qué no

- PARCIAL: las pruebas de 1–387 y 700–1500 no se leyeron; sólo enunciados. No verifiqué la conclusión completa de
  `specifications` (925), `conditional_density` (297) ni `draw_group` (352).
- ABIERTO: qué funciones concretas `J, H, F, R, Z` se enchufan (se decide en Part029–035) y por lo tanto el
  umbral real de `ready_eventually` y `message_bound`.
- Las estimaciones de umbral de la sección 4 y los puntos 2–4 de la sección 6 marcados *inferencia* son cuentas
  mías a mano, sin control numérico ni Lean.

## Primer paso que falla o falta

Leer en Part029:640–700 y Part030:340–600 con qué `J, H, Z, t, u, η` se instancian `Ready`, `message_bound` y
`cost`: sin eso, el mapa dice *dónde* están las holguras pero no *cuánto* cuestan.

## Siguiente paso concreto

Tabla de instanciación: para cada uso de la sección 5, la función concreta que ocupa cada parámetro `Small`/`Tiny`,
y con eso el umbral de `L` de `control_power`, `cycles_error` y `message_bound`. Cruzarla con los informes 20–33 y
45 (umbrales) de `review/enjambre/`, que no consulté en esta sesión.

ESTADO: PARCIAL — mapa de lectura: 20 declaraciones principales descritas (más unas 15 mencionadas) de 123 lemas y 53 definiciones; pruebas leídas enteras sólo en 388–700 y 1501–2137.
