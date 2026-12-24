# Encargo 03 · Tasa: la recursión de `get_smalls`

**Pregunta.** `get_smalls` con `m = 3` repite la extracción con `α ← min(α/2, ξ/4)` y por eso `1/ξ` llega a `exp₃`.
¿Se pueden extraer los tres bloques con el mismo `α`, o con una recursión que cueste una sola exponencial?

**Leer.** `review/2026-12-23/L_tasa_umbrales.md` (filas 1 y 2 y «Dónde se puede recortar», punto 3), `L_contraste.md`
y `GATE_L.md`. En el Lean: `Part014` cerca de la línea 1930 (`get_smalls`), `Part015:113` (`pool_lemma`) y `Part015`
cerca de la línea 1720 (`extraction_of_ggmt`, con `1/ξ = 128·4^j`, `j ≍ D/α`).

**Decidir.**
1. Por qué la segunda y la tercera extracción necesitan un `α` que depende del `ξ` anterior: qué desigualdad lo pide.
2. Si esa dependencia se puede evitar (extracción simultánea, otro orden, otra medida de «chico») y a qué costo.
3. Qué altura de torre queda para `1/ξ` y para el umbral final en `n`.

**Criterio.** PROBADO si la extracción alternativa está escrita y encaja con `pool_lemma`; REFUTADO si la dependencia
es necesaria para el argumento, con la razón; PARCIAL en otro caso.

**Salida.** `review/enjambre/03_tasa_get_smalls.md`.
