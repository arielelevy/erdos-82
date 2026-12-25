# Encargo · aplicar los hallazgos menores del gate de la v3 · 25/12/2026

Objetivo de Lienzo `17442acd12fdf9d28e3755f5`. Pedido de Ariel, textual, transmitido por la supervisora: «aplicá los 9 menores de la v3».
Aplica: frente Claude Sonnet 5.6. Revisa el diff contra el gate la coordinadora (Opus 5.6), antes de commitear.

Fuente: `review/2026-12-25/GATE_manuscrito_v3.md`, §3. Texto: `paper/v3/main.tex`.

## La regla que manda

**Si al aplicar uno cambia un enunciado (teorema, proposición, lema, conjetura), una hipótesis o una constante, o si no estás de
acuerdo con el gate, no lo apliques:** escribí cuál y por qué. Ante la duda, afuera.

## Qué hacer con cada uno

| # | Qué hacer |
|---|---|
| H1 | Resumen e ítem 4 de la lista de resultados: la predicción va con `h` y dice que es para la familia lineal de la Sección 5. En el resumen hay que decir qué es `h` en pocas palabras. No toques la fórmula de la Sección 5 |
| H2 | «verified by hand»: mirá qué hace de verdad `paper/publicados/gist_108/verificar_108.py` y qué guarda el JSON, y describí eso. Distinguí el testigo (cota inferior) de la infactibilidad (cota superior, que da el solver). No afirmes más de lo que hace el código |
| H3 | Remark 4.2: agregá la oración de que una ventana más angosta está contenida en una de ancho `ωy^{-1/2}`. Comprobá antes que el conjunto `S` y el borde del intervalo `[0,1]` no den problema |
| H4 | «optimal constant obtainable»: es el ínfimo sobre la familia y no lo alcanza ningún modelo fijo. Cambiá la redacción del resumen y la del párrafo que sigue a la Conjetura 1.3 si hace falta. **La conjetura no se toca**, ni su título. Cotejá con Dyson–McKay v3 (el gate dice dónde está el PDF) que cada modelo con `T` fijo da `√(2e/tanh T)` |
| H5 | Decí que la Prop. 4.5 es ilustrativa y no se usa en la prueba del Teor. 1.4. Antes, buscá todas las referencias a `prop:first` y a `\eqref{eq:c}`: si algo de la prueba depende de ella, frená y avisá. No la borres |
| H6 | **No se aplica.** Es una observación; el gate dice que no hace falta cambiar nada |
| H7 | El kernel de Alon–Krivelevich–Sudakov (`p(x)=1/4+x/2`): abrí arXiv:0710.2106 y cotejalo. Bajá el PDF a `.temp/`, nunca al repo. Si coincide, no cambia nada y anotás página y lugar. Si no coincide, corregilo con lo que dice la fuente. Si no lo podés abrir, queda sin cotejar y lo decís |
| H8 | **No se aplica.** Es una observación sobre cotas holgadas y correctas |
| H9 | Remark 3.8 (iii): la densidad de los `k` tipos es `(1−2α)^{-k}`. Rehacé la cuenta: el texto integra sobre `k−1` coordenadas centradas con la media congelada. Aplicalo sólo si el resultado mostrado de la raíz `k`-ésima, `2eC/(1−2α)`, queda igual |

## Después de editar

1. Compilá con el comando de `paper/v3/LEEME.md` (WSLC y tectonic). Tiene que dar 0 errores y sin referencias rotas. Se
   actualiza `paper/v3/main.pdf`.
2. Extraé el texto del PDF nuevo y buscá `??`, `frac`, `ceil`, `tfrac` sueltos. Leé en el PDF cada pasaje cambiado.
3. Comprobá que los enunciados de los teoremas, proposiciones, lemas, hipótesis y conjeturas no cambiaron: compará los bloques
   `theorem`, `proposition`, `lemma`, `conjecture`, `definition` y `corollary` del `.tex` nuevo con los de `git show HEAD:paper/v3/main.tex`. Tienen que ser idénticos.
4. Actualizá `paper/v3/LEEME.md`: el manuscrito integrado ya tiene el gate de **un agente** de otro modelo (enlace al
   informe) y en «Qué falta» sigue faltando el gate de varios agentes. Corregí el número de páginas si cambió.
5. Escribí `review/2026-12-25/INFORME_menores_v3.md`: una fila por hallazgo, H1 a H9, con aplicado o no, texto anterior, texto
   nuevo, motivo y cómo lo comprobaste.

## Reglas

- El `.tex` se edita sólo con Edit o Write, **nunca por bash, sed ni python**: los escapes se comen las barras.
- Lo mínimo por hallazgo. Sin otras mejoras: lo que veas de paso va al informe.
- Escribís sólo `paper/v3/main.tex`, `paper/v3/main.pdf`, `paper/v3/LEEME.md` y tu informe.
- **No toques `paper/retencion/` ni `paper/unificado/`**: otra sesión los está leyendo. Hay cambios de otros en `documentos/` e `historia/`: no son tuyos.
- Sin `git add`, `commit`, `checkout`, `stash`, `pull` ni `push`. Sin subagentes, sin VM. El repo es público: sin correos privados, IPs ni ids.
- Dudas, a la coordinadora. Cerrá tu turno con un resumen de qué se aplicó y qué no, y la línea `ESTADO: listo para revisar`.
  `entregar_informe` no sirve para este encargo porque no tiene id en Factory: avisame por mensaje.
