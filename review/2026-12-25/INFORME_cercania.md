# Informe · apartado «Qué tan cerca quedamos, y por qué no llegamos»

25/12/2026. Autor: un frente Claude Sonnet 5.6, sin subagentes, sin VM. Encargo:
`review/2026-12-25/encargo-cercania.md`. **Sin gate:** falta la revisión de la coordinadora. Sin matemática nueva y sin
subir etiquetas.

Archivos: `README.md`, `README.es.md`, `docs/img/figuras.py` (función `cercania`), `docs/img/cercania.svg`,
`docs/img/cercania.en.svg` y este informe.

## Fuente de cada afirmación

`AP` = `review/enjambre/APLICADO.md`; `TD` = `review/enjambre/TANDAS_3_A_8.md`; `174` =
`review/enjambre/174_cierre_lineas_3_y_4.md`. «Texto» es el apartado de los README; «Figura», los dos SVG.

| # | Afirmación | Dónde sale | Fuente |
|---|---|---|---|
| 1 | Tres metas, cada una más fuerte que la anterior | texto, figura | `AGENTS.md`, cabecera: «Siguen abiertos una tasa explícita y `F(n) ≥ n^c`» |
| 2 | No probamos ninguna | texto | filas 3, 5 y 6 |
| 3 | `F(n)/log n → ∞` es #82; la probaron Howe, Huffman, Kohlmeyer y Kruer; acá se recompiló un port público | texto, figura | `AGENTS.md` y `MAPA.md`, cabecera |
| 4 | `n^c` no es parte de #82 y es más fuerte | texto, figura | `AGENTS.md`, «El problema» (#82 pide `f(n)/log n → ∞`) |
| 5 | La tasa sigue abierta; candidata con `log₄`, lectura y no teorema | texto, figura | `174`, línea 3 (último punto); `TD`, línea 1 |
| 6 | `n^c` sigue abierta | texto, figura | `MAPA.md`, cabecera; `174`, línea 4 |
| 7 | Ramsey como piso: el mayor homogéneo puede quedarse en `2·log₂ n` | texto, figura | `documentos/R1_cap_en_C_2026-08-21.md`, l. 196; `documentos/R1_INDICE_2026-08-17.md`, l. 117 |
| 8 | Ramsey como hipótesis: faltó un límite local para un grafo fijo | texto, figura | `R1_INDICE`, «Y (P-2) NO SE PUEDE ACOTAR: es un LLT» (desde l. 428) |
| 9 | Los de dimensión creciente que cotejamos suponen aristas al azar | texto | `R1_INDICE`, «el (LLT) NO transporta», tabla (l. 456–461) |
| 10 | Reducciones: varios enunciados equivalentes a #82; no eran un escalón más fácil | texto, figura | `documentos/factory_2026-11-11/CIERRE.md` §1 y §5 |
| 11 | No teníamos el teorema inverso | texto, figura | `review/2026-12-23/D_segunda_mitad.md` §4 (lo que usa la prueba); que no lo teníamos: README, «La prueba por dentro» |
| 12 | Contábamos conjuntos regulares y ellos construyen uno | texto, figura | `D_segunda_mitad.md` §3 («construir el regular») y §5; `R1_INDICE` l. 466 (`N_y ≥ c·pred`); README, «La prueba por dentro» |
| 13 | El Lean no dice desde qué `n` vale | texto, figura | `TD`, línea 1, «Por qué no es teorema» |
| 14 | Tres lemas sostienen la altura (lectura) | texto | `AP`, fila 16; `174`, línea 3 |
| 15 | `pattern_uniform`: con `tol` fijo, ni los emisores ni el 27 lo sacan; revisado por un agente | texto, figura (sólo emisores) | `AP`, fila 39 (gate 168) |
| 16 | `prior_density`: el recorte 40 compila hasta el teorema final; un gate | texto, figura | `AP`, fila 40 (gate 169) |
| 17 | Que el recorte 40 baje el umbral es lectura | texto, figura | `AP`, fila 40; `TD`, línea 3 |
| 18 | Si vale esa lectura, la candidata pasaría a `log₃` | texto | `TD`, línea 3, segundo punto |
| 19 | `tilt_window`: el recorte 02 achica lo que recibe; el lema mismo no tiene recorte revisado | texto, figura | informe 16 §2 (`02` baja `e^T`); `174`, tabla de la línea 3 («Ninguno» en Lean con gate) |
| 20 | 17 rutas: 0, 2, 3, 12; ninguna avanzó; resumen de un agente sin gate | texto, figura | `174`, línea 4 y cabecera |
| 21 | Para la tasa: escribir en Lean el umbral como función explícita | texto, figura | `174`, «Lo que pide Lean», punto 1; `TD`, «Abierto» 3 |
| 22 | Para `n^c`: una ruta cuyo primer lema no equivalga a la meta | texto, figura | `174`, «Lo que pide Lean», punto 9; `TD`, línea 4 |
| 23 | Posiciones y tamaños no están a escala | figura | decisión del encargo |

## Diferencias con el encargo y puntos para mirar

- `tilt_window`: el encargo pide decir lo que dice hoy la fuente. «Sin recorte» a secas confundía, porque el 02 sí baja
  su umbral de `exp₅` a `exp₄`. Quedó como en la fila 19.
- Fila 8: después de agosto hay notas que dicen que KSSS transporta en el caso escalar
  (`documentos/KSSS_transporta_2026-08-20.md`). Por eso el texto dice «de dimensión creciente» y «que cotejamos».
- Filas 11 y 12: la comparación «no teníamos / contábamos» no tiene nota propia en `review/`; sale del README y de la
  lectura D. Es la de fuente más débil.
- Además de la tasa de `log₄`, `AGENTS.md` conserva la lectura de `exp₇` para la prueba sin cambios. El apartado no la
  repite: ya está en «La prueba por dentro».

## Revisión de la coordinadora (Opus 5.6, 25/12)

Cotejé las 23 filas con las fuentes y miré la figura en claro, en oscuro y a 360 px. **Pasa.** Es la revisión de un agente.

- **Filas 11 y 12:** tienen fuente directa. `D_segunda_mitad.md`, línea 48, dice que PFR y el banco «acá no estaban».
- **Agregado:** la prueba ajena está en Lean, sin artículo ni revisión por pares; qué quiere decir `log₄`; el umbral
  baja de siete a cuatro exponenciales sólo con los recortes 02 y 03 (`APLICADO.md`, fila 16).
- **Cambiado:** lo de `n^c` se presenta como primer paso, no como lo único que falta; en la figura, cada barra es un
  obstáculo y no un camino, porque las de la tasa no son caminos.

## Manuscritos

No los toqué. No propongo llevar el apartado a `paper/v3` ni a `paper/retencion`: es un balance del repo, no un
resultado.

## Comprobaciones

- `python docs/img/figuras.py`: escribe 10 figuras. Las 8 anteriores salen idénticas (`git status` sólo muestra las dos
  nuevas en `docs/img/`, además de `figuras.py`).
- Render con Chrome sin ventana, claro y oscuro, a 640 y 360 px, en la carpeta temporal. Miré la española y la inglesa:
  sin textos cortados ni encimados. No miré los ocho renders uno por uno.
- `python review/factory/53b93a1e3d57-ola-2-enlaces.py .`: ver la línea de abajo.

ESTADO: listo para revisar
