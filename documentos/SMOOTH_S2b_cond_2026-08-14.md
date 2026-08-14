# (S2b-cond): el calco NO es textual — es MEJOR: disyunción de coordenadas + Krawtchouk central

**2026-08-14 (noche).** La resolución de la 5ª moneda (`SMOOTH_S2b_2026-08-14.md` §C).
Al intentar el calco adversarial de `TRANS_rebanado` sobre el indicador de ventana
apareció una diferencia real y una estructura que la supera. Etiquetas: **Probado (Lema D,
estructural) / Esquema fuerte (la expansión, con BK-W nombrado) / Reducción**. Estado
global: `estado_2026-08-09.md`.

## 0. El punto adversarial, enfrentado primero

El indicador del rebanado (`traza(u,L) = π*`) es un **producto de bits**: su expansión es
el binomio exacto de `TRANS_rebanado` §1. El indicador de ventana **fija SUMAS**
(`d̃_u ∈ {q,q+1}`, `Σa = α`, `Σb = β`, `L` lows) — level sets, no bits. **El calco textual
no existe.** Lo que existe es mejor:

## 1. Lema D (disyunción de coordenadas) — **Probado** (estructural, dos líneas)

Para un par `(F₀, π)`:

- la **admisibilidad** lee sólo `A` restringida a `(F₀×F₀) ∪ (F₀×{a,b})` — aristas
  internas y bits `a,b` DE `F₀`;
- la **desviación** `dev_π = Σ_{v∉F₀} ξ_v·1[perfil(v) = π]` lee sólo
  `((V∖F₀)×F₀) ∪ ((V∖F₀)×{a})` — aristas hacia afuera y bits `a` DE afuera.

**Conjuntos de coordenadas disjuntos.** ⟹ en un host producto (`gnp`/dos bloques) la
admisibilidad es **independiente** de la desviación: `E[dev² | adm] = E[dev²]` **exacto**
— la condición es gratis, sin pérdida ninguna. Toda la dificultad de (S2b-cond) vive
únicamente en el paso producto → perfil, y el acople pasa **sólo** por la elección común
de `F₀`. ∎

## 2. La expansión — **Esquema (fuerte)**, con las tres piezas nombradas

> ⚠ **ENSAMBLADO el 2026-08-14 (noche): `SMOOTH_S2b_cond_ensamble_2026-08-14.md`** — con
> una corrección: la base de la expansión NO puede ser `p = ½` (diverge bajo el perfil,
> sesgo `0,09` por coordenada); es la **producto sesgada** por tipo de slot, donde la
> identidad es exacta (SC1: 1,8e−15) y la masa de ventana **se cancela algebraicamente**.
> Queda UN paso cuantitativo: **Lema E.2** (`corr_T`, un BK-K con inserción `φ_T`),
> Esquema con plantilla. Lo de abajo se lee con esa corrección.

Promediando sobre `F₀` (uniforme en `(k−1)`-subconjuntos) y expandiendo `1_adm(F₀)` en
las variables centradas de SUS coordenadas (las internas):

```
Avg_{F₀ adm}[dev²]  =  Avg[dev²] · (1 + E),
E  =  Σ_{S≠∅} λ_S · corr_S(host)
```

