# Informe · aclaraciones del README · 25/12/2026

Frente de Teorema (Claude Sonnet 5.6), sin subagentes, sin cómputo y sin git de escritura. **Sin gate.** No sube
ninguna etiqueta. Las líneas son de `README.md` salvo que se diga otra cosa; `README.es.md` dice lo mismo, con una
línea de diferencia como mucho.

Archivos: `README.md`, `README.es.md`, `LICENSES.md`, `documentos/REFERENCIAS_articulos_ajenos.md`, `CITATION.cff` (nuevo).

## a. Los recortes (fila, l. 38; tabla, desde la l. 146)

La fila dice cuatro recortes y enlaza a la tabla nueva. Cotejo, en `review/enjambre/`:

| Dato | Fuente |
|---|---|
| 01: qué cambia; solo es lema local | 01 §5; gate 19, l. 1–40 |
| 01 llega al final con 02 y 03 | 38, «Cómo entra cada recorte»; gate 167, puntos 3 y 4 |
| 02: qué cambia; llega al final | 02 §1 y §2; gate 15, punto 5 |
| 03: qué cambia; llega al final | 03 §2; gate 14, punto 2 |
| 40: qué cambia; llega al final solo y con 02 y 03 | 40 §1 y §3; gate 169, §2 |
| Modelos de los gates | cabeceras de 14, 15, 19, 167 y 169 |
| 40 junto con 02 y 03 | `_gate40/Todo40.lean`: 40 §3; recompilado en gate 169 §1 |
| Umbral: 01 no baja nada | 16 §3 |
| Umbral: 02 con 03, de 7 a 4 | 16 §1; gate 170 (un agente, no ciego) |
| Umbral: 03 solo, de 7 a 5 | 03 §3 |
| Umbral: 40 con 02 y 03, de 4 a 3 | 40 §4; `APLICADO.md`, l. 88; el gate 169 **no** lo decidió |

**No consta:** ningún archivo que compile 01 y 40 juntos (`Todo40.lean` no incluye 01, según 40 §3).

## b. Introducción (l. 11–13)

Dice que compilar no prueba que el umbral haya mejorado, y que la mejora es lectura que nadie probó.

## c. Tasa con `log₄` (l. 140–144)

Falta: el umbral explícito `N(A)` y su dependencia en `A`, testigos donde el Lean usa existencia, la composición de los
umbrales y las constantes (16 §5 y «Qué no»; 38 «Primer paso»; gate 170, «Qué no cubre»).

**La inversión no figura como faltante:** está probada en papel (68, Teorema 1) y pasa el gate 172, de un agente, no
ciego. Falta sólo en Lean. `c` sale de la constante del umbral (68: `c = 5^{6/5}K^{−1/5}`).

## d. Hipótesis 4.3 (l. 45–50)

Alcanza para `F(G) ≥ c√n`, en el borrador. Se usa en el segundo momento de una ventana, con `2 ≤ κ ≤ c₀y`.
Cotejo: `review/2026-12-23/N_solapamiento_lineal.md` §4; `paper/v3/main.tex`, l. 604–632 y 815–867; `GATE_N.md`
(pasa); `review/nube/GATE2_N.md` (pasa si valen H, K1 y los lemas 4.8 y 4.9; los dos lemas los rehizo).

## e. Los 108 valores (l. 43 y 52–54)

La fila dice que son `F(G)` de grafos del modelo por tipos y no valores de `F(n)`. Cotejo: `verificar_108.py` y
`exact_F_cpsat.py` (`at_least` chequea en Python tamaño y grados del testigo); el JSON tiene 108 registros,
`m` de 28 a 48, todos con `grafo_hex` y `certificado`. **No se volvió a correr.**

Se sacó «verificador independiente»: parte de los grafos guardados, pero usa la misma rutina y el mismo solver.

## f. `LICENSES.md` (l. 17–19)

Era falso que quedara un artículo en el árbol. `git ls-files` no muestra ninguna de las rutas de `REFERENCIAS`, y los PDF
versionados son propios. `git log --all` muestra en el historial un texto CC BY 4.0 y no muestra `codigo/kssstxt.txt` ni
`O1_lit/1609.01705.txt`. En `REFERENCIAS` se agregó que no queda copia en el árbol.

**Límite:** el control es por nombre, extensión y tamaño, no leyendo cada archivo. En el historial se probaron tres
rutas, no las 28.

## g. `CITATION.cff`

Formato 1.2.0, sin correo, ORCID, DOI ni fecha de publicación. Sin campo `license`: hay tres licencias y una lista en
ese campo se lee como «a elección». YAML válido con `yaml.safe_load`. **No se validó contra el esquema CFF**
(`cffconvert` no está instalado). Mencionado en `LICENSES.md`, l. 23.

## Cierre

`python review/factory/53b93a1e3d57-ola-2-enlaces.py .`: 520 archivos, 293 enlaces, 0 problemas. El guion no controla
anclas; `#the-four-trims` y `#los-cuatro-recortes` salen del título de cada sección. No se miró el renderizado.

`paper/`, `AGENTS.md` y `MAPA.md` no se tocaron desde este frente.

## Revisión de la coordinadora (Opus 5.6, 25/12)

**Pasa**, con dos arreglos míos. Cotejé la tabla de los recortes con 01, 03, 16, 40 y los gates 14, 15, 19, 167 y 169; el punto
d con la Remark de la Prop. 4.3 de la v3, que lo dice; y el punto e con el código.

- El README decía que `tilt_window` no tenía ningún recorte revisado en Lean. Era falso: 01 es de ese lema y lo revisó 19.
- La figura `caminos` decía «tres recortes»; ahora dice cuatro. Se cambió en `docs/img/figuras.py` y se regeneró.

ESTADO: revisado
