# Revisión de la corrección del paper A y del unificado · commit `e124bae` · 25/12/2026

**Quién:** un agente, Claude Fable 5.2 (el modelo que hizo `GATE_paperA.md`), solo, sin subagentes. La corrección es de
Opus 5.6. **No es un gate nuevo del paper:** se revisó el diff contra el gate. No se tocó ningún `.tex`.

**Orden de lectura:** encargo, gate, diff de los dos manuscritos, `paper/v3/main.tex` (Def. 1.2, Teor. 1.4, «Priority»,
«Scope», prueba del teorema), el texto actual de los dos `.tex` alrededor de cada cambio, y **al final**
`INFORME_correccion_paperA.md`. Las secciones 1 a 7 se decidieron antes de abrir ese informe; la 8 es el cotejo.

## 1. Veredicto

**PASA, con seis arreglos menores de redacción propuestos (§9). Ninguno es matemático de fondo y ninguno bloquea.**

- Los 11 hallazgos del gate están resueltos. Tres quedan «resueltos en parte» por residuos de redacción: H4 (una frase
  del unificado), H6 (la remark de la medición, en los dos) y H7 (el teorema no dice `L > 0`).
- **El arreglo no introduce ningún error matemático nuevo.** Rehíce las cuentas de la Prop. 3.2(a), la Remark 3.4 y el
  Teor. 4.1: salen.
- La cita `thm:quoted` reproduce el `thm:main` de la v3 con todas sus hipótesis, cubre los hosts del Teor. 4.1 y dice
  sus límites y la prioridad de Charroin sin afirmar de más.
- No queda ninguna cota de `F` que dependa de lo que se sacó.
- **H11: tiene razón el autor.** El gate lo escribió mal.

## 2. H1 a H11, por manuscrito

| | Paper A (`retencion`) | Unificado | Nota |
|---|---|---|---|
| **H1** (Lema 4.5 falso) | **Resuelto** | **Resuelto** | Salen `lem:window`, `lem:windowlower`, `rem:lwstatus`, `d^*`, `p_k`. Sin referencias colgadas (búsqueda de las etiquetas: 0). |
| **H2** (`m^{2/3}` sin prueba) | **Resuelto** | **Resuelto** | La frase salió con el teorema. La remark tras el Teor. 4.1 cita KSW Teor. 1.1 sólo para `W ≡ ½` y dice que no cubre los otros núcleos. En el unificado, además, las tres frases de `G_1` (§6). |
| **H3** (segundo momento) | **Resuelto** | **Resuelto** | Sin objeto: salieron `thm:types`, su esquema y `rem:tight`. La fila de la tabla dice «quoted; unpublished». |
| **H4** («does halve the spread») | **Resuelto** | **Resuelto en parte** | La remark habla del ancho de grados en `G` y usa `H_r` bien (§5.2). En el unificado queda «degree-rank bands **fail** on two-atom profiles» en la lista de callejones (l. 1493). |
| **H5** (Prop. 3.2(a)) | **Resuelto** | **Resuelto** | Cuenta rehecha en §5.1. |
| **H6** (frase medida; «proved») | **Resuelto en parte** | **Resuelto en parte** | La tabla dice «proved (sketch)» y la medición está fuera de la proposición. Pero la remark atribuye mal la medición en los dos (§7.2). |
| **H7** (Teor. 4.1) | **Resuelto en parte** | **Resuelto en parte** | (i), (ii) y (iii) aplicados y correctos (§5.3). Falta `L > 0` (§7.1). «Slope 2» sin `w → 0` sigue en títulos y, en el unificado, en resumen, tesis y discusión (l. 57, 212, 1823): es abreviatura, menor. |
| **H8** (citas sin cotejar) | Sin cambio | Sin cambio | No pedía cambio de texto. Sigue igual: no entran en ninguna prueba. |
| **H9** (grilla de AKS) | **Resuelto** | **Resuelto** | Ítem 3 de la introducción. |
| **H10** (Bloom, McKay) | **Resuelto** | **Resuelto** | La referencia de revista de McKay no la repetí (§10). |
| **H11** (uniformidad; «subadditive») | **Resuelto** | **Resuelto** | La oración de uniformidad se declara como lectura, que es lo correcto. «Increases by at most 1» es lo que vale (§5.4). |