- **`λ_S` — coeficientes del indicador de ventana, EXPLÍCITOS y sin host**: son Fourier
  del producto de level sets respecto de la medida sesgada — Krawtchouk evaluada en la
  ventana. La ventana está en el CENTRO (`q ≈ k/2`), y los coeficientes relativos de un
  level set central decaen `|λ_S|/λ_∅ = O((C·s/n_c)^{s/2})` (`s = |S|`,
  `n_c = C(k−1,2) + 2(k−1)` coordenadas) — la suavidad del CLT local del modelo PURO,
  cómputo explícito, no hipótesis. ⚠ **BK-W (bookkeeping nombrado)**: escribir esa cota
  central con constante — y el aparato para verificarla exacta **ya existe**:
  `p1_puro_seq`/`ngraf` computan exactamente estos conteos-coeficientes hasta `k = 25`.

  **BK-W PROBADO (2026-08-14 noche, `SMOOTH_BKW_2026-08-14.md`)**: la redacción encontró
  que el decaimiento central **no hace falta** — la cota trivial `|λ_S| ≤ λ_∅` (una
  línea) ya da `E ≤ (1+√β₂)^{n_c} − 1 = O(log²m·m^{−1/4}) = o(1)`. El decaimiento
  Krawtchouk queda como **margen Medido** (relajaría `n_c²β₂ = o(1)` a `n_cβ₂ = o(1)`),
  y las paridades determinadas están cocientadas exactas (`Γ = ⟨χ_{Σa}, χ_{Σb}⟩`).

  **BK-W VERIFICADO (2026-08-14, `smooth_bkw_test.jl`, Walsh–Hadamard completa sobre
  `2^{n_c}`, criterio prefijado BW1)**: `k=5` (`n_c = 20`, 3 combos de masa máxima):
  `C_s(rms) = 0.8–1.3` **plano** en `s = 1..8` ⟹ la serie converge con `C ≈ 1.3`; y
  `C_s(max)` NO crece (4.0 en `s=5`, luego 1.9, 1.76): **CUMPLE**. Hallazgo estructural:
  los máximos son las **direcciones de paridad determinadas** — `|λ_S| = λ_∅` EXACTO para
  el carácter `(−1)^{Σa}` (el combo fija `Σa = α`; ídem `Σb` y el handshake). No son
  fallas del decaimiento: son las duales de las sumas fijadas, **enumerables exactas**, y
  sus términos de correlación son XOR de fila completa (orden `≥ k`) ⟹ `β₂^{k/2}`,
  despreciables. En la redacción de BK-W se cocientan primero (trabajar en el sublático
  con las sumas fijas) y el decaimiento central rige para el resto.
- **`corr_S` — correlaciones centradas del host, entre adentro y afuera**: por el Lema D
  los índices de `S` (internos) y los de `dev²` (externos) son disjuntos ⟹ son
  **correlaciones centradas genuinas, sin diagonales** — la frase textual de
  `TRANS_rebanado` §1 — y el stack las acota: `|corr_S| ≤ β₂^{|S|/2}·(1+o(1))`, a órdenes
  `≤ n_c = O(k²)` (la forma en media no tiene tope de orden, `TRANS_rebanado` §5).
- **Convergencia de la serie**: `Σ_s C(n_c, s)·(Cs/n_c)^{s/2}·β₂^{s/2}` está dominada por
  `Σ_s (C'·√(s·n_c·β₂))^s / s^{s/2}`-tipo con `n_c·√β₂ = O(log²m · m^{−1/4}) → 0` ⟹
  `E = o(1)`. **La pérdida es `1+o(1)` — mejor que el `poly(k)` que (SMOOTH) exige.**

## 3. Por qué esto NO paga la moneda (y las cuatro anteriores tampoco lo hacían así)

La moneda aparecía siempre al **comparar la familia condicionada contra la libre pagando
la masa** (`1/P[cond] ≈ 2^k` o `m^{c−½}`). Acá la masa **no entra nunca**: el cociente
`λ_S/λ_∅` es interno al indicador (la masa se cancela), y las correlaciones son del host,
no del ensamble. El precio es una serie geométrica en `β₂^{1/2}` — el MISMO precio que el
rebanado ya pagó y tarifó. La diferencia estructural que lo permite: **Lema D**. Donde no
hay disyunción de coordenadas (p.ej. transferir el evento `k`-dimensional entero,
`TRANS_compatible` §1) la moneda es inevitable; donde la hay, no hay moneda.

## 4. Consecuencia y estado

```
(S2b-cond)  ⟸  Lema D (PROBADO)  +  BK-W (Krawtchouk central, explícito; verificable
                exacto con p1_puro_seq)  +  stack (H_w) en media (PROBADO, sin tope)
⟹  Σ_𝒜 dev²  ≤  O(B_spec)·q(1−q)·t̄·#𝒜·(1+o(1))     [la forma que (S3) consume]
```

**(S3)** queda: Paley–Zygmund sobre esta cota (estándar) + la no-degeneración de `X̄,Ȳ`
(fracción `1/poly(k)` de cores con marca — sale del mismo segundo momento). Después de
eso, (SMOOTH) entera queda reducida a: **BK-K** (S2b §A), **BK-W** (acá), la cola `Hw` §2
(Esquema, bootstrap), y redacción. Cada pieza con instrumento existente y verificación
numérica disponible.
