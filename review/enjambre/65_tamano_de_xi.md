# Encargo 65 · ¿Puede `1/ξ` ser polinomial en `C`?

24/12/2026. Autor: frente 65 del enjambre (Opus), un agente, sin subagentes. **Sin gate.**
Fuente: `~/howe82` (existe; sólo lectura; nada editado ni recompilado) y `review/enjambre/_gate_lean/Flat03.lean`.
Rutas relativas a `~/howe82/Conjectures/Erdos/P82/`. Sin cómputo: no hay script.
Esta sesión se cortó una vez (límite de uso) y siguió desde el borrador inicial.

## Respuesta corta

1. **De dónde sale la exponencial (PROBADO, cotejado contra el Lean):** `ξ` es el exponente de
   `opRate (log n/4) j = 3·exp(−(log n/4)/(16·4^j))` (Part015:513), con `j = depth`. El factor `4^{−j}` viene de
   usar momentos de orden `2^{j+1}` de cada lado (`log_sign_moment`, `vertex_le` → `rate R j = exp(−R/(4·4^j))`,
   Part015:468). `j` tiene que cumplir `100·H·log 8 ≤ l·j` (`cap_energy`, Part008:100–116), porque la cota que el
   código tiene del déficit de entropía de `dyad p j` decae como `2R·exp(−l·j/(100H))` (`cap_decay`, Part008:72).
   Así que `log(1/ξ) ≍ j ≍ H/l`.
2. **Dentro de esa cadena no se puede bajar `depth` a `O(log(H·D/σ))` (PROBADO, §2):** (a) cualquier `j` que dé
   ganancia positiva con `cap_decay` cumple `j > 100·H·log 2/l`; (b) **el cap no puede ser mayor que
   `l ≤ log n/log|F| ≈ 1/(4D log 2)`** en la aplicación de `four_at_once`: se ve con el subgrupo trivial, para
   cualquier norma o extracción que mantenga la definición `Cap`. Juntas dan `1/ξ ≥ exp(c·H·D)` con `c ≥ 100`.
   Eso **refuta**, para esta arquitectura (dyádica + `Cap` + `cap_decay`), que «otra norma u otra extracción» baste.
   Lo único que se puede ganar es el factor `σ` de `capL` (de `D/σ` a `D`), y eso **no** da un polinomio.
3. **La pregunta de fondo sigue ABIERTA:** ¿hay otra prueba de la cota `NormLE ≤ n^{−ξ}` de `Four` con `ξ ≥ 1/poly(D)`?
   Hace falta salir de `cap_decay`. Hay que mejorar la contracción por paso, `1 − l/(100H)`, a una constante, o
   cambiar el paso de momentos `2^{j+1}`. No encontré obstrucción al enunciado de `Four` mismo (§4: los ejemplos de
   Krawtchouk que miré dan sólo `ξ ≲ 1/D`).
4. **Qué altura ganaría el umbral (lectura PARCIAL, §3):** aunque `1/ξ` fuera polinomial, el mismo mecanismo vuelve a
   aparecer dentro de `Post.parameters`: `m = 2^{j+1}` y `g`, de `Ent.choose_depth` (Part008:417) con
   `l = capRate ≍ ξ/D`. Con `1/ξ` polinomial, `m`, `δ`, `g`, `e^T`, `η`, `ρ` bajan de altura 2 a altura 1, y los
   cuatro cuellos de 16 (`tilt_window` ×2, `prior_density` ×3, `pattern_uniform`) bajan de `exp₄` a **`exp₃`**.
   Eso empata con lo que 16 toma de 03 y 04 para la rama `SplitLemma` y el factorial (`exp₃`). Para bajar a `exp₂`
   habría que hacer polinomial también `m = 2^{j+1}`: es el mismo problema de profundidad, en `cb_moment`.

## 1. La cadena, línea por línea (leído en esta sesión)