## 3. La cita del Teorema 1.4 de la v3 (`thm:quoted`)

**El enunciado es el de `thm:main`, completo.** Cotejado palabra por palabra con `paper/v3/main.tex` l. 105–110 y 143–149:

| Elemento | v3 | `thm:quoted` |
|---|---|---|
| `W` | simétrica, Lipschitz, valores en `[p_0, 1−p_0]`, `0 < p_0 < ½` | igual |
| `L` | la **mínima** constante con `|W(x,y)−W(x',y')| ≤ L(|x−x'|+|y−y'|)` | igual |
| Hipótesis | `L > 0` | igual |
| Modelo | tipos i.i.d. uniformes en `[0,1]`, aristas independientes | igual |
| Constantes | `c, c' > 0` que dependen sólo de `p_0` y `L` | igual |
| Conclusión | para `n` grande, `P(F ≥ c√n) ≥ 1 − e^{−c'n^{1/4}}` | igual, con `m` |
| Número | 1.4 (contador único por sección: 1.1 DM, 1.2 definición, 1.3 conjetura, 1.4) | «Theorem 1.4» |

**Cubre los hosts del Teor. 4.1.** El modelo de §4.1 es el mismo. Rango de `g_W ≥ ηL > 0` obliga a `W` no constante, y
entonces la mínima constante es positiva. La frase «(where `L` may be any Lipschitz constant)» avisa bien la diferencia.
También es cierto que cubre `½ + ¼cos 2π(x−y)` y que no cubre `W` constante.

**Los límites están dichos:** sin publicar; la v2 pública da `n^{1/2−ε}` bajo dos hipótesis; pruebas escritas y revisadas
sólo por IA, un agente por revisión, sin lectura humana; `c` sin calcular y cota trivial para `m ≤ e^{32}` (la v3 dice
`c < e^{−16}`: coincide); prioridad de Charroin con el mismo texto que la v3 («announces», no «proves»). La entrada
`Cha26` es la de la v3. El título de `Levy26` es el de la v2 pública y el de la v3. **No afirma de más.**

Dos precisiones menores, propuestas:

- En el resumen de los dos, «a lower bound `F ≥ c√m` on the same family» no dice «with high probability».
- La v3 aclara que el teorema no da ninguna cota de `f(n)`, porque trata un modelo aleatorio por vez. En un paper cuyo
  tema es `f(n)` conviene repetirlo en el párrafo de límites.

## 4. ¿Queda algo que dependa de lo que se sacó?

**No.** Busqué en los dos `.tex`: `lem:window`, `thm:types`, `rem:tight`, `rem:lwstatus`, `LW`, `2/5`, `Rogozin`,
`warm-up`, `engine`, `program`, `modulo`, `second-moment`. Cero apariciones (el único `modulo` es de congruencias).

- **Resumen, introducción y tabla:** dicen que la contracción no da cota de `F` y que la cota es citada.
- **Discusión y trabajos relacionados:** KSW queda sólo para `G(n,½)`. En el unificado, el párrafo «Two remarks on our own
  earlier work» ya no compara con `thm:types`.
- **Problemas abiertos:** salieron los dos lemas y el análogo del Teor. 5.1 de KSW.
- «No other statement of this paper depends on Theorem 4.5»: cierto. Las cuatro referencias a `thm:quoted` (cinco en el
  unificado) son descriptivas.
- **PDF:** extraje el texto de los dos `main.pdf` (13 y 34 páginas, del 25/12 08:43). Sin `??`, sin `frac`/`ceil`
  sueltos, sin `2/5`; el teorema citado sale como 4.5 y sus referencias resuelven.

Lo que queda son los residuos de redacción de la tabla de §2 (H4, H7), no dependencias.

## 5. Enunciados que cambiaron: cuentas rehechas

### 5.1 Prop. 3.2(a) · correcto

Con perfil `β`-liso y `β < ½` fija, los intervalos de grado `[δ, δ+βs]` y `[Δ−βs, Δ]` tienen `βm(1+o(1))` vértices cada
uno. Un `S` uniforme de tamaño `ρm` toca los dos con probabilidad `1 − e^{−Ω(m)}`. Para `u ∈ S`, `deg_S(u)` es
hipergeométrica de media `ρ·deg(u) + O(1)`, y con cota de unión `deg_S(u) = ρ·deg(u) ± O(√(m log m))`. Entonces

