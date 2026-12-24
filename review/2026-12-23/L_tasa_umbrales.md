# L · Umbrales de la prueba: ¿qué tasa sale?

> **Etiqueta aceptada: ver `review/enjambre/LEEME.md`; lo no revisado por otro agente es PARCIAL.** La frase sobre el «piso natural `exp₃`» quedó caída el 24/12 (informes 04 y 16 del enjambre).

23/12/2026. Autor: teorema-A (`claude-opus-5-6`). **Estado: LECTURA CANDIDATA; gate de un agente (`GATE_L.md`);
no decidido que nada supere `exp₇`.** Lectura a mano del Lean; nada de esto está formalizado. Rutas relativas a `Conjectures/Erdos/P82/`.

> **Corregido tras el contraste con el código (23/12, `L_contraste.md`):**
> - El exponente que faltaba sale, como lectura candidata: `N(C) ≤ exp₇(O(C⁵ log⁶ C))`, o sea
>   `F(n) ≥ c·log n·(log₇ n)^{1/5}/(log₈ n)^{6/5}`. Vale con la misma salvedad del punto 2.
>   No es un teorema ni un corolario de `target`.
> - `envelope` no cambia el exponente `K`, como decía esta nota: una potencia fija de `exp₅` se absorbe en el `O(·)`.
> - La cuenta toma escalas mínimas admisibles donde el código usa elección clásica (Part035:1733, 1753 y 1846).

## Resultado
Escribo `L = log n`, `exp_k` para la exponencial iterada `k` veces y `log_k` para el logaritmo iterado `k` veces.

1. **La lectura tentativa de E, `(log₃ n)^c`, no sale de esta prueba.** E no contó cuatro exponenciales.
2. **Tasa candidata (no es un teorema ni un corolario de `target`).** Siguiendo las constantes tal como el código las elige, el umbral es `N(C) ≤ exp₇(C^K)`, con `K`
   absoluta. Equivale a:

   > existen `c > 0` y `n₀` tales que, para todo `n ≥ n₀`, `F(n) ≥ log n · (log₇ n)^c`.

3. **Obstáculo para mejorarla sin cambiar la prueba:** `CBS.tilt_window` (Part008:1032), alimentado por
   `Arc.choose_width` (Part009:1793), `eventually_row_bound` (Part013:397) y la recursión de `get_smalls` (Part014:1930).
   Con esas elecciones, el umbral también es al menos `exp₇(C^{K'})`.

El punto 2 es una cota superior: depende de que ningún umbral sin leer supere `exp₇`. El punto 3 sólo depende de la
cadena de abajo. Es un límite de **esta escritura** de la prueba, no de `F(n)`.

## La cadena dominante

| # | Lema | Qué elige | Tamaño |
|---|---|---|---|
| 0 | `Rich.scales` (Part001:1288) | `σ`, `ρ` | `1/σ`, `1/ρ` = `C^{O(1)}` |
| 1 | `extraction_of_ggmt` (Part015, ~1720) | `1/ξ = 128·4^j`, `j ≍ D/α` | una exponencial en `1/α` |
| 2 | `get_smalls` (Part014:1930), con `m = 3` en `pool_lemma` (Part015:113) | repite 1 con `α ← min(α/2, ξ/4)` | `1/ξ = exp₃(C^{O(1)})` |
| 3 | `choose_depth` (Part008:417), `eventually_row_bound` (Part013:397) | `m = 2^{j+1}`, `j ≍ (1/l)·log(D/ξ)`, `l ≍ ξ/D` | `m = exp₄` |
| 4 | `Support82.choose_delta` (Part009:1134) | `δ = ξ'/(100(m+1))` | `1/δ = exp₄` |
| 5 | `choose_sparse`, `choose_width` (Part009:1793) | `T = 2δ/α = 1,6·10⁸·A/δ`; `η = δ/(800A(e^T+g))` | `1/η = exp₅` |
| 6 | `CBS.tilt_window` (Part008:1032) | exige `(log L)^56 ≥ 6A/η` | `log L ≥ exp₅`, o sea **`n ≥ exp₇`** |

Todas las entradas de la última columna son con argumento `C^{Θ(1)}`.

**Por qué el paso 6 cuesta dos exponenciales.** La tolerancia de grados es `~L/(log L)^80` y hay `~L/(log L)^24`
emisores. El cociente es `(log L)^{−56}`: sólo decae en `log L`. Por eso una constante `1/η` se paga en `log log n`.

## Los pendientes que pedía el encargo

