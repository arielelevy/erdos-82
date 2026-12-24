# Encargo 17 · Gate de la barrera `O(log² n)` del método (frente 05)

> **Etiqueta aceptada: ver `review/enjambre/LEEME.md`; lo no revisado por otro agente es PARCIAL.** Vale también para los lemas propios de este gate.

24/12/2026. Autor: frente 17 (Opus 5.6), una sesión, sin subagentes. Gate de **un** agente. Lo nuevo de acá no tiene gate;
tres lemas están comprobados en Lean contra los `.olean` de `~/howe82` (anexo), sin escribir en ese proyecto.

Notación: `k = |X|`, `t = |Y|`, `s = |S|`, `L = log n`. Citas `PartNNN:línea`.

## 0. Veredicto

| Punto | Resultado | Etiqueta |
|---|---|---|
| T1, T2, T3 del informe 05, como enunciados sobre `HasSample` | correctos, con arreglos menores (§2) | PROBADO |
| `k ≤ t²` (`rowbound`) es indispensable | no: es un artefacto (§3) | REFUTADO |
| Sin `rowbound` se cae la cota cuadrática | no: `cost` da por su cuenta `k·t < (s+1)²` | PROBADO (Lean) |
| El cuadrado es el tope de `HasSample` | es una cota válida, pero floja: vale `k < (s+1)^{4/3}` | PROBADO (Lean + una línea) |
| «La interfaz no prohíbe `(log n)^{1+c}` con `c < 1`» (P1) | falso para `1/3 < c < 1` | REFUTADO |
| «Con esta arquitectura, cualesquiera sean los exponentes, no se pasa de `O(log² n)`»; «`n^c` es imposible con banco de trazas exactas» | no se sigue: el banco exacto y el ensamblaje admiten `k` arbitrario con `s` constante (§4) | REFUTADO como inferencia (Lean) |

**La barrera es de la forma de elegir la muestra (primer y segundo momento, `Sample.cost`), no del banco de trazas
exactas.** No cierra la vía `n^c` para toda variante de la arquitectura. Tampoco la abre: no hay ninguna tasa nueva.

## 1. Enunciado exacto

Lo que queda probado es un teorema sobre una estructura formal, no sobre una clase de argumentos:

> **(B)** Sean `G` un grafo finito y `b ≥ 0` con `HasSample G b` (Part001:1350), con testigos `S, X, Y, …`. Entonces
> `b < k`, `k ≤ t²`, `k·t < (s+1)²` y, por lo tanto, **`k < (s+1)^{4/3}`**. Las constantes son absolutas.
>
> **(B-inst)** Si además el banco es el de `eventually_prepare` (Part014:1416), con `n` grande en función de
> `ρ, σ, D, ξ, C`, entonces `s < (ξ/4)·log₂ n`, `ξ ≤ 1`, y `k < ((ξ/4)·log₂ n + 1)^{4/3}`.

«El método» quiere decir ahí: (i) `X` fijo y `Y` aleatorio con ley `ν`; (ii) demanda exacta de cada `x`; (iii) bits con
medias y covarianzas de a pares controladas (`Comparison.bit`, `pair`); (iv) `ω` elegido por Markov sobre el
segundo momento (`cost < 1`); (v) banco que corrige *todo* déficit centrado de radio `R` (`CanCorrect`). La frase
«la arquitectura muestra + emisores + banco» del informe 05 abarca más que (i)–(v), y ahí deja de ser teorema.

## 2. Las barreras contra las líneas citadas (leídas por mí)

**T1(i), `k ≤ t²`. Pasa.** `rowbound` está en `Sample` (Part001:395); `δ ≥ 0` sale de `xclose` si `X ≠ ∅`.

**T1(ii), `C(t,⌊t/2⌋) ≤ 108^s`. Pasa.** `CanCorrect` (Part000:637) cuantifica sobre todo `z`, y la primera cláusula de
`Correct` determina `z` a partir de `f`, con `D` y `w` fijos. Las `z ∈ {−1,0,1}^Y` balanceadas son admisibles:
`Σz² ≤ t ≤ (R/2)²` por `radius`. `state_card = 108` está probado en Part000.

**T1(iii). Pasa.** `hit` es binario y se suman `2s` términos (`regular_of_choice`, Part000:598).

**T2. Pasa como está enunciado; la lectura «`O(log² n)` en `G(n,½)`» tenía un hueco.** El máximo incluye `2mq`, y el
informe sólo lo acota en la instancia del Lean. Arreglo, sin `mq` y sin pedir `b₀ ≥ 64`:

> **T2′ (PROBADO).** Si `G` no tiene `P, Q` disjuntos y completos entre sí con `|P| ≥ a₀`, `|Q| ≥ b₀`, entonces
> `HasSample G b` implica `b < max(2a₀, (b₀/108 + 1)^{4/3})`.
>
> *Prueba.* Por `xedge`, `x_i` es adyacente a `a(r)` si y sólo si `o_i = r.2.2`. Para cada `u ∈ {0,1}`, los
> `x_i` con `o_i = u` son adyacentes a los `108s` vértices `a(r)` con `r.2.2 = u`; `Installed` instala todos los estados,
> no sólo los elegidos. Si `k ≥ 2a₀`, algún `u` tiene `≥ a₀` de los `x_i`; luego `108s < b₀`, y se aplica (B). ∎

Con `a₀ = b₀ = ⌈2log₂ n⌉+1` (el primer momento del informe es correcto: `2^{a(2log₂ n − a)} ≤ 2^{−a}`), a.a.s.
`HasSample G(n,½) b` implica `b = O(L^{4/3})`, no sólo `O(L²)`.

**T3. Pasa.** `flat : 2^u·d ≤ ½` (Part013:1129) se instancia con `d = exp(−ξL/4)` y `u = |Index|` (Part014:1440–1450).
`Index` tiene `2q + s·|T|·216` elementos (Part013:1510) y `|T| = trials ≥ 1` para `L > e` (Part004:1472), así que
`u ≥ s`. Falta decir en el informe que hace falta `|T| ≥ 1`. `ξ ≤ 1` sale de `NormLE` con indicadoras. T3 es una
hipótesis de esta instancia; no leí si otra `prepare` podría prescindir de `flat`.

**T4 queda superado.** Con (B-inst) y `k > AL/2`, hace falta `(ξ/4)·log₂ n + 1 > (AL/2)^{3/4}`. Si `A = L^c`,
eso obliga a `ξ ≥ const·L^{−(1−3c)/4}`, y para `c > 1/3` es imposible porque `ξ ≤ 1`.

**T5. La aritmética pasa.** Leí `errors` y `error` (Part028), `messages` (Part029:828), `3 ≤ C` y `τ ≤ 1` (Part030:334).
Da `T ≥ √30·k^{63/64}` y `k^{63/64} ≤ L/15550`. Vale para `Pretrial`, no para `SplitLemma`: ésta es un enunciado y
otra prueba podría dar más. No es parte de la barrera cuadrática. R1, R2 y D1 no los revisé.

## 3. `Moment.choose` y `rowbound` (leída la prueba entera, Part000:1212–1850)

**Dónde se usa.** `hc : |J|·δ ≤ |I|²` entra sólo en `avg_deficit_le`, para probar `|media del déficit| ≤ 4t`. No
interviene en la comparación de momentos, en Markov ni en la varianza. Del otro lado, el `4t` es la primera cláusula de
`Centered`, y `sender_selection` (Part004:131) lo convierte en un corrimiento común `|e| ≤ 6t`.

**Es un artefacto. PROBADO (Lean, `avg_deficit_le_sum`).** Alcanza con `|Σ_j (h_j − t/2)| ≤ t²`, que es una cota sobre la
suma; `rowbound` la deduce de una cota puntual, sin usar cancelación. Lo que sí es necesario es una identidad. Para todo
`Ready` con `CanCorrect`, contando `e(X,Y)` por los dos lados,

`| t·d − k·d + 2e(X) − 2e(Y) | = |Σ_y déficit(y)| ≤ t·s`,

o sea que `e(X)` caiga en una ventana de ancho `O(t·s)`. Es una condición sobre `X`, no una cota de `k`.

**Pero la barrera no cae.** En `Moment.cost` hay un sumando `2tk/(R/2)²` y los demás son `≥ 0`; con `cost < 1`,
`8tk < R²`. Y `CanCorrect` acota `R`: el déficit `z = (r, −r, 0, …, 0)` con `r = s+1` es de suma par, y ningún `f` lo corrige
porque `|z_y| ≤ s`. Luego no es `Centered`, o sea `2(s+1)² > (R/2)²`. Juntando:

> **Cota producto (PROBADO, Lean `product_bound`).** `Sample` y `CanCorrect` con `X ≠ ∅` implican **`k·t < (s+1)²`**.

