# Enjambre de erdos4 · qué resultado vale y dónde quedó aplicado

25/12/2026. Coordinadora (`claude-fable-5-2`), a pedido de Ariel. Cubre los 169 informes de `review/enjambre/`.
Base: la lectura completa de los informes (`LECTURA_coordinadora.md`, `REVISION_coordinadora.md`) y las etiquetas
aceptadas (`LEEME.md`, `TANDAS_3_A_8.md`). Los archivos Lean no los abrí: su evidencia es la compilación que cada informe
declara y, donde lo hay, la recompilación del gate.

**Regla de validez.** «Válido» es lo que pasó un gate de otro agente, de otro modelo o a ciegas. Lo que sólo compila, o
cuyo gate fue del mismo modelo que el autor o no fue ciego, va como PARCIAL. Todo gate es de **un** agente: nada de esta
tabla tiene gate multiagente, y nada sale del repo como teorema.

«Aplicado» quiere decir que el resultado está en los documentos de lectura primaria con su etiqueta. Ningún recorte se
mandó al repositorio de los autores de la prueba y ningún manuscrito cambió, salvo la v3 (filas 118 y 123).

## Válidos, con gate de otro agente

| Informe | Resultado | Evidencia | Estado | Dónde quedó |
|---|---|---|---|---|
| 02 | `choose_sparse` con testigo logarítmico: saca una exponencial del umbral | Lean compila hasta el teorema final; gate 15 (Opus sobre Fable), por dos caminos | PROBADO, un gate | `AGENTS.md`, `MAPA.md`, `README.md`; Lean en `_gate15/` y `_gate_lean/Sparse02.lean` |
| 03, filas 1 a 3 | extracción simultánea de los cuatro bloques en lugar de `get_smalls` | `Flat03.lean` compila; gate 14 (Fable sobre Opus), con cinco mutaciones que dejan de compilar | PROBADO, un gate | ídem; `_gate14/`, `_gate_lean/Flat03.lean` |
| 01 | `b = b(C)` como lema local; `Trials` uniforme en `(b, M)` | Lean compila; gate 19 | PROBADO, un gate. No baja ninguna altura | `AGENTS.md`, `MAPA.md`; `_gate19/` |
| 38 | `Tres.lean`: los recortes 01, 02 y 03 juntos llegan al teorema final | compila con los tres axiomas; gate 167 recompiló | PROBADO, un gate. Sin tasa | `AGENTS.md`, `MAPA.md`, `README.md`; `_gate38/` |
| 40 | recorte de `prior_density` | compila hasta el teorema final; gate 169 pasa todo el Lean | PROBADO, un gate. Que baje el umbral a `exp₃` es lectura, y 65 la discute | ídem; `_gate40/` |
| 39 | no se saca el cuello de `pattern_uniform` cambiando `senders` ni el 27 | Lean del autor; gate 168 lo confirma, también sin `rowbound` | REFUTADA la mejora, un gate. Dos frases del texto fallan (168) | `AGENTS.md`, `MAPA.md` |
| 05, T1 a T3 y T5 | cotas sobre `HasSample` | gate 17 | PROBADO **sobre `HasSample`**, no sobre la arquitectura | `AGENTS.md`, `MAPA.md` |
| 05, T4 y P1 | barrera `O(log² n)` «de la arquitectura» | gate 17: P1 falso para `1/3 < c < 1`; `rowbound` es un artefacto | REFUTADO en esa forma | ídem, con ⛔ |
| 04, última fila | piso con los tres recortes | gate 16 la refuta | REFUTADO | ídem, con ⛔ |
| 13 | no hay construcción con `F = o(√n)`; barrera «módulo N» | gate 18 | PROBADO con sus etiquetas, un gate | `AGENTS.md`, `MAPA.md`, `README.md` |
| 07 | `F(R − v) ≥ √m` en transitivos de orden potencia de primo y en Cayley resolubles | gate 36 pasa los cinco puntos | PROBADO, un gate. Citas de Hall y Burnside por enunciado | `AGENTS.md`, `MAPA.md`, `README.md` |
| 06 | régimen `F(G) < n^c` | gate 35 | tres enunciados falsos (el primero, §1.8); las cuentas pasan | `AGENTS.md`, `MAPA.md`. No se cita 06 como probado |
| 08, 09 | 4.1, K1, 4.3 y N, a ciegas | son gates | pasan; 09 marca la frase del resumen de la v3 | `AGENTS.md`; aplicado en la v3 (fila 123) |
| 11, 12 | enunciados formales de P82 y Q₀; Barvinok–Hartigan 1.4 e Isaev–McKay 4.4, 4.5 y 4.9 contra el texto | son gates | pasan; McKay–Wormald sin leer en 12; 11 declara ceguera imperfecta | `AGENTS.md` |
| 127 | censo de circulantes primos `p ≤ 31`; primer caso `p = 19`, `±{2,4,5}`, `8 < 9` | cómputo exhaustivo de otro agente | PROBADO en ese rango. El gate no fue ciego y no cubre los regulares de orden ≤ 14 | `README.md`. En `MAPA.md` el censo sigue «sin gate» para la parte de regulares |
| 118 | los Teoremas 1.2(2) y 1.3 del borrador de Charroin implican N1 y N2 | enunciados citados de la fuente | PROBADO como cotejo de enunciados; no dice nada de las pruebas ajenas | **v3, aplicado el 25/12**: nota después de `prop:cor` |
| 123 | revisión línea por línea de la v3: ningún paso de las pruebas falla; falla la frase del resumen | lectura de un agente, con las citas supuestas | PARCIAL | **v3, aplicado el 25/12**: resumen e introducción (§3 de 123). El refuerzo a `1+o(1)` (§4) **no** se aplicó: no tiene gate |

