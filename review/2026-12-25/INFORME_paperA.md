# Informe · paper A reescrito alrededor del resultado negativo · 25/12/2026

Encargo: `review/2026-12-25/encargo-paperA.md` (opción A de `PROPUESTA_cambio_paperA.md`).
Objetivo de Lienzo `17442acd12fdf9d28e3755f5`.

**Estado: los cuatro puntos están entregados. Los dos `.tex` compilan** (25/12, tectonic en contenedor; comando en
`paper/v3/LEEME.md`) y los `main.pdf` son los nuevos: 13 páginas en `retencion/` y 34 en `unificado/`. Se miró cada página:
sin `??` ni escapes sueltos; un renglón del unificado se pasa 1,5 pt. Nada de esto tuvo gate multiagente. No enviar todavía.

## 1. Qué afirma ahora cada paper

La §2 de los dos papers es la misma, letra por letra desde la definición del paso.

| enunciado | contenido | estado |
|---|---|---|
| `thm:explicit` | `H_r(K_1)`: todo inducido de spread ≤ t tiene ≤ max(2r, 2t+2) vértices; ningún paso con ρ > ½ y θ < ρ; `H_2`, de 8 vértices, para θ = ½ | probado, elemental |
| `lem:degseq` | probabilidad de una secuencia de grados a distancia O(1) de k/2 | probado dado McKay 2011, Thm 3 |
| `thm:nostep` | ningún par (ρ,θ) de (0,1)² es un paso uniforme; testigo aleatorio de spread 2 | probado dado McKay 2011, Thm 3; `m_0` no es explícito |
| `cor:retention` | el ínfimo de la retención de una mitad es 0 | corolario de `thm:nostep` |
| `rem:variants` | variantes que caen igual; la de spread > n^β con θ < ρ ≤ ½ queda sin decidir | probado / abierto |
| `rem:reduction` | la reducción bifase: implicación válida, hipótesis (i) falsa, no da ninguna cota | observación |
| `prob:Q` | grafos de spread ≤ 1 | abierto |
| `thm:band` | paso por banda de tipos, pendiente 2 | sin cambio de estado: probado |
| `thm:types` | `F ≥ m^{2/5−o(1)}` w.h.p. en grafos de tipos | sin cambio de estado: condicional a dos lemas de ventana |
| §5.1 (retención) | valores 0,700–0,775 hallados por la búsqueda | medido; cotas superiores, lejos del mínimo |

Ninguna etiqueta subió respecto de `REVISION_paperA_hipotesis_i.md`. Rehíce a mano las pruebas de los tres primeros
enunciados y no encontré un paso que falle. Es la relectura de quien escribió el texto: no cuenta como gate.

## 2. Tabla de cambios

«Línea vieja» es la de `HEAD` (`56a2780`); «línea nueva», la del archivo en disco. Son aproximadas al párrafo.

### 2.1 `paper/retencion/main.tex`

| línea vieja | qué decía | línea nueva | qué dice |
|---|---|---|---|
| 1–6, 30, 32 | título sobre la reducción por contracción; fecha de agosto | 1–33 | «There is no uniform contraction step for the degree spread…»; 25/12/2026; aviso SIN COMPILAR |
| 43–67 | resumen: reducción bifase, techo, retención ≥ 0,70 | 39–63 | resumen: no hay paso uniforme, testigos, y lo positivo con su alcance |
| 88–109 | contribuciones 1 y 2: reducción y techo condicional | 86–103 | una sola contribución: `thm:explicit` y `thm:nostep` |
| contrib. «types» | la conjetura vale para toda construcción extremal conocida | 110–122 | contiene, a parámetros fijos, las de AKS y Dyson–McKay |
| 130–147 | evidencia adversarial; (P) y (Q) suficientes | 126–137 | «A certified search, and what it missed»; sólo (Q) sigue abierto |
| `tab:status` | `thm:reduction`, `cor:weak`, `thm:ceiling`, (P) | 139–161 | `thm:explicit`, `thm:nostep`, `rem:reduction`, (Q) |
| 172–290 | §2: `thm:reduction`, `rem:uniform`, `cor:weak`, `thm:ceiling` y tabla, (P), (Q) | 163–367 | §2 nueva (tabla de §1 de este informe) |
| §3, `rem:rankband` y discrepancia | «umbral del Problema (P)»; «el contenido de (P) es de segundo orden» | 417–434 | pendiente 1; ninguna regla sirve para todo grafo |
| §4.1 | núcleo de AKS descrito como aditivo | 444–455 | multiplicativo `p(x)p(y)`; cotejado con los PDF de AKS y Dyson–McKay |
| §4.2 | la retención ¾ explica la meseta adversarial | 498–510 | es la cuenta de ese host; no es una cota general |
| §5.1 | tabla con `(⌈3m/4⌉−1)/m`, figura, `r* = ¾`, `r* ≥ 0,70` | 625–655 | fila de `H_{m/4}` con 0,500 en los siete órdenes; la búsqueda no lo encontró; sin control de poder |
| §5, límites y γ | la serie apoya `r* = ¾`; γ alimenta la reducción | 692–711 | no da cota inferior; no se concluye nada sobre γ |
| §6 | pendiente `< 4·10⁻⁴` del Thm 1.2 de AKS; (P) «va más allá» | 713–746 | comparación con Thm 1.2 y Prop. 1.5 de AKS; sin reclamo de prioridad |
| §7 y §8 | umbral, techo, puente para (P) y (Q) | 748–780 | dónde falla la contracción; aviso sobre el poder de la búsqueda; (Q) |
| bibliografía | — | 805 | entra `McK` (arXiv:1002.3018) |

