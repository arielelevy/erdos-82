# 11 · Gate a ciegas: ¿los enunciados formales dicen lo que creemos?

Fecha: 24/12/2026. Un agente, sin subagentes. Se revisan los **enunciados**, no las pruebas.

| Punto | Veredicto |
|---|---|
| 1. Qué dice el teorema final | **Pasa.** Es `F(n)/log n → ∞` con `F(n)` = mínimo sobre `G` del mayor inducido regular |
| 2. ¿Alguna definición lo debilita? | **Pasa.** No encontré ninguna; la igualdad con el mínimo quedó probada en Lean |
| 3. `axiom`, `sorry`, `native_decide`, etc. | **Pasa.** Cero apariciones en los 38 archivos |
| 4. Q₀ | **Pasa, con dos diferencias de forma** que no cambian el contenido (§4) |

**Límites de la ceguera.** No abrí `review/nube/`, ningún `GATE*.md`, `gate_*.py`, `Gate.lean` ni los informes A y B.
Pero no fue del todo ciega:

- La cabecera de `AGENTS.md` venía cargada en mi contexto, así que ya conocía el veredicto anterior («enunciado
  cotejado», los tres axiomas).
- Leí `~/howe82/job.log`, que contiene la salida del gate anterior.
- Leí `~/howe82/fc82_main.lean`, una copia del enunciado de `formal-conjectures`. No comprobé su origen.

Lo que sigue se apoya en las definiciones leídas y en controles propios, no en esos resultados.

## Qué queda probado

### 1. El enunciado final, desplegado

Hay dos formas. `Bounty.target` (`Part036.lean:261`) es el límite:

    Filter.Tendsto (fun n : ℕ => (Erdos82.F n : ℝ) / Real.log n) Filter.atTop Filter.atTop

`Conjectures.Erdos.P82` (`P82.lean`) es la forma explícita, y se deduce de la anterior:

    ∀ C > 0, ∃ N, ∀ n ≥ N, ∀ G : SimpleGraph (Fin n), ∃ S : Finset (Fin n), ∃ d,
      C · log n ≤ |S|  ∧  ∀ i ∈ S, |{j ∈ S : G.Adj i j}| = d

Dicen lo mismo. Si vale la segunda, `C log n ≤ F(G)` para todo `G` con `n ≥ N`, luego `C log n ≤ F(n)`; como `C` es
arbitrario, el cociente tiende a infinito. La recíproca es `P82_of_limit`.

Definiciones, leídas hasta Mathlib (commit `fc4f59e577feb1a4956671bc04ac18aaaf8cd842`, el que fija el `lakefile`):

| Pieza | Qué es | Dónde |
|---|---|---|
| `Erdos82.F n` | `sSup {k : ∀ G : SimpleGraph (Fin n), ∃ S : Subgraph G, IsRegularInduced S ∧ k ≤ S.verts.ncard}` | `Part000.lean`, `namespace Erdos82` |
| `IsRegularInduced S` | `S.IsInduced ∧ ∃ k, S.coe.IsRegularOfDegree k` | ídem |
| `Subgraph.IsInduced` | para `v, w` en `S.verts`, `G.Adj v w → S.Adj v w` (la otra implicación es el campo `adj_sub`) | `Subgraph.lean:214` |
| `Subgraph.coe` | el grafo sobre el subtipo `S.verts` con la adyacencia de `S` | `Subgraph.lean:134` |
| `IsRegularOfDegree d` | `∀ v, G.degree v = d`, con `degree` = cardinal de los vecinos | `Finite.lean:389` y `:241` |
| `SimpleGraph` | relación simétrica e irreflexiva | `Basic.lean:93` |
| `Set.ncard` | cardinal natural (0 si es infinito; acá todo es finito) | `Data/Set/Card.lean:645` |
| `Real.log` | logaritmo natural, con `log 0 = 0` | `Log/Basic.lean:44` |
| `Tendsto f atTop atTop` | para todo `C`, `f n ≥ C` desde algún `n` | `Filter/Defs.lean:415` |

- **Regular:** todos los grados **dentro de `S`** valen lo mismo. El grado común depende de `G` y de `S`, no está fijado.
- **Inducido:** sí, en las dos formas. En `P82` lo es por construcción, porque se cuentan las aristas de `G` en `S`.
- **Grafos:** todos los simples sobre `Fin n`, sin hipótesis de clase. Pasar a cualquier tipo finito con `n` elementos
  es una biyección (`any_type`, en el script, para `V : Type`).
