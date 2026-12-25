# Informe · v3 completa y compilada · 25/12/2026

Objetivo `17442acd12fdf9d28e3755f5`. Encargo: `encargo-v3.md`. Autora: sesión `teorema-paper-A` (Opus 5.6), sin subagentes.

**Resultado.** `paper/v3/main.tex` es el manuscrito entero: la v2 con `v3_propuesta.tex` integrado. Compila (22 páginas) y el
PDF renderizado está limpio. Rehíce las pruebas nuevas paso por paso y no encontré un paso que falle. Es la lectura de un
solo agente, que además integró el texto: **no reemplaza el gate de varios agentes ni la lectura de una persona**.

## 1. Hallazgos

Gravedad: **A** = enunciado falso o contradictorio; **B** = impreciso, desactualizado o mal citado; **C** = notación o forma.

| # | Lugar | Grav. | Hallazgo | Qué se hizo |
|---|---|---|---|---|
| 1 | Resumen, §1, §6.2 | A | La v2 da el problema de Erdős–Fajtlowicz–Staton por abierto y habla de «any counterexample» | Se cita la prueba formal de Howe, Huffman, Kohlmeyer y Kruer: sin artículo conocido, sin tasa, y lo recompilado es un port público |
| 2 | §1.1 | A | La v2 dice que Krivelevich–Sudakov–Wormald prueban `F = Θ(n^{2/3})` | Corregido con su Teor. 1.1, leído: `≤ 2n^{2/3}`, y `≥ k` para todo `k = o(n^{2/3})` |
| 3 | §5 | A | «`F` falls from 16 to 14» a `n = 48` no coincide con los datos (17, 17, 16 y 14, 16, 14) | Son medias: 16,7 y 14,7 |
| 4 | Obs. 4.6 | B | «matching its upper bound at the same α»: esa cota superior no está probada en el paper | Dice que coincide con la cuenta de la Obs. 3.8, que tampoco es una prueba |
| 5 | Obs. 3.8 y 3.10 | B | Los lemas de Dyson–McKay citados como 2.1 y 2.2 son 2.2 y 2.3 en su v3 | Corregido contra su texto. La base de la calibración ahora está escrita |
| 6 | Def. 1.2 | B | «constante de Lipschitz» sin decir la norma; las pruebas usan `ℓ¹` | Norma explícita |
| 7 | §1.1 | B | La enumeración por grados aparecía como insumo de todo argumento del área | Acotado a las cotas superiores. Se nombran los dos resultados que usan las pruebas nuevas |
| 8 | Alcance del Teor. 1.4 | B | No decía que la constante elegida deja vacío el enunciado a tamaños accesibles | Escrito: `c < e^{-16}`, trivial para `n ≤ e^{32}`; no da cota inferior para `f(n)` |
| 9 | Prueba del Teor. 1.4 | B | «`M` is of order `y^{3/2}`»: una ventana buena sólo da cota inferior | «at least of order» |
| 10 | Apéndice A.1 | B | El acotamiento del factor de corrección no está dentro del Teor. 1.4 de Barvinok–Hartigan | Se cita el texto que lo sigue y su Teor. 7.1 |
| 11 | §1.1 | B | Faltaba Isaev–McKay 2025 (arXiv:2508.18731) | Citado como relacionado. El texto dice que no se comprobó si cubre un caso de la Prop. A.1 |
| 12 | §4 | C | `c₀`, `C₀` y `m` tenían dos significados al unir los textos | Ventana en `β`, constante del Lema 4.7 `C_*`, cantidad de ventanas `J`; aviso de letras reusadas en el apéndice |
| 13 | §3 | C | Una fórmula de la v2 se salía 81 pt del margen, y dos renglones del apéndice, 10 y 14 pt | Partidas. No queda ningún renglón fuera del margen |

**McKay–Wormald 1990: no hace falta.** Ninguna prueba lo usa. El conteo de grafos regulares sale de Barvinok–Hartigan,
leído. Sigue en la bibliografía sólo como antecedente.

## 2. Qué se rehízo de las pruebas nuevas

| Parte | Control | Resultado |
|---|---|---|
| Prop. 4.1 | Hipótesis del Teor. 1.4 de Barvinok–Hartigan, paridad de `ty`, cambio de medida, costo `y/2 + O(1)` contra `y log 2` | Cierra para todo `x`, `S` y `t` admisible |
| Prop. A.1 | Hipótesis (a)–(d) del Teor. 4.4 de Isaev–McKay, su Lema 4.9 y Obs. 4.5; dos picos, cola y caja | Cierra; error `(log y)^9/√y` |
| Lemas A.2–A.4 | Determinantes, corrección `Ξ`, inclinaciones, identidad de aristas comunes | Cierran, uniformes en `H` |
| Prop. 4.3 | Grados centrales, intermedios y extremos; orden de elección de `c₀`, `C₀`, `K₀` | Dependen sólo de `p₀`; el umbral `y₀`, también de `L` |
| Teor. 1.4 | Los cuatro rangos de `κ`, elección de `c`, independencia entre ventanas | Cierra con probabilidad `≥ 1 − e^{−c'n^{1/4}}` |
| §§2–3 de la v2 | Lemas y proposiciones, a mano; `2K_{r,r}` y `C₅`, numéricamente | Sin errores nuevos aparte de los de la tabla |
| §5 | Tabla, media 1,295, rango 1,08–1,65 y 108 certificados, contra los datos guardados | Coinciden |

