# QA final del objetivo c540774b (caminos nuevos para #82)

23/12/2026. Claude Code (`claude-opus-5-6`), una sesión, cinco roles secuenciales, sin subagentes. Revisa integradas las
olas 0–4 del 14/12 (`7222e8b`, `8bce02b`, `1d71045`) y las olas 2 y 3 de Factory (`a30984f`, `113e5cf`, `fecd1fe`).

## Resultado
**Los criterios se cumplen, con los límites de abajo.** Había dos huecos y los cerré:
1. Los tres primeros lemas del objetivo se refutaron el 14/12 y ningún documento de cierre lo decía.
2. Esos tres lemas, T y P nunca habían tenido gate independiente. Lo hice acá, con informe propio.

| Lo que pedía el objetivo | Veredicto | Gate |
|---|---|---|
| A, filas parecidas (A₀, G1) | **refutado** con testigo; la extracción con `st ≤ b/32` vale | `GATE_A0_B0_C0_T_P.md` |
| B, doble complementario (B₀, G2) | **refutado** con `B` asimétrica; **probado** `h = Ω(n²)` con `B` simétrica | el mismo; `GATE_B2_E1.md` |
| C, circulantes primos (C₀, G3) | **refutado**: `log hom` mínimo `Θ(√log p · log log p)`, sin `p^δ` | `GATE_A0_B0_C0_T_P.md` |
| T y P | cortados con sus lemas probados | el mismo |
| E₁ y (P) | probados | `GATE_B2_E1.md`, `GATE_P.md` |
| R y V (ola 2) | probados | `ramas_RV/GATE_RV.md` |
| A₁, F₀ y D₁ | **parciales declarados**, sin gate | no tienen |
| `AGENTS.md` y `MAPA.md` al día | cumple, con las correcciones de acá | |

Todos los gates son de **un** agente. **Nada de esto acerca una tasa para `F(n)` ni sale del repo sin gate multiagente.**

## Qué contrasté yo
- **R y V.** Rehíce las cuentas de las dos pruebas contra los criterios sellados el 19/12. Cierran. No releí
  Bukh–Sudakov ni NST: los cotejó `GATE_RV.md`.
- **B₂, E₁ y (P).** Leí los dos gates y comparé sus enunciados con los documentos. Coinciden. No rehíce esas pruebas.
- **erdos4.** Las huellas de los cuatro registros y de los tres scripts coinciden con el repo. `az` confirma lo que la ola 3
  no había verificado: `ERDOS_EUS2`, eastus2, `Standard_F80als_v7`, suscripción «MPN - Azure PC 6 (Ariel)», desasignada.

## Hallazgos
HALLAZGO: la nota, MAPA, AGENTS y README omitían que A₀, B₀ y C₀ están refutados; los circulantes del título no tenían veredicto → corregido
HALLAZGO: A₀, B₀, C₀, T y P no tenían el gate que exige el objetivo → corregido: gate de un agente, 0 fallas
HALLAZGO: el control de cruce de V no probaba el factor 2; con matrices de hasta 3×3 y 2×4 también pasaba la cota sin él → corregido: se agregó 3×4
HALLAZGO: `gate_rv_controles.py` imprimía `bola < q` y exigía `bola < q/2` → corregido
HALLAZGO: las fichas 1 y 2 describen el plan del 12/12 y la 2 choca con la ola 2 de Factory → corregido: nota de reemplazo
HALLAZGO: el control de enlaces no recorre `documentos/`, donde la ola 3 agregó cinco → corregido para la nota de este objetivo
HALLAZGO: `GATE_RV.md` dice que en V «la cota se alcanza»; es cierto, pero con `r_ij = 0`, así que no respaldaba el factor 2 → aceptado: no edito informes aceptados; la prueba de V no cambia
HALLAZGO: la ola 2 pedía autores separados, adversario cruzado y otros modelos → aceptado: Ariel aceptó el desvío y está escrito
HALLAZGO: el QA de la ola 2 sólo repitió la prueba declarada → aceptado: este QA cubre esa ola
HALLAZGO: `memoria/decision/objetivo-c540774b.md` dice «pendiente» y `memoria/learning/teorema-ola4-t-signos-libres.md` dice «sin revisión independiente» → aceptado: Dory commitea al escribir y este paso no puede; queda para la coordinadora
HALLAZGO: `RAMA_T.md`, `RAMA_P.md` y `CRUCE.md` dicen «sin revisión independiente» → aceptado: son informes aceptados; el gate nuevo los enlaza
HALLAZGO: `memoria/resumen/charroin-correspondencia.md` enlaza un archivo sin versionar → aceptado: es de otro objetivo
HALLAZGO: cinco archivos versionados de `.temp/` figuran borrados en la carpeta de trabajo → aceptado: ya estaban así y no son de este objetivo
HALLAZGO: la prueba de T sería falsa porque `L ≥ 3` no está en el enunciado → descartado: `m ≥ 5` da `L ≥ 3`

