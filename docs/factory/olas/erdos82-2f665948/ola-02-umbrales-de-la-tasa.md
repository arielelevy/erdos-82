# Ola 2 · Decidir si algún umbral de la prueba de Howe supera `exp₇`

Objetivo `2f665948b0816a01342dc49c`, línea 2 (parte cuantitativa). Modo investigación. Un solo frente,
`claude-opus-5-6`, sin subagentes. Ficha del 23/12/2026.

## Estado al 23/12/2026: PARCIAL por decisión de Ariel

- **Falta `review/2026-12-23/M_umbrales.md`. La tasa candidata sigue sin decidir.**
- El frente (`claude-opus-5-6`) entregó PARCIAL: el filtro de seguridad del modelo cortó dos veces la respuesta que
  armaba la tabla. No se reescribió el pedido para pasarlo. Informe: `review/factory/2f665948b081-ola-2-a.md`.
- Commiteado en `df7178f`, sin gate: `review/2026-12-23/m_inventario.py` y `m_listado.txt` (1119 líneas, 38 de 38
  sha256). El script no tiene pruebas agénticas ni `code-audit`, y su control completo no corre sin el informe.
- Decisión de Ariel (`f9ff7d9f`, Bandeja, 23/12): «Dejarla parcial y no pasarla a otro modelo». La tabla no se encarga a
  Fable 5.2 ni a Opus 5.5.
- Si se retoma, ya medido por la coordinadora: 250 líneas con `∀ᶠ` en 22 archivos; Part018 a 023, 027 y 036 no tienen
  `∀ᶠ` pero sí otras formas de elegir umbral; `reassembly_budget` (`Part015:1836`) usa `log log log n` y pide
  `log n ≥ 128·(log log n)^(b+M)`, con `b` proporcional a `C·D/σ` (`:1846–1856`).

## Por qué

La tasa candidata `F(n) ≥ c·log n·(log₇ n)^{1/5}/(log₈ n)^{6/5}` (con `log_k` el logaritmo iterado `k` veces) depende
de que ningún umbral de la prueba supere `exp₇(O(C⁵ log⁶ C))`. `review/2026-12-23/GATE_L.md` dejó ese punto **no
decidido**: falta leer parte de los «para `n` suficientemente grande».

## Resultado

Un informe, `review/2026-12-23/M_umbrales.md`, que diga una de estas tres cosas:

- **PROBADO:** ningún umbral supera `exp₇(O(C⁵ log⁶ C))`, con la cuenta de cada uno. Es prueba en papel sobre lo leído
  en el código, bajo el supuesto de escalas mínimas de `L_contraste.md`. No es un corolario del teorema compilado.
- **REFUTADO:** hay un umbral mayor. Dar lema, archivo, línea y tamaño, y la tasa que queda.
- **PARCIAL:** la lista exacta de lo que no se pudo acotar y el primer paso donde la dependencia en `C` se pierde.

## Cómo

1. **Inventario completo.** Listar cada `∀ᶠ` de los 38 archivos de `.temp/a/p82/` (al 23/12 hay 250 líneas que lo
   contienen, en 22 archivos) y las otras formas de elegir un umbral: `.exists` sobre un filtro, `exists_nat_gt`,
   `eventually_*`, `Filter.Tendsto` usado para elegir y `∃ N`. Antes, comprobar los sha256 contra
   `review/2026-12-23/fuentes_sha256.txt`.
2. **Una fila por aparición:** archivo y línea, qué pide, tamaño en función de `C`, y de qué constantes depende. Se
   pueden agrupar las que salen del mismo lema, diciendo cuáles son.
3. **Empezar por lo que `GATE_L.md` marca sin leer:** Part028–030 (`Tiny` y selección con `H = divisor`),
   `SampleConstruction`, `SamplingScale`, `Budget`, `Ready`, las condiciones con `log log n` de Part014 y Part015, y
   Part000–004.
4. **Atención a** condiciones en `log log log n` o más, que agregan niveles de torre, y a constantes ya de tamaño
   `exp₄` o `exp₅` que vuelvan a entrar en un umbral.
5. Separar lo leído en el código de lo estimado a mano. Lo no leído se declara.

## Límites

- Sólo lectura. No compilar Lean ni correr nada pesado en esta PC: hay poca RAM y poco disco. No bajar archivos nuevos
  si los de `.temp/a/p82/` coinciden con las huellas.
- No repetir la ola 1 ni reabrir los exponentes 5 y 6, salvo que aparezca un error concreto.
- No tocar los encargos de la nube (`review/factory/nube-encargos-2026-12-23.md`) ni las hipótesis 4.1, 4.3 y N.
- Nada a Charroin ni a terceros. Sin publicar y sin escrituras Git.

## Verificación

- `python review/2026-12-23/m_inventario.py`: biblioteca estándar, unos segundos. Recorre los 38 archivos, extrae las
  apariciones y falla si alguna no figura en la tabla del informe. Los fuentes no están versionados: si faltan, tiene
  que decirlo y comprobar sólo el informe contra un listado guardado al lado, sin dar por leído lo que no pudo leer.
- El dictamen lleva gate de un agente distinto del autor. Lo hace la coordinadora, en `review/2026-12-23/GATE_M.md`,
  después de la entrega. Hasta entonces el informe se rotula «sin gate».
- `AGENTS.md` y `MAPA.md` los actualiza la coordinadora con el resultado del gate.
