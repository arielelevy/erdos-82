# Encargo 54 · Lean: de un umbral `N(C)` a una tasa para `F(n)`

**Plazo: 30 minutos; el proceso se corta solo a las 13:34 UTC.** Creá el informe a los 5 minutos y actualizalo cada tanto. Tandas 5 a 8 del enjambre, 24/12, objetivo `17442acd`. En `review/enjambre/` de tu carpeta están los informes que otros frentes ya habían entregado cuando arrancaste; puede faltar alguno.

**Para qué.** Pasar de «`F(n) ≥ C·log n` para todo `n ≥ exp₄(K·C⁵log⁶C)`» a
«`F(n) ≥ c·log n·(log₄ n)^{1/5}/(log₅ n)^{6/5}`» es hoy una cuenta en papel.

**Tarea.** En `review/enjambre/_gate54/Inversion.lean`, con Mathlib (podés importar `Part036` para usar
`Erdos82.F`), probá el lema abstracto: si `f : ℕ → ℝ` cumple `∀ C ≥ C₀, ∀ n ≥ exp₄(K·C⁵·(log C)⁶), f n ≥ C·log n`,
entonces existen `c > 0` y `n₀` con `f n ≥ c·log n·(log₄ n)^{1/5}/(log₅ n)^{6/5}` para `n ≥ n₀`. Si el exponente o
la potencia del logaritmo que sale no es ésa, decí cuál sale: ése es el hallazgo. Compilá con `bash review/factory/enjambre-vm-2026-12-23/lean_suelto.sh <archivo>`.

**Criterio.** `ESTADO: PROBADO` si el archivo compila con los tres axiomas habituales y el enunciado dice lo pedido; `ESTADO: REFUTADO` si el enunciado es falso, con el motivo; `ESTADO: PARCIAL` en otro caso, con el error de Lean o el paso que falta.

**Salida.** `review/enjambre/54_lean_inversion_umbral_a_tasa.md`.
