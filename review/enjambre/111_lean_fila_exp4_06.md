# Encargo 111 · Lean: la fila `exp₄` número 6 de las tablas de umbrales

24/12/2026. Un agente (Fable 5.2), sin subagentes. **Sin gate.** Dos sesiones (la primera se cortó por límite de uso
después de elegir la fila y leer el lema). Fuente: `~/howe82` (existe), sólo lectura; nada editado ni recompilado ahí.
Rutas de Lean relativas a `Conjectures/Erdos/P82/`.

Archivo: `review/enjambre/_gate111/Fila.lean`, compilado con `lean_suelto.sh` (rc 0, sin `sorry`, sin errores ni
avisos; 6 min 36 s). Log: `_gate111/Fila.log`. `#print axioms` de `total_explicit`, `recupera`, `total_nat` y
`resto_eventually`: `propext`, `Classical.choice`, `Quot.sound`.

## Qué fila es la número 6

Filas con altura `exp₄` para alguno de los dos lectores en las tablas 20 a 33, ordenadas por archivo Lean y línea, sin
repetir:

| n.º | Lema | Tablas |
|---|---|---|
| 1 | `Part003:995` `Scale.log_power_large` (paramétrica; `exp₄` en su peor llamada) | 20, 21 |
| 2 | `Part008:946` `sender_log_small` | 22, 23 |
| 3 | `Part008:1033` `tilt_window` | 22, 23 |
| 4 | `Part008:1340` `pattern_uniform` | 22, 23 |
| 5 | `Part008:1356` `restoration_uniform` | 22, 23 |
| **6** | **`Part009:653` `ScaleCB.total_uniform`** | 22 (fila 29), 23 |
| 7–9 | `Part009:1834`, `1890`, `1904` | 22, 23 |
| 10–16 | `Part013:22`, `236`, `249`, `266`, `274`, `399`, `414` | 24, 25 |
| 17 | `Part014:1526` `Post.parameters` | 26, 27 |

**Convención, que cambia cuál es la sexta.** Dejé afuera `Part001:1371` (`SampleConstruction`: las dos tablas dicen
«SIN DECIDIR», la 21 «al menos `exp₄`»), `Part003:1718` (`enlarged_sublinear`: sin llamadores, `exp₄` sólo hipotético)
y las filas «Howe `≤ exp₄`» de la 27 (cota, no altura). Si se cuenta `Part001:1371`, la sexta es `restoration_uniform`
(`Part008:1356`); si además se saca `Part003:995` por paramétrica, vuelve a ser `total_uniform`. No había en la
carpeta informes de los frentes hermanos (filas 1 a 5) para cotejar la convención.

## El lema, leído entero (`Part009:653–667`)

`total_uniform hA hδ hB g v N : ∀ᶠ L, ∀ R ≥ 64(log L)^27, Total A δ B L R g v N`, con `1 ≤ A`, `0 < δ`, `0 ≤ B`.
La prueba es un `filter_upwards` de seis filtros y después `add_errors` (cuatro errores `≤ 1/L^{N+1}` suman
`≤ 1/L^N` si `L ≥ 4`):

| Filtro | Qué pide (leído en la fuente) | Quedó explícito acá |
|---|---|---|
| `eventually_ge_atTop 4` | `L ≥ 4` | sí (sale de `L ≥ L0`) |
| `prior_window hδ` (008:1136) | `L ≥ (100/δ)²` | sí |
| `restoration_uniform hA hδ (N+1) v` (008:1355) | `pattern_uniform hδ v`; `δL ≥ 200`; `norm_power hA (N+1)`; `exp_senders (δ/100)`; `exp_linear (δ/2) (N+1)` | `pattern_uniform` y `δL ≥ 200` sí; los otros tres no |
| `integrated_uniform hA hδ hB g (N+1)` (008:2044) | cuatro filtros o más (`near_uniform`, `mid_uniform`, `arc_loss_small`, …); no leí sus pruebas | no |
| `tail_uniform hA (N+1) v` (008:1399) | siete filtros; no leí sus pruebas | no |
| `row_uniform hA (N+1)` (008:1152) | `norm_power hA (N+1)` | no |

## Qué queda probado

1. **PROBADO (Lean), `Gate111.total_explicit`.** Para todo `δ > 0`, `A`, `B` reales, `g v N : ℕ` y todo `L` real:
   > `L ≥ L1(δ,v) := max( max(200/δ, (100/δ)²), exp(max(120, (400·v/δ)^{1/23})) )` y `Resto A δ B g v N L`
   > `⟹ ∀ R ≥ 64(log L)^27, Total A δ B L R g v N`.

   `Resto` es una estructura con seis campos: las conclusiones, copiadas literalmente y evaluadas en `L`, de
   `integrated_uniform hA hδ hB g (N+1)`, `norm_power hA (N+1)`, `exp_senders (δ/100)`, `exp_linear (δ/2) (N+1)`,
   `tail_uniform hA (N+1) v` y `row_uniform hA (N+1)`. Las constantes 200, 100, 120, 400 y 23 son absolutas; el
   umbral no depende de `A`, `B`, `g` ni `N` (esa dependencia está toda dentro de `Resto`).
2. **PROBADO (Lean), `resto_eventually`.** Con `1 ≤ A`, `0 < δ`, `0 ≤ B`: `∀ᶠ L, Resto A δ B g v N L`, cerrado con
   los seis lemas de Howe sin más. Controla que los campos de `Resto` son copia fiel.
