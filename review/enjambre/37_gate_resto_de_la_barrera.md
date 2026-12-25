# Encargo 37 · Gate: lo que el gate 17 no revisó del informe 05 (R1, R2, T5, D1 y §4–§5)

24/12/2026. Autor: frente 37 (Opus 5.6), una sesión, sin subagentes. Gate de **un** agente; no es el modelo que escribió 05.
Sí es el modelo que escribió 17, así que el punto 5 no es una revisión cruzada entre modelos.
Lo nuevo de acá (§3, §5.2 y el anexo) no tiene gate. `~/howe82` existe y se usó en sólo lectura.

Notación: `k = |X|`, `t = |Y|`, `s = |S|`, `L = log n`, `θ = ρ/100`. Citas `PartNNN:línea`.

## 0. Veredicto

| Punto | Resultado | Etiqueta |
|---|---|---|
| 1. R2 | **pasa**; hay que escribir el rango de `g` (§1) | PROBADO |
| 1. R1 | **pasa** como cuenta, con `log(128g/L)` en lugar de `log(g/L)` y sólo para `g ≲ L^{3/2}/√log L` | PROBADO |
| 2. T5 | **pasa**: las hipótesis están en `Pretrial`, y ahora compila en Lean. Es cota de `Pretrial`, no de `SplitLemma` | PROBADO |
| 3. D1, como cota superior de `A` | **pasa y mejora**: `10¹²·A ≤ ρ²·τ·k^{1/128}` (Lean) | PROBADO |
| 3. D1, como «los exponentes toleran `A ≤ L^{c₀}`» | no se pudo decidir: falta la suficiencia (§3.3) | ABIERTO |
| 3. Ley de presupuesto `m·k^{63/64} ≲ L` | **pasa** para la iteración escrita, leída ahora la prueba | PROBADO |
| 4. §4.1 y §4.2 | **pasan**; §4.1 compila en Lean y §4.2 mejora a `O(1/ε)` | PROBADO |
| 4. §4.3 | es una pregunta, bien rotulada | ABIERTO |
| 4. §5(a), «T1–T4 no lo prohíben» para todo `c < 1` | **falla** para `c > 1/3` | REFUTADO |
| 4. §5(b), «hay que sacar el banco de trazas exactas» | **falla**, incluso en `G(n,½)` (§5.2) | REFUTADO como inferencia |
| 5. Lean del 17 | recompila sin errores; los enunciados dicen lo que el 17 afirma, con una precisión (§6) | PROBADO |

**La conclusión «hace falta otra arquitectura» no queda en pie.** Sí queda que esta escritura no pasa de `L^{1+1/63}` en la
construcción directa (de `L^{1+1/127}` con la cota de §3), ni de `(s+1)^{4/3}` en `HasSample`.

## 1. R2: la riqueza a partir de homogéneos

**Enunciado preciso (PROBADO).** Sea `g = g(n)` con `16L + 2 ≤ g ≤ 2n^{1/4}L + 2` y `p = 2L/(g−2)`, de modo que
`n^{−1/4} ≤ p ≤ 1/8`. A.a.s. `G = G(n,p)` cumple a la vez:
(i) toda clique y todo independiente tienen a lo sumo `g` vértices; (ii) para todo `σ ≥ 0`, todo `ρ ≥ 8L/(g−2)` y todo
`R` con `|R| ≥ √n`, `R` no es `(ρ,σ)`-rico. Por lo tanto es falsa, para `n` grande, toda implicación de la forma «si
`hom(G) ≤ g`, existe `R` con `|R| ≥ √n` que es `(ρ,σ)`-rico» con `ρ ≥ 8L/(g−2)`.

**Rehice la prueba y cierra.**
- Independientes: con `a ≥ 2L/p + 2`, el exponente `a(L − p(a−1)/2)` es `≤ −ap/2 ≤ −L`. Cliques: el tope
  `2L/log(1/p) + 2` es menor, porque `log(1/p) ≥ p`.
- Uniones de cliques iguales: la suma es sobre familias ordenables de `v` vértices, `≤ n^v`, y cubre las particiones.
  Da `Σ_v v·e^{−pv}` desde `v ≥ 2L/p`, que es `O(L·n^{−3/2})`. El informe no explica ese conteo, pero es correcto.
- No riqueza: con `m = |R|`, Chernoff da `exp(−pm(m−1)/6)` contra `e^{mL}` conjuntos, y `pm ≥ n^{1/4} ≫ L`. Tomando `S = R` en
  `IsRich` (Part000:518), quedan `≥ m/2 > m^{1/8}` vértices de grado `< ρm`.

