# Encargo 167 · Gate del informe 38 (tres recortes en un archivo)

24/12/2026. Un agente (Claude Fable 5.2), sin subagentes. Gate de un agente, de otro modelo que el autor (Opus 5.6).
Objeto: `review/enjambre/38_lean_tres_recortes_juntos.md` y `review/enjambre/_gate38/Tres.lean` (4098 líneas,
sha256 `36349cb2…8bc901`, el mismo que declara el informe). `~/howe82` existe y no se tocó: compilé copias en `/tmp`.
La sesión se cortó una vez; lo de abajo es lo hecho antes y después del corte.

## Qué queda probado (puntos que pasan)

1. **Recompilación: pasa.** `lean_suelto.sh` sobre una copia de `Tres.lean`: salida 0, cero `error`, cero `warning`,
   cero `sorry`. Mi salida coincide línea por línea con `_gate38/Tres.log` del autor.
2. **Axiomas: pasa.** `#print axioms target_tres` da `propext`, `Classical.choice`, `Quot.sound`. Lo mismo los otros
   13 teoremas impresos y el barrido de las 389 constantes nuevas. En el archivo no hay `axiom`, `sorry`, `admit`,
   `native_decide`, `unsafe` ni `implemented_by` (búsqueda de texto). Hay un solo `macro` (`dec`, que es
   `decide` u `omega` con `Par.hb`) y ninguna notación nueva.
3. **Enunciado final: pasa.** `target_tres` (l. 3975) es, carácter por carácter, el enunciado de `Bounty.target`
   (Part036:261): `Tendsto (fun n => (Erdos82.F n : ℝ) / Real.log n) atTop atTop`. No tiene hipótesis. `Tres.lean` no
   define nada en el espacio `Erdos82`: `Erdos82.F` es la de Part000:23. El control de uso del propio archivo dice que
   `Bounty.target` no se usa.
4. **Los tres recortes están en el enunciado de lo que se usa: pasa, leído.**
   - 03: `pool_flat_uniform` (l. 1316) da `∃ D, ∃ N₀, ∀ n ≥ N₀, ∀ M B, Win n M B → …` con `ξ = xi H σ D`: `D` y `N₀`
     antes que `M, B`, como dice el informe. `Win` (l. 421) es `1 ≤ M`, `0 < B`, `M+2 ≤ √(log log n)/2`,
     `B+4 ≤ √(log log n)/2`.
   - 01: en `Tres.exclude` (l. 3901) el orden es `C`; `ρ, σ`; `D, ξ, N₁`; `A = 4(C+1)`; `b₀`; y recién entonces
     `Par := ⟨max 80 b₀, _⟩`. `SampleConstruction` dice `∃ b₀, ∀ [Par], b₀ ≤ Par.b → ∀ᶠ n …`, con `M = 10b+300` y
     `B = b+3`. Coincide con el informe.
   - `Gate19.tilt_window_b` (l. 1467): hipótesis `1 ≤ A`, `0 < η`, `log(6A/η) ≤ p`, `exp(exp 1) ≤ L`; exponente `24+p`.
5. **Los tres umbrales de `tilt_window`: pasa, leído.** `N80 x = ⌈exp exp max(1, x^{1/56})⌉`, `Nb = ⌈exp exp exp 1⌉`;
   `tilt_window_80`, `tilt_window_C` (con `x = 4800·A²(peso+g)/δ`, `A = 4(C+1)`) y `tilt_window_b` (con
   `bexp(6A/η) ≤ b`) dicen lo que dice la tabla del informe. Hipótesis: sólo `1 ≤ A`, `0 < η` (o `0 < C`, `0 < δ`).
   No encontré hipótesis de más en ninguno de los tres.
6. **Mutaciones: seis, todas rechazadas** (m1 a m4 propias; m5 y m6 repiten dos de las cinco del autor). En las seis Lean sale con
   código 1 y la cadena deja de producir el teorema bien tipado:

   | Mutación | Primer error |
   |---|---|
   | m1: en `exclude`, `eventually_ge_atTop (n₀^2)` → `(n₀)` | l. 3922, el `mod_cast` de `hroot` |
   | m2: `N80` con exponente `1/57` en lugar de `1/56` | l. 3993–4000, `tilt_window_80` no cierra (agota el tiempo) |
   | m3: `Win.M2` con `M + 1` en lugar de `M + 2` | l. 580, 593, 699, 1127 |
   | m4: `xi` con 64 en lugar de 128 | l. 1080 y 1302 |
   | m5: en `exclude`, `Par := ⟨80, le_rfl⟩` (`b` fijo) | l. 3913, no puede usar `b₀ ≤ Par.b` |
   | m6: `bexp` con 23 en lugar de 24 | l. 2030 y 2032, `omega` en `tilt_window_abs` |

   Aclaración sobre m2: el fallo es por tiempo agotado en `whnf`, no un objetivo sin cerrar. Muestra que la prueba no
   pasa con `1/57`; no es una refutación limpia del enunciado mutado.

