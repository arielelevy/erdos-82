> **ARCHIVO (25/12/2026).** Copia del README de la raíz a esa fecha: su «estado vigente» ya no rige y sus enlaces
> relativos parten de la raíz del repo. Estado actual: [README](../README.es.md).

# Erdős Problem #82 — estado vigente (23/12/2026): hay prueba formal ajena en Lean, cualitativa

> **Este README dice el estado vigente y nada más.** El registro histórico está en
> [`historia/`](historia/) (la versión previa de este archivo:
> `historia/readme_archivo_2026-08-21.md`) y en las notas fechadas de
> [`documentos/`](documentos/). Última reescritura completa: **2026-08-21**; bloque de estado vigente actualizado el **2026-12-23**
> (todo lo fechado antes, más abajo, es registro de esa etapa y se lee con ese bloque).

**El problema.** Sea `F(G) = max{|U| : G[U] es regular}` (mayor subgrafo *inducido* regular)
y `f(n) = min{F(G) : |V(G)| = n}`. Erdős, Fajtlowicz y Staton (~1980) conjeturaron
`f(n)/log n → ∞`. Planteado ~1980. En diciembre de 2026 apareció una prueba formal ajena (abajo).

```
cota inferior cualitativa f(n)/log n -> infinito            Howe y otros (Lean, sin articulo)
cota con constante        f(n) >= (1/2 + eps)·log2 n        Ramsey diagonal (CGMS 2023)
techo de TODA ruta Ramsey lo mejor alcanzable es 2·log2 n    Erdos 1947 (hom = max(omega,alpha))
cota superior             f(n) <= C·sqrt(n)                  Dyson-McKay (arXiv:2604.08215)
```

**La cota inferior es donde trabaja este repo.** Quedan abiertas una tasa explícita y `f(n) ≥ n^c`.

---

## Estado vigente (23/12/2026)

Lectura de entrada: [`AGENTS.md`](AGENTS.md) → [`MAPA.md`](MAPA.md).

| línea | estado | fuente |
|---|---|---|
| **#82** | Un port público de la prueba de Howe, Huffman, Kohlmeyer y Kruer compila en Lean 4.36.0 (`propext`, `Classical.choice`, `Quot.sound`). Es cualitativa. No es el original; sin artículo ni revisión por pares; gate de un agente | [Recompilación](review/2026-12-23/B_recompilacion.md), [gate](review/2026-12-23/GATE_coordinadora.md) |
| Hipótesis 4.1 y 4.3 de arXiv:2608.08169 v2 | probadas a sus escalas, con gate de un agente. **No salen del repo sin gate multiagente** | [4.1](review/2026-12-23/H_hipotesis_4_1.md), [4.3](review/2026-12-23/I_hipotesis_4_3.md), [LLT](review/2026-12-23/K_llt_una_copia.md) |
| `F(G) ≥ c√n` en el modelo aleatorio | `c` sin calcular, gate de un agente. No dice nada de `f(n)` | [Nota N](review/2026-12-23/N_solapamiento_lineal.md) |
| Tasa de la prueba de Howe | **PARCIAL.** Hay una tasa candidata, no un teorema; falta la tabla de umbrales y no se completa por decisión del 23/12 | [Lectura](review/2026-12-23/L_tasa_umbrales.md), [gate](review/2026-12-23/GATE_L.md), [ola 2](review/factory/2f665948b081-ola-2-a.md) |
| Ramas R y V | los dos primeros lemas probados, con gate de un agente. No acercan una tasa para `F(n)`. Aceptadas con un desvío: un solo frente, sin el reparto de modelos pedido | [Gate](review/2026-12-23/ramas_RV/GATE_RV.md), [ola 2](review/factory/c540774bdffb-ola-2-a.md) |
| Caminos nuevos del 14/12 | B₂ simétrico, E₁ y (P) probados con gate de un agente; los tres primeros lemas (A₀, B₀ y C₀) refutados y T y P cortados con sus lemas probados, también con gate de un agente; A₁, F₀ y D₁ parciales, sin gate. Nada de esto acerca una tasa | [Nota](documentos/caminos_nuevos_2026-12-14.md) |
| Borrador v3 del paper | propuesta interna, sin compilar y sin gate multiagente. Su material nuevo no tiene revisión a mano. Nada enviado a arXiv | [Texto](review/2026-12-23/v3_propuesta.tex), [gate](review/2026-12-23/GATE_v3.md) |
| Borrador de François Charroin | revisado en `db5beb6`; sin validar como conjunto | [Revisión del 23/12](review/factory/53b93a1e3d57-ola-1-a.md), [detalle del 14/12, sobre `7849104`](review/2026-12-14/charroin/INFORME.md) |

Los enlaces de estos documentos y las cuentas chicas de 4.1, 4.3 y las correcciones de Charroin se controlan con el
runner del plugin pruebas-agenticas y `review/factory/53b93a1e3d57-ola-2-qa/pruebas-agenticas.json`. Tarda segundos y
no prueba órdenes asintóticos.

## Estado al 13/11/2026 (registro de esa etapa; «#82 abierto» ya no rige)

La línea activa desde septiembre era la hipótesis fuerte *F chico*
(suponer `F(G) ≤ K log n` y buscar contradicción); (RAM) estaba congelada y no se publicaban papers
intermedios. Lectura de entonces: [`PLAN_2026-08-22.md`](PLAN_2026-08-22.md)
y [`documentos/factory_2026-11-11/CIERRE.md`](documentos/factory_2026-11-11/CIERRE.md).

| línea | estado | fuente |
|---|---|---|
| Reducción a cocientes primos | #82 se reduce a primos de tamaño polinomial con F chico, sin pérdida `log log` (gate cruzado) | `documentos/equipo_2026-10-07/` |
| Familia `Q4[R_r[G]]` | halving entero óptimo → 7/12 uniforme (revisión de un agente) | `documentos/equipo_2026-10-08/CIERRE.md` |
| **Halving `P_L` de pareja fija** | **equivale a #82 en todas sus formas, sin endgame**: `θ=½` (lema `H_r`), `θ∈[½,1)` y `θ<½` (autor + gate de un agente; falta gate multiagente) | `documentos/factory_2026-11-11/` (A, C2, G1, G4) |
| Reducción con pareja variable / descenso | `EST_σ ∧ Q ⟹ #82` (Teoremas U, A, B⁺; autor + gate) — la única forma que aún puede ser más débil que #82 | `factory_2026-11-11/` (C, A2, G2) |
| Cografos | retención mínima = juego finito; constante óptima `8951/15881` hasta grado 9 (autor + gate) | `factory_2026-11-11/` (E2, G2) |
| **Núcleo abierto** | endgame Q; caso mínimo nombrado **Q₀**, un regular menos un vértice. #82 implica Q₀; la transferencia inversa sigue abierta. B1–B7 y FILTRO_2 pasaron el gate G de un agente; el censo sigue sin gate (PENDIENTE-VM) | [Objetivo del 13/11](documentos/objetivo_2026-11-13/OBJETIVO.md), [Camino B](documentos/objetivo_2026-11-13/B/INFORME.md) |
| **Bloques y suma cero (ola 3)** | la dicotomía exacta «solución o paridad obstructiva» tiene contraejemplos; los lifts con cruce c=1 tienen número Ramsey infinito para t≥2. El gate G de un agente confirma el entierro sólo en `s = 2`; con `s` creciente no hay testigo | [Camino C](documentos/objetivo_2026-11-13/C/INFORME.md), [QA de ola 3](review/factory/0708e800e074-ola-3-qa.md) |
| **Techo de Q y gate (olas 1 y 4)** | uniforme con spread ≤ 2, no constante y densidad constante: `F < m^{2/3+δ}` w.h.p. (Camino A, probado módulo gate de un agente; el grave G-A1 ya está arreglado). Es techo de Q: no acerca la cota inferior de #82. El instrumento del gate (`gate_g.py`) corrió en erdos4 el 14/12, con 0 fallas ([registro](codigo/objetivo_2026-11-13/G/qa/erdos4-2026-12-14/LEEME.md)) | [Camino A](documentos/objetivo_2026-11-13/A/INFORME.md), [Gate G](documentos/objetivo_2026-11-13/G/INFORME.md), [QA de ola 4](review/factory/0708e800e074-ola-4-qa-3.md) |

Enterrado con testigo en noviembre: la conjetura EST sin control de spread, «toda obstrucción al
halving es una sustitución», COLAPSO (A1) y la cota 3/5 en cografos. El 13/11 cayó P9 tal como estaba
escrita («h₁ ≥ m/2 en spread 2 falla para m grande»), y N1 dejó de excluir los gadgets por gemelos.
Detalle y retractaciones en el CIERRE. Cómputo: sólo en la VM de Azure (`AGENTS.md`), nunca en la PC local.

La prueba portátil de C se corre con el runner `ejecutar.mjs` del plugin pruebas-agenticas y
`codigo/objetivo_2026-11-13/C/pruebas-agenticas.json`. Su baseline está versionado en
`codigo/objetivo_2026-11-13/C/qa/baseline.json`: permite verificar integridad sin encender la VM.
La comprobación conserva la evidencia remota; no equivale al gate matemático M4.
Las funciones auxiliares de `gate_g.py` tienen pruebas de unidad con entradas de juguete
(`codigo/objetivo_2026-11-13/G/pruebas-agenticas.json`, baseline en `G/qa/`). No corren el gate.

---

## Dónde estaba el proyecto el 21/08/2026 (registro de esa etapa)

| línea | estado | qué falta |
|---|---|---|
| **(RAM)** — Ramsey como piso | **CERRADA** (16/08): capeada por `hom ≤ 2log₂n` | sólo la vara (cómputo) para T2 |
| **paper A** — reducción por spread | **LISTO**, gateado dos veces, 11 pp | decisión de envío |
| **paper B** — R1/Ramsey | **SUSPENDIDO** por su gate (17 bloqueantes) | reescribir el marco |
| **paper unificado** | **PLAN escrito**, pero su apuesta (el lema ventana) se cayó el 21/08 | re-decidir el eje |
| **R1** — C-Ramsey como hipótesis | vivo como material, no como paper | el **balance** de clases |

**Entrada de entonces** (hoy: `AGENTS.md`; `PARA_EL_QUE_SIGA.md` pasó a `historia/PARA_EL_QUE_SIGA_archivo_2026-10-08.md`): [`CLAUDE.md`](AGENTS.md) (hoy `AGENTS.md`) →
[`paper/PLAN_unificado_2026-08-22.md`](paper/PLAN_unificado_2026-08-22.md) →
[`MAPA.md`](MAPA.md) → [`PARA_EL_QUE_SIGA.md`](historia/PARA_EL_QUE_SIGA_archivo_2026-10-08.md) (los entierros con
certificado — el material que ahorra meses) →
[`historia/claude_jornada_2026-08-20_21.md`](historia/claude_jornada_2026-08-20_21.md).

## El paper A, en una tabla

`paper/retencion/main.tex` — *A two-phase contraction reduction for the problem of Erdős,
Fajtlowicz and Staton*. La coordenada es el **spread** `Δ − δ`.

| enunciado | contenido | estado |
|---|---|---|
| Teorema 2.2 + Cor. 2.4 | paso `(ρ,θ)` uniforme con `p>1` + endgame `γ>0` ⟹ `f ≥ n^{(1−1/p)γ}`; y con la forma débil del endgame, la conjetura | **probado** |
| Teorema 2.5 | techo condicional `r ≤ 2^{−1+1/(2γ)}` (`γ=2/3` ⟹ 0,841; `γ=½` ⟹ sin techo) | **probado** (dado `γ`) |
| Prop. 3.2 + Rem. 3.3 | ningún método de primer orden entrega el paso (azar, afín-en-grado, banda por rango) | **probado** |
| Teorema 4.1 | banda por tipo con pendiente 2 en hosts genuinamente heterogéneos | **probado** |
| Lema 4.3 | selección balanceada con masa fija (Banaszczyk + LSV) | **probado** |
| Lemas 4.5/4.6 | enumeración en ventana casi homogénea | **asumidos** (el «paso 1» del 21/08 se cayó — ver abajo) |
| Teorema 4.8 | tipos: `F ≥ m^{2/5−o(1)}` ⟹ la conjetura vale para todos los extremales conocidos | **condicional** |
| §5 | retención adversarial `0,700–0,775` certificada por CP-SAT, criterios prefijados | **medido** |
| Problemas 2.7 / 2.8 | (P) el paso uniforme · (Q) el endgame en spread ≤ 1 | **abiertos** = el problema |