**¿Sirve el testigo?** Sí, para lo que dice. Leí la cadena `solid_bound → Scale.solid → step → iterate → rich`
(Part001:1038–1135): la hipótesis `Bad` sólo entra por conjuntos `Solid`. Tres límites:
- Como `IsRich` se usa con `ρ < 1/4`, el enunciado tiene contenido sólo si `g > 32L + 2`.
- `G(n,p)` cumple `hom ≤ g`, no `F ≤ g`. La frase «tiene otros regulares grandes» no trae prueba ni cita para `p → 0`; no
  se usa en la prueba. No dice nada contra una derivación que use otros regulares.
- Usa `|R| ≥ √n`. Para reservorios de tamaño `r` hace falta `p·r ≫ L`.

## 2. R1 y T5

**R1. Pasa con dos precisiones.** `at_order` (Part001:1262) no es asintótico: vale con `C = g/L` si `L ≥ 256` y `64/ρ ≤ L`.
Con `K` del orden de su cota inferior `128aC` sale `σ ≈ 1/(1024·C·log(128C))` y `ρ ≈ 1/(262144·C²·log(128C))`.
- El informe escribe `log(g/L)`. Es equivalente sólo si `g/L → ∞` (con `C = 10` hay un factor 3).
- La condición `64/ρ ≤ L` pide `C²·log(128C) ≤ L/(1,7·10⁷)`, o sea `g ≲ L^{3/2}/√log L`. Fuera de ahí la fórmula no se aplica.

Entre R1 (`ρ ≈ (L/g)²/log`) y el techo de R2 (`ρ < 8L/(g−2)`) queda un factor `(g/L)·log(g/L)`. Cuál es el orden correcto
está ABIERTO.

**T5. Pasa.** Hipótesis usadas, todas campos de `Pretrial` (Part030:334) o de lo que contiene:

| Se usa | De dónde sale |
|---|---|
| `T² ≥ 10k·error`, `error = 1 + f + H + C·k^{31/32}` | `Ready.errors`, Part028 |
| `C ≥ 3`, `τ ≤ 1`, `n > 1` | `Pretrial.score`, `tau_le`, `large` |
| `(1+Hk)^{TJJ} ≤ exp(τL/4096)` | `Choices.messages`, Part029:828 |
| `T, J, H, k ≥ 1` | `groups`, `owners`, `group_size`, `sender_bound` |

El informe no dice de dónde sale `k ≥ 1`, y sale de `sender_bound`. Lean: `t5` (anexo), `k^{63/64} < L/15000`. Dos aclaraciones:
- En `Pretrial`, `T` y `k` son libres: la cota no depende de `cycles` ni de `k = ⌈AL⌉`.
- La frase «la `SplitLemma` no puede entregar más» es demasiado fuerte. `SplitLemma` es un enunciado; lo acotado es su prueba, que pasa
  por `Pretrial` (`trials_of_single`, Part035). El regular que sale tiene `k + TJH + O(k^{1/128}) ≤ 3k` vértices.

## 3. D1

### 3.1 La cota superior queda probada, y es mejor

> **D1′ (PROBADO, Lean `d1`).** Todo `Pretrial … ρ τ C w D` con `w ≥ 0`, y todo `A ≥ 0` con `A·L ≤ k`, cumplen
> **`10¹²·A ≤ ρ²·τ·k^{1/128}`**.

*Prueba.* `errors` da `T ≥ 5,4·k^{63/64}`; con `capacity : 8J·TJH ≤ θk` queda `43,2·J²H ≤ θ·k^{1/64}`. `charge` da
`J ≥ 16384·A·H/τ` y `margin` da `H ≥ 100/θ`. Se sustituye. ∎

- `w ≥ 0` vale en la instancia: `w = s.W(L)` y `Eligible.cost : 0 < s.W(L)` (Part034:728). `Choices` solo da `w > −1`.
- Como `ρ < 1/4` y `τ ≤ 1`, si `k = ⌈AL⌉` y `A ≥ 1` entonces `A ≤ L^{1/127}`. Es más fuerte que el `L^{1/63}` de T5.
- El `k^{1/100}` del informe sale de `T = cycles`, con exponente `99/100`. `errors` y `capacity` juntas ya dan `1/128`,
  para cualquier `T`. El cuello no es `capacity` sola.
- Con las constantes del reservorio (`ρ ≲ A^{−2}`, `τ ≤ σ/4 ≲ A^{−1}`, para `τ` constante) queda `A⁶ ≲ k^{1/128}`, o sea **`c₀ ≤ 1/767`**, no `1/600`.
- `Pretrial` con `A ≥ 1` y `w ≥ 0` obliga a `k > (1,6·10¹³)^{128}`, es decir `log n > 10^{1600}`. No alcanza tamaños de cómputo.

### 3.2 La ley de presupuesto