| Paso | Enunciado leído | Dónde |
|---|---|---|
| `capL σ D = min 1 (σ/4096/(4·D·log 2))` | definición | `Flat03`:305 |
| `depth = ⌈100·H·log 8/capL⌉₊` | definición | `Flat03`:307 |
| `xi = 1/(128·2^{2·depth})` | definición | `Flat03`:309 |
| `1/ξ ≤ 128·exp(2 log 2·(100·H·log 8·(1+16384·log 2·D/σ)+1))` | `xi_inv_le` | `Flat03`:316–346 |
| por qué `capL·4D log 2 ≤ σ/4096` | tamaño de la pieza: `power n (σ/4096) ≤ exp(−capL·log|F|)`, `log|F| = 4N log 2`, `N = ⌊D log n⌋` | `Flat03`:398–399, 469–475, `log_card_four` 382–384 |
| uso de `depth` | `hnorm`: `NormLE … (opRate (log n/4) depth)`, y `2·opRate = 6·power n (2ξ)` | `Flat03`:495–504, 527–534 |
| `opRate R j = 3·exp(−R/(16·4^j))` | definición | Part015:513 |
| `rate R j = exp(−R/(4·4^j))` | definición; `vertex_le` da `‖avg‖ ≤ rate R j` si `energy(dyad … j) ≤ exp(−3R/4)` de los dos lados | Part015:468, 1068–1078 |
| `energy(dyad p j) ≤ exp(−3 log|F|/4)` si `100·H·log 8 ≤ l·j` | `cap_energy` | Part008:100–116 |
| `log|F| + log energy(dyad p j) ≤ 2 log|F|·exp(−l·j/(100H))` | `cap_decay` (inducción de dos pasos con `cap_contraction`, factor `1 − 2l/(100H)` cada dos pasos) | Part008:72–99 y las líneas anteriores (`cap_step_numeric`) |
| `Cap p l`: `push p (mk' V) z ≤ exp(l·(log|V| − log|F|))` ∀ `V`, `z` | definición | Part005:598–600 |
| `GGMT m C` (Marton entrópico con constante `C`; acá `C = H`) | definición | Part005:462–466; `exists_ggmt` Part026:1890 |
| `piece_dichotomy` pide `100·C·log 8 ≤ l·j` y da `opRate (log n/4) j` | | Part015:1586–1640 |

Lo que **di por bueno sin releer**: el interior de `bil_le` (Part015:471) y `log_sign_moment` (Part008:331); `cap_contraction` lo leí en la continuación (§5). Sólo uso sus
enunciados. En particular, que el `4^j` de `rate` salga de los momentos `2^{j+1}` es una lectura del enunciado de
`log_sign_moment` (momento `2^{j+1}`, Part008:331; `moment_bound`, Part008:388), no de su prueba.

## 2. Obstrucción dentro de la arquitectura (PROBADO)

**Lema A (cap máximo).** Sea `F` un grupo abeliano finito, `P ⊆ X` finito no vacío, `φ : X → F`, y supongamos
`Cap (push (uniform P) φ) l` con `l ≥ 0`. Entonces `l·log|F| ≤ log|P|`.

*Prueba.* Tomar `V = ⊥` en la definición (Part005:598): `push p (mk' ⊥) z ≤ exp(l·(0 − log|F|)) = |F|^{−l}` para
todo `z`. Si `z = φ(x)` con `x ∈ P`, la masa de `z` es `≥ 1/|P|`. Entonces `1/|P| ≤ |F|^{−l}`. ∎

En `four_at_once`, el cap se pide para el mapa conjunto `c i : V → (Fin 4 → Fin N → ZMod 2)`, `log|F| = 4N log 2`
(`log_card_four`), `N = ⌊D log n⌋`, y `|P i| ≤ n`. Así que cualquier `l` admisible cumple
`l ≤ log n/(4⌊D log n⌋ log 2) = (1+o(1))/(4D log 2)`. Si sólo se proyecta a un par `(i,j)` (`hci`, `Flat03`:498),
la cota es `l ≤ (1+o(1))/(D log 2)`, porque la proyección tiene `log|F| = N log 2`. Por la línea 62 de `Flat03`
(`Cap.map_surj`), el cap del mapa conjunto pasa a la proyección con el mismo `l`, así que proyectar no ayuda a agrandar `l`.

**Lema B (profundidad mínima con `cap_decay`).** Si la única información sobre `dyad p j` es
`log|F| + log energy(dyad p j) ≤ 2 log|F|·e^{−λj}`, con `λ = l/(100H)`, entonces la cota de
`vertex_le`/`bil_le` (energía `≤ |F|^{−θ}` con algún `θ > 0`) exige `2e^{−λj} < 1`, o sea `j > log 2/λ = 100·H·log 2/l`.
El exponente que resulta es a lo sumo `R·θ/(4·4^j)` con `θ ≤ 1`.

*Prueba.* Con `e^{−λj} ≥ 1/2` la cota de `cap_decay` da `log energy ≤ 0`, que es trivial (`energy ≤ 1` siempre).
Entonces no hay ninguna cota de energía `≤ |F|^{−θ}` con `θ > 0` y `rate` no sale. Si `j > log 2/λ`, el factor
`4^{−j}` de `rate` es `≤ 4^{−log 2/λ}`. ∎