## Lectura de los umbrales: se registra, no es teorema

| Informe | Resultado | Evidencia | Estado | Dónde quedó |
|---|---|---|---|---|
| 16 | con 02 y 03 la lectura baja de `exp₇` a `exp₄`; tres cuellos | tabla línea por línea | PARCIAL: lectura candidata | `AGENTS.md`, `MAPA.md`, `README.md` |
| 20 a 33 | los 249 `∀ᶠ`, dos lectores por rango y de modelos distintos: ninguna fila sobre `exp₄` con 02 y 03 | lectura; gate 170 de un agente, no ciego: pasa como lectura | PARCIAL: no es teorema | ídem |
| 45, 99 a 105 | conciliación de los dos lectores | lectura; 99, 101, 103 y 105 no fueron ciegos; 45 decidió 46 filas sin segundo lector | PARCIAL | `TANDAS_3_A_8.md` |
| 46, 47 | umbrales escondidos (`.exists`, `Tiny`): ninguno sobre `exp₃` con escalas mínimas; tres `.exists` de Part035 sin cota | lectura | PARCIAL | ídem |
| 48 | las trece alturas de parámetros | gate no ciego | PARCIAL | ídem |
| 34, 37 | gates de 04 y del resto de 05 | 34 no decide dos puntos; 37 es del mismo modelo que 17 | PARCIAL | `AGENTS.md`, `MAPA.md` |
| 60 a 66, 116 | los cuellos: `exp₄` hace falta para la `η` que hoy recibe `tilt_window`; `1/ξ` no se pudo hacer polinomial con `cap_decay`; con el recorte 40 es polinomial en `D/σ` (171) | papel; 65 con gate 172 | PARCIAL | `TANDAS_3_A_8.md` |
| 67 | `c = 10⁻⁶` candidata | papel, sin gate | PARCIAL | `AGENTS.md`, como candidata |
| 68, 69 | inversión de umbral a tasa en papel; qué umbral daría una potencia de `log` | gate 172, un agente, no ciego: 68 pasa salvo su segundo orden; 69, con tres puntos sin decidir | PARCIAL | `TANDAS_3_A_8.md` |

## Compila, sin gate cruzado: PARCIAL

