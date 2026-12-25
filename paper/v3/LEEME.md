# Borrador v3 de arXiv:2608.08169

25/12/2026. **No está publicado ni enviado.**

- **Manuscrito:** [`main.tex`](main.tex) y [`main.pdf`](main.pdf), 22 páginas. Es la v2
  (`paper/publicados/arxiv/erdos82_arxiv_v2.tar.gz`) con el texto nuevo integrado.
- **Figura:** `figura_transicion.pdf`, la misma de la v2.
- **Informe de la integración:** [`INFORME_v3.md`](../../review/2026-12-25/INFORME_v3.md): hallazgos, los catorce lugares y
  lo que sigue abierto.
- **Texto que citan los gates:** [`v3_propuesta.tex`](../../review/2026-12-23/v3_propuesta.tex). Quedó como estaba. Si difiere
  de `main.tex`, vale `main.tex`.

## Qué afirma

- **Teorema 1.4:** en el modelo por tipos, `F(G) ≥ c√n` con probabilidad `≥ 1 − e^{−c'n^{1/4}}`. `c` no está calculada; con
  la elección de la prueba, el enunciado es trivial para `n ≤ e^{32}`.
- **Proposición 4.1** (era la Hipótesis 4.1): cota inferior de límite local, vía Barvinok–Hartigan, Teor. 1.4.
- **Proposición 4.3** (era la Hipótesis 4.3): correlación hasta solapamiento `κ ≤ c₀y`, con una constante `K₀` donde la
  v2 pedía `1+o(1)`.
- **Prioridad:** el orden `√n`, las ventanas disjuntas y una cota de la forma de la 4.3 están en el borrador anterior de
  François Charroin, que además da constante explícita. La v3 lo dice.
- **No dice nada de `f(n)`.** Menciona la prueba formal de #82 de Howe, Huffman, Kohlmeyer y Kruer.

## Cómo compilar

No hay LaTeX en la PC. Se usa WSLC con `alpine:3.22` y tectonic. Hace falta red y cerca de 1 GB de RAM libre. En PowerShell,
desde cualquier carpeta:

```powershell
& 'C:\Program Files\WSL\wslc.exe' run --rm --name teorema-tex -m 768M --cpus 2 -v D:/Apps/Teorema/paper:/paper -v teorema-tectonic:/root/.cache -w /paper/v3 alpine:3.22 sh -c "apk add --no-cache tectonic && tectonic main.tex"
```

Para el paper A se cambia `-w /paper/v3` por `/paper/retencion` o `/paper/unificado`. El volumen `teorema-tectonic` guarda los
paquetes de TeX entre corridas. Tectonic no deja archivos auxiliares.

Después hay que mirar el PDF, no sólo el log: extraer el texto y buscar `??`, `frac` y `ceil` sueltos.

## De dónde sale cada parte

| Parte | Nota | Gates, cada uno de un agente |
|---|---|---|
| 4.1 | [H](../../review/2026-12-23/H_hipotesis_4_1.md) | cabecera de H; [GATE2_H_K1](../../review/nube/GATE2_H_K1.md); informe 08 del enjambre, a ciegas |
| 4.3 | [I](../../review/2026-12-23/I_hipotesis_4_3.md), [K](../../review/2026-12-23/K_llt_una_copia.md) | [GATE2_4_3](../../review/nube/GATE2_4_3.md); 08 |
| `c√n` | [N](../../review/2026-12-23/N_solapamiento_lineal.md) | [GATE_N](../../review/2026-12-23/GATE_N.md); [GATE2_N](../../review/nube/GATE2_N.md); 09 |
| el texto nuevo | | [GATE_v3](../../review/2026-12-23/GATE_v3.md); revisión línea por línea: [123](../../review/enjambre/123_revision_a_mano_de_la_v3.md) |
| el manuscrito integrado | | relectura de quien lo integró: [INFORME_v3](../../review/2026-12-25/INFORME_v3.md); gate de **un agente** de otro modelo, pasa como lectura: [GATE_manuscrito_v3](../../review/2026-12-25/GATE_manuscrito_v3.md). Sus hallazgos menores: [INFORME_menores_v3](../../review/2026-12-25/INFORME_menores_v3.md), con el diff revisado por otro agente |
| cotejo con el borrador de Charroin | | [118](../../review/enjambre/118_borrador_ajeno_web.md) |
| citas contra el texto | | [12](../../review/enjambre/12_cotejo_de_citas.md): Barvinok–Hartigan e Isaev–McKay coinciden |

McKay–Wormald 1990 no se leyó y no hace falta: ninguna prueba lo usa.

## Qué falta antes de que salga

1. **Lectura de una persona.** Nadie leyó todavía las pruebas nuevas. El texto lo declara.
2. **El gate de varios agentes** que el repo exige antes de publicar. El manuscrito integrado sólo tiene el de un agente.
3. **Decidir con François Charroin** cómo se presenta: nota conjunta, o v3 que lo cite. Lo decide Ariel.
4. Opcional: el refuerzo a `1+o(1)` de 123 §4. No tiene gate y no está en el texto.
