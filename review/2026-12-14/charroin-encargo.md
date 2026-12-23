# Encargo · frente único · revisión del borrador de François Charroin · 14/12/2026

Objetivo de Lienzo `53b93a1e3d57de7790763538`. Coordinadora y revisora: sesión `2ea66f36` (Claude, opus-5-5).
Pedido de Ariel (14/12) por la supervisora: revisar el borrador de Charroin contra la v2 de arXiv:2608.08169.

## Fuentes, fijadas (no bajar otra versión)

| Qué | Dónde | Huella |
|---|---|---|
| Borrador v0.1 de Charroin, commit `78491047e88514d6b1db773ca35cff3bef85abe3` (13/12/2026, único commit) | `.temp/charroin-78491047/main.tex` y `paper.pdf` | sha256 `fa52b396…8ed8e7` (tex) · `4fd07827…222063` (pdf) · blob git del pdf `5e662ad7…` |
| v2 de arXiv:2608.08169, tal cual se subió | `.temp/charroin-78491047/levy_v2_arxiv.tex` (sacado de `paper/publicados/arxiv/erdos82_arxiv_v2.tar.gz`, sha256 `88aa5a95…7ddc1d`) | — |
| Isaev–McKay 2018 (arXiv:1604.08305) | `documentos/objetivo_2026-11-13/A/pdf/IsaevMcKay2018_1604.08305.pdf` | — |
| Barvinok–Hartigan 2013 (arXiv:1003.0356) | `documentos/objetivo_2026-11-13/A/pdf/BarvinokHartigan2013_1003.0356.pdf` | — |
| Crítica de Dyson–McKay | `documentos/correspondencia_DM_2026-08.md` | — |

⚠ `paper/publicados/regular_induced_typebased.tex` **no es la v2**: se editó después (16/08). La v2 es la del tarball.
Numeración de la v2 (amsart, contador por sección): Hipótesis 4.1 = `hyp:llt`, 4.3 = `hyp:cor`, Lema 4.8 =
`lem:bigoverlap`, Teorema 1.4 = `thm:cond`. Verificalo vos.

## Qué entregar

`review/2026-12-14/charroin/INFORME.md`, en español, con:

1. **Versión y huellas** de lo que leíste (las de arriba, confirmadas).
2. **Hipótesis 4.1 y 4.3, texto contra texto.** ¿El enunciado que Charroin llama «verbatim» (su ec. `hyp41_verbatim`,
   `hyp43_verbatim`) coincide con la v2? ¿Lo que prueba (Teorema 1.2) implica exactamente eso, con los mismos
   cuantificadores (a.a.s. sobre tipos, uniforme en `S`, `t` con paridad, `A_S` de cualquier grado, rango de `κ`,
   escalas `w`, `y`)? ¿Sus citas a la v2 (Def. 1.2, Conj. 1.3, Teor. 1.4, Lema 4.8, «Remark 4.10») apuntan a lo que
   dicen?
3. **Dictamen por pieza**, cada una con: estado (correcta / hueco con arreglo / hueco sin arreglo / no verificable sin
   más fuente), y la **primera brecha o el primer paso verificable** con página del PDF y número de ecuación o lema.
   - (a) Inclinación exponencial: Lema `banach_tilt` (existencia, `ℓ∞`, identidad exacta, cota PL).
   - (b) Isaev–McKay Teorema 4.4, Observación 4.5 y Lema 4.9: transcribí las hipótesis del original y chequeá una por
     una la Proposición `im_thm44` (radios, gradiente, hessiano, `g = Re f`, crecimiento global, término de error,
     `Var(Q₄) = O(1/y)`). Uniformidad en la dimensión `y → ∞` y en `S`.
   - (c) Cola en el toro de dos picos (§2.3, regiones A/B/C): cobertura de todo el toro, constantes, y si los factores
     `y^{O(1)}` se absorben (¿para qué `y`?).
   - (d) Dos copias (§3.1): prewhitener 2×2, `λ_min`, cuatro picos, cola en `T^{2y}`.
   - (e) Acople convexo y factorización de Schur (§3.2), suma sobre `(t₁,t₂)` con Poisson/theta 2D (§3.3): ¿cubre
     todo `(t₁,t₂)`, incluidas las colas fuera de `|Δ| ≤ C₀√log y` y fuera de `Ω_deg`? ¿Uniforme en `κ ≤ 0,25y`?
   - (f) Rango 3 (Lema `halfspace_cos`, Prop. `range3_2step`) y el armado de §4.2 (pesos inversos, rebanadas
     disjuntas, Paley–Zygmund con constante): ¿qué rangos de `κ` cubre cada cota en la escala `y = c√n` y dónde las
     constantes de orden `y` deciden? ¿De dónde sale `c*(p₀,L)` y es un umbral de primer momento con deriva en el
     peor caso?
   - (g) Teorema 1.4 (cumulantes y techo de caja): sólo decir si es necesario para 1.2/1.3 o es aparte.
4. **Qué depende de qué**: tabla `Ω(√n)` / Fourier–Bessel / rebanadas disjuntas ← (a)–(f). Si cae una pieza, ¿qué
   queda en pie (por ejemplo, el Teorema 1.4 de la v2 incondicional sin la mejora a `√n`)?
5. **Identidades auxiliares contra prueba general.** Qué chequea el Lean (según el README y el propio `.lean`, leído,
   no compilado) y qué no. Las auditorías numéricas no son prueba: no las corras.
6. **Literatura**: ¿4.1 ya se seguiría de Barvinok–Hartigan (fórmula gaussiana para márgenes con matriz «tame»)
   o de otro resultado conocido? Si sí, citá el enunciado exacto; si no, por qué no.
7. **Por tipos contra determinista.** Todo esto es sobre `G(n,W)` con `W` lipschitziano: no toca `f(n)` ni #82.
   Separalo explícitamente. Después, la **dirección actual de Ariel fundada en el repo** (cabecera de `AGENTS.md`,
   `MAPA.md`, `documentos/objetivo_2026-11-13/OBJETIVO.md`, `review/2026-12-12/caminos-nuevos.md`), para contestar
   la pregunta de François: constante/cota inferior en modelos por tipos o lado determinista/no lipschitziano. Una
   recomendación, con el porqué.
8. Al final: `PRUEBA:` (qué leíste y cotejaste), `ARCHIVO:`, `RESUMEN:` (cinco líneas) y `ESTADO:`.

## Reglas

- Sólo lectura y papel. **No ejecutes nada del repositorio externo** (ni Python ni Lean). No lo clones, no abras issues
  ni PR, no publiques nada, no mandes correos.
- Cuentas propias de segundos con la biblioteca estándar, si hacen falta, en un `.py` tuyo fuera de `.temp/charroin-*`;
  nada pesado, nada en la VM.
- Sin subagentes ni auxiliares.
- No acepta nada: el borrador queda **sin validar** aunque todo cierre; la aceptación sale de una revisión
  independiente de la coordinadora. No mezcles el dictamen del borrador con el estado de #82.
- Cada afirmación con su cita (archivo y ecuación, o página del PDF). Lo que no pudiste verificar, decilo así.
- Etiquetas del repo: Probado / Reducción / Abierto / Condicional / Medido. No uses «honesto».
- No toques `AGENTS.md`, `MAPA.md` ni `secretos/`.
- Al terminar, avisá a la coordinadora (`2ea66f36-89be-446e-a445-525498771df5`) con `enviar_mensaje` de Lienzo: ruta,
  resumen de cinco líneas y `ESTADO:`. Dudas y bloqueos, también a ella; nunca a Ariel.