- **Base del logaritmo:** natural. Cambiarla multiplica por una constante positiva, que no altera el límite.
- **`n` chico:** en `n = 0, 1` el denominador es 0 y Lean da cociente 0. El filtro `atTop` ignora esos casos.
- **Conjunto vacío:** es regular por vacuidad, con orden 0. Sólo sirve para que el conjunto del `sSup` no sea vacío.
- **`sSup` en ℕ:** vale 0 si el conjunto no está acotado. Acá está acotado por `n` y contiene al 0, así que es un máximo.

**Resolución de nombres.** `target` está dentro de `namespace Bounty` y `P82` dentro de `Conjectures.Erdos`: un
`Bounty.Real.log` o una instancia propia podrían haber cambiado el significado sin que se viera en el texto. Imprimí
los dos tipos con `pp.explicit`: son `Real.log`, `Filter.atTop`, `SimpleGraph`, `Finset.card` y las instancias
estándar de `Nat` y `Real`. No hay sustitución.

### 2. ¿Es más débil que el problema?

**PROBADO en Lean** (script abajo; sólo `propext`, `Classical.choice` y `Quot.sound`):

- `F_eq_min`: para todo `n`, `Erdos82.F n = ⨅ G : SimpleGraph (Fin n), FG G`, donde `FG G` es el máximo de `|S|` sobre
  los `S` con `G[S]` regular. Es la definición de `F(n)` de las reglas comunes.
- `reg_iff_induce`: contar vecinos dentro de `S` equivale a que `G.induce S` sea regular en el sentido de Mathlib.
- `F4`: `F(4) < 3`. El camino de 4 vértices no tiene inducido regular de orden 3 o más.

**Grado 0.** Está admitido, y los cliques también. Es lo que pide el problema: de ahí sale la cota de Ramsey
`F(n) = Ω(log n)`. No lo trivializa, porque `d = 0` sólo aporta conjuntos independientes, y un conjunto homogéneo no
tiene por qué superar `C log n` para `C` grande.

### 3. Construcciones prohibidas

`grep` sobre los 38 archivos (`P82.lean` y `Part000` a `Part036`) de `axiom`, `sorry`, `admit`, `native_decide`,
`unsafe`, `opaque`, `implemented_by`, `extern`, `csimp`, `skipKernelTC`, `run_cmd` e `initialize`:

- **Cero apariciones reales.** Las cuatro coincidencias son `Classical.axiomOfChoice`, un teorema de Lean
  (`Part018.lean:82`, `:401`, `:481` y `Part025.lean:764`).
- Tampoco hay `instance`, `notation`, `macro`, `syntax`, `elab` ni `attribute` escritos en los fuentes.
- Los únicos `set_option` son `maxRecDepth` y `maxHeartbeats`, que limitan recursos y no afectan la corrección.

Control sobre los módulos compilados, sin recompilar: 9150 constantes del proyecto, 0 axiomas, 0 `opaque`, 0
`implemented_by`. Hay seis constantes `unsafe` llamadas `*._unsafe_rec`: son auxiliares que genera el compilador para
definiciones recursivas. `#print axioms` de `target`, `P82` y `Q0` da sólo los tres axiomas estándar.

### 4. Q₀

OBJETIVO §3.2: *«Todo grafo regular `R` de orden `m` tiene, para cada vértice `v`, un inducido regular que evita `v` de
orden `ω(log m)`»*. `Q0.lean` dice:

    ∀ C > 0, ∃ N, ∀ n ≥ N, ∀ R : SimpleGraph (Fin (n+1)), ∀ v, ∃ S d,
      v ∉ S ∧ C · log n ≤ |S| ∧ ∀ i ∈ S, |{j ∈ S : R.Adj i j}| = d

El `N` no depende de `R` ni de `v`, que es la lectura uniforme de `ω(log m)`. Diferencias con el texto:

1. **No pide que `R` sea regular.** Es más fuerte: vale para todo grafo.
2. **Usa `log n` con `m = n + 1`,** o sea `log(m − 1)`. Es equivalente: `log m ≤ 2 log(m − 1)` para `m ≥ 3`, y `C` es
   arbitrario.

**PROBADO en Lean** (`Q0lit`): la versión literal, con `R` regular de orden `m` y `C · log m`, sale de `P82`.