Dos correcciones pasan de lo que pedía la lista: el núcleo de AKS en §4.1 y la cantidad de semillas en §5.1 (tres
hasta m = 36; una, con dos presupuestos, en 40 y 44, como dice el listado auxiliar).

### 2.2 `paper/unificado/main.tex`

| línea vieja | qué decía | línea nueva | qué dice |
|---|---|---|---|
| 1–3, 30–32 | «A contraction reduction, and second-order obstructions…» | 1–36 | «Contraction of the degree spread, and second-order obstructions…»; aviso SIN COMPILAR |
| 44–65, 94–97 | resumen: reducción, localización exacta, retención ≥ 0,70, dos enunciados limpios | 41–93 | no hay paso uniforme; la búsqueda no vio los grafos explícitos |
| 125–141 | contribuciones 1 y 2: reducción y techo | 121–135 | una contribución: no hay paso uniforme |
| 162–170 | evidencia adversarial certificada | 157–162 | «A certified search, and what it missed» |
| 196–204 | (P) y (Q) suficientes; localización débil | 188–191 | la falta de paso no dice nada contra la conjetura; (Q) abierto |
| 218–223 | «la anticoncentración que la contracción necesita» | 207–210 | control conjunto de los grados inducidos |
| 238–239, 255–256 | filas `thm:reduction`, `cor:weak`, `thm:ceiling`, (P) | 225–227, 243–244 | filas nuevas, iguales a las de retención |
| 268–387 | §2 vieja, idéntica a la de retención | 256–460 | §2 nueva, idéntica a la de retención |
| 447–456 | umbral de (P); «el contenido de (P)…» | 515–532 | igual que en retención |
| 537–539 | ¾ detrás de la meseta | 613–616 | cuenta de ese host |
| 650–664 | «dos enunciados»; (P) pide una selección que contraiga | 725–742 | el marco Ramsey no presupone un paso uniforme |
| 1285–1290 | lo establecido es «sobre el Problema (P)» | 1362–1367 | sobre el control conjunto de grados inducidos |
| 1539 (comentario) | pedido de VM para extender la serie de retención | 1615–1618 | marcado sin objeto |
| 1551–1602 | tabla, figura y `r* = ¾` | 1627–1656 | igual que en retención |
| 1644–1671 | `r* = ¾` en seis de siete órdenes; γ alimenta la reducción | 1698–1719 | igual que en retención |
| 1679–1702 | pendiente `< 4·10⁻⁴`; ataque a (P) y (Q) | 1721–1750 | Thm 1.2 y Prop. 1.5 de AKS; sin prioridad; sólo (Q) |
| 1718–1723 | «lo que da el esquema de contracción» | 1767–1770 | lo que da un paso de banda de tipos |
| 1734–1756 | umbral, techo, protocolo, puente | 1778–1799 | igual que en retención |
| 1825–1826 | (P), (Q), ¿persiste `r* = ¾`? | 1866–1869 | (Q) y la variante sin decidir |
| bibliografía | — | 2119 | entra `McK` |

## 3. Búsqueda de antecedentes

**Resultado: no encontré ninguno de los dos teoremas publicado. No se afirma que sean nuevos.** Los dos papers dicen
que la búsqueda fue limitada y que no reclaman prioridad.

Siete búsquedas web, antes de escribir la §2:

1. subgrafos inducidos grandes con Δ−δ acotado (versión aditiva);
2. trabajos que siguen a Alon–Krivelevich–Sudakov;
3. repetición de grados en inducidos (línea Caro–Yuster);
4. grafos aleatorios con secuencia de grados dada e inducidos casi regulares;
5. inducidos cuyos grados difieren en a lo sumo una constante;
6. Erdős 82 junto con contracción de spread;
7. blow-up de P4 / grafo split como testigo.