- La prueba no usa `rowbound` (la versión Lean lo recibe como campo de `Sample`, y pasa por `to_ready`). Cambiando ese
  campo por la cota de la suma queda `k < (s+1)²/2`, porque `window` da `t ≥ 2`. **El orden cuadrático sobrevive.**
- Con `rowbound`, `t ≥ √k` y entonces `k^{3/2} < (s+1)²`: es el `4/3` de (B).
- En los parámetros escritos, `R = width/5000`, `width < 2L/(log L)^8` y `t ≥ L/(log L)^24` dan
  `k < L·(log L)^8/(5·10⁷)`. En la instancia, `cost` corta mucho antes que `rowbound`.

**Por qué el segundo momento da eso.** Si `bit` y `pair` valen con error `≪ 1/k`, la varianza de `deg_X(y_i)` es `≈ k/4`,
y Markov sólo garantiza déficits de orden `√k`. El banco corrige a lo sumo `s` por emisor. Eso obliga a `√k ≲ s`
**para este modo de elegir `ω`**; no prohíbe que exista un `ω` mejor.

## 4. Contraejemplo a la versión amplia

**Enunciado (PROBADO, Lean `no_bound`).** Existen un tipo finito `S` y un `D : Design 2 S` **fijos** con `CanCorrect D 32 2`
tales que, para todo `a ∈ ℕ`, hay un grafo `G` con `4a + 4 + 216s` vértices y un `Ready G D …` con `|X| = 4a+2`, `|Y| = 2`,
`d = 2a+2`, `U = 1`, `R = 32`.

*Construcción.* `X ∪ Y` es `K_{d,d}` menos la arista `y₀y₁`, con un `y` en cada lado; `o` indica el lado. Cada `x`
tiene grado `d` y cada `y` tiene grado `d−1`: el déficit es 1 en los dos, así que `X ∪ Y` no es regular y el banco
tiene trabajo. El banco, instalado con trazas exactas, sale de `Bank.universal` con `q = 2`, `m = 32`, `t = 2`, `h = 6`.
`Assembly.finish` entrega un regular de `4a + 4 + 2s` vértices.

**Qué refuta.** Con `s = O(1)`, y por lo tanto muy por debajo de `log₂ n`, el regular tiene `n − O(1)` vértices. Ninguna
función de `s` acota `k` a partir de «banco de trazas exactas + demanda exacta + corrección». El paso que falla en el
informe 05 es el de §3.6 y P1: pasa de `HasSample` a «esta arquitectura».

**Qué no refuta.** Ese `G` es artificial y tiene otros regulares grandes. No cumple `Sample` con ese `k` (lo impide la
cota producto) ni prueba que una variante funcione en *todo* grafo. Que haya ejemplos con `k = n^c` dentro de
`G(n,½)` es ABIERTO acá.

### 4.1 Qué variante esquivaría la cota, y qué otra cota aparece

**Recorte de filas (ABIERTO).** `X` es fijo y cada `y_i` sale de un pool `P_i`. Se puede recortar `P_i` a los `v`
con `deg_X(v)` en un intervalo de largo `s`: por casillas, alguno conserva una fracción `≥ 1/(k+1)` del pool
(PROBADO, trivial), y para `k ≤ n^{o(1)}` eso es barato frente a `n^{−ξ}`. Con filas así, el término `2tk` de
`cost` desaparece. Falta que el centro del intervalo sea compatible con `d − deg_Y(y_i)` a menos de `s`, y rehacer
`Comparison` sobre los pools recortados, donde los bits de una fila ya no son casi independientes de a pares.

**Conteo cuando `X` no mira a `Y` (PROBADO).** Sean `P_X, P_Y` disjuntos, con las aristas de `P_X × P_Y` uniformes e
independientes entre sí y del resto, y `X ⊆ P_X`, `|X| = k`, elegido **sin mirar esas aristas**. Para todo `t ≥ 1`, la
probabilidad de que haya `d` e `Y ⊆ P_Y`, `|Y| = t`, con `deg_{X∪Y}(x) = d` para todo `x ∈ X` es
`≤ (k+t)·n^t·(2/(πt))^{k/2}`: fijados `Y` y `d`, los `k` sucesos son independientes y cada uno tiene probabilidad
`≤ max_h C(t,h)2^{−t} ≤ √(2/(πt))`. Tiende a 0 si `(k/2)·log(πt/2) − tL − log(k+t) → ∞`. Si además `t = O(L)`, que es lo que
dan T1(ii) y T2′ en grafos sin pares completos grandes cuando `k ≥ 2a₀`, queda `k = O(L²/log L)`, sin usar `rowbound` ni `cost`.
Esta cota sí depende de la arquitectura «primero `X`, después `Y`», pero sólo en ese modelo: si la elección de `X` depende
de las aristas hacia `P_Y`, como en `Accurate`/`hgood` (Part007:1455–1475), no se aplica.