`spr(G[S]) ≥ ρ(Δ−βs) − ρ(δ+βs) − O(√(m log m)) = ρ(1−2β)s − O(√(m log m))`.

Si vale para toda `β` fija, un argumento diagonal da `ρs − o(s)`. Con la cota superior, `θ = ρ(1+o(1))` y la pendiente
`log(1/θ)/log(1/ρ)` es `1 + o(1)`: «exactly 1» decía de más y está bien cambiado.

Observación que ya estaba y no es del diff: la definición de `β`-liso dice «every interval of length `βs`» sin pedir que
esté dentro de `[δ, Δ]`.

### 5.2 Remark 3.4 · correcto

- Banda de masa `> ½` sobre dos átomos de `m/2`: contiene los dos en proporción lineal; ancho de grados en `G` igual a `s`.
- Masa `½`: puede ser un átomo; ancho 0; retención `½`.
- `H_r`: `V_1 ∪ V_4` tiene grado `r` y `V_2 ∪ V_3` grado `3r−1`, dos átomos de `2r`. `V_2 ∪ V_3` es una clique (spread 0).
  `V_1` sólo ve a `V_2` y `V_4` sólo a `V_3`, así que `V_1 ∪ V_4` es independiente (spread 0). La frase es cierta.

Mejora opcional: la remark abre con «gives no guarantee» sobre el paso, pero su argumento habla sólo de grados en `G`.
El propio `H_r` da el testigo: por el Teor. 2.2(a), todo `S` con `|S| > 2r` tiene spread `≥ (|S|−2)/2`. Una banda de masa
`β > ½` tiene entonces `θ ≥ (2βr−1)/(2r−1) → β`, pendiente a lo sumo `1 + o(1)`. Una oración lo cierra.

### 5.3 Teor. 4.1 · correcto, salvo `L > 0`

- `E[deg_B(v)] = Σ_{u∈B} W(x_v,x_u) + O(1)`: el término `u = v` vale a lo sumo 1.
- Cada sumando cambia `≤ L·w` al mover `x_v` en la banda: la suma varía `≤ |B|·Lw`. Ya no hace falta `g_{W,B}`.
- `|B|·Lw = Lmw²(1+o(1))`, y `√(wm log m) = o(mw²)` sii `w ≫ ((log m)/m)^{1/3}`, que la hipótesis `w ≫ ((log m)/m)^{1/4}`
  implica.
- `θ ≤ w²/η·(1+o(1))` y `ρ = w(1+o(1))`: pendiente `≥ 2 − log(1/η)/log(1/w) − o(1)`, que es `2 − o(1)` sii `w → 0`.
- «In particular, `spr(G) = Θ_η(Lm)`»: la inferior es `ηLm(1−o(1))`; la superior, `Lm(1+o(1))` porque el rango de `g_W`
  es `≤ L`. Es consecuencia, no equivalencia. Usa `L > 0`.

### 5.4 Fila de la tabla y §5

«slope `2−o(1)` as `w → 0`» y «proved (sketch)»: de acuerdo con los enunciados.

## 6. H11: decide a favor del autor

Al borrar `v`, cada grado restante baja 0 o 1. El máximo nuevo es `≤ Δ` y el mínimo nuevo es `≥ δ − 1`: el spread
**aumenta a lo sumo 1**. Puede bajar mucho: en `K_{1,n}` el spread es `n−1` y sin el centro es 0. **El gate dijo «cambia
en a lo sumo 1», que es falso.** El texto nuevo, «increases by at most `1` when a vertex is deleted», es correcto.

## 7. Las tres frases del unificado sobre `G_1`

`G_1 = G(m, 1−h)` es homogéneo, de densidad constante distinta de `½` (l. 1098, 1154).

- **Es correcto pasarlas a «we expect».** El Teor. 1.1 de KSW se enuncia para `G(n,½)`. `thm:quoted` tampoco lo cubre:
  `W` constante tiene `L = 0`. No hay en el paper prueba de que `F(G_1)` sea polinomial.