⚠ La numeración es la del `main.aux` compilado (verificada). El `m = 40` da `0,775` — un
vértice **arriba** de `3m/4`, el único de los siete órdenes que no cae en `3m/4` ni un
vértice abajo; queda declarado como medido y sin explicación en §5 del paper.

## El frente activo: el Lema L2.2-ventana — ⚠ el paso 1 se cayó el 21/08

Sigue siendo el único abierto del paper A. **Pero el «paso 1 probado» de la mañana del
21/08 es falso**: afirmaba que el cambio de medida ventana→homogéneo cuesta `e^{O(L²)}`
—*una constante en `k`*— y el paso `k²w²/8 = L²/8` requiere `kw = L`, mientras que la
hipótesis del lema es `w√k ≤ L`; con ella `k²w² = kL²`, o sea **`e^{O(kL²)}`: constante por
vértice, no global**. Medido con script versionado y exhaustivo
([`codigo/l22ventana_paso1.py`](codigo/l22ventana_paso1.py), `k = 5,6,7`): `res/L²` sigue
una ley `c·k^{0,87–1,04}` con ajuste al 2,7 % — **lineal en `k`**, que es la cota corregida
y no la afirmada (y la tabla de la mañana no reproduce: tenía la tendencia en `k` invertida).

Lo que sobrevive: la **estructura** (en un kernel aditivo toda la no-aditividad está en la
forma cuadrática `f^T A f`) y el diagnóstico de dónde está la pérdida (la cota no usa el
centrado `Σf = 0`; para `A` completo el costo sí es `O(L²)`, pero el **peor `A` de la
fibra** cuesta `Θ(kL²)`). Con la constante corregida el paso 1 llega al **Lema 4.6** —el
inferior, que ya tolera `e^{−Ck}`— y **no al 4.5**, el superior, que pide `C` independiente
de `k`. ⟹ **el Teorema 4.8 sigue condicional en pleno, y esto no paga el condicional del
paper type-based.**
Detalle: [`documentos/L22ventana_paso1_2026-08-21.md`](documentos/L22ventana_paso1_2026-08-21.md).

## Correcciones del 21/08 (importan antes de usar el corpus)

1. **«`B_spec` global es falsa en clase» RETIRADA**: su contraejemplo tenía un bug de
   construcción y, bien construido, está fuera de clase con certificado ⟹ la cadena de
   casi-gemelos vuelve a **una** hipótesis.
2. **`(ND-w)` de tamaño resuelto** por el *richness lemma* de KSSS; el Lema 2 (Turán)
   dominado. El frente es el **balance**, no el tamaño.
3. **El WLOG C-Ramsey tiene cap potencial en `C`** — las constantes degradan con `C`.

## Método (lo que hace confiables los números de este repo)

- Cada valor de fitness de una búsqueda adversarial es un **óptimo certificado** por CP-SAT;
  un timeout **descarta** el movimiento, nunca se lee como valor chico.
- **Criterios de aceptación prefijados** antes de correr, y **control de poder** (corrida sin
  la restricción) en todo recocido.
- Cada testigo se **re-verifica** desde el artefacto guardado.
- **Gates adversariales multi-agente** antes de cualquier salida: los tres de agosto
  encontraron 13, 16 y 17 hallazgos bloqueantes que las revisiones a mano no vieron.

## Estructura en agosto (la actual está en «Estructura del repositorio», más abajo)

```
AGENTS.md · MAPA.md · README.md      entrada, mapa de decisión, estado
paper/PLAN_unificado_2026-08-22.md   el plan de esa etapa
paper/retencion/                     paper A (tex, pdf, figuras, resumen de envío)
paper/publicados/ · paper/ram/ · paper/r1b/
documentos/                          notas técnicas (las del 19-21/08 son las vivas)
codigo/ · codigo/resultados_funsearch/   experimentos y datos
historia/                            archivado
```

---

# (histórico, pre-21/08) ## ►►► MAPA DEL REPO — cinco ramas, dos manuscritos, y lo que vale aparte

Este repo no es una línea sola: son **ramas con estatus distinto**, y confundirlas es el
error más caro que se puede cometer al entrar. Primero el diagrama; después, las tablas con
el detalle de cada rama.

### El mapa, de un vistazo

```mermaid
flowchart TB
    P["<b>Erdős 82</b> — Erdős, Fajtlowicz, Staton ~1980<br/>F(G) = mayor inducido regular · f(n) = min F(G)<br/><b>¿f(n) / log n → ∞?</b> · abierto ~46 años"]

    P --> SUP["<b>COTA SUPERIOR</b><br/>f(n) ≤ √(2e)·√n = 2,3316·√n"]
    P --> INF["<b>COTA INFERIOR</b><br/>acá está TODA la dificultad<br/>y acá trabaja el repo"]

    SUP --> DM["Teorema de <b>Dyson–McKay</b><br/>arXiv:2604.08215v3 — ajeno"]
    SUP --> INV["<b>La dirección inversa</b>: ¿√n es ÓPTIMO?<br/>aporte propio, acreditado por D–M"]
    INV --> V1["<b>paper type-based v1</b> · arXiv:2608.08169<br/>anunciada 10/08 con la cota como teorema propio<br/><b>REFUTADA</b> por la crítica D–M del 12/08"]
    V1 --> V2["<b>v2, enviada como replacement</b> 14/08<br/>conjetura de optimalidad +<br/>F ≥ n^(1/2−ε) condicional a (LLT)+(COR)"]

    INF --> TECHO["⚠ <b>TECHO ESTRUCTURAL</b> · Erdős 1947<br/>hom = max(ω,α) no pasa de 2·log₂n<br/><b>⟹ NINGUNA ruta de Ramsey puede resolver 82</b>"]

    TECHO --> RAM["<b>(RAM)</b> — Ramsey como <b>PISO</b><br/>T1 = 0,5356 · T2 = 0,5224 · techo δ* externo<br/><b>CERRADA 16/08</b>: capeada por construcción"]
    RAM --> MS["manuscrito <b>RAM_esqueleto</b><br/>completo en estructura y prosa<br/><b>NO enviado</b> · falta LaTeX + 2 pruebas"]

    INF --> MOD["<b>cruce modular</b> vía M_q<br/><b>CERRADA</b> con razón medida:<br/>su techo es ρ = F_mod / f ≈ 1"]

    INF ==> R1["★ <b>R1</b> — Ramsey como <b>HIPÓTESIS</b><br/>hom ≤ C·log n es GRATIS · la misma dicotomía al revés<br/><b>VIVA</b> · si cierra da n^Ω(1), no una constante"]

    R1 --> P1["<b>(P-1)</b> término principal<br/>HECHA"]
    R1 --> P3["<b>(P-3)</b> duales espurios<br/>cerrada en la diagonal (exacta)<br/>REDUCIDA a <b>(CASI-GEMELOS)</b>"]
    R1 ==> P2["<b>(P-2)</b> error genérico<br/><b>ABIERTA</b> — concentra toda la dificultad"]

    P2 --> LLT["(P-2) no se ACOTA, se CALCULA: es un <b>LLT</b><br/>y el LLT <b>no transporta</b> — el grafo está FIJO<br/>⟹ hace falta una cota inferior <b>sin Fourier</b>"]
    LLT ==> KS["★ <b>k-swaps / A1–A2</b> a escala ω(log m)<br/>la única rama <b>no capeada</b> · τ potencialmente polinomial<br/><b>C4 pasó · C3 falló</b> ⟹ PRIORIDAD MÁXIMA"]

    RAM -.-> LOG
    R1 -.-> LOG
    MOD -.-> LOG
    V1 -.-> LOG
    LOG["★★ <b>LO QUE VALE FUERA DEL PROBLEMA</b> — §9<br/>identidades exactas · lemas de C-Ramsey ·<br/>negativos con certificado · instrumentos y datasets<br/><i>no depende de que la conjetura caiga</i>"]

    classDef viva fill:#dcfce7,stroke:#16a34a,stroke-width:3px,color:#052e16
    classDef frente fill:#fef3c7,stroke:#d97706,stroke-width:3px,color:#451a03
    classDef cerrada fill:#f1f5f9,stroke:#94a3b8,stroke-width:1px,color:#0f172a
    classDef refutada fill:#fee2e2,stroke:#dc2626,stroke-width:2px,color:#450a0a
    classDef valor fill:#e0e7ff,stroke:#4f46e5,stroke-width:2px,color:#1e1b4b
    classDef raiz fill:#ffffff,stroke:#0f172a,stroke-width:3px,color:#0f172a
    classDef hecho fill:#f0fdf4,stroke:#4ade80,stroke-width:1px,color:#052e16

    class P,INF,SUP raiz
    class R1,KS viva
    class P2,LLT frente
    class RAM,MOD,MS,DM,TECHO cerrada
    class V1 refutada
    class LOG valor
    class P1,P3,INV,V2 hecho
```

```
verde  rama VIVA        naranja  el frente abierto      gris  cerrada, con razón
rojo   refutada         violeta  vale aparte (§9)       ══⟹  el camino crítico de hoy
```

### Las ramas de matemática

| rama | la idea, en una línea | estatus | entrada propia | acá |
|---|---|---|---|---|
| ★ **R1** | Ramsey como **hipótesis**: `F ≥ max(ω,α)` ⟹ WLOG `hom ≤ C·log n`, y esa hipótesis es **gratis** | **VIVA** (abierta 2026-08-16). Si cierra da `n^{Ω(1)}`, no una constante | [`R1_INDICE_2026-08-17.md`](documentos/R1_INDICE_2026-08-17.md) | §0 (abajo) |
| **(RAM)** | Ramsey como **piso**: `f ≥ g·log₂n + δ`, dos teoremas sobre la **constante** | **CERRADA** (2026-08-16), y por razón **estructural**: `2·log₂n` la capea | [`PARA_EL_QUE_SIGA.md`](historia/PARA_EL_QUE_SIGA_archivo_2026-10-08.md) · prosa: [`divulgacion/LA_LOGICA_DE_RAM.md`](divulgacion/LA_LOGICA_DE_RAM.md) | §1–§5 |
| **`k`-swaps / A1–A2** | intercambio local a escala `ω(log m)`, donde `τ` es **potencialmente polinomial** | **abierta, prioridad máxima** — es la única no capeada, y R1 desembocó acá. `C4` pasó; `C3` se corrió el 11/08 y **falló** | [`kswaps_plan_2026-08-11.md`](documentos/kswaps_plan_2026-08-11.md) · [`C4_en_la_banda_2026-08-17.md`](documentos/C4_en_la_banda_2026-08-17.md) | §6 |
| **cota superior** | `f(n) ≤ √(2e)·√n`, y la **dirección inversa** (optimalidad) | el teorema es de Dyson–McKay; lo nuestro es la inversa, **condicional** | [`correspondencia_DM_2026-08.md`](documentos/correspondencia_DM_2026-08.md) | §7 |
| **cruce modular** | reformular #82 vía `M_q` (grados iguales mod `q`) | **cerrada con razón medida**: su techo es `ρ(n) = F_mod/f ≈ 1` donde haría falta `≫ log n` | [`reformulacion_rho_2026-08-04.md`](documentos/reformulacion_rho_2026-08-04.md) | §5 |

### Los dos manuscritos — y son papers distintos