## 5. Etiqueta que corresponde

- T1, T2 y T3: **PROBADO**, como enunciados sobre `HasSample` y su instancia. Conviene reemplazarlos por (B), (B-inst) y T2′.
- §3.6, P1 y la línea de estado del informe 05: bajar a **PROBADO para `HasSample`; ABIERTO para la arquitectura**.
- Texto propuesto: «Todo regular certificado por `HasSample` tiene `|X| < (|S|+1)^{4/3}`, y en la instancia del Lean
  `|S| < ¼ log₂ n`. La cota viene de elegir la muestra por segundo momento. No es una barrera del banco de trazas exactas ni
  descarta `n^c` para variantes que controlen los grados de los emisores hacia `X`».

## 6. Formato pedido

**Qué queda probado.** (B), (B-inst) y T2′; que `rowbound` es prescindible en `choose`; que `Ready ∧ CanCorrect` no acota `|X|`;
la cota de conteo de §4.1. En Lean: `product_bound`, `avg_deficit_le_sum` y `no_bound`. El resto es en papel.

**Qué no.** Que exista una variante de la prueba, válida para todo grafo, que pase de `log² n` (ni de `log^{4/3} n`).
Que `flat` sea inevitable. No revisé R1, R2, D1 ni §4–§5 del informe 05.

**Primer paso que falla.** Informe 05, §3.6: «con esta arquitectura, cualesquiera sean los exponentes». Lo probado usa
`Sample.cost` o `rowbound`, que son del paso de selección; sin ese paso, `no_bound` da `|X|` arbitrario.

**Siguiente paso concreto.** Decidir el recorte de filas: con `X` fijo y pools recortados a `|deg_X(v) − c_i| ≤ s`, ¿se
puede mantener la demanda exacta de cada `x` con error `n^{−Ω(ξ)}`? Primer control: si
`|c_i − (d − deg_Y(y_i))| ≤ s` es compatible con la identidad de `e(X)` de §3.

**Fuentes.** *Leído en el Lean:* Part000:300–660 y 1205–1850; Part001:370–484 y 1335–1530; de Part003, 004, 007, 013, 014, 028,
029 y 030, los tramos citados. *Dado por bueno:* las pruebas de los lemas que uso como caja (`universal`, `to_ready`), que valida
el kernel. *Mío:* §1 (B), T2′, §3 y §4. En `MAPA.md`, `documentos/` y `review/` no encontré un análisis previo de `rowbound`.

## Anexo. Lean

Compilado con Lean 4.36.0 por entrada estándar (unos 3 s, 4 hilos), con `LEAN_PATH` apuntando a los `.olean` de `~/howe82`. Sin errores
ni `sorry`; sólo advertencias de estilo. Los tres teoremas dependen de `propext`, `Classical.choice` y `Quot.sound`.

