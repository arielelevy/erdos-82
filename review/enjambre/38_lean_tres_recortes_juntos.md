# Encargo 38 · Un solo archivo Lean con los tres recortes, hasta el teorema final

24/12/2026. Un agente (Claude Opus 5.6), sin subagentes. **Sin gate.** Archivo: `review/enjambre/_gate38/Tres.lean`
(4098 líneas, importa `Conjectures.Erdos.P82.Part036`); salida en `_gate38/Tres.log`. `~/howe82` no se tocó.

## Respuesta corta

1. **Los tres recortes valen a la vez y compilan hasta `Erdos82.F n / log n → ∞`** (`target_tres`), con `propext`,
   `Classical.choice` y `Quot.sound`. No hay errores ni `sorry`.
2. **Tal como estaban, no encajaban.** `PoolLemma` y `Flat03` dan `∀ M B, ∃ D ξ`, y el recorte 01 necesita `D, ξ`
   antes que `M, B`, porque `M = 10b+300`, `B = b+3` y `b` depende de `D, ξ`. Hubo que reescribir `const_split`,
   `four_at_once` y `pool_explicit` de `Flat03`, y la cadena que usa `tol`, con el exponente 80 como parámetro.
3. **Umbral explícito para `tilt_window`:** hecho, en tres formas.
4. **Esto no da una tasa.** El teorema final sigue siendo cualitativo.

## Cómo entra cada recorte

Las líneas son de `Tres.lean`.

| Recorte | Lema que se usa | Dónde entra |
|---|---|---|
| 03, extracción simultánea | `Pool.four_at_once` (1153), con `ξ = xi H σ D` | `pool_flat_uniform` (1316) |
| 02, testigo logarítmico | `Gate15.choose_sparse_log` (1350) | `parameter_window` (2259), `choose`, `Post.parameters` (3718) |
| 01, `b = b(C)` | `Gate19.tilt_window_b` (1467), por `tilt_window_abs` (2024) | `parameter_window` con `η` y `envelope` (3090) con `ρ` |

- **Orden de elección en `Tres.exclude` (3901):** `C`; después `ρ, σ`; `D, ξ, N₁`; `A = 4(C+1)`; `b₀`; y al final
  `b = max(80, b₀)`. `b₀` es `max(bexp(4800·A²(e^W+g)/δ), bexp(6A/ρ))`, con `bexp x = 24 + ⌈max(0, log x)⌉` y
  `e^W = (1+4000A/δ)^40000`. Depende de `A, ξ, D, σ` y de la constante `H` de Marton; no depende de `n`.
- **La cadena con `b`** (espacio de nombres `Tres`) repite los lemas de la fuente que dependen de `tol`, de `cutoff` o
  de los exponentes 1098 a 1100. Hallé la clausura con las dependencias del propio Lean. Los cambios son: 72 = b−8,
  56 = b−24, 32 = b−48, 82 = b+2, 83 = b+3, 325 = 4b+5, 820 = 10b+20, 840 = 10b+40 y 1098 a 1100 = 10b+298 a 10b+300.
- **Dos umbrales exponenciales en `b` quedaron fuera:**
  - `eventually_power` pedía `log L ≥ 2^a`. Lo reemplaza `Tilt.power_b` (2473), con `log L ≥ max(e, a·log A)`.
    Era el primer paso que el gate 19 daba por faltante.
  - La extracción usa las versiones `_u` del gate 19, y su `N₀` ya no depende de `M, B` dentro de la ventana
    `M+2, B+4 ≤ √(log log n)/2`.

```lean
theorem pool_flat_uniform (hg : Ent.GGMT 2 H) (hH : 1 ≤ H) :
    ∀ C ρ σ : ℝ, 0 < C → 0 < ρ → ρ < 1/4 → 0 < σ → σ < 1/4 →
    ∃ D : ℝ, 0 < D ∧ ∃ N₀ : ℕ, ∀ n ≥ N₀, ∀ M B : ℝ, Win n M B → … Conclusion G R σ D (xi H σ D) M B …

theorem target_tres : Filter.Tendsto (fun n : ℕ => (Erdos82.F n : ℝ) / Real.log n) Filter.atTop Filter.atTop
```

## `tilt_window` con umbral escrito

Con `L = log n`, `A ≥ 1` y `η > 0`, y para todo `h` con `|h − s/2| ≤ 3·tol`, donde `s = senders L`, vale
`|2h/s − 1| ≤ η` en estos rangos:

| Lema (`Tres.Umbral`) | Exponente de `tol` | Rango |
|---|---|---|
| `tilt_window_80` (3993) | 80, el `tol` de la fuente | `n ≥ ⌈exp exp max(1, (6A/η)^{1/56})⌉` |
| `tilt_window_C` (4021) | 80, `A = 4(C+1)`, `η = δ/(800A(peso+g))` | el mismo, con `x = 4800·A²(peso+g)/δ` |
| `tilt_window_b` (4033) | `b ≥ bexp(6A/η)` | `n ≥ ⌈exp exp exp 1⌉`, sin `A` ni `η` |

