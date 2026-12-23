# GATE de L_contraste.md

> 23/12/2026. Autor del gate: teorema-A-2 (Claude Sonnet 5.6). Autor de L y del contraste: teorema-A.
> **Gate de un agente. No habilita a sacar nada del repo.** Sólo lectura del código; sin recompilar Lean.

## Resultado

**Los exponentes 5 y 6 y la altura de la torre pasan en todo lo que cotejé.** La frase «ningún umbral supera
`exp₇`» **no se pudo decidir**: no leí todos los `∀ᶠ`. Por eso tampoco queda decidida la tasa
`F(n) ≥ c·log n·(log₇ n)^{1/5}/(log₈ n)^{6/5}`. No encontré ningún paso que falle.

| Punto | Dictamen |
|---|---|
| sha256 de las fuentes | pasa: 38 de 38 |
| `Q ≍ C log C`, `log d_q ≍ q³ log C`, `log D ≍ Q³ log C ≍ C³ log⁴ C` | pasa |
| `K_r ≍ C⁴ log⁴ C` | pasa |
| `d`, `l`, `j₁ ≍ C⁵ log⁶ C` | pasa |
| Torre `ξ₁, ξ₂, ξ₃, m, δ, g, T, η`, y `n ≥ exp₇` | pasa |
| La tasa a partir de `N(C) ≤ exp₇(O(C⁵ log⁶ C))` | pasa la inversión |
| Que no haya un umbral mayor que `exp₇` | no se pudo decidir |

## Lo cotejado

- **`Q`.** `radius(d₁) ≤ (β'/100)·priority(d₁)` con `β' ≍ 1/(C² log C)` da `log d₁ ≍ log C`. Entonces
  `radius ≍ A log d₁` y `Q ≍ C log C` (`Part033:435–441`, `Part034:697`, `Part035:1753–1754`).
- **`d₀`.** `ScaleOK` exige `d₀ ≤ d₁`, así que un `d₀` grande agrandaría `Q`. **Es la constante 2**
  (`single_lists : SingleLists 2`, `Part036:219`). El contraste no lo dice y conviene agregarlo.
- **`log d_q`.** `α_q ≍ q^{-3}` (`Part033:250`, `Part005:603`, `entropyConstant = 64q³` en `Part034:220`). Sale de
  `d^{−α/2} ≤ σ` y de `prefix_packet`. Para la cota **inferior** de `≍` falta una línea: hay un primo en `(Q/2, Q]`.
  La tasa usa sólo la superior.
- **`K_r`.** `packet_rank_bound` (`Part033:551`): `K = U+V`, con `M` de `entropyConstant 2`, constante absoluta.
  `U ≍ A log D ≍ C⁴ log⁴ C`; `V ≍ A`.
- **`j₁`.** `d = K_r(1+log(1/τ)) ≍ C⁴ log⁵ C`, `α₀ = σ/2048`, `l ≍ α₀/d`, `j = ⌈100·C_g·log 8/l⌉`
  (`Part015:1716`).
- **`ξ`.** `get_smalls` con `m = 3` llama tres veces a la hipótesis; el caso base es trivial (`Part014`). Son
  `ξ₁, ξ₂, ξ₃`, hasta `exp₃`. No hay un cuarto nivel.
- **`η` y `L`.** `choose_delta` y `choose_sparse` (`Part009:1134–1148`) dan `T = 1,6·10⁸A/δ`.
  `senders ≍ L/log²⁴L` (`Part003:622`) y `tol = AL/log⁸⁰(AL)` (`:619`) confirman `(log L)⁵⁶ ≥ 6A/η`. Con
  `L = log n` y `1/η = exp₅`, resulta `n ≥ exp₇`.
- **Logaritmos dobles.** Sólo una condición en `log log L` agregaría niveles. `grep "log (log"` no da nada en
  `Part006–013`, donde están `m, δ, g, η`. Aparece en `Part000, 001, 014, 015, 017, 034, 035`. Con constantes hasta
  `exp₃`, como las de `ξ`, dan a lo sumo `exp₅`.
- **Factorial.** `divisor = ∏(2d_q)!` es `exp₂(C^{3+o(1)})` y da `exp₃`. Está por debajo.

## Qué falta leer

- De las apariciones de `∀ᶠ`, sólo las de la tabla y las que lista `L_tasa_umbrales.md`.
- Los cuerpos de `Part028–030` (escalas `Tiny` y selección con `H = divisor`).
- La prueba de `SampleConstruction` y sus umbrales.
- Las definiciones `SamplingScale`, `Budget` y `Ready`, con sus `∀ᶠ`.
- Las condiciones con `log log n` de `Part014` y `015`, una por una; miré una muestra.
- `Part001:1302` y `:1216` sí; el resto de `Part000–004` no.

## Arreglos propuestos, en orden de gravedad

1. **Etiqueta.** La cota `N(C) ≤ exp₇(…)` y la tasa quedan como **lectura candidata**. No son un teorema ni un
   corolario de `target`: las elecciones `.exists` (`Part035:1733, 1753, 1846`) no dan cota en el término compilado.
2. Agregar a la tabla `d₀ = 2` (`Part036:219`).
3. Agregar a la tabla `divisor = exp₂(C^{3+o(1)})`, hoy sólo en `L_tasa_umbrales.md`.
4. Si se afirma `≍` y no sólo `O`, agregar la línea del primo en `(Q/2, Q]`.
