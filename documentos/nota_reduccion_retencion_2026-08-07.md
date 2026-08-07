# La reducción por retención: #82 ⟸ una constante en `(0.5, 0.707]`

**2026-08-07.** Reemplaza a toda la familia (H)/(H′)/(H″)/(H‴), cerrada abajo con su razón
estructural. Etiquetas: **Probado / Medido / Abierto**.

## 1. La familia H, cerrada por completo (y por qué tenía que cerrarse)

| enunciado | estado |
|---|---|
| (H) `deg_S(v) = ⌊d_v/2⌋`, `\|S\| ≥ m/2` | **Refutada** con certificado (`G(28,½)`) |
| (H′) idem con `m/2 − O(1)` | **Refutada** con certificado (`G(36,½)`: `max\|S\| = 0`) |
| (H″) ventana ±1 a tamaño `m/2` | **Falsa a escala** (primer momento; colapso `m* ≈ 150–200`) |
| (H‴) target proporcional `β = \|S\|/m` | **VACUA**: `S = V` da `β = 1` y `deg_V(v) = d_v` — verificado por CP-SAT (`n=24 → max\|S\| = 24`) |

**Razón estructural (Probado, y es la lección):** la escalera necesita **contraer el
spread**, y ahí hay una dicotomía cerrada:

- **targets exactos** (`deg_S(v) = ⌊βd_v⌋`) sí contraen — `⌊d/2⌋ = ⌊(d+1)/2⌋` para `d`
  par — pero chocan con **obstrucciones de paridad** (es lo que refutó (H) y (H′));
- **targets con ventana ±1** evitan la paridad pero **no contraen**: iterar lleva
  `spread → β·spread + 2`, con punto fijo en `≈ 2/(1−β) ≥ 2`. Nunca llega a 0.

Ninguna variante de prescripción de grados puede dar la escalera. **Familia cerrada.**

## 2. La reducción por retención (Probado, dos renglones)

> **Definición.** Un *paso de contracción con retención `r`* es: todo grafo `G` tiene un
> inducido `H` con `|H| ≥ r·|G|` y `spread(H) ≤ spread(G)/2`
> (`spread = Δ − δ`).

> **Proposición.** Si existe un paso de contracción con retención `r`, entonces
> `f(n) ≥ n^{1+log₂ r}·(1−o(1))`.
> *Prueba.* Iterar `log₂ n` veces: el spread cae de `< n` a `< 1`, o sea a 0 (regular), y
> el tamaño queda `≥ n·r^{log₂ n} = n^{1+log₂ r}`. ∎

> **Corolario 1 (#82).** `r > 1/2` ⟹ `f(n) ≥ n^{δ}`, `δ = 1+log₂ r > 0` ⟹ **#82 resuelto**.

> **Corolario 2 (techo, condicional a Dyson–McKay).** Como `f(n) ≤ 4.26√n`, todo paso de
> contracción cumple `r ≤ 2^{−1/2} ≈ 0.7071`. **Ningún paso puede retener más del 70.7 %.**

⟹ **#82 se reduce a una única constante `r ∈ (0.5, 0.707]`.** Enunciado finitario, con
umbral explícito y techo demostrado.

## 3. Lo que dicen nuestros datos, y la tensión que los delata

- **Medido (certificado, 2026-08-06):** ventana 1 con target constante a retención
  **0.546 (`G(36,½)`) y 0.568 (`G(44,¼)`)** — *dentro* de la ventana viable `(0.5, 0.707]`.
- **Medido (certificado):** en spread 1 (aleatorios), `F ≈ 1.4·m^{2/3}`.

⚠ **Los dos juntos son imposibles como enunciados universales**: componer "spread 1 a
retención 0.55" con "`F ≈ m^{2/3}` en spread 1" daría `F ≳ n^{2/3}`, contradiciendo
`f(n) ≤ 4.26√n` de DM. Luego **al menos uno falla en el caso adversarial** — y cuál falla
es exactamente la pregunta abierta.

La sospecha, con su razón: ambas mediciones se hicieron sobre grafos **aleatorios** de la
clase (Havel–Hakimi + intercambios), no sobre los peores. La construcción de DM tiene
razón de grados 1.894 — lejos de spread 1 — así que no refuta directamente ninguna de las
dos; la pregunta es si existe una construcción **de spread 1** (o de retención) tan pobre
en regulares como la de DM.

## 4. El experimento que desbloquea (barato, decisivo)

**Minimizar `F` sobre grafos de spread 1**, adversarialmente: recocido sobre el espacio de
grafos con grados en `{d, d+1}` usando `F` exacto (CP-SAT) como fitness, `m = 24…32`,
minimizando sobre `d`. Maquinaria existente (`cstar_search.py --spread`, `exact_F_cpsat`).

- Si el mínimo adversarial sigue `≈ 1.4·m^{2/3}`: la serie es real, `(BOOT′)` se fortalece
  y el eslabón que falla es la retención (habría que medir retención adversarial).
- Si cae a `c·√m`: la serie era artefacto del muestreo aleatorio, y el último escalón
  (spread 1 → regular) cuesta `√m` — con lo que la escalera queda exactamente al borde del
  techo de DM.

**Análogo para el otro eslabón:** minimizar adversarialmente la retención alcanzable con
ventana 1 (¿existe un grafo donde ningún inducido de tamaño `0.51m` tenga spread ≤ 1?).

## 5. Estado del programa tras esta nota

- La escalera vuelve a estar **viva y bien planteada**, pero no por prescripción de grados
  sino por **contracción de spread con retención**.
- El objetivo cuantitativo es único y acotado: `r ∈ (0.5, 0.707]`.
- Los dos experimentos de §4 deciden si nuestros datos favorables sobreviven al caso
  adversarial. Requieren cómputo (VM o local con paciencia); ninguna teoría nueva.