- En `tilt_window_C`, `N₀` es función de `(C, δ, g)`, **no sólo de `C`**. En la prueba, `δ` y `g` salen de `D` y `ξ`,
  y `D` sale de `trials_const` por existencia, sin cota escrita.
- `tilt_window_C` y `tilt_window_80` son lemas aparte: `target_tres` no los usa.

## Controles

- **Uso real.** Un recorrido de dependencias dentro del archivo confirma que `target_tres` usa los tres lemas de la
  primera tabla. También confirma que **no** usa las versiones de la fuente de `Scale.tol`, `CBS.tilt_window`,
  `choose_sparse`, `get_smalls`, `get_ordinary`, `eventually_power`, `PoolLemma`, `Post.parameters`,
  `construct_sample`, `exclude` ni `target`.
- **Axiomas.** Hay `#print axioms` de 14 teoremas. En lugar de repetirlo para cada lema auxiliar, un barrido junta los
  axiomas de las 389 constantes nuevas: sólo aparecen los tres habituales.
- **Fidelidad.** Con `b = 80`, ocho definiciones (`tol`, `cutoff`, `alpha`, `theta`, `column`, `tiny`, `prior`,
  `qeBound`) coinciden con las de la fuente: siete por `rfl` y `qeBound` por `norm_num`. No cotejé así las estructuras
  ni los enunciados. Eso no afecta a `target_tres`, cuyo enunciado usa sólo `Erdos82.F` de la fuente.
- **Cinco mutantes, todos rechazados:**
  - `bexp` con 23 en lugar de 24;
  - `b ≥ 47` en lugar de 80;
  - `b = 80` fijo;
  - `b₀` sin la parte de `η`;
  - `ξ` con exponente `depth` en lugar de `2·depth`.

  Muestran que la prueba usa esas elecciones, no que sean óptimas. Se corrieron sobre una versión que sólo difiere de
  la entregada en dos nombres repetidos de la lista del control de uso.

Para repetir, unos 16 segundos con los `.olean` en memoria (la primera carga en frío tardó más de dos minutos):

```
bash review/factory/enjambre-vm-2026-12-23/lean_suelto.sh review/enjambre/_gate38/Tres.lean
sha256 36349cb2c92742115b52a0dd1873fb2cb6ac95011c2ce8528f5e1d6aab8bc901
```

`Tres.lean` se armó con guiones que no se conservan: el archivo se revisa por sí mismo.

## Qué queda probado

- **PROBADO (Lean, sin gate):** `target_tres`, con los tres recortes a la vez.
- **PROBADO (Lean, sin gate):** `pool_flat_uniform`, con `D` y `N₀` dependientes sólo de `C, ρ, σ` (y de `H`).
- **PROBADO (Lean, sin gate):** `Post.parameters` con `b₀` elegido antes que `b`, y `power_b`.
- **PROBADO (Lean, sin gate):** los tres umbrales explícitos de `tilt_window`.

## Qué no

- **La tasa.** `N₀` sigue sin cota en el teorema final: hay `∀ᶠ` en casi toda la cadena, y `D` y `N₀` salen por existencia.
- **PARCIAL (lectura):** sumar 01 no debería bajar el máximo de `exp₄`, como decía el informe 16. `prior_density` (Part013:235)
  y `pattern_uniform` (Part008:1339) se usan sin cambios, y no dependen de `b`.
- **PARCIAL (lectura):** `eventually_room` (Part011:2045), que el informe 16 dejó sin decidir, pide `log K ≥ 100/c`,
  `log K ≥ 100/e` y `10⁴(log K)^{6b+6} ≤ K`, con `K = AL`, `c = 1/(2A)` y `e = ξ/(4A)`. Si `1/ξ` es de altura 1, como
  dice ese informe, da `exp₃`. No revisé los demás filtros de la cadena con `b` contra `exp₄`.
- `moment_window` conserva la ventana con `∀ᶠ`, a través de `Tres.CBS.tilt_window`. Ahí `η` es una constante absoluta.

## Primer paso que falla o falta

Nada falla en la suma. Para tener una tasa, lo primero que falta es una cota escrita de `D` y `N₀` en
`Update.trials_const`, y pasar los `∀ᶠ` de `Post.parameters` a umbrales explícitos como los de `Tres.Umbral`.

## Siguiente paso concreto

1. Gate de otro agente sobre `Tres.lean`, empezando por `exclude`, `Post.parameters` y `pool_flat_uniform`.
2. Repetir lo hecho con `tilt_window` en `prior_density` y `pattern_uniform`: son los dos cuellos que quedan en la lectura
   `exp₄`, y sus condiciones ya están escritas en el informe 16 §1.

ESTADO: PROBADO — `Tres.lean` compila con los tres axiomas habituales y usa los tres recortes hasta el teorema final, tras reordenar `∃ D ξ` antes de `∀ M B` en `Flat03`; sin gate y sin tasa.
