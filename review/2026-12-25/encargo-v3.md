# Encargo · v3 completa, compilada y sin huecos conocidos · 25/12/2026

Objetivo de Lienzo `17442acd12fdf9d28e3755f5`. Coordinadora y revisora: sesión `a8e4fbfc-0e18-4237-a83e-243f95ef8917`.
Orden de Ariel (25/12, celular): el repo se hace público y lo van a leer; quiere «los papers ordenados y el v3 sin fisuras».

## Qué leer

1. `paper/v3/LEEME.md`: estado, de dónde sale cada parte y qué falta.
2. `review/2026-12-23/v3_propuesta.tex`: el texto de reemplazo, con la lista final de los otros catorce lugares.
3. La v2 tal como se subió: `paper/publicados/arxiv/erdos82_arxiv_v2.tar.gz`. `regular_induced_typebased.tex` de
   `paper/publicados/` **no** es la v2.
4. Notas y gates que lista el LEEME (H, I, K, N, los GATE y los informes 08, 09, 12, 118 y 123).

## Qué entregar

1. **`paper/v3/main.tex`**: el manuscrito entero. La v2 con el texto de reemplazo integrado, los catorce lugares
   aplicados y las macros `\vTwo…` cambiadas por referencias reales. `v3_propuesta.tex` no se toca: la citan los gates.
2. **Compilado.** En esta PC no hay LaTeX y no se instala nada. Usá un contenedor con WSLC
   (`C:/Program Files/WSL/wslc.exe`), con una imagen de LaTeX chica (por ejemplo, tectonic). No uses Docker Desktop ni
   toques los contenedores o imágenes que ya hay. Primero mirá RAM y disco libres. Dejá el comando exacto en
   `paper/v3/LEEME.md`. Verificá el PDF **renderizado** (extraé el texto con pypdf y buscá `??`, `frac`, `ceil` sueltos),
   no sólo el log. Si no se puede, decí por qué y seguí con el resto.
3. **Lectura de punta a punta como árbitro hostil**, con las pruebas nuevas rehechas paso por paso: cuantificadores,
   dependencia de las constantes, rangos de `κ`, `y`, `w`, paridad, uniformidad en `S`, y que cada cita se use dentro
   de sus hipótesis. Los PDF están en `documentos/objetivo_2026-11-13/A/pdf/` (copia local). McKay–Wormald 1990 no se
   leyó: decidí si hace falta o alcanza otra fuente leída.
   Cada hueco: arreglado en el texto, o escrito como hipótesis o límite. Ninguno se tapa con redacción.
4. **`review/2026-12-25/INFORME_v3.md`**: tabla de hallazgos (lugar, gravedad, qué se hizo), los catorce lugares uno
   por uno, y lo que sigue abierto.
5. `paper/v3/LEEME.md` al día.

## Lo que el texto tiene que decir

- El orden `√n`, las ventanas disjuntas y una cota de la forma de la 4.3 están antes en el borrador de François
  Charroin. Se le reconoce. No agregues coautores ni le atribuyas acuerdo: eso lo decide Ariel.
- La 4.3 se prueba con factor constante, no con `1+o(1)`. `c` no está calculada. Todo es asintótico.
- #82 lo probaron Howe, Huffman, Kohlmeyer y Kruer, con prueba formal en Lean y sin artículo.
- Lo hizo y lo revisó IA, y ningún humano leyó todavía las pruebas nuevas. «Sin fisuras» no se escribe en ningún lado:
  se informa qué se revisó y qué no.

## Reglas

- El `.tex` se edita con la herramienta de edición, **nunca por bash**. Ninguna cita o constante de memoria.
- Nada de cómputo pesado ni VM. Sin subagentes.
- Sos dueño de `paper/v3/` y de tu informe. `paper/retencion/` y `paper/unificado/` son de otro frente; el README y
  `docs/`, de otro. No corras `git add`, `commit`, `checkout`, `stash` ni `pull`. No publiques ni envíes nada.
- Dudas y bloqueos, a la coordinadora. Entregá con `entregar_informe`. Después lo va a revisar otro modelo.
