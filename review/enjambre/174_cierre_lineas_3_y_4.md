# 174 · Estado final de las líneas 3 y 4

25/12/2026. Un agente (Claude Sonnet 5.6), sin subagentes, **sin gate**. Es un resumen de los informes y gates que ya
están en `review/enjambre/`; no agrega matemática. Leí líneas de estado, cabeceras y `TANDAS_3_A_8.md`, no los cuerpos
de las 32 piezas de la línea 4. No compilé. Ninguna etiqueta sube salvo lo que dice «Cambios de etiqueta».

## Línea 3 · bajar de `exp₄`

**Estado: PARCIAL.** Hay recortes que compilan y pasan gate; que la tasa mejore sigue siendo lectura.

| Cuello | En Lean, con gate | Lean sin gate | Lectura | Falta |
|---|---|---|---|---|
| `pattern_uniform` | 39: con `tol` fijo, `senders` y el 27 no lo sacan (gate 168). Recortes 02 y 03 juntos (38, gate 167) | 51 y 109: umbral explícito, con recíproca en `C/δ` | Altura `exp₄`, por la de `(u+1)/δ` (16, 48) | Cambiar `tol`; exponer `u` y `δ` en `C` |
| `prior_density` | 40: `2^{d+1}` pasa a polinomial y llega al teorema final (gate 169) | 50: umbral explícito | Que el umbral baje a `exp₃` o `exp₂`; `1/ξ` polinomial en `D/σ` (171, sobre el Lean de 40) | La altura de `B` en `C`, compuesta en Lean; `D` en `C` |
| `tilt_window` | Ninguno | 49, 108: umbral explícito. 61: necesidad `log L ≍ (A/η)^{1/56}` (enunciados con gate de lectura, 173) | `exp₄` hoy; `exp₃` o `exp₂` si 40 baja `1/η`. 60: otra ventana (`δ_c`) | Altura de `1/η` en `Post.parameters`; para 60, el productor y `N(L)` |

- Los otros `∀ᶠ` en `exp₄` cuelgan de estos tres (116). Ningún lector halló uno sobre `exp₄` con 02 y 03 (gate 170,
  pasa como lectura).
- Si vale la lectura de 40, queda en `exp₃` el factorial de `divisor` en la rama `SplitLemma` (64).
- **La tasa con `log₄` y `c = 10⁻⁶` es candidata (67, gate 173), no teorema.** `N(C)` no está expuesto.

## Línea 4 · hacia `F(n) ≥ n^c`

**Estado: ninguna ruta avanzó.** Son **17 rutas**, no 16: 41, 42, 70 y las catorce de 71 a 84. Dieciséis tuvieron
refutador; la 70 no. (`TANDAS_3_A_8.md` dice 16 y 15.)

Regla aplicada: PROBADO o REFUTADO sólo con gate de un agente distinto que **haya leído** el resultado, de otro modelo
o a ciegas. Un refutador que trabajó sin ver el informe del autor no es su gate.

