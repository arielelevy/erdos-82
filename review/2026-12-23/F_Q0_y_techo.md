# F · `F(R − v)` y la distancia al techo `O(√n)`

23/12/2026. Autor: teorema-A (`claude-opus-5-6`). **Estado: Q₀ PROBADO en Lean, con gate de un agente (`GATE_coordinadora.md`): pasa; la
brecha con el techo sigue ABIERTA.**

## Q₀ queda probada
**Enunciado.** Para todo `C > 0` existe `N` tal que, para todo `n ≥ N`, todo grafo `R` de `n+1` vértices (en
particular, todo regular) y **todo** vértice `v`, hay un inducido regular que evita `v` y tiene al menos `C log n`
vértices.

**Prueba.** Se aplica el teorema a `R − v`, que tiene `n` vértices. Un inducido regular de `R − v` lo es de `R`.
Está formalizado en `Q0.lean`: compila contra la prueba recompilada, pasa `leanchecker` y usa sólo los tres axiomas
estándar.

Con `q(m) = min_{R,v} F(R − v)`, sobre los regulares `R` de orden `m`, resulta `q(m)/log m → ∞`.

## Qué pasa con el filtro Q₀ ⇒ #82
Los dos enunciados son ahora verdaderos, así que la implicación vale trivialmente y **el filtro queda sin objeto**. No
es una prueba de la transferencia de colas (TR): el argumento no pasa por ella.

## Distancia al techo

| Cantidad | Inferior | Superior |
|---|---|---|
| `F(n)` | `ω(log n)`, sin tasa | `O(√n)` (Dyson–McKay) |
| `q(m)` general | `ω(log m)`, sin tasa | `m^{2/3+o(1)}`, condicionada al Teorema A del repo |
| `q`, SRG | `(m−1)/2` | |
| `q`, arco-transitivos | `(√(4m−3) − 1)/2` | |
| `q`, Cayley abeliano de orden compuesto | `√m` | |

- La prueba **no** da una potencia de `n`. Aun la lectura tentativa del informe E queda en `log n` por un factor
  triplemente logarítmico.
- Las cotas estructurales de las tres últimas filas son mucho mejores que las del teorema general en sus clases y
  siguen siendo útiles.
- El censo (`q(13) = q(14) = 5`; `p = 19`: `8 < 9`) no cambia.

**Pregunta que queda:** ¿existe `c > 0` con `F(n) ≥ n^c`? Nada de lo leído la decide.
