# Informe · corrección del paper A y del unificado según el gate · 25/12/2026

Encargo: `encargo-correccion-paperA.md`. Gate: `GATE_paperA.md`. Autor de los cambios: un agente, Claude Opus 5.6.
**Revisada por Fable 5.2, el autor del gate: pasa** (`REVISION_correccion_paperA.md`). Sus arreglos 1 a 5 se aplicaron después (§12 de esa revisión).
La coordinadora leyó el diff (§7). Los dos `.tex` compilan y los `main.pdf` son los nuevos.

## 1. Cotejo del modelo: la v3 cubre el Teor. 4.1

| Punto | Paper A, §4.1 y Teor. 4.1 | v3, Def. 1.2 y Teor. 1.4 | Resultado |
|---|---|---|---|
| Tipos | i.i.d. uniformes en `[0,1]` | igual | coincide |
| Aristas | independientes, `W(x_i,x_j)` | igual | coincide |
| Valores | `[p_0, 1−p_0]`, sin rango para `p_0` | igual, `0 < p_0 < ½` | `p_0 = ½` obliga a `W` constante, y eso ya queda afuera |
| Lipschitz | «`L`-Lipschitz», cualquier constante, sin decir la norma | la **mínima**, con norma `ℓ₁` | toda `W` Lipschitz en una norma lo es en `ℓ₁`. La cita define `L` como en la v3 y el texto avisa la diferencia |
| `L > 0` | rango de `g_W ≥ ηL`, `η > 0` | `L > 0` | rango positivo implica `W` no constante, y entonces la mínima es `> 0` |

La v3 es más amplia: también cubre `½ + ¼cos 2π(x−y)`. No cubre `W` constante.
Observación: con `L = 0` la hipótesis del Teor. 4.1 se cumple de forma trivial. El teorema supone `L > 0` sin decirlo. No lo
agregué porque el gate no lo pide.

## 2. Hallazgos

Salvo donde se indica, el cambio es el mismo en los dos manuscritos.

| | Paper A | Unificado |
|---|---|---|
| H1 | Fuera los dos lemas supuestos, su remark, `d^*` y `p_k`. Entra `thm:quoted` (Teor. 4.5), citado | igual |
| H2 | Fuera la cota sin prueba. La remark 4.2 cita KSW sólo para `W ≡ ½` | igual, y además tres frases sobre `G_1` (§3) |
| H3 | Fuera el teorema, su esquema y la remark del exponente óptimo | igual |
| H4 | Remark 3.4: habla del ancho de grados en `G`; aclara con `H_r` que el perfil no fija el spread del inducido | igual |
| H5 | Prop. 3.2(a): `ρ(1−2β)s − O(√(m log m))` con `β < ½` fija; `ρs − o(s)` sólo si es lisa para toda `β` | igual |
| H6 | La frase medida pasa a una remark; la tabla dice «proved (sketch)» | la remark ya estaba; cambia la tabla |
| H7 | (i) la pendiente `2 − o(1)` pide `w → 0`; (ii) la variación se acota directo por `\|B\|·Lw`, sin `g_{W,B}`; (iii) «in particular» | igual |
| H8 | Sin cambio: el núcleo de AKS coincide con la p. 8 del PDF | igual |
| H9 | Ítem 3 de la introducción: «after replacing its grid of types by random types» | igual |
| H10 | McKay: Combin. Probab. Comput. 20 (2011), 413–433, comprobado en Crossref. Bloom: el acceso es anterior a la prueba de #82 y se cita por el enunciado | igual |
| H11 | Una oración sobre la uniformidad en la prueba del Lema 2.3. En §5, «subadditive» se reemplaza | igual |

El resumen, la introducción, la tabla, los trabajos relacionados y los problemas abiertos ya no derivan ninguna cota de `F` del
paso de banda. Junto a la cita, el texto dice los cuatro límites: sin publicar, pruebas escritas y revisadas por IA (un solo
agente por revisión, sin lectura humana), constante sin calcular y prioridad de Charroin. Entran `Cha26` y `Levy26`; sale `LW`.