**Corolario.** En la cadena `Cap` → `cap_decay` → `cap_energy` → `vertex_le` → `opRate`, aplicada con el cap de
`four_at_once`,

`log(1/ξ) ≥ j·log 4 − O(1) ≥ 100·H·log 2·log 4/l − O(1) ≥ 100·H·log 2·log 4·(4D log 2)·(1−o(1)) − O(1) ≈ 266·H·D`.

O sea, `1/ξ ≥ exp(c·H·D)` con `c ≈ 266`, **sin importar la norma o la extracción**, mientras la pieza tenga que tener
cap para el mapa conjunto en `F₂^{4N}`. El código actual pierde además el factor `σ` (`capL ≍ σ/D`, por el tamaño
de la pieza `n^{−σ/4096}`): ese sí se podría recortar, pero pasar de `exp(H·D/σ)` a `exp(H·D)` no hace polinomial a
`1/ξ`, porque `D` mismo es `≍ σ·X` según 16 (`D/σ ≍ X = C⁵ log⁶ C`, tomado de `L_contraste.md`, sin rehacer).

Alcance exacto: B es sobre **la cota** de `cap_decay`, no sobre la energía real de `dyad p j`. No dice que la
energía verdadera no pueda ser chica antes. Dice que con los lemas que hay no se ve.

## 3. Qué altura ganaría el umbral si `1/ξ` fuera polinomial (PARCIAL, lectura sobre la tabla de 16)

Notación de 16: «altura `k`» = `exp_k(O(X))`. Hoy (02 + 03): `1/ξ` altura 1; `m`, `δ`, `α`, `g`, `e^T`, `η`, `σ_w`,
`ρ` altura 2; los cuellos piden `log L ≥ (altura 2)`, o sea `n ≥ exp₄`.

Con `1/ξ = poly(X)` (altura 0):

- `1/l` con `l = capRate ξ σ D = min(ξ/8, σ/4096)/(2(D+1) log 2)` (Part014:1501): polinomial.
- `m = 2^{j+1}`, `j > (100H/l)·log(4·2D log 2/(ξ'/100))` (`choose_depth`, Part008:417–428, vía `eventually_row_bound`):
  `j` polinomial, **`m` altura 1**. Lo mismo para `g` y `1/δ = (ξ'/100)^{−1}(m+1)`.
- `1/α` (02): polinomial en `1/δ`, altura 1. `T = 40000·log(1+4000A/δ)`: polinomial. `e^T`: altura 1.
  `η`, `σ_w`, `ρ`: altura 1.
- Cuellos: `tilt_window` (`log L ≥ 6A/η`), `prior_density` (`log L ≥ 8·2^{d+1}a/δ*`), `pattern_uniform`
  (`log L ≥ 400(u+1)/δ`): todos `log L ≥ (altura 1)`, o sea **`n ≥ exp₃`**.
- Lo demás que lista 16 queda en `exp₃` o abajo. La rama `SplitLemma` y el factorial están en `exp₃` según 03 y 04,
  y no dependen de `ξ`.

**Resultado de la lectura: `exp₄ → exp₃`** con `1/ξ` polinomial, si ningún `∀ᶠ` sin leer está por encima (los dos
«no decididos» de 16 §4 siguen sin decidir). Si además `m = 2^{j+1}` fuera polinomial, los cuellos bajarían a
`log L ≥ poly`, o sea `n ≥ exp₂(poly)`. Pero `SplitLemma` y el factorial siguen en `exp₃`, así que **el piso sería
`exp₃`**. No hace falta tocar `m`.

Tasa candidata: con `N(C) ≤ exp₃(K₀·X^{k})` (con `k` según cuánto valga el polinomio de `1/ξ`; con `k = 1`), sería
`F(n) ≥ c·log n·(log₃ n)^{1/5}/(log₄ n)^{6/5}`. **Lectura condicional, no teorema:** depende de un `ξ` polinomial que
nadie tiene.

## 4. ¿Hay obstrucción al enunciado de `Four` mismo? (ABIERTO)