| Ruta | Autor / refutador | Estado | Qué queda |
|---|---|---|---|
| Potencia dentro de la arquitectura | 41 / 43 | PARCIAL | L41 equivale al objetivo; `Ready` obliga a densidad ½ |
| Simetría y órbitas | 42 / 44 | **REFUTADO** (44 lee 42; Fable sobre Opus, no ciego) | El inducido vértice-transitivo de orden `n^c` es falso en `G(n,½)` |
| Techo de `HasSample` | 70 / sin refutador | PARCIAL | El exponente `4/3` no se decidió |
| Primos lejos de módulos | 71 / 85 | PARCIAL | Núcleo literal vacuo; abierta la versión de distancia relativa (R3) |
| Bifase con Howe de endgame | 72 / 86 | **REFUTADO** (el paso uniforme es falso: `review/2026-12-25/REVISION_paperA_hipotesis_i.md`, Opus) | La ruta no mejora a Howe directo |
| Congruencia más casi-regular | 73 / 87 | CORTADO | Repite un entierro del 22/08 |
| Banco por elección aleatoria dependiente | 74 / 88 | PARCIAL | La refutación descansa en (B) del gate 17; 88 no leyó 74 |
| Grados distintos o regular grande | 75 / 89 | PARCIAL | El sublema L2 equivale al objetivo salvo el exponente |
| Método polinomial | 76 / 90 | CORTADO | Repite un entierro del 17/08 |
| Desigualdad funcional | 77 / 91 | PARCIAL | Cae el primer lema; la desigualdad queda abierta |
| Uniformidad local o estructura | 78 / 92 | CORTADO | Repite la ruta S |
| De «regular menos un vértice» a todo grafo | 79 / 93 | PARCIAL | Falta la transferencia (TR) |
| Contar grafos con `F` chico | 80 / 94 | PARCIAL (los dos dicen REFUTADO, sin gate) | Falso para `c` grande; para `c ≤ ½` equivale a la meta |
| Potencial para el pelado | 81 / 95 | PARCIAL | El lema equivale a la meta; caen los potenciales monótonos |
| Escalera de spread | 82 / 96 | PARCIAL | `g_{√n} = Ω(n)` refutado sin gate; `g_1 ≥ n^c` abierto |
| Absorbentes por casi gemelos | 83 / 97 | PARCIAL | Cae para `c > ½` sin gate; abierto `c ≤ ½` |
| Grafos `F`-críticos | 84 / 98 | PARCIAL (los dos dicen REFUTADO, sin gate) | La familia intersecante no sirve para `c < ½` |

Cuenta: 0 PROBADO, 2 REFUTADO, 3 CORTADO, 12 PARCIAL.

Techo: el modelo de Cayley aleatorio no da una construcción con `F = o(√n)` (124 y 125, PARCIAL).

## Cambios de etiqueta respecto de `TANDAS_3_A_8.md`

- Allí ocho rutas figuran «caídas con dos agentes» sin gate aparte. Con la regla de esta ola: 42 y 72 tienen gate (44 y
  la revisión del paper A); 73, 76 y 78 quedan CORTADO por lo que declara su autor; 74, 80 y 84 quedan PARCIAL.

## Lo que pide Lean (etapa futura con VM)

1. Exponer `N(C)`, o sea `D` y las escalas como funciones de `C`. Sin eso no hay tasa.
2. `residue_scale` y `packet_scale` con umbral explícito; acotar los `.exists` de Part035.
3. Componer en `C` los umbrales de 49 a 57 y 106 a 115, y darles gate.
4. Recompilar `Nec61` (61).
5. `tilt_window`: leer `N(L)` y probar la ventana `δ_c` de 60.
6. `pattern_uniform`: probar otro `tol` en una copia.
7. Acotar `D` en `C` en el enunciado de 40 (171).
8. De 172: 68, Teorema 1, como lema; `FixedTest` con la cota de `d`; el reemplazo de `eventually_poly`.
9. Línea 4: nada pide Lean hasta que una ruta tenga un primer lema que no equivalga a la meta.

## Texto propuesto

`TANDAS_3_A_8.md`, línea 4:

> Son 17 rutas, 16 con refutador (174): 0 PROBADO, 2 REFUTADO (simetría; bifase con Howe), 3 CORTADO (congruencia,
> método polinomial, uniformidad o estructura), 12 PARCIAL. Ninguna avanzó.

`MAPA.md` y `AGENTS.md`, en la cabecera de #82:

> 25/12, ola 3 (173 y 174, un agente): 61 pasa en su §2; 60 y 67 quedan PARCIAL. Líneas 3 y 4 cerradas en PARCIAL: los
> tres cuellos siguen, y ninguna de las 17 rutas hacia `n^c` avanzó. La tasa con `log₄` sigue siendo lectura.

ESTADO: PARCIAL — línea 3 con recortes que compilan y alturas leídas; línea 4 sin ninguna ruta que avance.