| Informe | Resultado | Por qué no sube | Dónde quedó |
|---|---|---|---|
| 49 a 57, 106 a 115 | umbrales `N₀` explícitos en Lean para los lemas de los cuellos y las filas `exp₄` | nadie los cotejó; fijan «parámetro → `N₀`» y la altura en `C` sigue siendo lectura; 108 y 109 repiten 49, 61 y 51; 110 y 112 son la misma fila | `_gate49/` a `_gate57/`, `_gate106/` a `_gate115/`; `AGENTS.md` |
| 58, 59 | los lemas propios de los gates 14, 15, 17 y 19 recompilan | 58 es del mismo modelo que 14; 59, que 17 y 19 | `AGENTS.md`, `MAPA.md` |
| 131, 135, 137, 139, 141, 159 | lemas locales que mejoran constantes o exponentes | sin gate y sin integrar; ninguno baja una altura | `LECTURA_coordinadora.md` |
| 153, 155 | constante de Marton: `GGMT m (32·m³)` y `GGMT m (30·m³+1)` en lugar de `64·m³` | sin gate; son dos vías que nadie combinó ni propagó a Part034 | ídem; `README.md` como PARCIAL |
| 163 | constantes del potencial: `1/α` baja 625 veces y compila hasta `Bounty.target` | sin gate; 137 compiló otra variante y no se compararon | ídem |
| 151 | piso `C_q > log⌊√q⌋/(2·log 2)` para la constante de Marton | en papel, sin gate | ídem |
| 130 a 166 | mapa de los 37 archivos de la prueba | lectura de un agente por archivo; varios no leyeron todas las pruebas | `README.md` (figura y sección); `LECTURA_coordinadora.md` |

## Rutas hacia `F(n) ≥ n^c`: ninguna avanzó

| Informe | Resultado | Estado | Dónde quedó |
|---|---|---|---|
| 42 y 44; 72 y 86; 73 y 87; 74 y 88; 76 y 90; 78 y 92; 80 y 94; 84 y 98 | ocho rutas caen, con autor y refutador de acuerdo | Etiquetas finales (174): 42 y 72, REFUTADO con gate de un agente; 73, 76 y 78, CORTADO; 74, 80 y 84, PARCIAL. Que dos agentes coincidan no es un gate | `TANDAS_3_A_8.md`, `MAPA.md` |
| 41 y 43; 71 y 85; 75 y 89; 77 y 91; 79 y 93; 81 y 95; 82 y 96; 83 y 97; 70 | sin lema probado | PARCIAL | ídem |
| 124, 125, 126 | el modelo de Cayley aleatorio no da `F = o(√n)`; barrera sin «módulo N» | PARCIAL | `TANDAS_3_A_8.md` |
| 128, 129 | corolarios y ramas R y V con `F` poco más que `log` | PARCIAL, papel | ídem |

## Sin aplicar, y por qué

| Informe | Qué dice | Por qué no se aplicó |
|---|---|---|
| 72, 86 | la hipótesis (i) de `thm:reduction` del paper A es falsa; el Problema (P) tiene respuesta «no» | **Válido desde el 25/12:** revisión ciega de otro modelo (`review/2026-12-25/REVISION_paperA_hipotesis_i.md`) y control exhaustivo de la coordinadora sobre `H_2(K_1)` y los siete órdenes de la tabla. Aplicado en `AGENTS.md`, `MAPA.md` y `README.md`. **No aplicado en los manuscritos:** opciones en `review/2026-12-25/PROPUESTA_cambio_paperA.md`, decide Ariel |
| 121 | el exponente de Bukh–Sudakov aparece como `1/5` en el repo y como `n^δ` en la fuente leída por web | hay que abrir el PDF; es una cita de agosto |
| 117 | Alon–Linial–Meshulam, Prop. 4.1 | no se pudo leer: escaneo sin texto |
| 123 §4 | la prueba de la v3 ya daría `1+o(1)` | una sesión, sin gate |
| 119, 120, 122 | literatura posterior, inducidos módulo `q`, estado público del problema | PARCIAL, por abstract o reseña en varias fuentes |
| 10 | N2 y la forma de N1 están en un borrador ajeno | lo cerró 118 |
| 133 y otros mapas | cambios propuestos sin compilar | sin Lean |

## Lo que queda sin validar

1. Que ningún `∀ᶠ` supere `exp₄`: es lectura. El Lean no expone `N(C)`, así que la tasa con `log₄` no es teorema.
2. Los 19 informes de umbrales explícitos (49 a 57 y 106 a 115) y los 9 lemas de mejora de constantes: sin gate cruzado.
3. Que el recorte de `prior_density` baje el umbral a `exp₃`: es lectura. La tensión entre 40 y 65 está cerrada (171):
   `1/ξ` es polinomial en `D/σ`; en `C`, sin decidir.
4. 72 y 86: revisados el 25/12 (un agente, ciego). Falta decidir el cambio en los manuscritos, leer el original de
   McKay–Wormald 1990 y buscar si el resultado negativo ya está en la literatura.
5. Gate multiagente de cualquiera de las filas de arriba.
