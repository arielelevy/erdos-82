# Encargo 14 · Gate: el Lean de la extracción simultánea (frente 03)

**Plazo: 60 minutos.** Creá el informe a los 10 minutos y actualizalo. Segunda tanda del enjambre, 24/12.

**Tarea.** Revisión adversaria de `review/enjambre/_gate_lean/Flat03.lean` (582 líneas, de otro agente y de otro
modelo). El 24/12 compiló en esta VM con Lean 4.36.0 y `#print axioms` dio sólo `propext`, `Classical.choice` y
`Quot.sound` para `pool_explicit`, `xi_inv_le` y `target_flat`. Que compile no dice que pruebe lo que el informe
`review/enjambre/03_tasa_get_smalls.md` afirma. Eso es lo que decidís.

**Leer.** El archivo entero, línea por línea; el informe 03; y en `~/howe82/Conjectures/Erdos/P82/` las definiciones
que usa (`PoolLemma`, `Four`, `Family`, `Crossing`, `Conclusion`, `Context`, `Pairing.opRate`, `piece_dichotomy`,
`get_ordinary`, `conditional_limit`, `construct_sample`).

**Decidir.**
1. Si el archivo redefine, oculta o reabre algún nombre del proyecto (`namespace`, `open … hiding`, `local notation`,
   `instance` locales, `variable` implícitas, `set_option`) de modo que un enunciado signifique otra cosa.
2. Si `pool_lemma_flat` tiene exactamente el tipo `PoolLemma` del proyecto y si `target_flat` es el mismo enunciado
   que el teorema final de Howe. Comparalos desplegando las definiciones.
3. Si `xi H σ D` es de verdad una sola exponencial en `D/σ` **con `D` el mismo `D` que entrega `const_split`**, y de
   qué depende ese `D` (¿de `C`, `ρ`, `σ`, `M`? ¿puede esconder una torre?). Leé `const_split` y lo que invoca.
4. Si `four_at_once` usa alguna hipótesis que el camino viejo (`get_smalls`) no tenía, o un `∀ᶠ n` cuyo umbral
   dependa de algo más alto que `exp₁(D/σ)`. Listá cada `filter_upwards` y cada `eventually` del archivo con su
   condición.
5. Recompilalo vos: copiá el archivo a una carpeta tuya dentro de `review/enjambre/_gate14/` y corré
   `bash review/factory/enjambre-vm-2026-12-23/lean_suelto.sh <tu copia>`. Probá además una mutación: cambiá un
   exponente de `xi` y comprobá que deja de compilar (control de que la prueba no es vacía).

**Criterio.** Por punto: pasa, falla o no se pudo decidir. `ESTADO: PROBADO` si los cinco pasan; `ESTADO: REFUTADO`
con la línea que falla; `ESTADO: PARCIAL` si quedó algo sin leer, diciendo qué líneas.

**Salida.** `review/enjambre/14_gate_lean_extraccion_simultanea.md`.