El informe la deja PARCIAL porque no leyó la prueba de `PoolLemma`. La leí: `HasSplit`, `iter_classes` (Part014:995–1035) y
`get_ordinary` (Part015:62). Cada bloque se saca con un `RefSplit` y se sigue dentro de `T`, del que sólo se sabe
`|T| ≥ |W|^{1−τ/16}`. Para que el factor `a` por paso esté garantizado hace falta `6a ≤ |W|^{−τ/16}`, y la densidad final pide
`a^m ≥ exp(−L/log L)`. Como `log|W| ≥ (1−σ/16)L`, sale `m·τ ≤ 17/log L`. La prueba de T5, sin usar `τ ≤ 1`, da
`k^{63/64} ≤ τL/15000`. Juntas: **`m·k^{63/64} ≤ L/(800·log L)`**. PROBADO para esa iteración y esa garantía; otra
extracción puede evitarla.

**Corrección a §5(b) de 05:** de ahí no se sigue que `m ≤ L^{o(1)}`. Con `k ≥ L` sólo se sigue `m ≤ L^{1/64}`.

### 3.3 Qué falta

La dirección que falta es la suficiencia: que `A = L^c` con algún `c > 0` sirva. D1′ es sólo una condición necesaria. Sin auditar:
`SelectionWindow`, `ReplayBudget`, `costs` y sobre todo `Eligible` (Part034:724), donde `H` y `W` dependen de `A` y `ρ` por medio de
`TypeChoice`. Que `H` sea `Small` con `A` fijo no controla su tamaño cuando `A` crece. No hay razón para leer D1 como
«toleran hasta `L^{1/600}`».

## 4. §4 del informe 05

- **§4.1. Pasa.** Lean: `rich_regular`. La composición directa da el regular en `G`, no en `G[R]`, porque `HasSample` no obliga a
  sus vértices a estar en `R`. Para tenerlo en `G[R]` se aplica al grafo `G[R]` con `R` total, y la riqueza se conserva
  porque sólo mira aristas dentro de `R`. No da tasa.
- **§4.2. Pasa para `0 < ε ≤ 1/2`** y `n` grande (lo pide el rango de R2). El informe deja `2mq` dentro del máximo y aun así dice que
  el banco es constante. T2′ del 17 lo limpia: `HasSample` certifica menos de `2⌈4/ε⌉ + 2` vértices, sin depender de `n`.
- **§4.3.** Es una pregunta y está rotulada así.

## 5. §5 del informe 05 a la luz del 17

### 5.1 Hacia `(log n)^{1+c}`

La cota `k < (s+1)^{4/3}` del 17, con `s < ¼·log₂ n`, prohíbe `c > 1/3` dentro de `HasSample`. Para `c < 1/3` la condición
necesaria es `ξ ≥ const·L^{−(1−3c)/4}`, más exigente que la de T4. Además, la prueba completa pasa por `Pretrial` con
el mismo `A` salvo constantes, y D1′ corta en `c ≤ 1/767`. Entonces el lema de extracción polinomial **no es el primero** que hace falta:
antes hay que rehacer los exponentes de `Pretrial`. El lema sigue ABIERTO y sería necesario más adelante.

### 5.2 Hacia `n^c`: el banco no es lo que lo impide

El 17 dio un `Ready ∧ CanCorrect` con `s` constante en un grafo artificial, y dejó ABIERTO si eso pasa en `G(n,½)`. Pasa:

> **Proposición (PROBADO en papel, sin gate; usa el Teor. 1.1 de Krivelevich–Sudakov–Wormald).** Sean `S`, `D : Design 2 S` fijos con
> `CanCorrect D 32 2` (existen por `Bank.universal`). Para todo `κ ∈ (0, 1/2)` y `K = K(n) ~ n^κ` con `K ≡ 1 (mod 4)`, a.a.s.
> `G(n,½)` tiene un `Ready G D …` con `|X| = K − 2`, `|Y| = 2` y ese mismo banco. `Assembly.finish` da un regular de `K + 2s` vértices.

*Teorema usado, leído en la fuente (arXiv:0808.2023v1):* «for `k = o(n^{2/3})`, with high probability `G` contains a set of
`k` vertices that span a `(k−1)/2`-regular graph».

*Prueba.*
1. **Banco.** Se parte `V` en dos mitades. A.a.s. la primera contiene inducido el grafo fijo de `216s` vértices que pide `D`. Se fija.
2. **Pools.** La segunda mitad se parte en cuatro partes iguales `A₁, A₀, B₀, B₁`. En cada una se guardan los vértices cuya traza al banco es la
   que corresponde (lado 1, lado 0, palabra `ww 0`, palabra `ww 1`). A.a.s. quedan `≥ cn` en cada una, `c = c(s) > 0`. Las aristas
   dentro de la segunda mitad son independientes de todo lo anterior.