Lo que pide `Four` (Part000, `Conclusion.four`): cuatro bloques de tamaño `n^{1−σ/1024}`, con matrices `A` de rango
`≤ D log n` en `F₂`, y `NormLE (sign A) ≤ n^{−ξ}`. Ejemplo que miré en papel (sin prueba completa): `f(S)`, `g(T)` en
esferas de Hamming de peso `w` en `F₂^d`, `d = D log n`. Entonces `sign A` es un bloque de Krawtchouk y su segundo
valor normalizado es del orden de `(1 − 2w/d)^w ≈ exp(−2w²/d)`. Con `C(d,w) ≥ n^{1−σ}`, eso da `ξ ≲ 1/(D·polylog D)`.
Es una cota superior **polinomial** para `ξ`, no exponencial: **no refuta** que `ξ = 1/poly(D)` sea posible. Es
exactamente el tipo de estructura que la extracción tiene que partir, así que la verdad podría estar en `1/poly`.
Una prueba de eso pediría un paso de contracción de entropía con factor constante (no `1 − l/(100H)`) o un argumento
sin momentos `2^{j+1}`. Es un problema del tipo «cotas polinomiales para casi-aleatoriedad de matrices de rango bajo
en `F₂`»: no lo busqué en la literatura en esta sesión.

## Qué queda probado
- La cadena de §1, leída línea por línea: `log(1/ξ) ≍ depth ≍ H/capL` y `capL ≍ σ/D`.
- Lema A (cap máximo `l ≤ log|P|/log|F|`) y Lema B (profundidad mínima con la cota de `cap_decay`). Juntos:
  dentro de la arquitectura `Cap`/`cap_decay`/momentos dyádicos, `1/ξ ≥ exp(c·H·D)`, `c ≈ 266`. **REFUTADO**,
  para esa arquitectura, que otra norma u otra extracción haga polinomial a `1/ξ`.

## Qué no
- **ABIERTO:** que no haya otra prueba de `Four` con `ξ = 1/poly`. El Lema B es sobre una cota, no sobre la energía.
- **PARCIAL:** el `exp₄ → exp₃` de §3 es lectura sobre la tabla de 16, con sus mismas salvedades. No releí
  `eventually_row_bound` ni los «no decididos» de 16 §4.
- No releí `bil_le` ni `log_sign_moment` por dentro (`cap_contraction` sí, §5). Que `D ≍ σX` lo tomo de 16 y de `L_contraste.md`.

## 5. Dónde entra el factor `l` (leído en la continuación)

`cap_contraction` (Part008:13–52) da, con `R = log|F|`, `v = −log energy(p*p)` y `u = −log max p`:
`l·(R − v) ≤ 13·C·(v − u)`. Su única entrada del cap es `cap_entropy` (l. 33–37), que acota
`l·log|F| − l·log|V_s|` por `residual + KL`: **el cap convierte sólo la fracción `l` de la co-dimensión del
subgrupo de Marton en entropía**. De ahí, `R − v ≤ (R − u)·13C/(13C + l)`, contracción `1 − Θ(l/C)` por paso,
y `cap_step_numeric` (l. 54) la escribe como `exp(−2l/(100C))` cada dos pasos. Por eso el Lema B no es un
accidente de constantes: el factor `l` está en la desigualdad de `Cap` (`exp(l·(log|V| − log|F|))`), que es lineal
en `l` en el exponente. Para tener una contracción constante habría que usar una hipótesis de dispersión más fuerte
que `Cap l`. Con `l ≤ 1/(4D log 2)` (Lema A), `Cap` no puede dar más de `1/D` de la co-dimensión. **ABIERTO:** si una
noción de dispersión «relativa» (por ejemplo, cap respecto del subgrupo generado por la imagen, o un cap en entropía
por escala) se conserva en `refine_all` y da contracción constante. No lo probé ni lo refuté.

## Primer paso que falla o falta
Para `1/ξ` polinomial falta un reemplazo de `cap_decay` cuyo déficit baje en `O(log(D/σ))` pasos (contracción con
factor constante, independiente de `l`). Con `Cap` tal como está definido y `l ≤ 1/(4D log 2)` (Lema A), cualquier
contracción `1 − Θ(l/H)` por paso fuerza `exp(Ω(H·D))`.

## Siguiente paso concreto
1. Leer `cap_contraction` (Part008, antes de la l. 60) y ver si la contracción `1 − 2l/(100C)` usa el cap sólo para
   acotar el tamaño del subgrupo de Marton. Si es así, probar una versión con cap «a escala»: déficit relativo en vez
   de absoluto, que daría un factor constante por paso.
2. Gate del Lema A y del Lema B por otro modelo, con el enunciado de `Cap` y de `cap_decay` leídos de nuevo.

ESTADO: PARCIAL — dentro de la arquitectura de Howe (`Cap` + `cap_decay` + momentos dyádicos) `1/ξ ≥ exp(c·H·D)` está probado y no se baja con otra norma ni otra extracción; fuera de ella queda abierto, y un `1/ξ` polinomial bajaría el umbral de `exp₄` a `exp₃` (lectura).
