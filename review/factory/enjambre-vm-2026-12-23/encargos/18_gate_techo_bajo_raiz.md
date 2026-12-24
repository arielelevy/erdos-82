# Encargo 18 · Gate: la construcción con `F = o(√n)` y la nota N″ (frente 13)

**Plazo: 60 minutos.** Creá el informe a los 10 minutos y actualizalo. Segunda tanda del enjambre, 24/12.

**Tarea.** Revisión adversaria de `review/enjambre/13_techo_bajo_raiz_de_n.md` (de otro agente y de otro modelo).
El techo conocido de `F(n)` es `O(√n)`. Ese informe trata si se puede bajar de `√n` con una construcción, y qué lo
impide en la nota N del repo.

**Leer.** El informe 13 entero; `review/2026-12-23/N_solapamiento_lineal.md` (o el archivo de la nota N que haya en
esa carpeta) y lo que 13 cite de H, I y K. No abras ningún `GATE*.md`.

**Decidir.**
1. Qué afirma exactamente el informe: enunciados con todos sus cuantificadores, y con qué etiqueta cada uno.
2. Si la cota `|Σ_u η⁰_u| ≤ C` de N se usa como el informe dice y si en un bloque balanceado con `p_e` variables esa
   suma puede ser `Θ(√y)`. Rehacé la cuenta.
3. Si N″ (la variante que el informe propone) está bien planteada y si H, I y K usan los tipos fuera de la cota de
   oscilación, como el informe pide verificar.
4. Si la «construcción con `F = o(√n)`» existe o es una barrera para una familia de construcciones. No es lo mismo.
5. Los controles numéricos del informe: corré el script que trae pegado y decí qué comprueba y qué no.

**Criterio.** Por punto: pasa, falla o no se pudo decidir. `ESTADO: PROBADO` si los enunciados del punto 1 se
sostienen con sus etiquetas; `ESTADO: REFUTADO` con el primer paso que falla; `ESTADO: PARCIAL` en otro caso.

**Salida.** `review/enjambre/18_gate_techo_bajo_raiz.md`.
