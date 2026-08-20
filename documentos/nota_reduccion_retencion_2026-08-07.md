# La reducción por retención: #82 ⟸ el paso uniforme + el endgame de spread ≤ 1

> ⚠⚠ **TÍTULO Y RANGO CORREGIDOS por el gate del 2026-08-20** (el original decía «una
> constante en `(0.5, 0.707]`»): (a) el `0.707` como techo fue retirado por la corrección
> de §2 del MISMO día y nunca llegó al título/§3/§5 — el techo vigente es **condicional**:
> `r ≤ 2^{−1+1/(2γ)}` con `γ` el exponente del endgame (Medido `2/3` ⟹ `0.841`; si fuera
> `½`, sin techo); (b) la reducción tiene DOS hipótesis, no una: el paso `(ρ,θ)` con
> constantes **uniformes** y el endgame `γ > 0` — que es #82 restringido a spread `≤ 1`.
> Disposición completa: `documentos/GATE_paperA_2026-08-20.md`.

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

> **Definición.** Un *paso de contracción con retención `r`* es: **para una constante
> `r` fija (uniforme sobre todos los grafos — ⚠ cuantificación precisada por el gate del
> 20/08: sin uniformidad la hipótesis es vacua)**, todo grafo `G` tiene un inducido `H`
> con `|H| ≥ r·|G|` y `spread(H) ≤ spread(G)/2` (`spread = Δ − δ`).

> **Proposición.** Si existe un paso de contracción con retención constante `r`, entonces
> `f(n) ≳ n^{1+log₂ r}` (el `≳` absorbe un factor constante `r^{O(1)}` por el redondeo
> del número de pasos — ⚠ el `(1−o(1))` original era incorrecto, gate 20/08).
> *Prueba.* Iterar `⌈log₂ n⌉` veces: el spread cae de `< n` a `< 1`, o sea a 0 (regular),
> y el tamaño queda `≥ n·r^{⌈log₂ n⌉} ≥ r·n^{1+log₂ r}`. ∎

> **Corolario 1 (#82).** `r > 1/2` ⟹ `f(n) ≥ n^{δ}`, `δ = 1+log₂ r > 0` ⟹ **#82 resuelto**.

> ⚠ **CORRECCIÓN (revisión del mismo día).** La Proposición de arriba es correcta pero su
> **hipótesis es asintóticamente falsa**: a spread 1 el paso obliga a spread 0 (exhibir un
> regular) y ahí la retención medida es `1.4·m^{−1/3} → 0`, no constante. Hay que separar
> el endgame (ver `teorema_pendiente_2026-08-07.md`, Prop. 1′):
>
> ```
> Fase 1 (spread → 1): n → n^{1−1/p}      Fase 2 (spread 1 → 0): m → 1.4·m^{2/3}
> ⟹ f(n) ≳ n^{(1−1/p)·(2/3)}
> ```
>
> Sobrevive con las DOS hipótesis explícitas *(gate 20/08)*: **`r > 1/2` uniforme
> (equivalentemente `p > 1`) MÁS el endgame `γ > 0` ⟹ #82** — el endgame no es
> decorado: si en spread `≤ 1` sólo valiera Ramsey (`F = Ω(log m)`), la cadena da
> `c·log n` y no resuelve #82. La selección aleatoria no supera el umbral (`θ ≤ ρ + o(1)`;
> exactamente `1` en perfiles suaves). **El techo es CONDICIONAL a `γ`**: `f ≤ C√n`
> fuerza `r ≤ 2^{−1+1/(2γ)}` — con `γ = 2/3` (Medido): `0.841`; con `γ = 1/2`: sin techo.

⟹ **#82 se reduce a: el paso uniforme `r > ½` + #82 restringido a spread `≤ 1`.**
Enunciado finitario con umbral incondicional; el techo `0.841` es condicional al `γ`
Medido *(«techo demostrado» era etiqueta superior al estado — gate 20/08)*.

## 3. Lo que dicen nuestros datos, y la tensión que los delata

- **Medido (certificado, 2026-08-06):** ventana 1 con target constante a retención
  **0.546 (`G(36,½)`) y 0.568 (`G(44,¼)`)** — *dentro* de la ventana viable
  (`(0.5, 0.841]` con el techo corregido — gate 20/08).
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

## 3bis. ★★★ MEDICIÓN ADVERSARIAL (2026-08-07): `r ≈ 2^{−1/2}`, el techo teórico

Recocido sobre todos los grafos (volteo de aristas), máximos **certificados** por CP-SAT.

**(a) Retención de UN halving** — la hipótesis exacta de la reducción
(`adversarial_halving.py`, fitness `max{|S| : spread(G[S]) ≤ ⌊spread(G)/2⌋}/m`):

```
m = 20 → 0.7000     m = 24 → 0.7083     m = 28 → 0.7500
umbral que resuelve #82: 0.5    techo (DM, con endgame): 0.841
```

Los tres **muy por encima del umbral 0.5** y por debajo del techo corregido. El valor
`≈ 0.70–0.71` coincide con el que predice el mecanismo tipo-graphon (`w² = ½ ⟹
w = 2^{−1/2}`) y con la cota de aristas del core en densidad ½ (`√(2e)/m = 2^{−1/2}`):
**tres derivaciones del mismo número, todas sobre grafos densos por tipos.** ⚠ La
"cuarta coincidencia" (techo de DM) era artefacto de la versión ingenua de la reducción y
queda retirada: el techo real es `2^{−1/4}`.

**(b) Contracción COMPLETA en un paso (a spread ≤ 1): REFUTADA**
(`adversarial_retencion.py`): `m = 20 → 0.450`, `m = 24 → 0.500`, `m = 28 → 0.500`.
No todo grafo tiene un inducido de ventana 1 de tamaño `≥ m/2`. Esto **resuelve la
tensión de §3**: el eslabón que falla es la retención en su versión de un tiro, no la
serie `F ≈ 1.4·m^{2/3}`.

**(c) `F` adversarial en spread 1** (`adversarial_spread1.py`, dobles intercambios que
preservan la clase): `m=24 → F=12` (ratio 1.44), `m=28 → F=13` (ratio 1.41) contra 14
aleatorio. El adversario apenas araña un punto: **la serie `1.4·m^{2/3}` es robusta**,
no un artefacto del muestreo aleatorio. `(BOOT′)` sale fortalecida.

**(d) Anatomía del enemigo**: los grafos extremales de (b) tienen densidad `≈ ½`,
spread `≈ m/2` y 10–12 grados distintos en escalera — **el recocido redescubrió por su
cuenta la familia por tipos de Dyson–McKay**. Evidencia directa de que el enemigo del
problema es la familia tipo graphon.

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
- El objetivo cuantitativo: `r ∈ (0.5, 0.841]` (techo condicional a `γ = 2/3` Medido;
  gate 20/08) — MÁS el endgame `γ > 0`, que es la segunda hipótesis, no un detalle.
- Los dos experimentos de §4 deciden si nuestros datos favorables sobreviven al caso
  adversarial. Requieren cómputo (VM o local con paciencia); ninguna teoría nueva.
