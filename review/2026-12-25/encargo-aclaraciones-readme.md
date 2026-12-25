# Encargo · aclaraciones del README · 25/12/2026

Objetivo de Lienzo `17442acd12fdf9d28e3755f5`. Pedido de Ariel, transmitido por la supervisora. Salió de una revisión externa hecha sólo sobre el
README; textual de Ariel: «tomalo con mucha pinza» y «si algo hay que aclarar, aclaralo». Revisa el resultado la coordinadora.

Se aclaran `README.md` y `README.es.md`, que dicen lo mismo. Frases cortas, para alguien que no conoce el repo. **Cada dato se coteja con la fuente
antes de escribirlo.** Si la fuente no lo dice, el README dice que no consta.

## Qué aclarar

**a. Los recortes.** La tabla dice «Three changes to that proof», pero más abajo el recorte 40 también compila. Corregí la fila y agregá, en la
sección sobre la prueba, una tabla chica con una fila por recorte (01, 02, 03 y 40):

| Columna | Fuente |
|---|---|
| qué cambia, en pocas palabras | informes 01, 02, 03 y 40 de `review/enjambre/` |
| compila hasta el teorema final, o sólo como lema local | los mismos y sus `.lean`. Ojo con 01: solo compila como lema local (gate 19) y llega al final dentro de `Tres.lean` |
| quién lo revisó | gates 14, 15, 19, 167 y 169: un agente cada uno, y de qué modelo si consta |
| con cuáles se compiló junto | `Tres.lean` = 01 + 02 + 03. Comprobá si 40 se compiló junto con alguno; si no consta, decí que no consta |
| efecto sobre el umbral, **marcado como lectura** | 16, 40, 169, 170 y `APLICADO.md` |

**b. Introducción.** «lower its thresholds as we read them»: que quede claro que compilar prueba que el teorema sigue saliendo con el cambio, y no
que el umbral haya mejorado. Nadie probó esa mejora.

**c. Tasa candidata con `log₄`.** Una frase con lo que falta para que sea un teorema: el umbral explícito `N(A)` y cómo depende de `A`, las
constantes ocultas, la composición de los umbrales y la inversión. Cotejalo con 16, 68, 170 y 172: poné sólo lo que de verdad falta según ellos.

**d. Hipótesis 4.3.** Ya dice que se prueba con un factor constante y no con `1+o(1)`. Agregá si esa versión alcanza para `F(G) ≥ c√n` y en qué
paso se usa. Fuentes: `review/2026-12-23/N_solapamiento_lineal.md`, `GATE_N.md`, `review/nube/GATE2_N.md` y la prueba del Teor. 1.4 en
`paper/v3/main.tex`. Si no se puede afirmar, decilo.

**e. Los 108 valores.** Son `F(G)` de 108 grafos concretos del modelo por tipos, no valores de `f(n)`, el mínimo sobre todos los grafos. «108 exact
values of `F`» se lee mal: corregilo. En una línea, qué comprueba `paper/publicados/gist_108/verificar_108.py`: un testigo de tamaño `F` chequeado
fuera del solver, e `INFEASIBLE` en `F+1` para todo grado, con CP-SAT; la cota superior confía en el solver. Mirá el código. No digas que se volvió a correr.

**f. `LICENSES.md`.** Dice que un artículo ajeno «is still in the tree». Comprobalo con `git ls-files` contra
`documentos/REFERENCIAS_articulos_ajenos.md` y corregí lo que corresponda en los dos.

**g. `CITATION.cff`** en la raíz: chico, formato 1.2.0, **sin correo**. Mismos datos que «How to cite» de `LICENSES.md` y la referencia
arXiv:2608.08169. Sin ORCID ni DOI salvo que ya estén en el repo. Tiene que ser YAML válido. Mencionalo en `LICENSES.md`.

## Qué no hacer

- No cambiar el título, no reordenar el README, no sacar salvedades, no crear una taxonomía de estados nueva.
- Nada de Zenodo, GitHub Actions ni reparto del cómputo.
- No subir ninguna etiqueta. Compila es compila; lectura es lectura; el gate de un agente se dice así.
- No tocar `paper/` (salvo leer), `AGENTS.md` ni `MAPA.md`.

## Reglas

- Sin `git add`, `commit`, `checkout`, `stash`, `pull` ni `push`. Sin subagentes, VM ni cómputo. El repo es público: sin correos, IPs ni ids.
- Al cerrar: `python review/factory/53b93a1e3d57-ola-2-enlaces.py .` sin problemas; los dos README dicen lo mismo; ninguna tabla queda ancha de más.
- Informe en `review/2026-12-25/INFORME_aclaraciones_readme.md`: por cada punto, qué cambió, con qué archivo y línea se cotejó, y lo que no consta.
- Avisá por mensaje a `teorema-coordinadora-2` con un resumen y la línea `ESTADO: listo para revisar`. `entregar_informe` no sirve: el encargo
  no tiene id en Factory.