- **Ningún enunciado lo usaba.** La prueba de `thm:m4false` (l. 1153–1182) usa sólo que `G_1` es `C`-Ramsey y la cuenta de
  `Σf_W³`. `rem:meta` lo usa como comparación («a sharper barrier than one built on `G_1`»), no como paso.
  `prop:fdens` no nombra a `G_1`.
- **Queda afirmado, y es cierto:** «the class contains hosts whose `F` is polynomial» (l. 221 y 1826). Vale por `G(m,½)`,
  que es `C`-Ramsey a.a.s. para `C > 2` y tiene `F = m^{2/3+o(1)}` por KSW. Conviene decirlo, porque el lector lo va a
  leer como dicho de `G_1`: agregar «(for instance `G(m,½)`, by \cite{KSW})» en l. 221.

## 8. Los dos puntos sin aplicar

### 8.1 Que el Teor. 4.1 diga `L > 0` · aplicar

Con `L = 0` la hipótesis «rango de `g_W ≥ ηL`» se cumple sola, `W` es constante y la conclusión es falsa (la remark
siguiente dice `θ ≈ √w` para esos hosts). La prueba divide por `L`. No es un contraejemplo serio, porque nadie lee
«`L`-Lipschitz» con `L = 0`, pero cuesta una palabra. **Propuesta**, en la primera oración de §4.1 de los dos:
«symmetric and `L`-Lipschitz for some `L > 0`, in the sense that `|W(x,y) − W(x',y')| ≤ L(|x−x'| + |y−y'|)`». De paso fija
la norma, que hoy no está dicha, y la deja igual a la de la cita.

### 8.2 La medición sobre «AKS-kernel hosts at `m = 1024`» · reescribir en los dos

**El respaldo existe, pero no donde se buscó, y el rótulo está mal.**

- La medición está en `documentos/retencion_paso_2026-08-20.md` §3 (l. 42–52), a `m = 1024`:

  | host | `corr(deg, asort)` | pendiente `β` | `β/s` |
  |---|---|---|---|
  | `gnp` | −0,053 | −0,85 | −0,008 |
  | `aks` | −0,129 | −2,03 | −0,006 |

- **No encontré el script que la produjo.** No está en `paper/*/ancillary/` (`seleccion_cuadratica.py` mide la banda y
  el borrado, no esto). Busqué `assortativ`, `asortativ` y `D_u` en `codigo/` y en los dos `ancillary/`: nada que
  combine ese estadístico con esos hosts. Es un número de una nota, de agosto, sin artefacto.
- **El host `aks` del repo no tiene el núcleo de AKS.** En `seleccion_cuadratica.py` (l. 20–24) es
  `(p_i + p_j)/2` con `p_i = ¼ + i/(2m)`: los parámetros de AKS con núcleo **aditivo**. La nota de agosto lo dice
  («su construcción `p_i + p_j`») y la Tabla 3 del paper ya lo aclara. Que la medición usó ese generador es inferencia
  mía por el nombre y por esa frase, no un dato verificado.
- **El paper A tampoco está bien:** dice «on the hosts of Section 5». Los hosts de `m = 1024` de §5 son el aditivo y la
  escalera de 12 tipos; lo medido fue `G(m,½)` y el aditivo.
- «Across-vertex variation … negligible» no describe lo medido. Lo medido es la pendiente de la regresión del
  funcional contra el grado, relativa al spread.

**Propuesta, la misma oración en los dos:** «On `G(m,½)` and on the additive-kernel host of Table~\ref{tab:band}, at
`m = 1024` and on one graph each, the regression slope of the functional in (b) on the degree, divided by the spread,
was measured below `0.01` in absolute value; the measurement is not among the ancillary files, and it is evidence, not
part of the proposition.» **Alternativa más corta: borrar la remark.** Ningún enunciado la usa. Si no aparece el
script, prefiero borrarla: es un número sin artefacto en un paper que dice que todo lo medido se puede rehacer.

## 9. Arreglos propuestos, en orden