## Límites
- El gate nuevo no es ciego y no buscó antecedentes. Los controles son casos chicos: no prueban la asintótica.
- B₁, C₁ y A₁ siguen abiertos. A P le falta una fuente de pares en primos difíciles.
- El censo de la ola 2 del objetivo anterior sigue pendiente: sus trazas están en `erdos3`.
- No hay interfaz ni `mobile/` en este repo: no corresponden recorridos de navegador. No corrí ninguna suite global.

## Pruebas agénticas
Config `c540774bdffb-ola-3-qa/pruebas-agenticas.json`; roles en `resultados/roles.json` y logs en `resultados/`.
- **Explorer, Analyser, Designer:** blueprint, 3 requisitos y 3 casos válidos, sin aceptación de una persona.
- **Executor:** 3 de 3 en verde. Revisé los logs antes de fijar el baseline. Corrida final en `ejecutar-final.log`.
- **Mutación:** primera vuelta, 3 de 4 (`mutar-1.log`). Tras agregar 3×4, 4 de 4 y el control vivo (`mutar.log`).
- **Detective:** cada mutante muere por el cambio introducido. Las fuentes quedaron restauradas (`cmp`).
- **Compuerta:** ESCALAR, no PASS (`compuerta.log`): faltan aprobaciones de una persona y la mutación salió de una lista
  externa. La primera corrida final dio rojo porque el code review citaba una fórmula que parece un enlace; la reescribí.
- **Tendencia:** `tendencia.log`.

FALLA: review/factory/c540774bdffb-ola-3-qa/test_caminos.py | un signo, el corrimiento final o la exclusión de v mal escritos rompen los márgenes o dejan un I mayor que L; o la nota de caminos enlaza algo que no está en el repo

CODE_REVIEW: review/2026-12-23/code-review-c540774b-qa-final.md

PRUEBA: node D:/Apps/pruebas-agenticas/runner/ejecutar.mjs review/factory/c540774bdffb-ola-3-qa/pruebas-agenticas.json

ARCHIVO: AGENTS.md
ARCHIVO: MAPA.md
ARCHIVO: README.md
ARCHIVO: documentos/caminos_nuevos_2026-12-14.md
ARCHIVO: review/2026-12-14/caminos/GATE_A0_B0_C0_T_P.md
ARCHIVO: review/2026-12-23/code-review-c540774b-qa-final.md
ARCHIVO: review/2026-12-23/ramas_RV/gate_rv_controles.py
ARCHIVO: review/factory/c540774bdffb-ola-1-ficha.md
ARCHIVO: review/factory/c540774bdffb-ola-2-ficha.md
ARCHIVO: review/factory/c540774bdffb-ola-3-qa/
ARCHIVO: review/factory/c540774bdffb-ola-3-qa.md

RESUMEN: los tres primeros lemas del objetivo están refutados y ahora figuran en los documentos; T, P y esos tres tienen gate de un agente; se corrigió un control de V que no probaba su factor 2.

ESTADO: QA final listo para integrar