7. **`b₀` y `power_b`: pasa, leído.** En `Tres.Post.parameters` (l. 3718) el testigo es
   `max (bexp (4800·A²·(peso A δ + g)/δ)) (bexp (6A/ρ))` (l. 3743), con `bexp x = 24 + ⌈max 0 (log x)⌉₊` (l. 1501).
   `δ, g, ρ` salen por existencia de `ScaleCB.choose`, `Ent.eventually_row_bound` y `Tilt.eventually_sampling`, antes
   del `∀ᶠ L`: dependen de `A, ξ, D, σ, H` y no de `n`. `Tres.Tilt.power_b` (l. 2473) pide `e ≤ log L` y
   `a·log A ≤ log L`; la fuente (`eventually_power`, Part012:93) pedía `log L ≥ max(log A, 2^a)`. Los valores con
   `b = 80` (`10b+300 = 1100`, `b+3 = 83`, `4b+5 = 325`) son los que el informe atribuye a la fuente.
8. **Fidelidad: pasa en lo que afirma.** Los ocho `example` de las l. 4079–4087 están en el archivo y compilan.

## Qué no

- **No se pudo decidir:** que las cinco mutaciones del autor se hayan corrido como dice. El informe avisa que fue
  sobre otra versión del archivo y que los guiones no se conservan. Repetí dos (m5, m6) sobre el archivo entregado y
  dan lo que dice; las otras tres (`b ≥ 47`, `b₀` sin la parte de `η`, `ξ` con `depth`) no las repetí.
- **No se pudo decidir:** «hallé la clausura con las dependencias del propio Lean» y la lista de sustituciones
  (72 = b−8, 56 = b−24, 32 = b−48, etc.). No cotejé lema por lema la cadena `Tres.*` (unas 2400 líneas) contra
  Part008–Part017. No afecta a `target_tres`: su enunciado no menciona nada de `Tres` y Lean verifica la prueba.
- **No revisé** las dos afirmaciones PARCIAL (lectura) del informe 38: que 01 no baja de `exp₄` y la altura de
  `eventually_room`. El autor ya las entrega como PARCIAL; siguen así.
- **Alcance, no defecto:** el resultado es cualitativo. `D` y `N₀` siguen saliendo por existencia; no hay tasa. Los
  umbrales `tilt_window_80` y `tilt_window_C` son lemas aparte, no usados por `target_tres` (el informe lo dice).
- Detalle de redacción del 38: en `bexp(6A/ρ)` el `ρ` es el de `Tilt.eventually_sampling` (l. 3741), no el `ρ` del
  reservorio de `exclude`. Mismo nombre, objeto distinto; no cambia ningún enunciado.
- Incidente mío: tras el corte de sesión se perdió `/tmp/g167` y una corrida dejó por error `m5/`, `m6/` y dos `.log`
  dentro de `_gate38/`. Los borré enseguida; `Tres.lean` y los logs del autor no se tocaron (el sha256 es el del 38).

## Primer paso que falla o falta

Ninguno falla. Falta, para subir más allá de «gate de un agente», el cotejo de la cadena `Tres.*` contra la fuente
(sólo importa si se quieren citar sus lemas intermedios, no para el teorema final).

## Siguiente paso concreto

Si se van a usar `Tres.Post.parameters` o `pool_flat_uniform` como base de una tasa: cotejar `Parameters`, `Ready`,
`Window` y `Conclusion` de `Tres` con las estructuras de la fuente a `b = 80`, que el autor declara no haber hecho.

## Cómo repetir

```
bash review/factory/enjambre-vm-2026-12-23/lean_suelto.sh <copia>/Tres.lean     # ~20 s en caliente
```

Cada mutante es un reemplazo de texto único (verifiqué una sola aparición) sobre una copia en `/tmp`:

```python
import sys   # python3 -I mut.py Tres.lean salida.lean 'texto viejo' 'texto nuevo'
s = open(sys.argv[1]).read(); a, b = sys.argv[3], sys.argv[4]
assert s.count(a) == 1
open(sys.argv[2], "w").write(s.replace(a, b))
```

ESTADO: PROBADO — `Tres.lean` recompila con los tres axiomas habituales, `target_tres` es el enunciado de la fuente, los enunciados dicen lo que afirma el informe 38 y seis mutaciones rompen la compilación; gate de un agente, sin cotejo de la cadena intermedia.
