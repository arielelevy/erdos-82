# Borrador v3 de arXiv:2608.08169

25/12/2026. Coordinadora. Esta carpeta es un puntero: el texto vive donde lo citan los informes y los gates, para no
tener dos copias.

**Texto:** [`review/2026-12-23/v3_propuesta.tex`](../../review/2026-12-23/v3_propuesta.tex). Es texto de reemplazo para
la v2 (`paper/publicados/arxiv/erdos82_arxiv_v2.tar.gz`), no un manuscrito completo: resumen e introducción, la sección
4.1 con las dos hipótesis convertidas en proposiciones, la prueba del Teorema 1.4 y un apéndice. Al final trae la lista
de los otros catorce lugares de la v2 que hay que tocar al integrarlo.

## Qué afirma

- **Teorema 1.4:** en el modelo por tipos, `F(G) ≥ c√n` con probabilidad `≥ 1 − e^{−c'n^{1/4}}`. `c` no está calculada.
- **Proposición 4.1** (era la Hipótesis 4.1): cota inferior de límite local, vía Barvinok–Hartigan, Teor. 1.4.
- **Proposición 4.3** (era la Hipótesis 4.3): correlación hasta solapamiento `κ ≤ c₀y`, con una constante `K₀` donde la
  v2 pedía `1+o(1)`.
- **Prioridad:** el orden `√n`, las ventanas disjuntas y una cota de la forma de la 4.3 están en el borrador anterior de
  François Charroin, que además da constante explícita. La v3 lo dice.

## De dónde sale cada parte

| Parte | Nota | Gates, cada uno de un agente |
|---|---|---|
| 4.1 | [H](../../review/2026-12-23/H_hipotesis_4_1.md) | cabecera de H; [GATE2_H_K1](../../review/nube/GATE2_H_K1.md); informe 08 del enjambre, a ciegas |
| 4.3 | [I](../../review/2026-12-23/I_hipotesis_4_3.md), [K](../../review/2026-12-23/K_llt_una_copia.md) | [GATE2_4_3](../../review/nube/GATE2_4_3.md); 08 |
| `c√n` | [N](../../review/2026-12-23/N_solapamiento_lineal.md) | [GATE_N](../../review/2026-12-23/GATE_N.md); [GATE2_N](../../review/nube/GATE2_N.md); 09 |
| el texto | | [GATE_v3](../../review/2026-12-23/GATE_v3.md); revisión línea por línea: [123](../../review/enjambre/123_revision_a_mano_de_la_v3.md) |
| cotejo con el borrador de Charroin | | [118](../../review/enjambre/118_borrador_ajeno_web.md) |
| citas contra el texto | | [12](../../review/enjambre/12_cotejo_de_citas.md): Barvinok–Hartigan e Isaev–McKay coinciden; McKay–Wormald sin leer |

## Cambios del 25/12

- Resumen e introducción: la salvedad de que la 4.3 se prueba con factor constante (informe 123, §3).
- Después de la Proposición 4.3: la forma de la cota no se reclama como nueva (informe 118).

## Qué falta antes de que salga

1. **Revisión a mano.** Ningún humano leyó las pruebas nuevas. El texto lo declara.
2. **Compilarla.** En esta PC no hay LaTeX. Un script comprobó referencias, citas, entornos y llaves.
3. **Gate de varios agentes**, que el repo se exige antes de publicar.
4. **Acordar con François Charroin** cómo se presenta: nota conjunta, o v3 que lo cite.
5. Decidir si se menciona la prueba formal de #82 (punto 12 de la lista del `.tex`).
6. Opcional: el refuerzo a `1+o(1)` de 123 §4. No tiene gate.
7. Integrar el texto en el manuscrito de la v2 y reemplazar las macros `\vTwo…` por referencias.