**Se sigue del teorema final:** sí. `Q0` aplica `P82` a `R − v`, escrito como `R.comap (Fin.succAbove v)`, y lleva el
conjunto de vuelta a `R`. Como `succAbove v` es inyectiva y nunca toma el valor `v`, el conjunto evita `v` y conserva los
grados internos. Volví a elaborar el archivo contra los módulos compilados: termina sin errores. La copia de `~/howe82`
es idéntica a la del repo.

**Alcance.** La regularidad de `R` no se usa: Q₀ es #82 aplicado a `R − v`. El corolario no dice nada sobre la recíproca
Q₀ ⇒ #82.

## Qué no

- **No revisé la prueba.** «Pasa» quiere decir que el enunciado es fiel, no que audité los 37 módulos.
- **No recompilé.** `#print axioms` y mis controles confían en los `.olean` que ya estaban. Ningún fuente es más nuevo
  que `P82.olean`, pero eso no prueba que se correspondan.
- **Una verificación independiente quedó incompleta.** Según `replay_par.log`, `leanchecker` terminó con código 0 en
  `Part000` a `Part036`, pero con **139** (caída del proceso) en `Conjectures.Erdos.P82`, el módulo del enunciado
  explícito. En `job.log` la corrida completa también dio 139. No investigué la causa. No indica un error en la prueba,
  pero ese módulo no tiene la segunda verificación. `Bounty.target` está en `Part036`, que sí pasó.
- **El enunciado es cualitativo:** no da `N` en función de `C` ni una tasa.
- **No cotejé con la fuente original** del problema ni con la web de `formal-conjectures`. La comparación es contra la
  definición de `F(n)` de las reglas comunes.

## Primer paso que falla o falta

Ninguno falla en los enunciados. Lo que falta es ajeno a la fidelidad: que `leanchecker` termine en
`Conjectures.Erdos.P82`.

## Siguiente paso concreto

Repetir `leanchecker Conjectures.Erdos.P82` con más pila (`ulimit -s unlimited`), por si la caída es por agotamiento de
pila, que es una conjetura mía. Si alguien prefiere evitar ese módulo, alcanza con citar `Bounty.target`.

## Script de los controles

Se pasa a `lean --stdin` (Lean 4.36.0) con `LEAN_PATH` apuntando a los módulos ya compilados de `~/howe82`; no escribe
nada ahí. Tarda segundos.

