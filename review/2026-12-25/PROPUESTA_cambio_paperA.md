# Propuesta de cambio al paper A · para decisión de Ariel

25/12/2026. Coordinadora (Claude Fable 5.2). **No se tocó ningún manuscrito.** Sale de la revisión ciega
[`REVISION_paperA_hipotesis_i.md`](REVISION_paperA_hipotesis_i.md) (Opus 5.6, un agente, sin gate multiagente) y de un
control propio de la coordinadora.

## Qué quedó establecido

| Afirmación | Evidencia | Estado |
|---|---|---|
| El Problema (P) tiene respuesta **no**: ningún `ρ > ½` sirve con `θ = ½` | Testigo `H_2(K_1)`, 8 vértices, spread 3: todo inducido con spread `≤ 1` tiene `≤ 4` vértices. Prueba a mano en la revisión §1.1. La coordinadora lo reprodujo con otro script: fuerza bruta en 8 y 12 vértices | PROBADO, gate de un agente de otro modelo y control exhaustivo |
| La hipótesis (i) es falsa para todo `ρ > ½` | `H_r(K_1)` con `r > (1−θ)/(2(ρ−θ))`; elemental, sin insumos externos | PROBADO, mismo gate |
| La hipótesis (i) es falsa para todo `(ρ,θ) ∈ (0,1)²` | Grafo aleatorio de grados prescritos y spread 2 (informe 72, Lema 1). La revisión rehízo la cuenta paso por paso | PROBADO dado el teorema de enumeración citado (McKay–Wormald 1990; el enunciado leído es McKay 2011, Thm 3). Gate de un agente |
| La tabla de retención de §5.1 no mide `r*` | En los siete órdenes (20 a 44) `H_{m/4}(K_1)` retiene exactamente `½`; la búsqueda encontró `0,70` a `0,775`. Reproducido por la coordinadora: `½` en los siete | PROBADO (cuenta exacta, dos instrumentos) |
| 72 y 86 no son dos confirmaciones completas | El caso `H_r` de 86 es independiente de 72. El caso `θ < ½` de 86 es la misma idea que 72 | Lectura de la revisión |

Lo que **no** se hizo: leer el original de McKay–Wormald 1990, rehacer los lemas A3 a A7 del Teorema A (no hacen falta),
revisar las pruebas de los resultados que no dependen de (i), buscar si el resultado negativo ya está publicado.

## Qué cae y qué queda en `paper/retencion/main.tex`

- **Quedan vacíos** (implicación válida, antecedente falso): `thm:reduction`, `cor:weak`, `thm:ceiling` y su tabla.
- **Deja de ser problema abierto:** `prob:P`.
- **Son falsas como están escritas:** «What the data support is `r* = 3/4`» (588–591) y «hence in particular
  `r* ≥ 0.70`» (634–636). La cuenta del borrado con retención `¾` vale para ese host, no como cota general.
- **Siguen en pie, porque no usan (i):** `thm:band` (banda de tipos, pendiente 2), `lem:sel`, `prop:firstorder`,
  `thm:types` (`F ≥ m^{2/5−o(1)}` en tipos, condicional a los dos lemas ventana, como ya estaba), §5.2 y §5.3, y el
  Problema (Q).
- `paper/unificado/main.tex` repite el enunciado palabra por palabra (líneas 270–387) y la misma lectura de `r*`.

El paper A nunca se envió y el unificado tampoco. El artículo de arXiv (2608.08169) es el de tipos y no contiene nada
de esto. No hay nada que corregir en público.

## Opciones

**A (recomendada). Reescribir el paper A alrededor del resultado negativo.** El teorema central pasa a ser: no existe
un paso de contracción uniforme en la coordenada spread. Primero `H_r(K_1)` (media página, elemental), después el
testigo aleatorio para el resto de los pares. Lo positivo queda como propio de una familia: la banda de tipos y
`F ≥ m^{2/5−o(1)}` condicional. Cambios concretos:

1. Resumen, aportes 1, 2 y 6, Tabla 1: sacar (i) como hipótesis plausible y (P) como abierto.
2. §2: `thm:reduction` baja a observación («la implicación es válida y su antecedente es falso»); se quitan
   `cor:weak`, `thm:ceiling` y la tabla del techo; entra el teorema negativo con sus dos pruebas.
3. §5.1: se conserva la tabla como cotas superiores, se agrega la fila `H_{m/4}(K_1) = ½`, se quitan las dos frases
   sobre `r*` y se declara que la búsqueda no reencuentra un testigo explícito (sin control de poder).
4. Trabajo relacionado, discusión y problemas abiertos: se quita lo que «(P) necesita»; queda (Q).
5. Lo mismo en el unificado, líneas 270–387, 1549–1602, 1644–1657 y las de presentación que lista la revisión §3.2.

Antes de escribirlo hace falta: buscar en la literatura si el resultado negativo ya se conoce, y leer el original de
McKay–Wormald 1990 o citar sólo McKay 2011, Thm 3.

**B. Nota de corrección sin reescribir.** Un bloque al principio de los dos `.tex` que diga qué quedó vacío y por qué,
con el testigo de 8 vértices. Es una tarde de trabajo y deja los manuscritos coherentes con el repo, pero no los deja
en estado de envío.

**C. Archivar el paper A.** Mover `paper/retencion/` a `historia/` con una nota y llevar el resultado negativo y la
banda de tipos a un texto nuevo y corto. Tiene sentido si el unificado tampoco se va a retomar.

En las tres, el repo ya dice hoy que (i) es falsa (`APLICADO.md`, `AGENTS.md`, `MAPA.md`, `README.md`).

## Una ruta que la revisión deja sin decidir

Paso `(ρ,θ)` con `θ < ρ ≤ ½`, exigido sólo a grafos con `spr(G) > |G|^β`. La fase 1 daría orden
`≥ ρ·n^{1−(1−β)/(p−β)}`, y el endgame tendría que valer para spread `≤ m^β`, que es más fuerte que (Q). Es una
sugerencia con la cuenta hecha a mano, no un resultado. No se abre sin pedido.