| manuscrito | qué enuncia | estado de envío |
|---|---|---|
| **type-based** (la cota superior) · [`paper/publicados/regular_induced_typebased.tex`](paper/publicados/regular_induced_typebased.tex), [`paper/publicados/arxiv/`](paper/publicados/arxiv/) | **v1** — `f(n) ≤ (√(2e)+o(1))√n` como teorema **propio**. ⚠ **REFUTADA**: la crítica de Dyson–McKay del 12/08 desarmó las dos pruebas, se verificó punto por punto y es correcta.<br>**v2** — reposicionada: *conjetura de optimalidad* + Teorema **condicional** `F ≥ n^{1/2−ε}` bajo (LLT)+(COR) + lemas incondicionales nuevos (traza uniforme, overlap grande por anticoncentración, ponderado) | v1 anunciada 10/08 ([arXiv:2608.08169](https://arxiv.org/abs/2608.08169), endorsement de McKay) · **v2 enviada como replacement** (`submit/7951719`, 14/08), tras un gate de tres revisores que cazó un bug de paridad en (LLT) |
| **(RAM)** · [`paper/ram/RAM_esqueleto_2026-08-16.md`](paper/ram/RAM_esqueleto_2026-08-16.md) | `T1 = 0,5356` condicional a (H1) + la vara · `T2 = 0,5224` condicional **sólo** a la vara | **NO enviado.** Completo en estructura y prosa; falta LaTeX y las dos pruebas centrales. Tres gates adversariales, el último cerró **32 hallazgos** ([`GATE3`](paper/ram/GATE3_2026-08-16.md)) |

⚠ **Los dos van en direcciones opuestas** (uno acota `f` por arriba, el otro por abajo) y no
comparten maquinaria salvo el (LLT). No mezclarlos.

### Y aparte: lo que vale sin #82

Buena parte de lo producido **no depende de que la conjetura caiga**: identidades exactas,
lemas sobre grafos `C`-Ramsey, negativos con certificado, instrumentos y datasets.
Está curado en **§9**, y es lo que sobrevive a cualquier decisión sobre las ramas.

### Cómo entrar, según para qué (agosto; hoy se entra por `AGENTS.md`)

```
los entierros, por tema       → historia/PARA_EL_QUE_SIGA_archivo_2026-10-08.md
entender la técnica en prosa  → divulgacion/LA_LOGICA_DE_RAM.md
trabajar en R1 hoy            → documentos/R1_INDICE_2026-08-17.md   (índice único)
el estado de (RAM) al 09/08   → documentos/estado_2026-08-09.md
qué decidir                   → MAPA.md   (sólo vigente; se reescribe, no se apila)
estatus de los dos teoremas   → documentos/ESTATUS_teoremas_2026-08-16.md   (tabla canónica)
lo reutilizable fuera de #82  → §9 de este README
por qué la constante no abre  → documentos/SUBIR_la_cota_2026-08-16.md
```

⚠ **Regla del repo**: ninguna nota declara el estado global; sólo el suyo, y apunta al
estado. El 2026-08-09 se declararon tres estados incompatibles el mismo día.

---

## ►►► La línea (RAM) está CERRADA (decisión del 2026-08-16)

El manuscrito se cierra donde está y la línea **no se persigue más**. Queda como base
para otro camino a #82, no como trabajo en curso.

**La razón es estructural, no de cansancio:**

> `hom = max(ω,α)` no pasa de `2·log₂n` (Erdős 1947) ⟹ **ninguna ruta de Ramsey puede
> resolver #82**: `f(n)/log n` queda acotado por construcción.

Esta línea llegó a `0,5224·log₂n`. Aunque alguien llegara a `2`, **el problema seguiría
abierto**. Por eso subir la constante **no es un camino hacia la conjetura**, y por eso
lo que este trabajo ofrece es *el aparato* —que genera la ganancia sin invocar Ramsey— y
*los límites con certificado*.

---

## §0. ►►► Y una línea NUEVA que sí está viva: **R1** (abierta 2026-08-16)

Cerrar (RAM) dejó ver el reencuadre que faltaba, y es de una línea:

> `F(G) ≥ max(ω,α)` ⟹ si `hom(G) = ω(log n)` **ya está**. Luego **WLOG `hom ≤ C·log n`:
> el grafo es C-Ramsey, y esa hipótesis es GRATIS.**

Es la **misma dicotomía de (RAM) leída al revés**. (RAM) usó Ramsey como **piso**
(`f ≥ g·log₂n + δ`) y por eso quedó capeada por construcción; R1 lo usa como **hipótesis**,
y una hipótesis no capea nada. Le dimos de comer al aparato la información equivocada.

```
techo medido      y* ~ m^{0,51–0,67} sobre 15 perfiles de grado; el mínimo cae en √m
                  control: el perfil plano reproduce el m^{2/3} de KSW  ✓
                  ⟹ si cierra, da f(n) = n^{Ω(1)} — la conjetura con margen, no +δ
gates corridos    hom exacto (CP-SAT) · conteo exhaustivo + pendiente · clases de patrón
                  hasta m=2048 · adversario dentro de la clase        — PASAN los cuatro
probado           11 lemas + 6 refutaciones propias, en documentos/R1_lemas_2026-08-16.md
abierto           la forma débil ES #82. No es un lema pendiente.
```

**El lema central, y explica todo el fenómeno**: `N(u) ⊆ N(v) ⟹ u ≁ v` (si no, `v ∈ N(v)`).
Luego toda cadena de anidación **es un conjunto independiente** — verificado y ajustado: en
el grafo umbral la cadena mide `512` y `α` mide `512`, el mismo objeto. ⟹ *la degeneración
que rompería el conteo y el `hom` grande que la hipótesis excluye **son la misma cosa**.*

**Lemas 9 y 10**: si todos los `y`-conjuntos tienen el mismo número de aristas **mod 2**
—que es exactamente el dual espurio medido en `¼𝟙`— entonces `A_{uv} = x_u ⊕ x_v ⊕ k`, o
sea **dos cliques o bipartito completo**, y por lo tanto **`hom ≥ ⌈m/2⌉`**. Vale para todo
`y ≥ 3` y está verificado exhaustivamente. ⟹ **degenerar cuesta la mitad del grafo**, y con
eso la pieza (P-3) **cierra en la diagonal**.

### ★★ El nudo se volvió teoría de códigos (2026-08-17)

`(P-3)` en su versión **exacta** estaba cerrada, pero es de medida nula; lo que la prueba
usa es la **cuantitativa**, y ésa era *el nudo*. Ahora tiene **fórmula cerrada exacta**:

```
β ≤ √(E_T[g(T)²])                                  Cauchy–Schwarz            Probado
g(T) = 1 − 2·w_{fuera de T}(Σ_{i∈T} r_{v_i})/(m−t) identidad de códigos      exacta a 1e-16
E_T[g̃(T)²]·m = (1/m)·Σ_{u,u'} K̂_t(d(u,u'))        ★ KRAWTCHOUK normalizado  exacta a 1e-12
```

con `r_v ∈ F₂^m` la fila de `v` y `t = y−1`. O sea: **el sesgo de capa es el sesgo del peso
de Hamming de sumas `F₂` de filas** — un enunciado sobre pesos de un código binario. La
diagonal `u=u'` aporta el `1` que `gnp` mide exacto (`E[g̃²]·m = 1,000` a `m = 64…512`), y
el exceso sobre `1` es estructura pura (`umbral` da 4,4 → 71; `2cliques` da `m`).

⚠ Y es **el mismo Krawtchouk** que el repo ya maneja del lado de `Σ^{1/k}` en (RAM).

**⟹ Queda UN enunciado abierto, y está aislado:**

> **(CASI-GEMELOS)** — *Abierto*. ¿Cuántos pares `u ≠ u'` con `d(u,u') ≤ m/log m` tiene un
> grafo `C`-Ramsey? Hace falta `O(m·polylog)`.

**El caso de gemelos EXACTOS sale gratis**: una clase de gemelos es un clique o un
independiente, así que `hom` la acota, y `N₀ ≤ C·m·log m ⟹ β = O(√(log m/m)) → 0`.
⚠ El teorema **no** pide *«no hay casi-gemelos»* —eso es falso: explotar un `C`-Ramsey da
`m/2` pares de gemelos y **sigue siendo `C`-Ramsey**— pide **conteo**.

⚠ **Etiqueta: Reducción, no Teorema.** Detalle completo, con qué está Probado y qué
Verificado paso por paso: [`R1_teorema_estabilidad_2026-08-17.md`](documentos/R1_teorema_estabilidad_2026-08-17.md).

### ★ La ley de intercambio `Q(hom)`, medida con `hom` certificado

`Q = E_T[g̃²]·m` (genérico `1`, máximo `m`). Barriendo un objetivo de `hom` y certificando
cada punto con **CP-SAT** (óptimo, conjunto verificado a mano):

```
m = 128  (umbral C-Ramsey 17,5)        m = 256  (umbral 20,0)
hom 25 → Q 4,24    hom 43 → Q 13,5     hom 30 → Q 4,64    hom 74 → Q 16,4
hom 27 → Q 4,49                        hom 45 → Q 7,05
```

> **`Q ≈ 4,2–4,6` en `hom ≈ 25–30`, IGUAL a `m=128` y a `m=256`.** El mismo múltiplo del
> umbral da el mismo `Q` **absoluto** ⟹ `Q/m` se parte al medio cuando `m` se duplica:
> **`Q` no crece con `m`.** Y llegar a `Q = 0,1m` cuesta `hom ≈ 0,3·m` — **lineal contra el
> `O(log m)` que la clase permite**, un margen de `m/log m`.

⟹ **(CASI-GEMELOS) sobrevive el ataque adversarial.** ⚠ **Verificado, no Probado**: ningún
punto certificado cayó *dentro* de la clase C-Ramsey (el adversario nunca bajó el `hom` real
hasta `2,5 log₂m`), y el recocido no es exhaustivo.

**Las otras dos monedas, medidas:** hundir el **conteo** cuesta `hom` (9/9 con `hom`
certificado — ⚠ *esa* ley es sobre el conteo `N_y`, **no** es la `Q(hom)` de arriba, que es
sobre el sesgo de capa: objetos distintos); y bajar **`F`** cuesta **spread de grados**
(`F` 10→8 y lo único que se mueve es el spread 9→12). Eso explica por qué todas las
construcciones extremales conocidas son perfiles heterogéneos.

### El estado de la prueba

```
(P-1)  término principal        HECHA
(P-3)  duales espurios          CERRADA en la diagonal (exacta) ·
                                REDUCIDA a (CASI-GEMELOS) en la versión cuantitativa
(P-2)  error genérico           ABIERTA — y concentra toda la dificultad:
                                pide cancelación de raíz cuadrada uniforme en θ
```

⚠ **La reducción de `(P-2)` a conteo de COLISIONES está REFUTADA (17/08)**
(`documentos/R1_p2_colisiones_refutada_2026-08-17.md`). La identidad
`∫|Φ|² = #{(T,T') : d(T)=d(T')}` es exacta y no se toca, pero el Cauchy–Schwarz que la
consume pierde **`≈ y^{(y−2)/4}`**: medido `1,2 · 5,0 · 22 · 350` en `y = 4,6,8,10`, y la
razón es `√(p_col)/p_eq`, que **no contiene `m` ni al host** ⟹ ningún `m` la salva. Y
`gnp` —que **maximiza** los vectores de grado distintos— ya la incumple por `350×`, así que
*«un `C`-Ramsey realiza muchos vectores de grado distintos»* **no puede arreglarla**: la
verdad no pasa el criterio. Tampoco sirve subir a `L^{2k}` ni localizar (el pico cuesta
`p_eq^{1/2k}`). **Lo que queda en pie es excisar el pico: arcos menores / Weyl sobre `Φ`.**

**★ Y el techo de la ventana quedó DERIVADO**: el blanco `m^{y/2}·polylog` **es** el piso de
fluctuación `√(C(m,y))`, y está debajo del término principal sólo si `m ≳ (π/2e)·y²`, o sea
**`y ≲ 1,3·√m`** (verificado con conteos exactos; cruce en `y ≈ 7` a `m = 20..30`). Arriba de
ahí la arquitectura no afirma nada — blanco **vacío**, no falso. El objeto, en cambio, está
bien: `E_θ[|Φ|]/N_y` baja `1,93 → 0,85` con `m = 20..30` a `y = 6` (⚠ cota inferior, no
certifica `(P-2)`).

**★★ El detector de duales era CIEGO, y ya está arreglado**
(`documentos/R1_p2_instrumento_2026-08-17.md`). El recocido en `θ` de `R1_p2_offdiag` no
encuentra duales **exactos**: a `m = 128, y = 21` la verdad vale `|Φ(¼𝟙)|/Φ(0) = 1,0000` —por
aritmética exacta, con `y` impar `e(S) = C(y,2) − a(y−a)` es constante mod 2— y el recocido
informa `0,0105`, o sea «en el piso, sin degeneración». ⟹ **`R1_INDICE §10(C)` queda
retirada** y (D) baja con ella. **El arreglo sale de (P-3)**: los duales exactos sólo pueden
tener `θ_i ∈ {0,½}` o `θ_i ∈ {¼,¾}`, y como `Φ` es simétrica en las coordenadas de `θ` sólo
importa **cuántas** toman el valor alto ⟹ la lista completa tiene **`O(y)` puntos, no `4^y`**.
Poder demostrado: `1,0000 = 200×` piso en los degenerados, **246/246 filas**, todo `y` y las
dos paridades. Con él, dentro de la banda (`m ≤ 4096`, `y ≤ 1,3√m`) los hosts en clase se
quedan en el ruido.

**★★★ Y la jerarquía de arcos ES la jerarquía de clases de patrón.** El blanco puntual
«`|Φ| ≤ m^{y/2}polylog` fuera de los dos duales» es **falso y falla en `gnp`**
(`θ = (¼,0,…,0)` da `2^{−(y−1)/2}`, cuatro órdenes sobre el blanco). El máximo sobre hosts no
degenerados cae **siempre** en un patrón de **una** coordenada distinta, donde la fase colapsa
a `¼·deg_S(v)` ⟹ `|Φ|/Φ(0) = |E_S[i^{deg_S(v)}]|`: el arco de orden `w` **es** la clase de
patrón de orden `w` (`w=1` = Lema 2 / Turán, `w=2` = Lema 3 / anidación). ⟹ **`(P-2)` y
`(P-3)` cuantitativo son la misma pieza, ordenadas por `w`**, y el hueco `w ≥ 3` pasa a ser
**el** frente.

**★★ Y los arcos son colas gaussianas ⟹ no son la obstrucción**
(`documentos/R1_p2_arcos_2026-08-17.md`). El pico de `W = |E_gnp[Φ]|/Φ(0)` es gaussiano de
desvío `σ = 1/(π√(y−2))`, y excisando `k` desvíos el arco de orden `w` aporta
`Q(w)/Q(0) ≈ λ^w/w!` con `λ = y·P(|N(0,1)|>k)` — una cola de **Poisson** en `w`. Con
`k = 2√(log y)` (un factor `√log y` sobre el ancho del pico) **todos los arcos juntos aportan
`O(1/y)` del término principal, y sale gratis**. Verificado con muestreo por importancia:
control `2Q(0)/p_eq = 0,70–0,73` estable en `y`, y `Q(1)/Q(0)` medido siempre **por debajo** de
`y·P(|N|>k)` (es cota superior). ⟹ **el blanco se repara cambiando el RADIO de excisión, no el
nivel**, y lo que queda como obstrucción de `(P-2)` es la **fluctuación** `|Φ_G| − |E Φ|`, o sea
cancelación de raíz cuadrada para el host concreto — donde viven el piso `√(Φ(0))` y el techo
`y ≲ 1,3√m`.

**★★★ Y ahí `(P-2)` resulta que NO SE PUEDE ACOTAR: es un teorema local**
(`documentos/R1_p2_es_LLT_2026-08-17.md`). El blanco es `p_eq ≈ y^{−y/2}`, que en toda la banda
(`y ≫ log m`) es **superpolinomialmente chico en `m`**. Cuatro rutas por valor absoluto, cuatro
pérdidas exponenciales en `y`: colisiones + Cauchy–Schwarz (`y^{(y−2)/4}`), momentos `L^{2k}`
(`p_eq^{1/2k}`), **Weyl** (da `m^{−1/2}` y es **plano en `y`** — medido `0,31–0,40`, con
`cota/blanco` creciendo `5 → 25 → 100`; e **iterar empeora**, porque Cauchy–Schwarz repetido
degrada el ahorro doblemente exponencial), y el **peel por clases de patrón** (`c^y`, `c ≈ 0,6`
medido). ⟹ **el error no se acota, se calcula**, y eso es un LLT:
`P(d(S) = c) = (1+o(1))·g(c)` uniforme en la ventana central, que controla el error **relativo**
y nunca compara una cota absoluta contra `y^{−y/2}`. ⚠⚠ **No es progreso: es identificar la
herramienta** — `(P-2-LLT)` es el mismo enunciado y sigue abierto.

**★★★ Y el (LLT) no transporta; pero R1 sólo necesita una cota INFERIOR**
(`documentos/R1_LLT_no_transporta_2026-08-17.md`). Chequeado contra los enunciados: MW90 /
Liebenau–Wormald (`arXiv:1702.08373`), la propia Hipótesis 4.1 del paper type-based y
Sah–Sawhney (`arXiv:2006.11369`) tienen **todos** la aleatoriedad en las **aristas**; en R1 el
grafo está **fijo y adversarial** y lo aleatorio es el **`y`-conjunto**, así que `d(S)` es un
funcional **cuadrático** de `1_S` con suma fija — **sin independencia ni linealidad, no hay nada
que perturbar**. Único puente parcial: la *transference fixed-size ↔ independent* de
Sah–Sawhney, pero es escalar y sobre `G(n,p)`.

Y de esa comparación sale lo que vale más: R1 quiere `N_y ≥ c·N_y^pred`, **un solo lado**,
mientras que las cuatro rutas muertas acotan el error de un desarrollo **asintótico** (dos
lados). ⟹ **la pared es una propiedad de la arquitectura de Fourier, no del problema**, y
`(P-1)+(P-2)+(P-3)` prueba **más** de lo que R1 necesita. ⚠ Con precisión: una cota inferior
*por Fourier* choca igual; la esquiva una cota inferior **sin Fourier** — concentración
(«muchos conjuntos con spread `≤ c√(y log y)`») más **movimientos locales**. Es decir: **la
línea `k`-swaps**, ya abierta, a escala `ω(log m)`.

⚠⚠ **Corregido el mismo día** (`documentos/R1_C3_ya_estaba_decidido_2026-08-17.md`): **`C3` no estaba sin correr — se
corrió el 11/08 y falló** (`kswaps_B2` §2: `A2` sola da `τ = Ω(2/(1−t)) = O(1)`, `≈18` y sin
crecer con `m`). Pero **`C3` (rama estructural de la dicotomía) y `C4` (disponibilidad de
descenso local) son mecanismos distintos**, y la ruta de la cota inferior usa **`C4`, que
pasó**. Lo accionable es **llevar `C4` a la banda** — y la propia aritmética de `C4`
(`c_k = k/log₂(1/p_k)`) pone el precio: `c = 3 → k = 7`, `c = 4 → k = 11`, o sea **`k` tiene
que crecer (`~√m/log m` en el techo), y la enumeración completa topa en `k = 4`.**

⚠ **Dos hallazgos de R1 que tocan a (RAM):**

1. **`λ` (= `B_spec`) no controla el conteo a una escala fija.** Refutado con certificado:
   hay hosts con `λ` dentro del rango de `gnp` (`0,93` y `0,95` contra `0,85`/`0,95`) que
   hunden `y = 7` por **45× y 110×**, con `hom = 6` certificado por CP-SAT.
   ✅ **Chequeado contra la cadena y CERRADO**: con el estadístico que sí discrimina
   (`Σ|λ·corr|`), los siete adversarios que cumplen (H1)+(H2) caen en el rango sano
   (`0,145–0,537` contra `0,371` de `gnp`), y el único patológico (`98`/`1680`, peor que
   el twin) **viola (H1)**. La cadena es robusta y **(H1) tiene poder real**.
   ⚠⚠ **Y el alcance de esa refutación se acotó el 17/08**: `y = 7` a `m = 28` es `1,32·√m`,
   o sea **pasando el techo derivado**, donde el piso de fluctuación ya es `5,9×` el término
   principal — ahí un `110×` es **compatible** con que `(P-2′)` valga. **Dentro** de la
   ventana el mismo adversario deja `ϱ ∈ [0,75, 1,63]`, o sea nada. Y a `m = 28` la ventana
   **está vacía** (`2,5·log₂m ≈ 12` contra `1,3√m ≈ 7`), así que ese experimento **no puede**
   decidir el punto. Para (RAM) cambia poco (`y = c·log₂m` está bien adentro); para R1 decide
   si `(P-2)` es **por escala** o **existencial en `y`**, que es la diferencia entre una
   prueba de Weyl y una con acoplamiento entre escalas. Es el próximo paso de R1.
2. **Redondear `y` al `≡ 1 (mod 4)` más cercano es gratis, y compra robustez.** El
   handshake fuerza `y·r` par: con `y` impar sólo hay `r` pares, y con `y ≡ 3 (mod 4)` el
   blanco queda además descentrado. Medido: `log ϱ ≈ +0,30` (par) / `−0,20` (`1 mod 4`) /
   `−0,70` (`3 mod 4`), y **el adversario eligió `y ≡ 3 (mod 4)` en 23 de 23 corridas**
   independientes (5 tamaños, 2 modos). Cambiar `y` en `O(1)` no cuesta nada.

Índice único de la línea: [`R1_INDICE_2026-08-17.md`](documentos/R1_INDICE_2026-08-17.md) ·
estabilidad: [`R1_teorema_estabilidad_2026-08-17.md`](documentos/R1_teorema_estabilidad_2026-08-17.md) ·
lemas: [`R1_lemas_2026-08-16.md`](documentos/R1_lemas_2026-08-16.md) · criterios fijados
antes de medir: [`R1_criterios_2026-08-16.md`](documentos/R1_criterios_2026-08-16.md).

---

## 1. Los dos teoremas, y de qué cuelga cada uno

Tabla canónica ([`ESTATUS_teoremas_2026-08-16.md`](documentos/ESTATUS_teoremas_2026-08-16.md)).
**Ninguna otra nota del repo declara este estatus: todas apuntan acá.**

```
                       T1 = 0,5356              T2 = 0,5224
─────────────────────────────────────────────────────────────────────────────
(H1) gap de gemelos    HIPÓTESIS, y es          eliminada por los bancos
                       PERMANENTE (§4(d))       de books

(H2) clase espectral   cerrada — el corte la entrega POR CONSTRUCCIÓN
                       (⚠ falta ESCRIBIRLO: el manuscrito aún la enuncia)

tres ítems mecánicos   —                        cerrados (Bloque B)

la vara                Medido, margen 0,79 %    Medido, margen 2,45 %
─────────────────────────────────────────────────────────────────────────────
⟹ ESTATUS             Condicional a (H1)       Condicional a LA VARA
                       + la vara                 y a nada más
```

- **T1**: `F(G) ≥ (½+δ)·log₂n` para todo `δ < δ* = 0,0356`, en hosts sin pares
  casi-gemelos.
- **T2**: `f_𝒞(n) ≥ 0,5224·log₂n` sobre la clase `𝒞`. Excedente **`+0,0031`** sobre el
  piso heredado `g = 0,51929`.

⚠ **Ninguno de los dos está Probado**, y **T1 nunca fue incondicional** — el que estuvo
mal etiquetado así fue T2.

**T1 no puede ser incondicional, y eso está probado.** §4(d) del esqueleto muestra que la
vía estructural (bancos de books) **sí** elimina (H1) pero **no conserva `δ`**:

```
con (H1) asumida    δ* = 0,0356  ⟹  0,5356      (T1)
eliminando (H1)     δ′ = 0,0224  ⟹  0,5224      (T2)
```

⟹ *"T1 sin (H1)" no es una meta pendiente: **es T2**.* No son dos resultados
independientes, son el mismo con y sin pagar el peaje de `0,0132`. La mejor forma
posible de T1 es un condicional limpio a (H1), y se alcanza **probando la vara**.
**T2 sí puede llegar a incondicional**: le falta sólo la vara.

**Qué es (H1).** `⟨z_u, z_{u′}⟩/n ≤ 1 − 2ε₀`, **de un solo lado**. La violan exactamente
los pares casi-gemelos; los anti-gemelos la cumplen. Los hosts medidos la cumplen con
holgura grande: el verificador del gate midió `0,19` contra el umbral `0,91` sobre la
población correcta. Es una clase natural y verificable, no una condición artificial.

⚠ **`b₀ = 0,20` NO es el `ε₀` del gap de gemelos.** El nombre `ε₀` designaba dos objetos
distintos —el gap de gemelos y el exponente del corte espectral— y confundirlos da
`κ = 0,0170`, por debajo de `δ*` **y** de `g − ½`: mata los dos teoremas por colisión de
nombres. El exponente del corte se bautizó **`b₀`**, banda `(0,1424, 0,45)` no vacía,
fijado en `0,20` (`κ = 0,05`, margen `1,40×`).

## 2. La vara — la única cosa matemática que falta

Es la pieza con etiqueta **Medido, no Probado**, y es de la que cuelgan los dos teoremas.
Formalmente es **`(H_w-cond)`**, cuya versión **en media está probada incondicional**.

**No es un número fijo: depende de `δ`.**

```
T1 (δ* = 0,0356)   vara 1,90995   peor punto certificado 1,895   margen 0,79 %  (1,18× en δ)
T2 (δ′ = 0,0224)   vara 1,94143   peor punto certificado 1,895   margen 2,45 %  (1,88× en δ)
```

⚠ **Las dos lecturas hay que darlas juntas**: `0,79 %` en unidades de `Σ` suena fatal y
`1,18×` en unidades de `δ` suena cómodo, y **ninguna sola es fiel** — son el mismo hecho.
El *"2,8 %"* era contra la vara de `δ = 0,0202`, y el *"3×"* nunca fue un margen contra
la vara.

**Lo medido:**

- `Σ^{1/k} = 1,62–1,88` sobre la curva operativa (`k = 3..7`), tres familias, **5/5** en
  los dos hosts sanos.
- El control adversarial (`twin`) **supera** la vara en `k = 4,5,6` ⟹ el criterio **no**
  se cumple por vacuidad.
- Tendencia en los pesos que sostienen la vara: **`ϱ_eff ≈ 0,087`, plano de `k = 12` a
  `k = 24`** (DFT en `BigFloat`), contra un umbral de `0,910` — un orden de magnitud.
  El crecimiento hacia 1 existe pero vive en los pesos extremos (`w = 0,1`), que son
  **regalables**: la prueba no los necesita.

⚠ **La vara geométrica por vértice está muerta.** La DFT hasta `k = 80` mostró cola
**polinomial** `~k^{−0,9}` ⟹ la tasa **→ 1** y cruza en `k ≈ 80`. La extrapolación
geométrica previa (`ρ∞ ≈ 0,90`, *"margen 28 %"*) queda **retirada**. Lo que sobrevive es
la formulación **agregada** (P1-frac): barra constante sobre un promedio, con margen que
**crece** con `k`.

**Cómputo abierto (no alimenta conclusiones).** Al cerrar la línea se recortó la corrida
de celdas `noresu` en la VM: se dieron de baja los nueve procesos `titan` y quedaron
siete `bestia` (`k = 7,8,9`) con los 16 cores. Lo que entregan al cerrar es margen
(`0,79 % → ~10,8 %` para T1) y la tabla de tendencia hasta `k = 9` sobre notas ya
escritas. **Deallocar la VM cuando terminen.**

## 3. El techo `δ*` es EXTERNO — no se optimiza

`δ* = 0,0356` no es una limitación de nuestras cuentas: es una **envolvente de Ramsey
off-diagonal** en `λ ∈ [2,3]`, con **mínimo plano** ⟹ mejorar un `λ` solo no compra nada.
Subirlo pide `R(k, 2,56k) ≤ 7,106^k`.

```
binding DERIVADO (no supuesto):  s = ½, t = 0,6225, p = 0,8112, λ* = 2,56, base 7,106
NO es λ = 3,6 / 9,304 — eso es el TECHO (borde de la zona libre, p = 0,6125), otro objeto
```

**Cinco confirmaciones independientes** de que el techo es externo: la envolvente misma;
que los bancos son min-max y suben el piso pero nunca el techo; que pivotes+increment
está incluido en GNNW; que el extremo `K(p→1)` no lo mueve; y que `δ*(q)` es no
decreciente ⟹ `q = ½` es peor caso **probado**.

⚠ **Mejorar la diagonal de Ramsey no abre nada**: tiene `+17,9 %` de holgura en el
binding y `λ_bind` nunca baja de `~2,16`. Además **juega en contra**, porque sube el piso
heredado.
⚠ `γ₀` en layercake §2(v) es el gap de gemelos, **no** la `γ` de la curva `δ*(γ)`.

**Vida útil del resultado**: la ventana de mejora del piso de Ramsey que se tolera es
**`8,2 %` para T1** y **`0,79 %` para T2**, contra un salto histórico CGMS→GNNW de
`4,8 %`. Finita y medida.

## 4. El aparato — qué se construyó, y qué es reutilizable

**En una frase.** Una identidad exacta convierte energías de sesgos de Fourier en un
estadístico χ² de equidistribución por celdas; sobre esa identidad se montan una
transferencia de momentos, un input espectral de host y un argumento de Markov. Con eso
se cuentan los subconjuntos que inducen subgrafos regulares clasificándolos por su patrón
de adyacencia (**"traza"**) a un conjunto testigo — **sin invocar Ramsey en ningún paso**.

Los mecanismos están escritos para leerse sueltos en
[`paper/ram/RAM_esqueleto_2026-08-16.md`](paper/ram/RAM_esqueleto_2026-08-16.md) §1:

| mecanismo | qué hace, y su límite medido |
|---|---|
| **Identidad de Parseval para trazas** | traduce energía de sesgos de Fourier en un χ² de equidistribución por celdas. Exacta, `≤ 6e−14`. Límite: si reemplaza al argumento espectral, pierde `√m` |
| **El principio de no expandir** | expandir en una base y acotar término a término puede dar una cota que **crece cuando el objeto decrece** (medido: cota `×8` arriba, objeto `×6–12` abajo), porque destruye independencia estructural o identidades exactas |
| **Matar una suma sobre patrones condicionando** | baja una dependencia exponencial a polinomial |
| **Los pisos de fluctuación** | cuatro veces una cota resultó insatisfacible por estar debajo de un piso (CLT plano en el orden; diagonal `(2^ℓ−1)/n`), y **una de esas veces el defecto estaba dentro del lema escrito para reparar la anterior** |
| **Re-centrado por pares con perfil estimado** | saca estructura espectral sin costo en bits; el estimado iguala al oráculo |
| **Both-sides** y **composición off-diagonal** | del lado combinatorio |

**Estado de la cadena al cierre**: **4 lemas maestros + 1 prueba larga (S1.1) + 1
hipótesis de host ((H1), y sólo para T1) + 1 Medido (la vara)**. La identidad
`ε₂(F) ≡ Q(F)` —la energía de (EB-Ψ) **es** el χ² de trazas— sacó del camino crítico
H-cola, el colapso-instancia y la hebra (H̄)/B.2, que van a apéndice. Todo el lado
probabilístico descansa en **un** parámetro de host, `B_spec`, y **(F-recentrado) está
completo**: el corte lo entrega por construcción (F.4).

**(H2) dejó de ser hipótesis.** La entrega el corte espectral por construcción: la
uniformidad en escala está cerrada —la recursión no baja, termina en `m_f = n^{0,968}`—,
la referencia del corte cae en banda, su rank medido es `2`, y el Lema F.3c′ cubre la
banda ancha. (H2) va sobre la matriz **re-centrada**, con sustraendo `Σ_u‖x_u‖⁴` (**no**
`m³`): sobre la matriz de **signos** es falsa en casi toda la clase (spike de rango uno
`Θ((2q̄−1)²m)`, medido `41,98` a `q̄ = 0,570` contra `3,97` a `q̄ = ½`).

**Qué falta escribir** (sin ideas nuevas, todo redacción):

```
(H2) por construcción en la Definición 3.1      la tercera rama de la tricotomía
F.3c′ en banda ancha                             la nota de re-entrada
re-etiquetar B.2 de Medido a Probado             LaTeX: los 2 lemas centrales + referencias
```

El esqueleto (`paper/ram/RAM_esqueleto_2026-08-16.md`) está **completo en estructura y
prosa**: enunciados con sus etiquetas, mecanismos (§1), la sección técnica en prosa (§3),
los entierros con certificado (§4) y el trabajo relacionado (§5). Cuatro revisiones a
mano y tres gates adversariales; el último cerró **32 hallazgos**
([`paper/ram/GATE3_2026-08-16.md`](paper/ram/GATE3_2026-08-16.md)), incluidos dos que cambiaban
enunciados. Validaciones con scripts y logs: [`paper/ram/validaciones/`](paper/ram/validaciones/)
([gist público](https://gist.github.com/arielelevy/fb3bf43fa8f6afeb22c0ea5b9298a06f), 44
archivos).

⚠ **`n₀` es enorme**: `log₂n₀ ~ 10⁴–10⁶`, dominado por el layer-cake (y AKS como segundo
generador del umbral).

## 5. ★ Los entierros con certificado — lo más valioso que queda

Esto es lo que ahorra meses. Cada uno tiene prueba o refutación medida, no impresión.

**Dieciséis herramientas descartadas**, en cinco categorías
([`nota_structural_intractability_draft_v0.md`](documentos/nota_structural_intractability_draft_v0.md)):
contenedores, pseudoaleatoriedad rala, métodos aditivos, entropía, graphons, DRC,
Malliaris–Shelah, polinomios lorentzianos, TDA, cuerdas, física, ergódica…
⚠ **La razón que dábamos era falsa**: decíamos que la construcción extremal es heterogénea
*"en su perfil de probabilidades, no en sus grados"*, y AKS §3.1 usa `p_i = 1/4 + i/(2n)`,
o sea que **los grados esperados varían por factor 3**. La razón correcta hay que darla
técnica por técnica.

**Cuatro obstrucciones con adversario explícito** (esqueleto §4): incremento de densidad ·
cancelación de signos (entierro **parcial**: sólo niveles pares y bajo `t^ℓ > 2ℓ²/(m−ℓ)`) ·
pivotes+increment · quitar (H1) conservando `δ`.

**Prömel–Rödl, enterrado sin depender de su constante**: `hom ≤ c₁log n ⟹ c₂log n`-universal
incluye `K_N`, luego `hom ≥ c₂log n`; con la hipótesis de rama queda **`c₂ ≤ c₁`**. La ruta
**nunca certifica más que su propio umbral de activación**.

**Del proyecto viejo, cerrado con razón**: el cruce modular (su techo es `ρ(n) = F_mod/f`,
medido `≈ 1` donde haría falta `≫ log n`) · `N_{≥7} ≥ 31` por el método de D–M (pide
≫10⁸ testigos) · Fourier L1 sobre `Z₄` (criterio cierto y **vacío**: techo `0,097n`) ·
lift de Gallai `Z/2→Z/4` (libertad `O(1)` contra déficit `≈ n/4`, plano hasta `n = 1024`) ·
`(H)`/`⌊m/2⌋` (refutadas con infactibilidad certificada) · Weisfeiler–Leman (refinamiento
totalmente discreto en los 6 minimizadores certificados) · la ruta algorítmica (los
testigos son genéricos) · método del círculo, Chevalley–Warning y Fourier mod 4, que se
detienen **en el mismo lugar** —el factor `x_v`—, y por eso el análogo **no inducido** sí
es teorema.

**De (RAM)**: DRC · cancelación de signos · pivotes+increment como palanca de techo ·
bancos para subir `δ*` (min-max) · quitar gemelos de T1 vía bancos (capea `δ`: T1 sería
falso) · matar a Schur (pierde `2 ≤ w ≪ log m`) · subir `ℓ/y` · Chuffed (no sobrevive a
CP-SAT paralelo) · re-derivación barata de (TD) (tres rutas → `m^{c−½}`).

## 6. La puerta que queda abierta — y está lista para usarse

**`k`-swaps / A1–A2 a escala `ω(log m)`** ([`kswaps_plan_2026-08-11.md`](documentos/kswaps_plan_2026-08-11.md)).
Es la **única línea viva que no está capeada**: abandona la dicotomía por books —que a esa
escala **no puede** cerrarse— y se re-arma sobre A1/A2, donde `τ` es **potencialmente
polinomial** (`n^c`, no `log n`).

**Y los criterios están fijados de antemano y sin correr**, que es lo caro de hacer bien:

> **C4 (barato, primero).** Greedy sobre `k`-swaps de granularidad 1 **enumerados** —no
> muestreados: el muestreo mide *buscabilidad*, no *disponibilidad*—. La fracción de
> conjuntos con bajada debe **crecer con `k`** a `c` fija en `y = 12`.
> **Control de validez incorporado**: `k = 1` debe reproducir el `0–4 %` de
> `medir_steering`; si no lo hace, el script no es comparable y **no se lee nada más**.
> `contar_kswaps` ya los enumera (109 para `k=2`, 1435 para `k=3` a `m=40, y=10`).

> ⚠⚠ **C3 ya se corrió (11/08) y FALLÓ** (`kswaps_B2` §2: `τ = O(1)`, `≈18`, sin crecer con
> `m`) ⟹ su consecuencia —«rediseñar la dicotomía»— ya está disparada. Queda como enunciado del
> criterio, no como tarea. Ver `documentos/R1_C3_ya_estaba_decidido_2026-08-17.md`.
>
> **C3 (el decisivo, binario).** La negación del perfil a `y = ω(log m)` debe producir un
> `τ` **creciente en `y`**. Si `τ` queda `O(1)`, **hay que rediseñar la dicotomía, no
> ajustar constantes**.

⚠ **Hueco conocido de `log m`**: la rama estructural da `O(1)` donde el boost necesita
`Θ(log m)`. No es una línea lista para cobrar; es una línea **con la pregunta bien
planteada**.

**Otras dos retomables**: la línea **(LLT)** (ruta perturbativa sobre
McKay–Wormald/Liebenau–Wormald, ventana casi homogénea) y **(BOOT′ v2) / T1-RLCD**
(`F ≥ 2,34√m` en la ventana estrecha; T1 ⟸ RLCD vía el determinante de codegrees).

## 7. La cota superior, y el paper enviado

```
f(n) ≤ (√(2e)+o(1))·√n = 2,3316·√n     TEOREMA DE DYSON–McKAY (arXiv:2604.08215v3)
```

**Estado propio, sin adornos.** La v1 de nuestro paper type-based
([arXiv:2608.08169](https://arxiv.org/abs/2608.08169), anunciada 2026-08-10, endorsement
de McKay) enunciaba esa cota como teorema propio; la **crítica de Dyson–McKay del 12/08
la refutó**, se verificó punto por punto y es correcta: las dos pruebas de la v1 no
cierran. Su v3 probó la cota por vía logística, dejando explícitamente la dirección
inversa (correspondencia privada).

La **v2 está enviada como replacement** (`submit/7951719`, 14/08), reposicionada:
**conjetura de optimalidad + Teorema condicional `F ≥ n^{1/2−ε}` bajo (LLT)+(COR) +
lemas incondicionales nuevos** (traza uniforme, overlap grande por anticoncentración,
ponderado). Pasó un gate adversarial de tres revisores —que cazó un bug de paridad en
(LLT) antes de publicar— más dos pasadas a mano.
Correspondencia y pendientes: correspondencia privada, no versionada.

**Lección que quedó como regla del repo:** *nada sale con etiqueta superior a su estado
interno.* La v1 enunció como Teoremas lo que el mapa tenía Abierto.

## 8. Hechos probados y medidos que sobreviven a la línea

| resultado | detalle |
|---|---|
| **★ la regularidad es UNA ecuación** | `G[S]` regular ⟺ `Q(S) := \|S\|·Σdeg_S² − (Σdeg_S)² = \|S\|²·Var(deg_S) = 0`, o sea **Cauchy–Schwarz apretado** ⟹ `F(G)` = mayor submatriz principal de `A` con el vector de unos como autovector. **53.580 subconjuntos, 0 fallas; `max{\|S\| : Q = 0} = F` en 180/180 grafos** |
| **★ `F = M_{q*}` es una identidad, no una cota** | el mayor regular tiene los grados iguales, luego es `q`-modular para todo `q`. **34.584 grafos, 0 fallas** |
| **★ la grilla de minimizadores, CERTIFICADA** | **108/108** puntos con `F` exacto y **infactibilidad probada** (CP-SAT). Sólo 5 de las 32 consultas son duras (`d ∈ [8,13]`); 21 salen en `0,0 s` |
| **spread 1: `F = ⌊m/2⌋` exacto hasta `m = 28`, y REFUTADO en 32 y 36** | mínimo certificado `= ⌊m/2⌋` en `m = 20,24,28` (75 instancias); refutado con infactibilidad certificada en `m = 32` (`F ≤ 15 < 16`) y `m = 36` (`F ≤ 17 < 18`) |
| **el mecanismo del testigo** | todos tienen `\|S\| = m/2` y grado `d′ = d/2` exacto: cada superviviente conserva **la mitad** de su vecindad ⟹ el objetivo es un problema de **grados prescriptos**, no de regularidad |
| **★ los testigos regulares máximos son genéricos** | `d_reg/d_host = 0,517`, `d_reg ≈ d·\|S\|/m` (grado **medio**, no extremo), `dist(S)/dist(host) = 1,015`. Mata la ruta algorítmica |
| **★ el conteo lo gobierna un determinante de codegrees** | `log N_y ≈ log C(m,y) − (y−1)/2·log(2π(σ²−ρ)) − ½log y + [y par]·log 2`, con `ρ ≈ q(1−q)·codeg`. Contra conteo exhaustivo: sd del desvío `0,510 → 0,160`, y **desaparece la deriva**. El término de paridad sale de que `Σ deg_S(v) = 2e(G[S])` es par (subretículo de índice 2): razón par/impar `= 2` exacta, medida `1,043 × log 2` |
| **`F ≥ ⌊m/2⌋` es falso con 2 clases de grado** | `9¹³19¹³` en `m = 26` da `F = 8 < 13`. El parámetro es el **tamaño del hueco**, no el número de clases |
| **Lema A1** | una clase de gemelos exactos de tamaño `τ` es clique o independiente ⟹ **todo** subconjunto suyo es regular ⟹ `F ≥ τ`. Corolario: **los gemelos no son el enemigo** |
| **Lema A2** | `τ` vértices con vecindades mutuamente `s`-cercanas en Hamming ⟹ `F ≥ (τ−1)/(2(s+1))` |
| **normalización libre** | por AKS Teor. 1.2 más `F(G) = F(Ḡ)`: **WLOG el grafo es casi regular y denso**, con reducción de tamaño **lineal** ⟹ una ganancia constante **se compone** hasta `f(n) ≥ n^δ` |
| **el umbral de movimientos es MÓVIL** | `c_k = k/log₂(1/p_k) → ∞`: la barrera *"no hay constructivo arriba de `log₂m`"* es del **movimiento**, no del problema. Ley medida **45/45**, criterio prefijado |
| **Ψ-q exacto en el host puro** | en `G(m,½)` los grados internos de un `S` de tamaño `y` dependen sólo de las `C(y,2)` monedas de adentro ⟹ `Ψ_q` **no depende de `m`**: `r₃ → 1` a seis decimales desde `y = 13`, `r₅ → 1`, `r₄ → 2` **exacto** (paridad del handshake) |
| **P1-puro exacto hasta `k = 8`** | `T/ΣH` no depende de `m` (identidad); el ratio decae geométrico con tasa `→ 0,68` ⟹ P1-puro cierra término a término. El cruce en `k ≈ 38` quedó refutado por cómputo exacto |
| **la dinámica confirma el teorema de umbral** | steering por 1-swaps: **99–100 % de éxito en 2–4 pasos** bajo el umbral (`c ≤ 1`), colapso a **0–4 %** en `c ≈ 1,9`. Clausura del steering **vacía** en instancias reales (0 vértices pobres en 57 grafos certificados, `γ_min = 0,903`) |
| **las cotas de `C*` de julio no informan** | están **saturadas en el piso de Ramsey**: `F = max(ω,α)` exactamente en **21 de 22** testigos |
| **mod 4 sola no restringe `F`** | 196 grafos con `M₂ = M₄ = n` exacto y `F` indistinguible de `max(ω,α)` |
| **el funcional de Dyson–McKay, en forma cerrada** | `f(n) ≤ √(e·X(α))·√n` con `X(α) = 2(1−α)/((1−2α)√(α(1−α)))`; reproduce `9/163` y `4,2557` a cuatro cifras. Cambiar su distribución **no** mejora la constante: la uniforme minimiza `sup ρ` |
| **`N_{≥7} ≥ 31` se reduce a SAT sobre 29 variables** | sin ILP por candidato |

**Valores pequeños** (Dyson–McKay, arXiv:2604.08215): `N_{≥5} = 17`, `N_{≥6} ≥ 21`,
`N_{≥7} ≥ 30`; con `f(n) = max{k : n ≥ N_{≥k}}`,

```
f(16) = 4,   f(17) = … = f(20) = 5,   5 ≤ f(n) ≤ 6 para 21 ≤ n ≤ 29.
```

## 9. ★ Lo que vale FUERA de #82 — y no depende de que la conjetura caiga

Las ramas se abren y se cierran; esto no. Son enunciados, negativos e instrumentos cuyo
valor **no está condicionado** a que #82 se resuelva por acá. Cada ítem con su etiqueta.

*(§8 es la lista **completa** de lo probado y medido; ésta es la **selección** de lo que se
puede usar sin creer nada sobre la conjetura, más lo que §8 no cubre: los lemas de R1, los
negativos y los instrumentos.)*

### (a) Identidades exactas y reformulaciones — teoría de grafos, sin `f(n)`

| resultado | etiqueta y verificación |
|---|---|
| **La regularidad inducida es UNA ecuación.** `G[U]` regular ⟺ `Q(U) := \|U\|·Σdeg_U² − (Σdeg_U)² = 0` ⟺ Cauchy–Schwarz **apretado** ⟹ `F(G)` = mayor submatriz principal de `A` que tiene al vector de unos como autovector | **Probado** · 53.580 subconjuntos sin fallas; `max{\|U\| : Q = 0} = F` en **180/180** grafos |
| **`F = M_{q*}` es una identidad, no una cota** — el mayor regular tiene grados iguales, luego es `q`-modular para todo `q` | **Probado** · 34.584 grafos, 0 fallas |
| **El conteo de `y`-conjuntos regulares lo gobierna un determinante de codegrees**: `log N_y ≈ log C(m,y) − (y−1)/2·log(2π(σ²−ρ)) − ½log y + [y par]·log 2`, con el término de paridad saliendo de que `Σdeg_U = 2e(G[U])` es par (subretículo de índice 2) | **Medido**, y ajusta: sd del desvío `0,510 → 0,160` contra conteo exhaustivo, y **desaparece la deriva**; razón par/impar `= 2` exacta (medida `1,043 × log 2`) |
| **El sesgo de capa es un problema de códigos binarios**: `g(T) = 1 − 2·w_{fuera de T}(Σ_{i∈T} r_{v_i})/(m−t)` y `E_T[g̃²]·m = (1/m)Σ_{u,u'} K̂_t(d(u,u'))` — **Krawtchouk normalizado** | **Probado** (identidad) · exacta a `1e−16` y `1e−12` por enumeración completa |
| **Normalización libre**: por AKS Teor. 1.2 más `F(G) = F(Ḡ)`, **WLOG el grafo es casi regular y denso**, con reducción de tamaño **lineal** ⟹ una ganancia constante **se compone** hasta `f(n) ≥ n^δ` | **Probado** (composición de resultados publicados) |
| **El funcional de Dyson–McKay en forma cerrada**: `f(n) ≤ √(e·X(α))·√n` con `X(α) = 2(1−α)/((1−2α)√(α(1−α)))`; y **cambiar su distribución no mejora la constante** (la uniforme minimiza `sup ρ`) | **Medido** · reproduce `9/163` y `4,2557` a cuatro cifras |
| **`Ψ_q` no depende de `m`** en `G(m,½)`: los grados internos de un `U` de tamaño `y` dependen sólo de las `C(y,2)` monedas de adentro | **Probado** · `r₃ → 1` a seis decimales desde `y = 13`; `r₄ → 2` **exacto** (paridad del handshake) |

### (b) Lemas sobre grafos `C`-Ramsey — valen solos, salieron de R1

- **`N(u) ⊆ N(v) ⟹ u ≁ v`** (si no, `v ∈ N(v)`) ⟹ **toda cadena de anidación de vecindades
  es un conjunto independiente**. *Probado*, y ajustado: en el grafo umbral la cadena mide
  `512` y `α` mide `512` — **el mismo objeto**.
- **Degenerar cuesta medio grafo (Lemas 9–10).** Si todos los `y`-conjuntos tienen el mismo
  `e(U)` **mod 2** para algún `y ≥ 3`, entonces `A_{uv} = x_u ⊕ x_v ⊕ k`, o sea **dos cliques
  o bipartito completo**, y por lo tanto **`hom ≥ ⌈m/2⌉`**. *Probado* + verificado
  exhaustivamente. Es un enunciado de rigidez sobre `F₂`, sin `f(n)` adentro.
- **Una clase de gemelos exactos es homogénea** ⟹ `hom` la acota ⟹ el conteo de gemelos
  exactos en un `C`-Ramsey sale **gratis**. *Probado*. (El caso **casi**-gemelos es el hueco:
  ver (CASI-GEMELOS), §0.)
- **Los arcos de Fourier del conteo son colas gaussianas, y el orden `w` se paga como
  Poisson**: `Q(w)/Q(0) ≈ λ^w/w!` con `λ = y·P(|N(0,1)| > k)`. *Verificado* por muestreo por
  importancia, con control estable en `y` (`0,70–0,73`).
- **La jerarquía de arcos ES la jerarquía de clases de patrón**: el arco de orden `w` mide la
  anti-concentración **conjunta de `w` grados** (`w=1` = Turán, `w=2` = anidación). *Probado*
  por álgebra exacta en el máximo, que cae siempre en un patrón de una coordenada.
- **El umbral de movimientos locales es MÓVIL**: `c_k = k/log₂(1/p_k) → ∞` ⟹ la barrera *"no
  hay constructivo arriba de `log₂m`"* es del **movimiento**, no del problema. *Ley medida
  45/45*, criterio prefijado.

### (c) Negativos con certificado — esto es lo que ahorra meses

Un negativo con prueba vale más que una intuición positiva, y acá hay muchos. Detalle en
§5 y en [`PARA_EL_QUE_SIGA.md`](historia/PARA_EL_QUE_SIGA_archivo_2026-10-08.md) §2.

- **Ninguna ruta de Ramsey puede resolver #82** (`hom = max(ω,α) ≤ 2·log₂n`, Erdős 1947).
  Esto **cierra una familia entera de ataques**, no una técnica.
- **Dieciséis herramientas clásicas descartadas** en cinco categorías, y **cuatro
  obstrucciones con adversario explícito**.
- **Prömel–Rödl enterrado sin depender de su constante**: `c₂ ≤ c₁` ⟹ la ruta nunca certifica
  más que su propio umbral de activación.
- **`F ≥ ⌊m/2⌋` para spread 1: exacto hasta `m = 28` y REFUTADO en `m = 32` y `36`** con
  infactibilidad **certificada** (`F ≤ 15 < 16`, `F ≤ 17 < 18`). Y con **dos** clases de
  grado es falso ya en `m = 26` (`9¹³19¹³` da `F = 8 < 13`) ⟹ el parámetro es el **tamaño del
  hueco**, no el número de clases.
- **La cota multiplicativa de Krawtchouk `|K̂_t| ≤ |ρ|^t` es FALSA** punto a punto (falla en
  `k ≈ m/2`, razón hasta `10⁶`); la correcta es la absoluta sobre la banda.
- **Los LLT de grafos aleatorios NO transportan a un grafo fijo**: en MW90 /
  Liebenau–Wormald / Sah–Sawhney la aleatoriedad está en las **aristas**; si el grafo está
  fijo y lo aleatorio es el `y`-conjunto, `d(U)` es un funcional **cuadrático** de `1_U` con
  suma fija — **sin independencia ni linealidad, no hay nada que perturbar**.
- **Cuatro rutas por valor absoluto pierden exponencialmente en `y`** (colisiones +
  Cauchy–Schwarz `y^{(y−2)/4}` medido `1,2 · 5,0 · 22 · 350` · `L^{2k}` · **Weyl**, que da
  `m^{−1/2}` y es **plano en `y`**, e iterar **empeora** · peel por clases `c^y`, `c ≈ 0,6`).
  ⟹ hay errores que **se calculan, no se acotan**.
- **Los testigos regulares máximos son genéricos** (`d_reg/d_host = 0,517`,
  `dist(U)/dist(host) = 1,015`) ⟹ **mata la ruta algorítmica**: no hay nada especial que
  buscar.
- **Una extrapolación geométrica que era polinomial**: la vara por vértice tenía cola
  `~k^{−0,9}` hasta `k = 80` ⟹ la tasa **→ 1**. El *"margen 28 %"* quedó retirado.

### (d) Instrumentos — sirven en cualquier proyecto de cómputo matemático

- **`pyrandom.jl` — el MT19937 de CPython replicado en Julia** (`seed`, `getrandbits`,
  `_randbelow`, `sample`), validado **20/20**. Con el stream idéntico, **todos los
  acumuladores enteros coinciden bit a bit** y la aceptación de un port **deja de ser
  estadística**: tolerancia **0**. Es el patrón general para validar cualquier reescritura de
  un cómputo aleatorizado.
- **`F` exacto barato por factibilidad**: preguntar *"¿existe inducido `d`-regular de tamaño
  `≥ k`?"* (`Σx ≥ k`) en vez de **maximizar** (`exact_F_fast.py` / `exact_F_cpsat.py`).
  CP-SAT validado **10/10** contra Gurobi: `2,5×` en probar infactibilidad y `10–300×` en
  encontrar testigos.
- **CP-SAT no paraleliza como branch-and-bound**: corre un portfolio con cláusulas
  compartidas, y en **UNSAT** eso no es un factor constante. Medido: la misma consulta estuvo
  **22,5 h sin decidir** con ~1,8 threads efectivos y se probó infactible en **26 min** con
  10 workers ⟹ **concentrar** un punto con todos los workers, nunca varios puntos en paralelo.
- **`certificar_hom.py`** — `hom` exacto por CP-SAT **más verificación a mano del conjunto**.
  Existe porque el greedy subestima **40–60 %** y un optimizador lo explota.
- **Julia sin paquetes gana mucho**: `139×` en conteo exhaustivo, `700–800×` en dinámica,
  `44–124×` en el medidor de `Σ` — escribiendo `lgamma` propio y usando binomios exactos.
- **Identidad de Parseval para trazas** (exacta, `≤ 6e−14`) y **el principio de no expandir**
  (expandir y acotar término a término puede dar una cota que **crece cuando el objeto
  decrece**: medido cota `×8` arriba, objeto `×6–12` abajo). Ver §4.
- **Datasets certificados y publicados**: la grilla **108/108** con `F` exacto e
  infactibilidad probada, `resultados_R1/`, y las validaciones del manuscrito
  ([gist público](https://gist.github.com/arielelevy/fb3bf43fa8f6afeb22c0ea5b9298a06f), 44
  archivos).

### (e) Reglas de método que se pagaron caro

Están enteras abajo (**«Reglas de método que costaron caro»**), y tres son de aplicación
general en cualquier trabajo experimental:

1. **Un criterio por CONSTANTE no separa hipótesis asintóticas; las separa el ESCALADO.**
2. **Un detector que es cota INFERIOR no sirve como detector de RESTRICCIÓN**: el optimizador
   lo explota. (Mordió tres veces en un día.)
3. **Todo recocido lleva control de PODER** — la corrida *sin* la restricción. Si el
   instrumento no alcanza el óptimo conocido sin restricción, un *"no encontró"* con
   restricción **no significa nada**.

Y la meta-regla: **una corrección no está hecha hasta que llega a los documentos que se leen
PRIMERO** — no al que estabas editando.

### (f) Lo que quedó acreditado afuera

La **dirección inversa** de la cota superior (que `√n` es óptimo, no sólo alcanzable) es
aporte propio y así lo reconoce Dyson–McKay en su v3.
La v1 nuestra enunció de más y su crítica la refutó — **las dos cosas son parte del
resultado**, y la segunda dejó la regla del repo: *nada sale con etiqueta superior a su
estado interno*.

---

## Estructura del repositorio

```
README.md                  este archivo — estado vigente, sin narrativa
AGENTS.md                  contexto operativo (se lee en cada sesión)
MAPA.md                    ★ mapa de decisión
review/                    informes, gates y revisiones fechados
docs/                      releases y fichas de olas de Factory
divulgacion/               la lógica de (RAM) en prosa y otros textos
historia/                  registro anterior completo; NO se carga en contexto
                           (incluye PARA_EL_QUE_SIGA_archivo_2026-10-08.md: los entierros)

documentos/   (notas de agosto; lo posterior está en carpetas fechadas)
  estado_2026-08-09.md              estado de (RAM) al 09/08
  ESTATUS_teoremas_2026-08-16.md    ★ la tabla canónica de los dos teoremas
  SUBIR_la_cota_2026-08-16.md       por qué la constante está capeada y qué no lo está
  kswaps_plan_2026-08-11.md         la puerta abierta, con C3/C4 prefijados
  consolidacion_RAM_2026-08-08.md   la cadena completa con cuantificadores
  sintesis_RAM_2026-08-08.md        las pruebas en detalle
  delta_star_gamma_2026-08-13.md    δ*(γ), el binding y la envolvente off-diagonal
  port_sigma_julia_2026-08-13.md    §8: el port a Julia, la aceptación 13/13, Σ^{1/k}
  Psiq_resuelto_2026-08-13.md       Ψ-q exacto (corrige Psiq_test, que medía otra variable)
  nota_structural_intractability_draft_v0.md   las 16 herramientas y por qué fallan
  correspondencia_DM_2026-08.md     Dyson–McKay: la crítica, la respuesta, los pendientes
  reformulacion_rho_2026-08-04.md   el techo de la ruta del cruce: ρ(n) = F_mod/f
  demostraciones_paso_a_paso.md     cada demostración línea por línea (ES)

paper/
  ram/RAM_esqueleto_2026-08-16.md   ★ manuscrito de (RAM) (§1 mecanismos · §4 límites · §5 relacionado)
  ram/GATE3_2026-08-16.md           los 32 hallazgos del último gate y su disposición
  ram/validaciones/                 scripts y logs de TODAS las mediciones citadas
  publicados/arxiv/                 paquetes enviados del paper type-based (la v2 es erdos82_arxiv_v2.tar.gz)
  publicados/regular_induced_typebased.tex   copia editada después de la v2: no es la v2
  unificado/ · retencion/ · r1b/    borradores de la etapa de agosto

codigo/
  ── R1 (2026-08-16/17) ──
  R1_codigo.jl               ★ la identidad de códigos (BitMatrix: SIN el límite de m ≤ 64)
  val_krawtchouk_estabilidad.jl ★ la fórmula cerrada ES un Krawtchouk — exacta por enumeración
  val_kraw_puntual.jl        la refutación de la cota multiplicativa |K̂| ≤ |ρ|^t
  val_kraw_banda.jl          M_t(ε,m): la cota en su forma correcta (absoluta sobre la banda)
  R1_casigemelos.jl          N_ε con los tres controles (verdad · dientes · degenerados)
  R1_estabilidad_probada.jl  la fórmula cerrada contra la medición directa
  R1_adversario_estabilidad.jl  el adversario contra Q, con criterios v2 y control de poder
  R1_ley_intercambio.jl      ★ la curva Q(hom) — barre el objetivo, no restringe
  certificar_hom.py          ★ hom EXACTO por CP-SAT + verificación a mano del conjunto
  R1_llt.jl, R1_clases.jl, R1_hom.py, R1_espectro.jl, R1_p2_colisiones.jl,
  R1_p2_perdida.jl, R1_p2_generico.jl, R1_p2_aguja.jl, R1_p2_banda.jl,
  R1_p2_estructurado.jl, R1_p2_arcos.jl, R1_p2_arcos2.jl, R1_p2_weyl.jl, …
  resultados_R1/             los datos que respaldan la ley de intercambio y la certificación

  ── el solver exacto y su validación ──
  exact_F_cpsat.py           ★ backend CP-SAT (OR-Tools), el más rápido; validado 10/10
  exact_F_fast.py            F exacto CERTIFICADO por factibilidad con umbral (Σx ≥ k)
  exact_F_gurobi.py          Gurobi con restricciones indicadoras; queda para computeIIS
  validar_cpsat.py, validar_gurobi.py, validate_solver.py, verify_result.py
  repesca_concentrada.py     ★ certificar F CONCENTRADO: un punto, todos los workers
  spread1_certified.py       mínimos certificados de F en la familia de spread 1

  ── medición de la cadena (RAM) ──
  sigma_core.jl, sigma_celda.jl   ★ el medidor de Σ^{1/k} (modos rapido/normal/vm/bestia/titan)
  pyrandom.jl                ★ MT19937 de CPython replicado ⟹ aceptación con TOLERANCIA 0
  val_pyrandom.jl, val_adj.jl, val_perfiles.jl, val_muestrea.jl   los 4 niveles del port
  conjunta.jl                ★ la conjunta (w,t): K(p), δ*, binding y λ*
  robustez_gamma.jl          break-even en γ — la vida útil del teorema
  psi_q_exacto.jl            Ψ_q EXACTO de G(y,½) por caracteres, O(y^{q−1})
  psi_q_perfil.jl            Ψ_q bajo el perfil, sobre la curva
  medir_kswaps.jl            núcleo de k-swaps (139× / 700–800× sobre Python)

  ── estructura y conteo ──
  anatomia_testigos.py       ★ los testigos máximos son GENÉRICOS
  abundancia_det.py          ★ conteo por determinante de codegrees + paridad
  abundancia_spread1.py      conteo exhaustivo vs primer momento
  transicion_heterogeneidad.py, figura_transicion.py   la grilla (m,h) y su figura
  witness_audit.py           ★ ω y α exactos: detecta saturación en el piso de Ramsey
  verify_crossover_identity.py   F = M_{q*} en 34.584 grafos, 0 fallas
  test_all_claims.py         ★ suite de verificación de afirmaciones (16/16)
  pasada_en_frio.py          ★ detector de afirmaciones superadas — correr antes de entregar

  ── la línea modular, cerrada (se conserva por sus negativos) ──
  modular_ladder.py, exact_Mq_structured.py, gallai_mechanism.py, twin_reduction.py,
  expansion_mod4.py, joint_fourier.py, averaging_proof.py, tower_calculation.py, …

  resultados_funsearch/      todos los datos (JSON + logs)
```

## Uso rápido

⚠ El cómputo (CP-SAT, Julia, barridos) va en la VM, no en la PC local (`AGENTS.md`).

```bash
pip install numpy pulp ortools

cd codigo
python test_all_claims.py                   # ★ verifica las afirmaciones (16/16)
python validar_cpsat.py                     # CP-SAT contra HiGHS, índice por índice
python witness_audit.py                     # ★ ω, α exactos: saturación de Ramsey
python verify_crossover_identity.py         # F = M_{q*} en 34.584 grafos
python anatomia_testigos.py --ms 24,28,32 --por-m 3        # los testigos son genéricos
python abundancia_det.py --m 20 --ys 4,5,6,7,8 --muestras 2  # conteo por determinante

# certificar F: CONCENTRADO, nunca varios puntos en paralelo
python repesca_concentrada.py resultados_funsearch/transicion_heterogeneidad.json \
       --idx 95 --workers 10                # 69 min; en paralelo eran 22,5 h sin decidir

# el control que hay que correr ANTES de leer cualquier barrido
python F_exacto_k3sem.py resultados_funsearch/hosts_F_exacto.txt 60 300 8
                                            # F exacto certificado + holgura F − y*(k)
```

```bash
# Julia (sin paquetes). JL = ...\Julia-1.12.6\bin\julia.exe
cd codigo
$JL val_pyrandom.jl                              # el RNG replicado, 20/20 bloques
$JL sigma_celda.jl twin --rapido --celda=12      # celda de aceptación (1,8731 / 1,874)
$JL --threads=4 sigma_celda.jl gnp --vm --celda=18   # la corrida que resolvió (TD)
$JL --threads=4 conjunta.jl gamma                # ★ δ*(γ): sup = 0,0356
$JL --threads=4 conjunta.jl lambda               # el λ que ata, por p
$JL --threads=4 robustez_gamma.jl                # break-even vs γ (vida útil)
$JL psi_q_exacto.jl                              # Ψ_q EXACTO de G(y,½), sin MC
$JL --threads=6 medir_kswaps.jl validar          # 225 entradas contra Python, exacto
```

⚠ Las corridas de minimización son largas: lanzarlas **desacopladas**, con logs y guardado
incremental, nunca en una llamada interactiva.

## Reglas de método que costaron caro

Valen para cualquier ruta, no sólo para ésta.

1. **Fijar el criterio de corte ANTES de medir.** Salvó la lectura de `m = 64` tres veces
   (16 → 20 → 24: siempre era saturación de búsqueda, no decaimiento). Su contracara:
   **cuatro criterios mal diseñados** en esta línea, incluido pedir coincidencia contra
   una referencia que no la tiene.
2. **Correr todo criterio nuevo primero sobre el caso ya probado.** Si la verdad exacta no
   lo pasa, el criterio está mal — pasó con (C1), que lo fallaban la verdad de `gnp` y la
   de `spread`.
3. **Un objeto medido y uno teórico con el mismo nombre no son el mismo objeto.** Antes de
   comparar, escribir de dónde sale cada uno. (Hay **dos** «leyes de intercambio» en este
   repo — una sobre el conteo `N_y`, otra sobre el sesgo de capa `Q` — y no son la misma.)
3bis. **★ Un criterio por CONSTANTE no separa hipótesis asintóticas; las separa el
   ESCALADO.** Los criterios prefijados para el adversario de estabilidad se pisaban entre
   sí a `m` chico (`muere si Q ≥ 0,1m` = 9,6 contra `sostiene si Q ≤ 5 log m` = 22,8 a
   `m=96`), y peor: el máximo **sano** alcanzable valía `Q ≈ 16`, o sea que habría
   disparado el criterio de muerte estando en el régimen bueno. Rehechos por pendiente
   log-log, con la enmienda escrita en el propio script.
3ter. **★ Un detector que es cota INFERIOR no sirve como detector de RESTRICCIÓN, y el
   optimizador lo va a explotar.** El greedy de `hom` subestima **40–60 %** (decía
   16/18/32/64 donde CP-SAT prueba 25/27/43/74, todos óptimos) y **mordió tres veces en un
   día**: el adversario aprendió a satisfacer al greedy violando la clase por 1,3–1,7×.
   Todo grafo que salga de un recocido pasa por `certificar_hom.py` antes de que se lea su
   número.
4. **Una corrección no está hecha hasta que llega a los documentos que se leen PRIMERO.**
   Apareció cuatro veces en un solo día: uno corrige el manuscrito y `CLAUDE.md`/`MAPA.md`
   se quedan con la versión vieja, que es la que se lee al empezar la sesión siguiente.
5. **Nada sale con etiqueta superior a su estado interno**, y antes de cualquier envío:
   checklist enunciado-por-enunciado contra el estado **+ pasada adversarial
   independiente**. Los gates encontraron errores que tres revisiones a mano no vieron.
6. **Verificar si el mecanismo se USA antes de responder sobre el mecanismo.**
7. **Para *minimizar* `F(G)`, un fitness barato es el fitness equivocado.** La primera
   versión usaba una cota inferior heurística y el buscador aprendió a engañarla
   (reportaba `F ≈ 5` en grafos con `F` real 12). Hay que usar el valor **exacto**.
8. **`F(G)` es entero con mesetas ⟹ hace falta un gradiente.** Minimizar además el
   *número* de subgrafos regulares de tamaño `F` convierte la meseta en descenso, y una
   fase de tunneling remata los últimos.
9. **Un ILP con timeout entrega una cota, nunca optimalidad.** Para **maximizar** `F` un
   testigo alcanza; para **minimizar** `F` hace falta infactibilidad certificada, y un
   timeout debe **descartar** el candidato. Verificar siempre a mano la propiedad del
   conjunto devuelto.
10. **Los grafos simétricos son inútiles acá**: los 256 circulantes de `n = 16` dan todos
    `F = 16` (vértice-transitivo ⟹ regular).
11. **Para escalar, buscar fórmulas antes que más cómputo.** `M_q` exacto en familias
    estructuradas dio datos a `n = 53.248`, 2000× el alcance del ILP.

## Limitaciones

- **No se resuelve la conjetura**, y está **probado** que esta arquitectura no puede
  resolverla: mueve una constante dentro de una familia capeada por `2·log₂n`.
- **La vara es Medido, no Probado** ⟹ los dos teoremas son condicionales. T1 lo es además
  a (H1), y esa dependencia es permanente.
- **El techo `δ* = 0,0356` es externo**: subirlo requiere una mejora de Ramsey off-diagonal
  (`R(k, 2,56k) ≤ 7,106^k`) sobre una envolvente de mínimo plano.
- **`n₀` es astronómico** (`log₂n₀ ~ 10⁴–10⁶`): el enunciado es asintótico y muy lejano.
- **A `n ≤ 64` las escalas `2log₂n`, `n^{2/3}` y `0,3n` coinciden numéricamente**: ninguna
  búsqueda en ese rango separa `Θ(n)` de `Θ(log n)`. Toda conclusión de crecimiento sacada
  de ahí es inválida.
- ⚠ **Antes de leer un barrido, verificar que no esté saturado por el techo del host**:
  medir `F` exacto primero y correr sólo donde queden `≥ 3` vértices de holgura.
- **La suite computacional verifica identidades y modelos, no teoremas universales.** Las
  afirmaciones matemáticas se apoyan en demostraciones independientes del solver.
- **R1: `(P-2)` está abierta y concentra toda la dificultad**; `(P-3)` cuantitativo es
  **Reducción**, no Teorema, y cuelga de (CASI-GEMELOS). ⚠ Y la ruta que parecía abrirla
  —colisiones + Cauchy–Schwarz, con literatura externa— **está refutada**: pierde
  `y^{(y−2)/4}` y `gnp` ya la incumple.
- **R1: el `E_θ[|Φ|]` medido es una COTA INFERIOR del error genérico** (el MC uniforme no ve
  los picos angostos), así que **no certifica `(P-2)`**; sirve sólo para mostrar que la cota
  está lejos del objeto. Y el `L²` por MC a 400 muestras **no es legible** (excede el conteo
  exacto de colisiones hasta `+137 %`): la fracción de masa en los picos quedó sin medir.
- **R1: la ley `Q(hom)` es Verificada, no Probada** — *ningún* punto certificado cayó dentro
  de la clase C-Ramsey (el adversario nunca bajó el `hom` real a `2,5 log₂m`), así que la
  evidencia es de una clase estrictamente más grande; y el recocido no es exhaustivo.
  Además `m = 384` no produjo puntos: la penalización de dos lados es demasiado dura ahí.
- **El paso de banda del teorema de estabilidad está Verificado, no escrito**: falta la
  cota clásica de Krawtchouk sobre `M_t(ε,m)`.
- **Cuello de botella: el solver, no la CPU.** CP-SAT **no** paraleliza como un
  branch-and-bound clásico: corre un portfolio con cláusulas compartidas, y en **UNSAT**
  eso no es "un factor constante". Medido: la misma consulta (`m = 48`, `d = 10`, `k = 19`)
  estuvo **22,5 h sin decidir** con ~1,8 threads efectivos y se probó **infactible en
  26 min** con 10 workers ⟹ **concentrar** un punto con todos los workers.

## Referencias

- **[Gallai]** El teorema de Gallai (partición en dos partes de grados pares); demostración
  en L. Lovász, *Combinatorial Problems and Exercises*, 2ª ed., AMS Chelsea, Problema 5.17.
- **[Caro]** Y. Caro. *On induced subgraphs with odd degrees.* Discrete Math. 132 (1994), 23–28.
- **[Scott]** A. D. Scott. *Large induced subgraphs with all degrees odd.* Combin. Probab.
  Comput. 1 (1992), 335–349; y *On induced subgraphs with all degrees odd.* Graphs Combin. 17 (2001).
- **[DM]** P. W. Dyson, B. D. McKay. *Ramsey numbers for regular induced subgraphs.* (2026)
  [arXiv:2604.08215](https://arxiv.org/abs/2604.08215) — la v3 contiene `√(2e)`.
- **[GNNW]** Gupta, Ndiaye, Norin, Wei. *Optimizing the CGMS upper bound on Ramsey
  numbers.* (2024) [arXiv:2407.19026](https://arxiv.org/abs/2407.19026) — de acá sale el
  piso heredado `g = 0,51929`. ⚠ Su abstract enuncia `R(k,k) ≤ 3,8^{k+o(k)}`; el `3,7992`
  es lectura propia de su Lema 11.
- **[CGMS]** Campos, Griffiths, Morris, Sahasrabudhe. *An exponential improvement for
  diagonal Ramsey.* Annals of Math. (2026).
- **[AKS]** Alon, Krivelevich, Sudakov. *Large nearly regular induced subgraphs.* SIAM J.
  Discrete Math. 22 (2008). [arXiv:0710.2106](https://arxiv.org/abs/0710.2106)
- **[FK]** Ferber, Krivelevich. *Every graph contains a linearly sized induced subgraph with
  all degrees odd.* Adv. Math. (2021). [arXiv:2009.05495](https://arxiv.org/abs/2009.05495)
- **[FHK]** Ferber, Hardiman, Krivelevich. *On subgraphs with degrees of prescribed residues
  in the random graph.* RSA (2023). [arXiv:2107.06977](https://arxiv.org/abs/2107.06977)
- **[KSW]** Krivelevich, Sudakov, Wormald. *Regular induced subgraphs of a random graph.*
  [arXiv:0808.2023](https://arxiv.org/abs/0808.2023)
- **[KS]** Kwan, Sauermann. *Quadratic Littlewood–Offord / anticoncentración.*
  [arXiv:2312.13826](https://arxiv.org/abs/2312.13826)
- **[KSSS]** Kwan, Sah, Sauermann, Sawhney. *Anticoncentration in Ramsey graphs and a proof
  of the Erdős–McKay conjecture.* Forum of Math. Pi 11 (2023).
- **[RHdQ]** Ramos, Barros Hulak, de Queiroz. *Pair-Trace Absorption Certificates for
  Regular Induced Subgraphs.* (2026) [arXiv:2604.23882](https://arxiv.org/abs/2604.23882)
- Datos y muestras de `N_k, N_{≥k}`: Dyson–McKay y
  [erdosproblems.com/82](https://www.erdosproblems.com/82)

---

Autor: **Ariel Levy**. Experimento computacional y análisis realizados con asistencia de IA
(declaración explícita, estilo Alexeev–Mixon 2025).
Repo: <https://github.com/arielelevy/erdos-82> (privado).