3. **Grupos.** Se elige `δ` con `κ/2 < δ < 1 − 3κ/2`; existe porque `κ < 1/2`. Se forman `M = ⌊c'n^δ⌋` grupos disjuntos de `N ~ n^{1−δ}`
   vértices: `N/K` de `B₀`, `N/K` de `B₁` y el resto por mitades de `A₁` y `A₀`. Como `K = o(N^{2/3})`, cada grupo tiene con
   probabilidad `1 − o(1)` un `K`-conjunto que induce un `(K−1)/2`-regular.
4. **Etiquetas.** Se elige uno de esos conjuntos al azar uniforme. Por la simetría de `G(N,½)` es un `K`-subconjunto uniforme del grupo, sin
   relación con las etiquetas. Los conteos son hipergeométricos: con probabilidad `≥ c''/√K` hay exactamente un vértice de `B₀`,
   uno de `B₁`, y los de `A₁` y `A₀` difieren en a lo sumo 128.
5. **Repetición.** Los grupos son independientes y `M/√K → ∞`: a.a.s. alguno sirve.
6. **`Ready`.** `d = (K−1)/2` es par, `|2d − (|X|+2)| = 1` y todos los déficits son 0. Las demás condiciones las comprueba
   `ready_flat` (Lean, anexo), con `m = 32`, `U = 1`, `R = 32`. ∎

**Qué refuta.** La inferencia de 05 «en grafos genéricos el banco mide `≤ 2log₂ n`, luego hay que sacarlo para llegar a `n^c`». El tamaño del
banco está bien acotado, pero no acota `k`.

**Qué no da.** El conjunto `X ∪ Y` ya era regular y el banco no corrige nada. No es un método nuevo ni dice algo de un grafo
arbitrario. Tampoco contradice T2: esos `Ready` no vienen de un `Sample`.

### 5.3 Qué queda en pie

- **Queda:** T1–T3 mejoradas por el 17, T5, D1′ y la ley de presupuesto, todas como límites de los pasos escritos: elegir por segundo
  momento, `errors`, `capacity`, `messages` y la iteración de `RefSplit`.
- **No queda:** §3.6 y el nivel «arquitectura» de la escalera, ni «imposible con banco de trazas exactas» (P1). La fila «riqueza no
  constante: `L^{o(1)}`» vale porque la prueba pide `H` `Small`; las desigualdades de `Pretrial` permiten `ρ` polinomialmente chico, `ρ ≳ k^{−1/128}`.
- **Lema (T) de §5(b), transversal sin banco:** ABIERTO. No encontré contraejemplo ni prueba. Es una ruta posible, pero dejó de ser obligada; el
  recorte de filas del 17 (§4.1) conserva el banco y es otra. A las dos les falta lo mismo: un grafo arbitrario, no `G(n,½)`.

## 6. El Lean del 17

No hay carpeta `_gate17` en `review/enjambre/`. Extraje el bloque del anexo y lo compilé por entrada estándar, con la misma versión y las mismas rutas que
`lean_suelto.sh`; no usé el script porque exige crear otro archivo. Resultado: `rc=0`, una advertencia de estilo, sin `sorry`, y los tres
teoremas con `propext`, `Classical.choice` y `Quot.sound`.

| Teorema | ¿Dice lo que el 17 afirma? |
|---|---|
| `product_bound` | Sí: `Sample`, `CanCorrect` y `X ≠ ∅` dan `k·t < (s+1)²`. **Precisión:** su comentario dice «sin usar `rowbound`», pero la prueba pasa por `to_ready`, que sí lo usa. El texto del 17 lo admite y afirma en papel que se puede quitar |
| `avg_deficit_le_sum` | Sí: cambia la cota puntual por `|Σ(h_j − t/2)| ≤ t²` y concluye `|media| ≤ 4t`, lo que pide `Centered`. Es el lema local; no recompila `choose` con él |
| `no_bound` | Sí, y el orden de los cuantificadores es el correcto: `S` y `D` se eligen antes que `a`. Grafo de `4a + 4 + 216s` vértices, `|X| = 4a+2`, `|Y| = 2`, déficits iguales a 1 |

**Cierro la precisión:** `product_core` (anexo) prueba `k·t < (s+1)²` sólo con `CanCorrect`, `t ≥ 2`, las condiciones de `w`, `o`, `d`, `R` y
`cost < 1`. Ni `rowbound` ni `to_ready` aparecen. Lo que el 17 decía en papel queda compilado.

## 7. Formato pedido