1. `L > 0` y la norma en §4.1 (§8.1). Los dos.
2. La remark de la medición: reescribir o borrar (§8.2). Los dos.
3. Unificado l. 1493: «fail» → «give no guarantee» (H4).
4. Unificado l. 221: «(for instance `G(m,½)`, by \cite{KSW})» (§7).
5. Resumen de los dos: «with high probability»; y en el párrafo de límites, que la cota no dice nada de `f(n)` (§3).
6. Opcional: la oración de `H_r` en la Remark 3.4 (§5.2); «slope 2» → «slope `2 − o(1)`» en el resumen, la tesis y la
   discusión del unificado.

## 10. Cotejo con `INFORME_correccion_paperA.md` (leído al final)

- **Coincidimos** en la tabla del modelo, en H11, en que `thm:m4false` no usa `F(G_1)`, y en que «hosts whose `F` is
  polynomial» vale por `G(m,½)`.
- El autor ya había visto lo de `L > 0` y no lo aplicó porque el gate no lo pedía. Coincido con la coordinadora en
  aplicarlo.
- Sobre la medición, el autor buscó en `seleccion_cuadratica.py` y no la halló. **Agrego:** la tabla está en la nota del
  20/08; el rótulo «AKS-kernel» es el error que `INFORME_paperA.md` (l. 140) ya había corregido en la figura y que
  sobrevivió en esta remark; y la versión del paper A también es inexacta.
- **No estaban en el informe del autor:** el residuo «fail» de l. 1493 del unificado; «with high probability» en el
  resumen; la aclaración sobre `f(n)`.
- El autor dice que comprobó en Crossref la referencia de McKay y que abrió KSW. No lo repetí.

## 11. Qué no verifiqué

- **No compilé** (regla del encargo). Los `main.log` de las dos carpetas son de agosto y no sirven de evidencia; me
  apoyo en el texto extraído de los PDF del 25/12. No miré páginas como imagen.
- Las **pruebas** de la v3 y el borrador de Charroin: sólo cotejé enunciados contra `paper/v3/main.tex`. No abrí el
  repositorio de Charroin; lo que el paper dice de él es lo que dice la v3.
- KSW Teor. 1.1 (alcance `G(n,½)`), la referencia de revista de McKay y el resto de H8: sin cotejar por mí.
- Que `F(G(m,q))` sea polinomial para `q ≠ ½` constante: no lo busqué en la literatura. El texto dice «we expect».
- La parte negativa (§2) y `lem:sel`: no las rehíce; el diff sólo les agrega la oración de H11, y eso sí lo leí.
- Del unificado, fuera de los pasajes del diff y de los que nombran `G_1`, `Levy26` o «polynomial»: no se leyó.
- El script de la medición de asortatividad: no lo encontré; puede existir con otro nombre o fuera del repo.
- `paper/README.md`, `AGENTS.md`, `MAPA.md` y `review/README.md`, que el commit también tocó: fuera del encargo.

## 12. Nota de la coordinadora (Opus 5.6, 25/12)

Sobre el script de §8.2: `documentos/retencion_paso_2026-08-20.md` l. 242 dice «sesión 20/08, 15 líneas numpy». No se guardó en el
repo, así que el número no se puede rehacer con lo que hay. Eso inclina a **borrar** la remark en los dos manuscritos.

**Aplicado el 25/12, con el OK de Ariel:** los arreglos 1 a 5 de §9. En el 2 se borró la remark. El 6, opcional, no se aplicó. Los puso la
coordinadora y nadie más los revisó. Los dos PDF están recompilados (13 y 34 páginas), sin `??` ni referencias rotas. La línea ESTADO de
abajo es la de la revisión, anterior a estos cambios.

ESTADO: PASA CON ARREGLOS MENORES. Los 11 hallazgos del gate están resueltos en los dos manuscritos (H4, H6 y H7 en
parte, por redacción); el arreglo no introduce errores matemáticos; `thm:quoted` reproduce el Teor. 1.4 de la v3 con sus
hipótesis, límites y la prioridad de Charroin; nada depende ya de lo que se sacó. H11: tiene razón el autor. Quedan seis
arreglos de redacción propuestos (§9), los dos primeros recomendados: `L > 0` en §4.1 y reescribir o borrar la remark de
la medición a `m = 1024`, cuyo host no tiene el núcleo de AKS y cuyo script no apareció. Revisión de un agente; no
reemplaza el gate de varios agentes.