| Pendiente | Veredicto | Umbral en `n` |
|---|---|---|
| `Post.parameters` (Part014:1524) | encadena los pasos 3 a 6 | **`exp₇`** |
| `ScaleCB.choose` (Part009:1900) | contiene los pasos 4 a 6 | **`exp₇`** |
| `Tilt.eventually_sampling` (Part012:1155) | constantes explícitas; `1/ρ` es polinomial en `1/η` | no pasa de `exp₇` |
| `affine_tiles` (Part015:1683) | sin constante propia; hereda `piece_rich_scale` (1471) | `exp(C^{O(1)})`; con `reassembly_budget` (1836), `exp₂` |
| `nonbinary_test` (Part033:2044) | `coset_scales` (1651) da `L ≥ exp(C^{O(1)})` | `exp₂` |
| Tipo binario (Part034:48, Part033:2069) | el rango no depende de `τ`; pide `L ≥ 256/τ` | no es cuello |

`far_constants` (Part012:912) alimenta a `envelope` (Part013:21), que vuelve a llamar a `tilt_window`. Como `1/ρ` es
polinomial en `1/η`, no cambia ni la altura de la torre ni el exponente (corregido, ver arriba).

## El factorial que señalaba E
`fixedUnit = ∏(2d_i)!` (Part034:481) es `exp₂(C^{3+o(1)})`. Entra por las escalas `Tiny` (Part028–030), que son
condiciones del tipo `f(L) ≤ L^a` con `f` producto de potencias, constantes y `log L`. Da `n ≥ exp₃(C^{O(1)})`. **Es
real, pero está cuatro exponenciales por debajo del cuello.**

## Otros umbrales leídos
Ninguno supera `exp₇(C^{O(1)})`:
- **Arcos y Fourier:** `arc_loss_small` (lineal en `g`), `near_uniform`, `mid_uniform`, `pattern_uniform`,
  `norm_power`, `support_decay`, `gap_window`.
- **Condicionamiento:** `eventually_condition`, `eventually_allowed`, `eventually_caps`, `sides_size`, `gp_comparison`,
  `countWords_le`, `ratio_lean`.
- **Ajuste:** `tuningA`, `tuningB`, `eventually_slack`, `finish_budget`, `budget_strict`, `ordinary_balance`,
  `error_window`.
- **Densidad previa:** `prior_density` (Part013:235), con `(log L)^4 ≥ 8·2^{d+1}a/δ`: queda en `exp₆`.
- **Series y conteos:** `eventually_room`, `eventually_scales`, `eventually_power`, `eventually_ordinary_counts`.
- **Banco y palabras:** `scaled`, `slots`, `trial_estimates`, `eventually_scale`, `scaled_words`. Sus constantes
  existenciales son absolutas: no dependen de `C`.

No encontré ultrafiltros ni un paso no efectivo. La compacidad que vi es `box_compact` (Part002:972) y mínimos finitos.

## De `N(C)` a la tasa
Si `N(C) ≤ exp₇(C^K)` para todo `C ≥ C₀`, dado `n` se toma `C = (log₇ n)^{1/K}`. Entonces `n ≥ N(C)` y el teorema da
`F(n) ≥ C·log n`. Es la tasa del punto 2, con `c = 1/K`. No calculé `K`.

## Dónde se puede recortar (ideas, sin probar)
1. **`tilt_window`:** una tolerancia que gane una potencia de `L`, y no de `log L`, ahorraría una exponencial. Choca con
   el error `(log log n)^{−B}` de los bloques; habría que rehacer las escalas.
2. **`choose_width`:** `e^T` con `T ≍ A/δ` viene de acotar un peso exponencial. Una cota polinomial ahorraría otra.
3. **`get_smalls`:** la recursión `α ← ξ/4` cuesta dos. Extraer los tres bloques con el mismo `α` las ahorraría.

Aun con las tres quedaría `exp₃`, que es también el orden del factorial. **Ése sería el piso natural del método, y
coincide con la lectura de E.** Ninguna de las tres está probada como posible.

## Control numérico
`l_controles.py`: 4 controles, 0 fallas. Comprueba las desigualdades de `choose_sparse`, `choose_width` y
`far_constants` con las fórmulas transcriptas, y muestra el crecimiento de la recursión con constantes de juguete. No
prueba la cadena.

## Qué falta leer (según `GATE_L.md`)
- De las apariciones de `∀ᶠ`, sólo están leídas las de las tablas y listas de esta nota y de `L_contraste.md`.
- Los cuerpos de Part028–030: escalas `Tiny` y selección con `H = divisor`.
- La prueba de `SampleConstruction` y sus umbrales.
- Las definiciones `SamplingScale`, `Budget` y `Ready`, con sus `∀ᶠ`.
- Las condiciones con `log log n` de Part014 y Part015, una por una.
- Part000–004, salvo lo citado en las tablas.

## Qué no se verificó
- **No se leyeron las ~189 apariciones de `∀ᶠ` una por una.** Leí las que reciben constantes dependientes de `C` en la
  cadena y las de la lista. El punto 2 queda condicionado a que las demás no superen `exp₇`.
- De las escalas `Tiny` leí los enunciados y las pruebas principales, sin calcular sus exponentes.
- No se formalizó ninguna cota ni se compiló nada para este informe.
- El gate es de un solo agente y no habilita a sacar nada del repo.