**Qué queda probado.** R2 con su rango; R1 con sus dos precisiones; T5; D1′ y la ley de presupuesto; §4.1 y §4.2; la proposición de §5.2. En
Lean: `t5`, `d1`, `rich_regular`, `product_core` y `ready_flat`. R1, R2, la ley, §4.2 y §5.2 son en papel.

**Qué no.** La suficiencia en D1. El orden correcto de `ρ` entre R1 y R2. El lema (T), el lema de extracción polinomial y §4.3. Ninguna tasa nueva ni
nada sobre `F(n)`.

**Primer paso que falla.** En 05, §5(b): «hay que sacar el banco de trazas exactas (T2)». T2 acota lo que certifica `HasSample`, y el
paso a la arquitectura no se sigue. En §5(a) falla «T1–T4 no lo prohíben» para `1/3 < c < 1`.

**Siguiente paso concreto.** (1) Gate de §5.2 y del anexo por otro modelo. (2) Etiquetas que propongo para `LEEME.md`: R1, R2 y §4.1–§4.2 PROBADO
(un gate); D1 «PROBADO como cota superior, ABIERTO como tolerancia»; §5(a) y §5(b) REFUTADO en esa forma. (3) Para una tasa mejor, seguir cómo crecen `H` y
`W` con `A` en `TypeChoice`: es lo que decide la suficiencia de D1.

**Fuentes.** *Leído en el Lean:* Part000:455–660; Part001:372–470, 795–830 y 985–1410; Part014:965–1035, 1130–1175 y 1671–1730; Part015:30–145; Part017:500–560;
Part028:1655–1700 y 1960–2000; Part029:636–720 y 800–900; Part030:35–75 y 334–375; Part034:682–735; Part035:1590–2040. *Leído en arXiv:* los enunciados de KSW, no
sus pruebas. *Dado por bueno:* lo que valida el kernel en `~/howe82`. No encontré en el repo un intento previo de §5.2.

## Anexo. Lean

Lean 4.36.0 por entrada estándar contra los `.olean` de `~/howe82`, unos segundos. Sin errores ni `sorry`; una advertencia de estilo. Los cinco teoremas
dependen de `propext`, `Classical.choice` y `Quot.sound`.