| fuente | qué se leyó | relación |
|---|---|---|
| Alon–Krivelevich–Sudakov, [arXiv:0710.2106](https://arxiv.org/abs/0710.2106) | Thm 1.2 y su prueba, Prop. 1.5, Lema 2.3 | **lo más cercano.** Prop. 1.5: para K ≥ 2, grafos cuyos inducidos K-casi regulares tienen ≤ 7Kn/log n vértices. Mide el cociente Δ/δ, no la diferencia |
| Krivelevich–Sudakov–Wormald, [arXiv:0808.2023](https://arxiv.org/abs/0808.2023) | pp. 1–5 | misma enumeración (Thm 2.1); trata inducidos regulares de G(n,½) |
| McKay 2011, [arXiv:1002.3018](https://arxiv.org/abs/1002.3018) | pp. 1–5 de la copia local | insumo del testigo aleatorio (Thm 3) |
| Southwell–Wormald, [arXiv:2303.08339](https://arxiv.org/abs/2303.08339) | sólo las primeras páginas | grados del inducido sobre un conjunto dado |
| Dyson–McKay, [arXiv:2604.08215](https://arxiv.org/abs/2604.08215) | pp. 1–6 (v3) | cota superior √n; sin paso de contracción en lo leído |
| Caro–Yuster y afines: arXiv 1811.07221, 1704.08472, 1705.08998, 2505.00504, 2609.01681 | **sólo resultados de búsqueda**; el primero, además, por palabras clave | repetición de grados máximos; no leídos |

**Sin consultar:** MathSciNet, citas en Google Scholar, y erdosproblems.com/82 con su foro (respondieron HTTP 403).

## 4. Referencias controladas

Control por script sobre los dos `.tex`:

- `\ref`/`\eqref` sin `\label`: ninguno. `\label` duplicados: ninguno.
- `\cite` sin `\bibitem`: ninguno. `\bibitem` sin citar: ninguno.
- Entornos, llaves y signos `$`: balanceados.
- Restos de `prob:P`, `cor:weak`, `thm:ceiling`, `thm:reduction`, `rem:uniform` y `fig:retention`: ninguno.
- `\label` que nadie cita, sin efecto en el PDF: en retención `sec:firstorder`, `sec:reduction`, `sec:discussion`,
  `sec:related`, `sec:open`, `def:step`, `def:smooth`, `rem:lwstatus`; en unificado `sec:related`, `sec:open`,
  `def:step`, `def:smooth`, `rem:lwstatus`, `rem:E2cost`, `rem:C0value`, `rem:against`, `lem:E1`, `fig:cap`.

Aparte, `thm:explicit` se contrastó por perfiles de bloques para r = 2 a 11 y todo t < 2r: 0 fallas.

PRUEBA: python -c "import re;R=[(f,sorted(set(re.findall(r'\\(?:ref|eqref)\{([^}]+)\}',t))-set(re.findall(r'\\label\{([^}]+)\}',t))),sorted({c.strip() for g in re.findall(r'\\cite(?:\[[^\]]*\])?\{([^}]+)\}',t) for c in g.split(',')}-set(re.findall(r'\\bibitem\{([^}]+)\}',t)))) for f in ['paper/retencion/main.tex','paper/unificado/main.tex'] for t in [open(f,encoding='utf-8').read()]];print(R);assert not any(a or b for _,a,b in R)"

## 4 bis. Segunda vuelta, por pedido de la coordinadora (25/12)

Cierra los puntos 1, 2, 3 y 5 de la §5, que queda como registro de la primera vuelta. Los números de línea de la §2
de este informe son de la primera vuelta y ahora están corridos.

| punto | qué se hizo |
|---|---|
| #82 abierto | Resumen e introducción de los dos: lo probaron Howe, Huffman, Kohlmeyer y Kruer, prueba formal en Lean, sin artículo conocido, recompilado un port público y no el original, sin tasa. Siguen abiertos una tasa explícita y `f(n) ≥ n^c`. Entra `HHKK` en las dos bibliografías |
| «the conjecture» | No queda ninguna mención a #82 como conjetura. En el unificado, los cuantificadores «para todo C» se refieren ahora a una cota superlogarítmica |
| `rem:meta` (unificado) | Decía que exhibir una familia con `F ≤ K log m` refutaría la conjetura. Ahora: por el teorema esa familia no existe, así que una barrera por testigo tiene que debilitar la hipótesis |
| `prob:fdens` (unificado) | **Ya no es un problema: es `prop:fdens`, con prueba.** Con `F ≤ K log m` quedó sin objeto y mi reformulación con `F ≤ m^ε` no era una pregunta aparte: la coordinadora vio que equivale a `f(n) ≥ n^c`, por `H = G ⊔ Ḡ` (`F(H) ≤ 2F(G)`, `\|1−2q(H)\| = m/(2m−1) > ½`). Rehíce la cuenta y vale para todo `η ≤ ½`. Antecedente interno: `documentos/F_dens_dilucion_2026-09-05.md`; no se reclama novedad. Salieron la «evidencia» a favor del sí y el párrafo del ritmo `O(m^{-1/4})`. La identidad `eq:palindrome` queda como observación. De su texto saqué dos frases falsas: que una cota no simétrica en `q` está en error, y que nada se gana tratando `G` y `Ḡ` juntos |
| Cierre de la discusión (unificado) | «Why the bound has not moved» era falso con el teorema. Se reescribió como «What the Ramsey route can and cannot give» |
| `fig_bound` (unificado) | Retirada: adentro del PDF dice «every proved bound lives here» y «the conjecture asks for ∞». Sus tres constantes pasaron al texto |
| «every known extremal construction» | Igualado a retención en los cinco lugares del unificado |
| Escapes rotos | Corregidos `\tfrac12` y `Lov\'asz`. Sin otros del mismo tipo: se buscaron caracteres de control, comandos sin barra y acentos sin barra |
| Correo | `ariel.e.levy@gmail.com` en los dos; coincide con el del `.tar.gz` de la v2 |
| `fig_band` | **El epígrafe correcto era el del unificado:** `seleccion_cuadratica.py` elige por rango de grado. Había otro error en los dos papers y dentro de la figura: el host «AKS kernel» usa el núcleo aditivo `(p_i+p_j)/2`, no el multiplicativo de AKS. Como el rótulo está en el PDF, la figura se cambió por una tabla con los mismos cuatro números del JSON |

`fig_band.pdf`, `fig_retention.pdf` y `fig_bound.pdf` ya no se usan en ningún `.tex`. No los borré.

## 5. Para decidir (coordinadora), primera vuelta

1. **«No bound of order ω(log n) is known»** sigue en las dos introducciones (retención, 76; unificado, 107). Choca con
   la prueba formal de #82 que registra `AGENTS.md` (23/12). No lo toqué: está fuera de los cinco cambios. Los dos
   papers también siguen tratando #82 como conjetura abierta. Hay que resolverlo antes de cualquier envío.
2. **«Every known extremal construction»** quedó en el unificado (resumen, contribución de tipos, tesis y §4.1). En
   retención lo acoté a las construcciones de AKS y Dyson–McKay. Conviene igualarlo.
3. **Dos escapes rotos, anteriores a este encargo**, en el unificado: línea 2010, `$q = <TAB>frac12$` por `\tfrac12`, y
   línea 2045, `Lov'asz` sin la barra. El primero sale mal en el PDF. No los toqué por alcance.
4. **`fig_retention.pdf`** ya no se usa en ningún paper: dibuja el techo retirado. `ancillary/README.md` todavía la nombra.
5. **`fig_band`** tiene epígrafes distintos: banda de tipos en retención, banda de rango de grados en unificado. No
   averigüé cuál corresponde a los datos.
6. **`paper/retencion/RESUMEN_envio_2026-08-21.md` y `paper/PLAN_unificado_2026-08-22.md`** describen la versión vieja.

El exponente del Thm 1.2 de AKS estaba mal transcripto: el `ln(1/p)` va multiplicando, `(144/ε²)·ln(1/p)`, según la
prueba del propio teorema. La cuenta de pendiente que se apoyaba en él se retiró de los dos papers.

## 6. Sin verificar

- La prueba del Thm 3 de McKay: se leyó el enunciado y se usa como caja negra.
- McKay–Wormald 1990: no se abrió. El texto lo nombra sólo a través de McKay y de KSW.
- Los enunciados que no dependen de (i) (`thm:band`, `lem:sel`, `thm:types` y las secciones Ramsey del unificado): no se
  volvieron a probar.
- Los valores medidos de §5: se conservan como estaban, sin repetir la búsqueda.

**Desvío:** el encargo pide trabajar sin subagentes. Usé uno, sólo para abrir erdosproblems.com/82 porque la sesión no
tiene lector web propio; devolvió 403 y no aportó contenido.

ARCHIVO: paper/retencion/main.tex
ARCHIVO: paper/unificado/main.tex
ARCHIVO: review/2026-12-25/INFORME_paperA.md
RESUMEN: Los dos papers quedan reescritos alrededor del resultado negativo, sin referencias rotas y compilados. No se encontró antecedente publicado y no se reclama prioridad. Los puntos 1, 2, 3 y 5 de la §5 están cerrados; quedan el 4 y el 6.
ESTADO: COMPLETO