## 3. Los catorce lugares

| # | Lugar | Estado |
|---|---|---|
| 1 | Resumen: sacar «conditionally…» y «requires no correlation hypothesis» | Hecho |
| 2 | Borrar «exact division of labour»; van *Priority* y *Scope* | Hecho |
| 3 | «What this paper contains», punto 3 | Hecho, con las ventanas disjuntas |
| 4 | Nota sobre las versiones | Hecho: «Note on versions 1 and 2» |
| 5 | Comienzo de la §4: `w = ωy^{-1/2}` y ventana buena | Hecho |
| 6 | Prop. 4.5 y Obs. 4.6 | Hecho; además, hallazgo 4 |
| 7 | Lemas 4.7–4.9 sin cambios | Sin cambios de contenido. En el 4.7, `C_0` pasa a `C_*`; en el 4.8, `C_1 ≥ 1` explícito y sin «unconditional» en el título |
| 8 | Obs. 4.10 | Reescrita |
| 9 | Obs. 4.11 | Hecho |
| 10 | §5: mención a las hipótesis | Quitada |
| 11 | §6.1–6.2 | Hecho: el orden no depende de la conjetura; la constante sí |
| 12 | Prueba formal de #82 | Mencionada, como pide el encargo |
| 13 | Título y resumen | Título sin cambios: no decía «conditionally». Resumen corregido. Los metadatos de arXiv son del envío |
| 14 | Bibliografía | BH13, Cha26 e IM18, más HHKK e IM25 |

Las macros `\vTwo…` ya no están: todas son referencias. La numeración de la v2 se conserva. `v3_propuesta.tex` no se tocó.

## 4. Compilación

- Tectonic 0.15.0 en un contenedor `alpine:3.22` con WSLC y 768 MB. El comando está en `paper/v3/LEEME.md`.
- Único aviso: un renglón flojo en la bibliografía.
- PDF: 22 páginas miradas una por una. En el texto extraído no hay `??`, `frac` ni `ceil` sueltos.
- Con el mismo contenedor compilé el paper A: `paper/retencion/main.pdf` (13 páginas) y `paper/unificado/main.pdf` (34).
  **Reemplazan a los PDF viejos.** Mismo control, limpio.

## 5. Lo que sigue abierto

1. Ninguna persona leyó las pruebas nuevas. El texto lo dice en el resumen, en la §1 y en los agradecimientos.
2. Falta el gate de varios agentes que el repo exige antes de publicar.
3. `c` y `y₀` no están calculadas. La constante `√(2e)` sigue siendo conjetura.
4. La 4.3 vale con `K₀`, no con `1+o(1)`. El refuerzo del informe 123 §4 no se incorporó: no tiene gate y el encargo pide
   el factor constante.
5. No se comprobó si Isaev–McKay 2025 cubre un caso de la Prop. A.1.
6. Cómo se presenta el trabajo de François Charroin lo decide Ariel. El texto reconoce la prioridad y no atribuye acuerdo.
7. **Para el paper unificado (no lo toqué):** la §11 dice que arXiv:2608.08169 llega a `n^{1/2−ε}` bajo dos hipótesis.
   Eso describe la v2; si sale la v3, hay que actualizarlo. Su bibliografía usa un título distinto del que lleva la v3.

## 6. Sin verificar

- La corrección de las pruebas de Charroin: el texto dice que no se pronuncia. Se leyeron sus enunciados.
- Las medias geométricas 0,962–0,992 de la Obs. 3.7 y la regeneración de la figura: vienen de la v2.
- Las frases de la v2 «checked by hand» y «every witness verified by hand»: son del autor y las conservé para lo que ya
  estaba en la v2.
- Barvinok–Hartigan e Isaev–McKay se usan como caja negra: leí los enunciados y sus hipótesis, no sus pruebas.

ARCHIVO: paper/v3/main.tex
ARCHIVO: paper/v3/main.pdf
ARCHIVO: paper/v3/figura_transicion.pdf
ARCHIVO: paper/v3/LEEME.md
ARCHIVO: paper/retencion/main.pdf
ARCHIVO: paper/unificado/main.pdf
ARCHIVO: review/2026-12-25/INFORME_v3.md
ARCHIVO: review/2026-12-25/INFORME_paperA.md
RESUMEN: La v3 está integrada, compilada y revisada en el PDF. Trece hallazgos corregidos, tres de ellos enunciados falsos o contradictorios de la v2. No hallé un paso fallido en las pruebas nuevas; es la lectura de un agente y ninguna persona las leyó.
ESTADO: COMPLETO