## 3. Lo que conviene mirar en la revisión

1. **El gate se equivoca en un detalle de H11.** Dice que borrar un vértice cambia el spread en a lo sumo 1. Es falso: en la
   estrella, borrar el centro lo lleva de `m−2` a 0. Lo que vale es que **aumenta** a lo sumo 1, y eso puse.
2. **H2 alcanzaba más texto del unificado.** El resumen, la §7 y la Remark 7.8 daban por probado que `F(G_1)` es polinomial, con
   `G_1 = G(m,1−h)`, por KSW. Abrí KSW (arXiv:0808.2023): su Teor. 1.1 es sólo para `G(n,½)`. Ahora dice «we expect» y que no se
   prueba. El Teor. 7.3 no usa ese dato. «The class contains hosts whose `F` is polynomial» queda: vale con `G(m,½)`.
3. **H7 cambia el enunciado del Teor. 4.1** sólo en los puntos (i) y (iii) del gate.
4. H4: también cambié «fail» por «give no guarantee» en el ítem 2 de la introducción y al comienzo de §4.2.
5. H5: «slope is exactly 1» pasó a `1 + o(1)`, que es lo que da la cota.

## 4. Bloques que no se tocaban

Comparados por script contra `HEAD`, enunciado y prueba, en los dos manuscritos:

- `thm:explicit`, `thm:nostep`, `cor:retention` y `lem:sel`: **idénticos**.
- `lem:degseq`: enunciado idéntico; en la prueba, el único agregado es la oración de H11.

## 5. Controles

- Compilación con tectonic: salida 0 en los dos; 13 y 34 páginas. Queda un desborde de 1,5 pt en el unificado, que ya estaba.
- Referencias y citas rotas, `\bibitem` sin uso y etiquetas duplicadas: ninguna.
- Texto de los PDF: 0 `??`, 0 `frac`/`ceil`/`tfrac` sueltos. Leí ahí los pasajes cambiados de §3 y §4 y, por muestreo, el resto.
  Como imagen miré la p. 9 del paper A y la p. 5 del unificado.
- Búsqueda de `2/5`, `2/3`, `window`, `modulo`, `lem:window`, `thm:types` y `rem:tight`: lo que queda es de otros temas
  (`n^{2/3}` de KSW, `γ`, ventanas de densidad, congruencias).

## 6. No aplicado o sin verificar

- La remark de H6 en el unificado habla de «AKS-kernel hosts», pero `INFORME_paperA.md` dice que ese host usa el núcleo aditivo.
  No encontré en `seleccion_cuadratica.py` la medición que la respalda. No la toqué.
- `paper/PLAN_unificado_*.md` todavía nombra `m^{2/5−o(1)}`; son planes de agosto, ya marcados como superados.
- En `paper/README.md` cambié sólo las dos filas pedidas. La fila de `v3/` no menciona el gate del manuscrito integrado.
- No revisé las pruebas de la v3 ni el borrador de Charroin: se citan por lo que dice la v3.

ARCHIVO: paper/retencion/main.tex
ARCHIVO: paper/retencion/main.pdf
ARCHIVO: paper/unificado/main.tex
ARCHIVO: paper/unificado/main.pdf
ARCHIVO: paper/README.md
ARCHIVO: review/2026-12-25/INFORME_correccion_paperA.md
ESTADO: listo para revisar

## 7. Lectura de la coordinadora (Opus 5.6, 25/12)

**Sin objeciones.** Leí el diff entero de los dos manuscritos. No reemplaza la revisión de Fable: soy del mismo modelo que quien lo
corrigió.

- Con otro script: enunciados y pruebas de la parte negativa y de `lem:sel` iguales a los de antes, salvo la oración de H11.
- Referencias, citas y bibliografía sin huecos. PDF de 13 y 34 páginas, sin `??` ni `2/5`.
- De acuerdo con el autor en H11: borrar un vértice aumenta el spread a lo sumo en 1, y puede bajarlo mucho.
- Quedan para la revisión: que el Teor. 4.1 diga `L > 0`, y la medición sobre «AKS-kernel hosts» del unificado, sin respaldo.