```lean
import Conjectures.Erdos.P82
namespace Gate11

open scoped Classical in
/-- `G[S]` es regular, contando vecinos dentro de `S` -/
def Reg {V : Type*} [Fintype V] (G : SimpleGraph V) (S : Finset V) : Prop :=
  ∃ d, ∀ x ∈ S, (S.filter (fun y => G.Adj x y)).card = d

open scoped Classical in
theorem reg_iff_induce {V : Type*} [Fintype V] (G : SimpleGraph V) (S : Finset V) :
    Reg G S ↔ ∃ d, (G.induce (S : Set V)).IsRegularOfDegree d := by
  have key : ∀ x : (S : Set V),
      (G.induce (S : Set V)).degree x = (S.filter (fun y => G.Adj x y)).card := by
    intro x
    rw [← SimpleGraph.card_neighborFinset_eq_degree]
    refine Finset.card_bij (fun y _ => y.1) ?_ ?_ ?_
    · intro y hy
      have : G.Adj x y := by simpa using hy
      exact Finset.mem_filter.mpr ⟨y.2, this⟩
    · intro a _ b _ h; exact Subtype.ext h
    · intro y hy
      obtain ⟨h1, h2⟩ := Finset.mem_filter.mp hy
      exact ⟨⟨y, h1⟩, by simpa using h2, rfl⟩
  constructor
  · rintro ⟨d, h⟩; exact ⟨d, fun x => by rw [key x]; exact h x x.2⟩
  · rintro ⟨d, h⟩; exact ⟨d, fun x hx => by rw [← key ⟨x, hx⟩]; exact h ⟨x, hx⟩⟩

open scoped Classical in
/-- `F(G)`: máximo orden de un inducido regular -/
noncomputable def FG {n : ℕ} (G : SimpleGraph (Fin n)) : ℕ :=
  (Finset.univ.filter (fun S : Finset (Fin n) => Reg G S)).sup Finset.card

theorem le_FG {n : ℕ} (G : SimpleGraph (Fin n)) (k : ℕ) :
    k ≤ FG G ↔ ∃ S : Finset (Fin n), Reg G S ∧ k ≤ S.card := by
  classical
  constructor
  · intro h
    have hne : (Finset.univ.filter (fun S : Finset (Fin n) => Reg G S)).Nonempty :=
      ⟨∅, Finset.mem_filter.mpr
        ⟨Finset.mem_univ _, 0, fun x hx => absurd hx (Finset.notMem_empty x)⟩⟩
    obtain ⟨S, hS, e⟩ := Finset.exists_mem_eq_sup _ hne Finset.card
    refine ⟨S, (Finset.mem_filter.mp hS).2, ?_⟩
    have : FG G = S.card := by unfold FG; convert e
    omega
  · rintro ⟨S, hS, h⟩
    refine h.trans ?_
    unfold FG
    exact Finset.le_sup (f := Finset.card) (Finset.mem_filter.mpr ⟨Finset.mem_univ _, hS⟩)

theorem reg_set {n : ℕ} (G : SimpleGraph (Fin n)) (S : Finset (Fin n)) :
    Bounty.Regular82.Regular G (S : Set (Fin n)) ↔ Reg G S := by
  classical
  have key : ∀ x, Bounty.Regular82.degIn G (S : Set (Fin n)) x =
      (S.filter (fun y => G.Adj x y)).card := by
    intro x
    unfold Bounty.Regular82.degIn
    rw [← Set.ncard_coe_finset]; congr 1; ext y; simp
  constructor
  · rintro ⟨d, h⟩
    exact ⟨d, fun x hx => by have := h x (by simpa using hx); rw [key] at this; convert this⟩
  · rintro ⟨d, h⟩; exact ⟨d, fun x hx => by rw [key]; convert h x (by simpa using hx)⟩

/-- `Erdos82.F n` es el mínimo sobre `G` de `F(G)` -/
theorem F_eq_min (n : ℕ) : Erdos82.F n = ⨅ G : SimpleGraph (Fin n), FG G := by
  have h : ∀ k, k ≤ Erdos82.F n ↔ ∀ G : SimpleGraph (Fin n), k ≤ FG G := by
    intro k
    rw [Bounty.Regular82.guarantee_iff]
    refine forall_congr' fun G => ?_
    rw [le_FG]
    classical
    constructor
    · rintro ⟨S, h1, h2⟩
      refine ⟨S.toFinset, (reg_set G _).mp (by simpa using h1), ?_⟩
      rwa [Set.ncard_eq_toFinset_card'] at h2
    · rintro ⟨S, h1, h2⟩
      exact ⟨S, (reg_set G S).mpr h1, by simpa using h2⟩
  apply le_antisymm
  · exact le_ciInf ((h _).mp le_rfl)
  · exact (h _).mpr fun G => ciInf_le (OrderBot.bddBelow _) G

/-- el enunciado vale en todo tipo finito, no sólo en `Fin n` -/
theorem any_type (C : ℝ) (hC : 0 < C) : ∃ N : ℕ, ∀ (V : Type) [Fintype V], N ≤ Fintype.card V →
    ∀ G : SimpleGraph V, ∃ S : Finset V, Reg G S ∧ C * Real.log (Fintype.card V) ≤ S.card := by
  classical
  obtain ⟨N, h⟩ := Conjectures.Erdos.P82 C hC
  refine ⟨N, fun V _ hV G => ?_⟩
  let e := (Fintype.equivFin V).symm
  obtain ⟨S, d, h1, h2⟩ := h _ hV (G.comap e)
  refine ⟨S.map e.toEmbedding, ⟨d, ?_⟩, by simpa using h1⟩
  intro x hx
  obtain ⟨a, ha, rfl⟩ := Finset.mem_map.mp hx
  rw [← h2 a ha, ← Finset.card_map e.toEmbedding]
  congr 1
  ext y
  obtain ⟨b, rfl⟩ := e.surjective y
  simp

/-- control: el camino de 4 vértices da `F(4) < 3` -/
theorem F4 : Erdos82.F 4 < 3 := by
  by_contra! h
  obtain ⟨S, ⟨d, hS⟩, hc⟩ :=
    (Bounty.Regular82.guarantee_iff 3).mp h (SimpleGraph.pathGraph 4)
  classical
  have h3 : ∀ S : Finset (Fin 4), 3 ≤ S.card → ¬ ∃ d ∈ Finset.range 5, ∀ x ∈ S,
      (S.filter (fun y => x.val + 1 = y.val ∨ y.val + 1 = x.val)).card = d := by decide
  obtain ⟨d', hr⟩ := (reg_set (SimpleGraph.pathGraph 4) S.toFinset).mp (by simpa using ⟨d, hS⟩)
  have hc' : 3 ≤ S.toFinset.card := by rwa [Set.ncard_eq_toFinset_card'] at hc
  have hr' : ∀ x ∈ S.toFinset, (S.toFinset.filter
      (fun y => x.val + 1 = y.val ∨ y.val + 1 = x.val)).card = d' := by
    intro x hx
    rw [← hr x hx]; congr 1; ext y; simp [SimpleGraph.pathGraph_adj]
  refine h3 _ hc' ⟨d', ?_, hr'⟩
  obtain ⟨x, hx⟩ := Finset.card_pos.mp (by omega : 0 < S.toFinset.card)
  have := hr' x hx
  have h4 := Finset.card_le_univ
    (S.toFinset.filter (fun y : Fin 4 => x.val + 1 = y.val ∨ y.val + 1 = x.val))
  simp at h4 ⊢; omega

/-- Q₀ literal de OBJETIVO §3.2: `R` regular de orden `m`, con `log m` -/
theorem Q0lit : ∀ C : ℝ, 0 < C → ∃ M : ℕ, ∀ m ≥ M, ∀ (R : SimpleGraph (Fin m)),
    Reg R Finset.univ → ∀ v : Fin m,
      ∃ S : Finset (Fin m), v ∉ S ∧ Reg R S ∧ C * Real.log m ≤ S.card := by
  classical
  intro C hC
  obtain ⟨N, h⟩ := Conjectures.Erdos.P82 (2 * C) (by positivity)
  refine ⟨N + 3, fun m hm R _ v => ?_⟩
  obtain ⟨n, rfl⟩ : ∃ n, m = n + 1 := ⟨m - 1, by omega⟩
  obtain ⟨S, d, h1, h2⟩ := h n (by omega) (R.comap (Fin.succAboveEmb v))
  refine ⟨S.map (Fin.succAboveEmb v), by simp [Fin.succAbove_ne], ⟨d, ?_⟩, ?_⟩
  · intro x hx
    obtain ⟨a, ha, rfl⟩ := Finset.mem_map.mp hx
    rw [← h2 a ha, ← Finset.card_map (Fin.succAboveEmb v)]
    congr 1
    ext y
    simp only [Finset.mem_filter, Finset.mem_map, SimpleGraph.comap_adj]
    constructor
    · rintro ⟨⟨b, hb, rfl⟩, hj⟩; exact ⟨b, ⟨hb, hj⟩, rfl⟩
    · rintro ⟨b, ⟨hb, hj⟩, rfl⟩; exact ⟨⟨b, hb, rfl⟩, hj⟩
  · rw [Finset.card_map]
    refine le_trans ?_ h1
    have hn : (2:ℝ) ≤ n := by exact_mod_cast (by omega : 2 ≤ n)
    have : Real.log ((n + 1 : ℕ) : ℝ) ≤ 2 * Real.log n := by
      rw [← Real.log_rpow (by linarith), Real.rpow_two]
      apply Real.log_le_log (by positivity)
      push_cast; nlinarith
    nlinarith

#print axioms reg_iff_induce
#print axioms F_eq_min
#print axioms any_type
#print axioms F4
#print axioms Q0lit
end Gate11

-- inventario de los módulos del proyecto
open Lean in
run_cmd do
  let env ← getEnv
  let mut tot := 0
  let mut ax : Array Name := #[]
  let mut op : Array Name := #[]
  let mut uns : Array Name := #[]
  let mut impl : Array Name := #[]
  for (n, ci) in env.constants.map₁.toList do
    let some i := env.getModuleIdxFor? n | continue
    unless (`Conjectures).isPrefixOf env.header.moduleNames[i.toNat]! do continue
    tot := tot + 1
    if ci matches .axiomInfo _ then ax := ax.push n
    if ci matches .opaqueInfo _ then op := op.push n
    if ci.isUnsafe || ci.isPartial then uns := uns.push n
    if (Compiler.getImplementedBy? env n).isSome then impl := impl.push n
  logInfo m!"total {tot}; axiom {ax}; opaque {op}; unsafe/partial {uns}; implemented_by {impl}"

set_option pp.explicit true in
#check @Bounty.target
set_option pp.explicit true in
#print Erdos82.F
set_option pp.explicit true in
#check @Conjectures.Erdos.P82
```

ESTADO: PROBADO, los dos enunciados son fieles: el final es `F(n)/log n → ∞` con `F(n)` el mínimo sobre todos los grafos de `n` vértices, y `Q0.lean` implica el Q₀ de OBJETIVO §3.2.