3. **PROBADO (Lean), `recupera`.** De 1 y 2 sale el enunciado original de `total_uniform`, palabra por palabra.
4. **PROBADO (Lean), `total_nat`.** Forma en `n` natural con `L = log n`: existe `N₀ ≤ exp(L1(δ,v)) + 1` tal que para
   todo `n ≥ N₀`, `Resto … (log n)` implica la conclusión en `log n`.
5. **Cuenta del umbral (a mano, sobre 1).** Si `v/δ` tiene altura 2 (`v/δ ≈ exp₂(X)`), entonces
   `L0 = exp((400v/δ)^{1/23})` es `exp₃` en `L`, o sea **`exp₄` en `n`**; los términos `200/δ` y `(100/δ)²` son
   polinomiales en `1/δ`: `exp₂` en `L`, `exp₃` en `n`. La altura 2 de `(u+1)/δ` en la llamada real (`Part009:1907`,
   desde `Part014:1542`) la tomo de los informes 16, 22 y 23; no la rehice.
   La parte explícita es la raíz 23 de lo que anotaban 22 y 23 (`log L ≥ 400(u+1)/δ`); no cambia la altura. Las
   piezas `raw_two`, `sender_log_small_at` y `pattern_at` son las del frente 51 (`_gate51/Umbral.lean`), copiadas
   porque `lean_suelto.sh` compila un solo archivo.

## Qué no

- **PARCIAL: no hay `N₀` explícito para el lema entero.** Los seis campos de `Resto` siguen siendo `∀ᶠ` sin umbral.
  Las tablas 22 y 23 los leen como `≤ exp₃`; **no lo verifiqué**: de `integrated_uniform` y `tail_uniform` leí el
  enunciado y la lista de filtros, no las pruebas.
- **ABIERTO: que `exp₄` sea necesario para `Total`.** El frente 51 probó que la conclusión de `pattern_uniform`
  obliga `log L ≥ (50C/δ)^{1/23}`. Eso no pasa solo a `Total`: ahí el conteo `w·d^n·w^b` entra multiplicado por
  `e^{−δL}` y otros factores, y no probé que `Total` falle por debajo de `L0`. Lo probado es una cota superior del
  umbral (y sólo de su parte explícita).

## ¿Se baja a `exp₃` cambiando una constante o una definición?

- **Cambiando una constante: no, en la parte explícita (cuenta a mano, sin Lean).** El cuello es
  `senders L · v · log L ≤ δL/200`, con `senders L ≈ L/(2(log L)^24)` (`raw L 24`): pide `(log L)^23 ≳ v/δ`.
  Cambiar 24, 200, 400 o 1000 sólo cambia la raíz o el factor; la altura en `v/δ` sigue siendo 1 en `L`.
- **Cambiando una definición: candidato sin verificar (ABIERTO).** Bajaría un nivel si (a) `senders L` fuera
  `L^{1−c}` en vez de `L/(log L)^24`: la condición pasa a `L^c ≳ (v/δ)·log L`, polinomial, `exp₃` en `n`; o (b) el
  rango de `d` en `Total` fuera `d ≤ (log L)^v` en vez de `d ≤ L^v`, que deja `v·log log L/(log L)^23 ≲ δ`, sin
  ganar altura: **(b) no sirve**. La opción (a) toca `senders` en todo el desarrollo (`Part003`) y no miré qué rompe.
  La otra vía es bajar la altura de `(u+1)/δ` en la llamada, que no es de esta fila.

## Primer paso que falla o falta

Hacer explícito `Resto`. El primero en orden de dificultad es `norm_power hA (N+1)` (008:1107: `normalizer`,
`log_count`, `L ≥ 128`), que cierra de paso `row_uniform`; después `exp_senders` y `exp_linear` (los dos por
`linear_log`), y al final `tail_uniform` e `integrated_uniform`, que son los largos.

## Siguiente paso concreto

Un frente por campo de `Resto`, con el mismo molde (`…_at` puntual más control `∀ᶠ`), y componer con
`Gate111.total_explicit`, que ya recibe `Resto` como hipótesis. Aparte, decidir la necesidad: buscar testigos
`(k, n, b, j, z, d, e, w, P)` que violen `Total` con `log L < (c·v/δ)^{1/23}`.

## Leído en la fuente / dado por bueno

- **Leído:** `Part009:653–667` entero (y `Total`, `add_errors`); `Part008:1136–1147` (`prior_window`), `1152–1160`
  (`row_uniform`, inicio), `1355–1375` (`restoration_uniform`, entero), enunciados de `norm_power`, `exp_senders`,
  `exp_linear`, `tail_uniform`, `integrated_uniform`, `count_bound`, `restore_bound`, `sender_log_small`.
- **Dado por bueno:** la altura 2 de `(u+1)/δ` (16, 22, 23); que los campos de `Resto` sean `≤ exp₃` (22, 23); la
  recíproca del frente 51 (su informe dice que compila; no la recompilé).

ESTADO: PARCIAL — compila con los tres axiomas el umbral explícito `L1(δ,v)` de `total_uniform` (Part009:653) para su parte `exp₄`, `prior_window` y las cotas numéricas, pero seis filtros quedan como hipótesis `Resto` sin `N₀` y la necesidad de `exp₄` no está probada.