```lean
import Conjectures.Erdos.P82.Part004
namespace Gate17
open Bounty.Regular82 Bounty.Regular82.Bank Bounty.Regular82.Assembly Bounty.Regular82.Selection Finset
open scoped Classical
noncomputable section
variable {V S X Y Ω J : Type} [Fintype V] [Fintype S] [Fintype X] [Fintype Y]
  [Fintype Ω] [Fintype J] {q : ℕ}

theorem deficit_le (D : Design q S) (f : S → State) (o : X → Bool) (w : Y → Word q)
    (z : Y → ℤ) (d : ℤ) (h : Correct D f o w z d) (y : Y) : z y ≤ Fintype.card S := by
  have h1 := h.1 y
  have h2 : ∑ p : Pair S, D.hit (w y) (Bank.lift f p) ≤ ∑ _p : Pair S, (1:ℤ) :=
    sum_le_sum fun p _ => (D.hit_binary _ _).2
  rw [h1] at h2
  simp [Pair, Fintype.card_prod] at h2
  linarith

theorem radius_le {G : SimpleGraph V} {D : Design q S} {x : X → V} {y : Y → V}
    {a : Vertex S → V} {o : X → Bool} {w : Y → Word q} {d m : ℕ} {U : ℤ} {R : ℝ}
    (h : Ready G D x y a o w d m U R) (hc : CanCorrect D m (Fintype.card Y))
    (ht : 2 ≤ Fintype.card Y) :
    R^2 < 8 * ((Fintype.card S : ℝ) + 1)^2 := by
  by_contra hcon
  push Not at hcon
  obtain ⟨u, v, huv⟩ := Fintype.exists_pair_of_one_lt_card (α := Y) (by omega)
  let s : ℤ := Fintype.card S + 1
  let z : Y → ℤ := fun i => if i = u then s else if i = v then -s else 0
  have hz : ∑ i, z i = 0 := by
    have : ∀ i, z i = (if i = u then s else 0) + (if i = v then -s else 0) := by
      intro i; by_cases h1 : i = u
      · subst h1; simp [z, huv]
      · simp [z, h1]
    simp [this, sum_add_distrib]
  have hz2 : ∑ i, ((z i : ℝ))^2 = 2 * (s:ℝ)^2 := by
    have : ∀ i, ((z i : ℝ))^2 =
        (if i = u then (s:ℝ)^2 else 0) + (if i = v then (s:ℝ)^2 else 0) := by
      intro i; by_cases h1 : i = u
      · subst h1; simp [z, huv]
      · by_cases h2 : i = v
        · subst h2; simp [z, h1]
        · simp [z, h1, h2]
    simp only [this, sum_add_distrib]
    simp; ring
  have hzr : (∑ i, (z i : ℝ)) = 0 := by exact_mod_cast hz
  have hcen : Centered z R := by
    unfold Centered
    simp only [hzr, zero_div, sub_zero, abs_zero]
    refine ⟨by positivity, ?_⟩
    rw [hz2]
    have : (s:ℝ) = (Fintype.card S : ℝ) + 1 := by simp [s]
    rw [this]; nlinarith
  obtain ⟨f, hf⟩ := hc o w z d U R rfl h.equi h.center h.round h.bal h.small hcen h.radius
    (by rw [hz]; exact Even.zero)
  have := deficit_le D f o w z d hf u
  simp [z, s] at this

/-- Cota producto: sale de `Sample.cost` y de `CanCorrect`, sin usar `rowbound`. -/
theorem product_bound {G : SimpleGraph V} {D : Design q S}
    {x : X → V} {y : Ω → Y → V} {a : Vertex S → V} {o : X → Bool} {w : Y → Word q}
    {μ ν : Law Ω} {B : Ω → Y → X → ℝ} {E : J → Ω → Prop} {F : X → Y → Ω → Prop}
    {d m : ℕ} {U : ℤ} {R p ε α β H δ : ℝ}
    (s : Sample G D x y a o w μ ν B E F d m U R p ε α β H δ)
    (hc : CanCorrect D m (Fintype.card Y)) [Nonempty X] :
    (Fintype.card X : ℝ) * Fintype.card Y < ((Fintype.card S : ℝ) + 1)^2 := by
  obtain ⟨ω, hω⟩ := to_ready s
  have j₀ : X := Classical.arbitrary X
  have hδ : 0 ≤ δ := (abs_nonneg _).trans (s.xclose j₀)
  have ht : 2 ≤ Fintype.card Y := by
    have := s.window
    have : (2:ℝ) ≤ Fintype.card Y := by linarith
    exact_mod_cast this
  have hr := radius_le hω hc ht
  have prob0 : ∀ E : Ω → Prop, 0 ≤ μ.prob E := by
    intro E; unfold Law.prob Law.mean
    exact sum_nonneg fun i _ => mul_nonneg (μ.nonneg i) (by beta_reduce; split <;> norm_num)
  have hα : 0 ≤ α := (sum_nonneg fun u _ => prob0 (E u)).trans s.rare
  have hβ : 0 ≤ β := (sum_nonneg fun i _ => prob0 (F j₀ i)).trans (s.edits j₀)
  have hH : 0 ≤ H := by
    refine le_trans ?_ s.init
    unfold Law.mean Moment.intErr
    exact sum_nonneg fun i _ => mul_nonneg (μ.nonneg i) (sum_nonneg fun _ _ => sq_nonneg _)
  have he := s.err
  have hcost := s.cost
  unfold Moment.cost at hcost
  have hR2 : 0 < (R/2)^2 := by have := s.pos; positivity
  generalize hk' : (Fintype.card X : ℝ) = k at *
  generalize ht' : (Fintype.card Y : ℝ) = t at *
  have hk : 0 ≤ k := by rw [← hk']; positivity
  have ht0 : 0 ≤ t := by rw [← ht']; positivity
  have h1 : (2 * ((H + t^3 * (3 * ε)) + t * (k + k^2 * (3 * ε)))) / (R/2)^2 < 1 := by
    have : 0 ≤ (α + (Fintype.card J : ℝ) * ε) + k * (2 * β + t * ε) := by positivity
    linarith
  rw [div_lt_one hR2] at h1
  have h3 : 0 ≤ t^3 * (3 * ε) := by positivity
  have h4 : 0 ≤ t * (k^2 * (3 * ε)) := by positivity
  nlinarith

/-- `rowbound` se puede cambiar por una cota sobre la SUMA de las demandas centradas. -/
theorem avg_deficit_le_sum {I J : Type} [Fintype I] [Fintype J] [DecidableEq I]
    (hI : 0 < Fintype.card I) {d : ℝ}
    (A : I → I → ℝ) (B : I → J → ℝ) (h : J → ℝ)
    (hA : ∀ i l, A i l ∈ Set.Icc 0 1) (he : ∀ j, ∑ i, B i j = h j)
    (hd : |d - ((Fintype.card J : ℝ) + Fintype.card I)/2| ≤ 1)
    (hc : |∑ j, (h j - (Fintype.card I : ℝ)/2)| ≤ (Fintype.card I : ℝ)^2) :
    |Moment.avg (Moment.deficit d A B)| ≤ 4 * (Fintype.card I : ℝ) := by
  have ht : (0 : ℝ) < Fintype.card I := by positivity
  have h1 : (1 : ℝ) ≤ Fintype.card I := by exact_mod_cast hI
  have ident : Moment.target h (Fintype.card I) - (Fintype.card J : ℝ)/2 =
      (∑ j, (h j - (Fintype.card I : ℝ)/2)) / Fintype.card I := by
    rw [Moment.target, ← sum_div, sum_sub_distrib, sum_const, card_univ, nsmul_eq_mul]
    field_simp
  have hh : |Moment.target h (Fintype.card I) - (Fintype.card J : ℝ)/2| ≤ Fintype.card I := by
    rw [ident, abs_div, abs_of_pos ht, div_le_iff₀ ht, ← sq]; exact hc
  obtain ⟨hl,hu⟩ := Moment.avg_internal_bounds A hA
  rw [Moment.avg_deficit_eq hI d A B h he, abs_le]
  rw [abs_le] at hd hh
  constructor <;> linarith

abbrev XX (a : ℕ) := Bool × Fin (2*a+1)
abbrev VV (a : ℕ) (S : Type) := (XX a ⊕ Bool) ⊕ Vertex S

def ww (y : Bool) : Word 2 := fun s j => s && decide (j = if y then 1 else 0)

def rel (a : ℕ) (D : Design 2 S) : VV a S → VV a S → Prop
  | .inl (.inl x), .inl (.inl x') => x.1 ≠ x'.1
  | .inl (.inl x), .inl (.inr b) => x.1 ≠ b
  | .inl (.inr b), .inl (.inl x) => x.1 ≠ b
  | .inl (.inr _), .inl (.inr _) => False
  | .inl (.inl x), .inr r => x.1 = r.2.2
  | .inr r, .inl (.inl x) => x.1 = r.2.2
  | .inl (.inr b), .inr r => D.hit (ww b) r = 1
  | .inr r, .inl (.inr b) => D.hit (ww b) r = 1
  | .inr r, .inr r' => D.edge r r' = 1

def host (a : ℕ) (D : Design 2 S) : SimpleGraph (VV a S) where
  Adj := rel a D
  symm := by
    constructor
    rintro ((x|b)|r) ((x'|b')|r') h <;> simp only [rel] at h ⊢ <;>
      first | exact h | exact fun e => h e.symm | (rw [D.symm]; exact h)
  loopless := by
    constructor
    rintro ((x|b)|r) h <;> simp [rel, D.loopless] at h

theorem bin_ite {z : ℤ} [Decidable (z = 1)] (h : Binary z) :
    (if z = 1 then (1:ℤ) else 0) = z := by
  obtain ⟨h0, h1⟩ := h
  split <;> omega

/-- `Ready` y `CanCorrect` con banco FIJO y `|X| = 4a+2` arbitrario. -/
theorem no_bound : ∃ (S : Type) (_ : Fintype S) (D : Design 2 S),
    CanCorrect D 32 2 ∧ ∀ a : ℕ, ∃ (G : SimpleGraph (VV a S)) (x : XX a → VV a S)
      (y : Bool → VV a S) (v : Vertex S → VV a S) (o : XX a → Bool) (w : Bool → Word 2),
      Ready G D x y v o w (2*a+2) 32 1 32 := by
  obtain ⟨K, hK⟩ := Bank.universal
  obtain ⟨S, fS, D, -, hD⟩ := hK (q := 2) (m := 32) (t := 2) (h := 6)
    (by norm_num) (by norm_num) (by norm_num) (by decide) (by norm_num)
  refine ⟨S, fS, D, hD, fun a => ⟨host a D, fun x => .inl (.inl x), fun b => .inl (.inr b),
    fun r => .inr r, fun x => x.1, ww, ?_⟩⟩
  have tx (i : XX a) : total (host a D) (fun x : XX a => (.inl (.inl x) : VV a S))
      (.inl (.inl i)) = 2*a+1 := by
    unfold total edge host rel
    rw [Fintype.sum_prod_type]
    rcases i with ⟨_|_, i⟩ <;> simp
  have ty (i : XX a) : total (host a D) (fun b : Bool => (.inl (.inr b) : VV a S))
      (.inl (.inl i)) = 1 := by
    unfold total edge host rel
    rcases i with ⟨_|_, i⟩ <;> simp
  have ux (b : Bool) : total (host a D) (fun x : XX a => (.inl (.inl x) : VV a S))
      (.inl (.inr b)) = 2*a+1 := by
    unfold total edge host rel
    rw [Fintype.sum_prod_type]
    rcases b with _|_ <;> simp
  have uy (b : Bool) : total (host a D) (fun b : Bool => (.inl (.inr b) : VV a S))
      (.inl (.inr b)) = 0 := by
    unfold total edge host rel
    simp
  have df (b : Bool) : deficit (host a D) (fun x : XX a => (.inl (.inl x) : VV a S))
      (fun b : Bool => .inl (.inr b)) (2*a+2) b = 1 := by
    unfold deficit
    rw [total_join, ux, uy]; push_cast; ring
  have inst : Installed (host a D) D (fun x : XX a => (.inl (.inl x) : VV a S))
      (fun b : Bool => .inl (.inr b)) (fun r => .inr r) (fun x => x.1) ww :=
    { xi := fun _ _ h => by simpa using h
      yi := fun _ _ h => by simpa using h
      ai := fun _ _ h => by simpa using h
      xy := fun _ _ h => by simp at h
      xa := fun _ _ h => by simp at h
      ya := fun _ _ h => by simp at h
      xedge := fun i r => by simp only [edge, host, rel, side]; congr
      yedge := fun j r => by
        simp only [edge, host, rel]; convert bin_ite (D.hit_binary (ww j) r); congr
      aedge := fun r s => by
        simp only [edge, host, rel]; convert bin_ite (D.edge_binary r s); congr }
  refine { toInstalled := inst, de := ⟨a+1, by ring⟩, ordinary := ?_, equi := ?_, center := ?_,
           round := ?_, bal := ?_, small := by norm_num, scatter := ?_, radius := ?_ }
  · intro i; rw [total_join, tx, ty]; push_cast; ring
  · have : Bank.count (fun x : XX a => x.1) true = 2*a+1 := by
      unfold Bank.count side
      rw [Fintype.sum_prod_type]; simp
    rw [this]; simp [Fintype.card_prod]
  · simp [Fintype.card_prod]
    rw [abs_le]; constructor <;> linarith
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
  · norm_num
end
end Gate17
#print axioms Gate17.product_bound
#print axioms Gate17.avg_deficit_le_sum
#print axioms Gate17.no_bound
```

ESTADO: PARCIAL — T1–T3 pasan como teoremas sobre `HasSample` (y mejoran a `|X| < (|S|+1)^{4/3}`), pero `rowbound` es un artefacto y la barrera no vale para «la arquitectura»: con el mismo banco de trazas exactas, `Ready ∧ CanCorrect` admite `|X|` arbitrario con `|S|` constante.