```lean
import Conjectures.Erdos.P82.Part030
namespace Gate37
open Real Finset Filter
open Bounty.Regular82 Bounty.Regular82.DirectScale
open scoped Classical
noncomputable section

section Direct
variable {V : Type} [Fintype V] {G : SimpleGraph V} {W : Set V}
  {n k H J Q R T E f : ℕ} {ρ τ C w D : ℝ}

/-- `errors`: `T ≥ 5,4·k^{63/64}`. -/
theorem cycles_ge (h : DirectScale.Ready k J H R T f (ρ/100) C) (hC : 3 ≤ C) :
    5.4 * (k:ℝ)^(63/64:ℝ) ≤ T := by
  have hk : (0:ℝ) < k := by
    have h1 := h.sender_bound
    have h2 : 0 < T*J*H := Nat.mul_pos (Nat.mul_pos (by have := h.groups; omega) h.owners) h.group_size
    exact_mod_cast lt_of_lt_of_le h2 h1
  have he := h.errors
  unfold DirectScale.error DirectScale.score at he
  have hx : ((k:ℝ)^(63/64:ℝ))^2 = k * (k:ℝ)^(31/32:ℝ) := by
    rw [← Real.rpow_mul_natCast hk.le]
    nth_rw 2 [← Real.rpow_one (k:ℝ)]
    rw [← Real.rpow_add hk]; norm_num
  have hp : 0 < (k:ℝ)^(31/32:ℝ) := by positivity
  have h1 : 30 * (k * (k:ℝ)^(31/32:ℝ)) ≤ (T:ℝ)^2 := by
    refine le_trans ?_ he
    have : 3 * (k:ℝ)^(31/32:ℝ) ≤ 1 + (f:ℝ) + H + C * (k:ℝ)^(31/32:ℝ) := by
      have := mul_le_mul_of_nonneg_right hC hp.le
      have h3 : (0:ℝ) ≤ f := by positivity
      have h4 : (0:ℝ) ≤ H := by positivity
      linarith
    nlinarith
  apply le_of_sq_le_sq _ (by positivity : (0:ℝ) ≤ T)
  rw [mul_pow, hx]
  have : 0 < k * (k:ℝ)^(31/32:ℝ) := by positivity
  nlinarith

/-- T5 del informe 05. -/
theorem t5 (a : Pretrial G W n k H J Q R T E f ρ τ C w D) :
    (k:ℝ)^(63/64:ℝ) < log n / 15000 := by
  have r := a.choices.schedule.ready
  have hT := cycles_ge r a.score
  have hL : 0 < log n := Real.log_pos (by exact_mod_cast a.large)
  have hk : 1 ≤ k := by
    have h2 : 0 < T*J*H := Nat.mul_pos (Nat.mul_pos (by have := r.groups; omega) r.owners) r.group_size
    exact lt_of_lt_of_le h2 r.sender_bound
  have hb : (2:ℝ) ≤ 1 + H*(k:ℝ) := by
    have : 1 ≤ H*k := Nat.mul_pos r.group_size hk
    have : (1:ℝ) ≤ H*(k:ℝ) := by exact_mod_cast this
    linarith
  have hm : (2:ℝ)^T ≤ exp ((τ/4096)*log n) := by
    refine le_trans ?_ a.choices.messages
    refine (pow_le_pow_left₀ (by norm_num) hb T).trans (pow_le_pow_right₀ (by linarith) ?_)
    have := Nat.mul_pos r.owners r.owners
    calc T = T*1 := by ring
      _ ≤ T*(J*J) := Nat.mul_le_mul_left T this
      _ = T*J*J := by ring
  have hl := Real.log_le_log (by positivity) hm
  rw [Real.log_exp, Real.log_pow] at hl
  have h2 := Real.log_two_gt_d9
  have h3 : τ/4096*log n ≤ log n/4096 := by
    have := mul_le_mul_of_nonneg_right a.tau_le hL.le
    linarith
  have hT0 : (0:ℝ) < T := by have := r.groups; exact_mod_cast (by omega : 0 < T)
  nlinarith

/-- D1 como cota superior, con `w ≥ 0`: `10¹²·A ≤ ρ²·τ·k^{1/128}`. -/
theorem d1 (a : Pretrial G W n k H J Q R T E f ρ τ C w D) (hw : 0 ≤ w)
    {A : ℝ} (hA : 0 ≤ A) (hk : A * log n ≤ k) :
    10^12 * A ≤ ρ^2 * τ * (k:ℝ)^(1/128:ℝ) := by
  have r := a.choices.schedule.ready
  have hT := cycles_ge r a.score
  have hL : 0 < log n := Real.log_pos (by exact_mod_cast a.large)
  have hρ := a.rho
  have hτ := a.tau
  have hk0 : (0:ℝ) < k := by
    have h2 : 0 < T*J*H := Nat.mul_pos (Nat.mul_pos (by have := r.groups; omega) r.owners) r.group_size
    exact_mod_cast lt_of_lt_of_le h2 r.sender_bound
  have hH0 : (0:ℝ) < H := by exact_mod_cast r.group_size
  have hJ0 : (0:ℝ) < J := by exact_mod_cast r.owners
  have hch := a.choices.charge
  unfold denominator at hch
  have h1 : 16384 * A * H ≤ J * τ := by
    have e : (4096*τ⁻¹*(H:ℝ)*(w+1))⁻¹ * log n = τ * log n / (4096*H*(w+1)) := by
      field_simp
    rw [e, ← mul_div_assoc, le_div_iff₀ (by positivity)] at hch
    have h5 : 16384 * (A*log n) * H ≤ J*(τ*log n) := by
      refine le_trans ?_ hch
      have h6 : 16384 * (A*log n) * H ≤ 16384 * k * H := by gcongr
      have h7 : 0 ≤ 16384 * (k:ℝ) * H * w := by positivity
      linarith
    have h8 : (16384*A*H) * log n ≤ (J*τ) * log n := by linarith
    exact le_of_mul_le_mul_right h8 hL
  have hu : (k:ℝ) = (k:ℝ)^(63/64:ℝ) * ((k:ℝ)^(1/128:ℝ))^2 := by
    rw [← Real.rpow_mul_natCast hk0.le, ← Real.rpow_add hk0]; norm_num
  set v := (k:ℝ)^(63/64:ℝ) with hv
  set u := (k:ℝ)^(1/128:ℝ) with hu'
  have hv0 : 0 < v := by positivity
  have hu0 : 0 < u := by positivity
  have h2 : 43.2 * (J:ℝ)^2 * H ≤ ρ/100 * u^2 := by
    have hc := r.capacity
    have h3 : 8*(J:ℝ)*((5.4*v)*J*H) ≤ 8*(J:ℝ)*((T:ℝ)*J*H) := by gcongr
    have h4 : (43.2 * (J:ℝ)^2 * H) * v ≤ (ρ/100 * u^2) * v := by
      have := h3.trans hc
      rw [hu] at this
      linarith
    exact le_of_mul_le_mul_right h4 hv0
  have hm : 10000 ≤ ρ * H := by have := r.margin; linarith
  have h3 : (16384*A*H)^2 ≤ (J*τ)^2 := by gcongr
  -- multiplicar por H y por ρ³
  have h4 : 43.2 * (16384*A*H)^2 * H ≤ ρ/100 * u^2 * τ^2 := by
    calc _ ≤ 43.2 * (J*τ)^2 * H := by gcongr
      _ = (43.2 * (J:ℝ)^2 * H) * τ^2 := by ring
      _ ≤ _ := by gcongr
  have h5 : (10000:ℝ)^3 ≤ (ρ*H)^3 := by gcongr
  have h6 : 43.2*16384^2*A^2*(10000:ℝ)^3 ≤ ρ^4/100 * u^2 * τ^2 := by
    calc _ ≤ 43.2*16384^2*A^2*(ρ*H)^3 := by gcongr
      _ = (43.2 * (16384*A*H)^2 * H) * ρ^3 := by ring
      _ ≤ (ρ/100 * u^2 * τ^2) * ρ^3 := by gcongr
      _ = _ := by ring
  apply le_of_sq_le_sq _ (by positivity)
  have : 0 ≤ A^2 := sq_nonneg A
  nlinarith
end Direct

/-- §4.1 del informe 05: la composición de los dos enunciados, con `R` cualquiera. -/
theorem rich_regular (hp : Pool.PoolLemma) (hs : SampleConstruction)
    {A ρ σ : ℝ} (hA : 1 ≤ A) (hρ : 0 < ρ) (hρ' : ρ < 1/4) (hσ : 0 < σ) (hσ' : σ < 1/4) :
    ∀ᶠ n : ℕ in atTop, ∀ {V : Type} [Fintype V] (G : SimpleGraph V) (R : Set V), R.ncard = n →
      Rich.IsRich G R ρ σ → ∃ T, Regular G T ∧ A/2 * log n < (T.ncard:ℝ) := by
  obtain ⟨D,ξ,hD,hξ,h⟩ := hp (A/2) ρ σ 1100 83 (by positivity) hρ hρ' hσ hσ' (by norm_num) (by norm_num)
  filter_upwards [h, hs A ρ σ D ξ hA hρ hρ' hσ hσ' hD hξ] with n h1 h2
  intro V _ G R hR hr
  by_contra! hno
  obtain ⟨T,hT,hb⟩ := (h2 G R hR hr (h1 G R hR hr fun S _ hS => by rw [hR]; exact hno S hS)).extract
  exact absurd hb (not_lt.mpr (hno T hT))

section NoRow
open Bounty.Regular82.Bank Bounty.Regular82.Assembly
variable {S X Y : Type} [Fintype S] [Fintype X] [Fintype Y] {q : ℕ}

/-- Cota producto del gate 17 sin `Sample`: ni `rowbound` ni `to_ready` figuran entre las hipótesis. -/
theorem product_core {D : Bank.Design q S} {o : X → Bool} {w : Y → Word q} {d m : ℕ} {U : ℤ}
    {R ε α β H u : ℝ} (hc : CanCorrect D m (Fintype.card Y)) (ht : 2 ≤ Fintype.card Y)
    (equi : |2 * Bank.count o true - Fintype.card X| ≤ 2 * ((m * q : ℕ) : ℤ))
    (center : |2 * (d : ℤ) - (Fintype.card X + (Fintype.card Y : ℤ))| ≤ 2)
    (round : Rounded w m R) (bal : Bank.Balanced w U) (small : 32 * (U+1) ≤ ((m * q : ℕ) : ℤ))
    (radius : 4 * (Fintype.card Y : ℝ) ≤ R^2) (pos : 0 < R)
    (hε : 0 ≤ ε) (hα : 0 ≤ α) (hβ : 0 ≤ β) (hH : 0 ≤ H) (hu : 0 ≤ u)
    (cost : Moment.cost (Fintype.card Y) (Fintype.card X) u α β H ε (R/2) < 1) :
    (Fintype.card X : ℝ) * Fintype.card Y < ((Fintype.card S : ℝ) + 1)^2 := by
  have hr : R^2 < 8 * ((Fintype.card S : ℝ) + 1)^2 := by
    by_contra! hcon
    obtain ⟨a, b, hab⟩ := Fintype.exists_pair_of_one_lt_card (α := Y) (by omega)
    let s : ℤ := Fintype.card S + 1
    let z : Y → ℤ := fun i => (if i = a then s else 0) - (if i = b then s else 0)
    have hz : ∑ i, z i = 0 := by simp [z, sum_sub_distrib]
    have hz2 : ∑ i, ((z i : ℝ))^2 = 2 * (s:ℝ)^2 := by
      have : ∀ i, ((z i : ℝ))^2 =
          (if i = a then (s:ℝ)^2 else 0) + (if i = b then (s:ℝ)^2 else 0) := by
        intro i
        by_cases h1 : i = a
        · subst h1; simp [z, hab]
        · by_cases h2 : i = b
          · subst h2; simp [z, h1]
          · simp [z, h1, h2]
      simp only [this, sum_add_distrib]; simp; ring
    have hzr : (∑ i, (z i : ℝ)) = 0 := by exact_mod_cast hz
    have hcen : Centered z R := by
      unfold Centered
      simp only [hzr, zero_div, sub_zero, abs_zero]
      refine ⟨by positivity, ?_⟩
      rw [hz2]
      have : (s:ℝ) = (Fintype.card S : ℝ) + 1 := by simp [s]
      rw [this]; nlinarith
    obtain ⟨f, hf⟩ := hc o w z d U R rfl equi center round bal small hcen radius
      (by rw [hz]; exact Even.zero)
    have h1 := hf.1 a
    have h2 : ∑ p : Pair S, D.hit (w a) (Bank.lift f p) ≤ ∑ _p : Pair S, (1:ℤ) :=
      sum_le_sum fun p _ => (D.hit_binary _ _).2
    rw [h1] at h2
    simp [Pair, Fintype.card_prod, z, s, hab] at h2
    linarith
  unfold Moment.cost at cost
  have hR2 : 0 < (R/2)^2 := by positivity
  have hk : (0:ℝ) ≤ Fintype.card X := by positivity
  have ht0 : (0:ℝ) ≤ Fintype.card Y := by positivity
  have h0 : 0 ≤ (α + u * ε) + (Fintype.card X : ℝ) * (2 * β + (Fintype.card Y : ℝ) * ε) := by
    positivity
  have h1 : (2 * ((H + (Fintype.card Y : ℝ)^3 * (3 * ε)) + (Fintype.card Y : ℝ) *
      ((Fintype.card X : ℝ) + (Fintype.card X : ℝ)^2 * (3 * ε)))) / (R/2)^2 < 1 := by linarith
  rw [div_lt_one hR2] at h1
  have h3 : 0 ≤ (Fintype.card Y : ℝ)^3 * (3 * ε) := by positivity
  have h4 : 0 ≤ (Fintype.card Y : ℝ) * ((Fintype.card X : ℝ)^2 * (3 * ε)) := by positivity
  nlinarith

def ww (y : Bool) : Word 2 := fun s j => s && decide (j = if y then 1 else 0)

/-- Un inducido regular `X ∪ {y₀,y₁}` con trazas correctas ya es `Ready` (déficits 0). -/
theorem ready_flat {V : Type} [Fintype V] {G : SimpleGraph V} {D : Bank.Design 2 S} {x : X → V}
    {y : Bool → V} {a : Bank.Vertex S → V} {o : X → Bool} {d : ℕ}
    (inst : Installed G D x y a o ww) (hd : Even d)
    (hx : ∀ i, total G (join x y) (x i) = d) (hy : ∀ b, total G (join x y) (y b) = d)
    (equi : |2 * Bank.count o true - Fintype.card X| ≤ 128)
    (center : |2 * (d : ℤ) - (Fintype.card X + 2)| ≤ 2) :
    Assembly.Ready G D x y a o ww d 32 1 32 := by
  have df (b : Bool) : deficit G x y d b = 0 := by unfold deficit; rw [hy]; ring
  refine { toInstalled := inst, de := hd, ordinary := hx, equi := by simpa using equi,
           center := by simpa using center, round := ?_, bal := ?_, small := by norm_num,
           scatter := ?_, radius := by norm_num }
  · intro z hz
    refine ⟨fun j => z (decide (j = 1)), ?_, ?_⟩
    · intro j
      have h1 : ((z (decide (j = 1)) : ℝ))^2 ≤ (32:ℝ)^2 :=
        (single_le_sum (f := fun y => ((z y : ℝ))^2) (fun _ _ => sq_nonneg _)
          (mem_univ (decide (j = 1)))).trans hz
      have h2 := abs_le_of_sq_le_sq h1 (by norm_num)
      exact_mod_cast h2
    · intro y
      cases y <;> simp [delta, ww, bit, Fin.sum_univ_two]
  · intro s j
    cases s <;> fin_cases j <;> simp [ww, bit]
  · unfold Centered
    simp only [df]
    norm_num
end NoRow
end
end Gate37
#print axioms Gate37.t5
#print axioms Gate37.d1
#print axioms Gate37.rich_regular
#print axioms Gate37.product_core
#print axioms Gate37.ready_flat
```

ESTADO: PARCIAL — pasan R1, R2, T5, §4.1–§4.2 y el Lean del 17, y D1 queda probada como cota superior (`10¹²·A ≤ ρ²·τ·k^{1/128}`); fallan §5(a) para `c > 1/3` y §5(b), así que «hace falta otra arquitectura» no se sigue, y la suficiencia en D1 queda abierta.
