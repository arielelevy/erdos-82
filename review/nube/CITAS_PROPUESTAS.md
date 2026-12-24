# Citas que faltan en K, R y la v3 · propuesta, sin aplicar · 24/12/2026

Coordinadora (`claude-fable-5-2`). Sale de `ANTECEDENTES.md` (sesión de la nube, un agente, sin gate).
**No toqué `K_llt_una_copia.md`, `RAMA_R.md` ni `v3_propuesta.tex`.** Sin commitear.

## Qué se pudo confirmar

| Fuente | ¿La abrí? | Resultado |
|---|---|---|
| Isaev y McKay, *Asymptotic enumeration of graph factors by cumulant expansion*, arXiv:2508.18731 (v1, 26/8/2025) | Sí, la versión HTML, en parte | Título, autores y fecha coinciden. Supuestos 1.1 y Teor. 1.2 coinciden con lo que describe `ANTECEDENTES.md` §2.2 |
| Alon, Linial y Meshulam, *Additive bases of vector spaces over prime fields*, JCTA 57 (1991) 203–210 | **No** | La copia de la página de Alon es un escaneo sin texto y en esta PC no hay con qué leerlo. ScienceDirect y la ficha de la Universidad Hebrea rechazan la descarga |

**Isaev–McKay 2025, leído:** cuenta los subgrafos de `G` con sucesión de grados `d` (los `d`-factores) con error
relativo `O(n^{−p})` para todo `p`. Pide, entre otras cosas, `d_j ≤ g_j`, `|β_j − β_k| ≤ C`, expansión
`h(G) ≥ Λ^{−1}log² n` y `q(G) ≥ τ_Q·n` (lejos de bipartito, lo que da grado mínimo `Ω(n)`). Las probabilidades son
sólo de la forma `λ_jk = e^{β_j+β_k}/(1+e^{β_j+β_k})`. No leí el final del artículo ni la sección 6: no puedo afirmar
que no trate otras probabilidades.

**Alon–Linial–Meshulam, sin leer:** el enunciado de la Prop. 4.1 lo tengo sólo por `ANTECEDENTES.md`, que dice
haberlo leído en la página 209. Un resultado de búsqueda confirma el tema (la unión de `Ω(p log n)` bases de `Z_p^n`
es una base aditiva), no la proposición ni su cota `(p−1)n`.

## La deducción de `ANTECEDENTES.md` §3.1

La revisé paso por paso, **dando por buena la Prop. 4.1 tal como está citada**. Cierra:

1. La definición de tupla genérica de `RAMA_R.md` cuantifica sobre todo `λ ≠ 0` y todo `a ∈ F_p`. Eso es exactamente
   «todo funcional no nulo de `F_p^{k+1}` es no nulo en al menos `εl/2 − k` columnas `(v_y, 1)`». Con `λ = 0` el
   funcional es una constante no nula y vale en todas.
2. Un conjunto de columnas genera si ningún funcional no nulo se anula en todas. Sacar menos de `εl/2 − k` columnas
   conserva eso, así que se extraen `O(p log(pk))` bases disjuntas con `O(kp log(pk))` columnas.
3. La proposición, en dimensión `k+1`, da `T₀` con `Σ v_y = z`, `|T₀| ≡ t (mod p)` y `|T₀| ≤ (p−1)(k+1) ≤ t`.
4. Lo que falta, un múltiplo de `p`, se completa con grupos de `p` columnas iguales, que suman cero. Hay a lo sumo
   `2^k` columnas distintas, así que sobran grupos.

**La cota `(p−1)n` es necesaria.** Sin ella `|T₀|` podría llegar a `O(kp log(pk))`, que para `p` chico y `l` enorme
supera a `t = ⌈Ap²k ln p⌉`. Por eso el teorema principal del artículo, solo, no alcanza: hace falta la Prop. 4.1.

**Alcance.** Da la existencia de `T` para cada `z`, que es la conclusión del paso 2 de R. No da la proporción
`≥ (1/3)p^{−k}` de elecciones que sirven, que es lo que R prueba de más.

## Propuesta de cambios

### `review/2026-12-23/ramas_RV/RAMA_R.md`
Agregar a «Insumo citado» y decirlo en el paso 2:

> **Antecedente del paso 2.** La existencia de `T` para cada `z` se deduce de Alon, Linial y Meshulam (JCTA 57, 1991,
> Prop. 4.1) aplicada a las columnas `(v_y, 1)` en dimensión `k+1`. El paso 2 no es nuevo: lo que agrega esta nota es
> otra prueba, que además cuenta una proporción `≥ (1/3)p^{−k}` de elecciones.

**Condición:** antes de aplicarlo, alguien tiene que leer la Prop. 4.1 en la fuente.

### `review/2026-12-23/K_llt_una_copia.md`
Agregar, donde se cita Isaev–McKay 4.4:

> **Trabajo relacionado.** Isaev y McKay (arXiv:2508.18731, Teor. 1.2) enumeran los factores de un grafo denso, con
> buena expansión y lejos de bipartito, a precisión `O(n^{−p})`, cuando las probabilidades tienen la forma
> `e^{β_j+β_k}/(1+e^{β_j+β_k})`. Cubriría K1 en ese caso. K1 admite probabilidades arbitrarias en `[δ, 1−δ]`.

**Condición:** `ANTECEDENTES.md` dice que las hipótesis sobre `G = K_y − E_I` «parecen cumplirse (lectura, no cuenta
completa)». Mientras nadie haga esa cuenta, va como trabajo relacionado y no como «implica».

### `review/2026-12-23/v3_propuesta.tex`
- Una entrada de bibliografía para Isaev–McKay 2025 y una frase en la sección de trabajos relacionados, con el mismo
  texto y la misma condición.
- No hace falta citar a Alon–Linial–Meshulam: la v3 no usa la rama R.
- Del enjambre, frente 12 (un agente, sin gate): propone sacar una referencia de la l. 157 y dejar sólo `BH13`, que es
  lo que la prueba usa. Sin cotejar.
- Sigue pendiente la salvedad del resumen (l. 69–71): para la 4.3 se prueba `K₀`, no `1+o(1)`.

## Qué falta
1. Leer la Prop. 4.1 de Alon–Linial–Meshulam en la fuente. Hace falta un lector de PDF escaneado o que Ariel la abra.
2. La cuenta de que `K_y − E_I` con `κ ≤ y/32` cumple los Supuestos 1.1 de Isaev–McKay 2025.
3. Decisión de Ariel sobre aplicar los cambios: la v3 no se toca sin él.
