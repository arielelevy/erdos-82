# Lema BK-W: la serie de (S2b-cond) converge con la cota espectral TRIVIAL — el decaimiento central pasa de obligación a margen

**2026-08-14 (redacción).** El segundo ítem de la lista de `SMOOTH_S3_2026-08-14.md` §3.
El plan (`SMOOTH_S2b_cond_2026-08-14.md` §2) era probar el decaimiento central
`|λ_S|/λ_∅ ≤ (Cs/n_c)^{s/2}` (Krawtchouk central, un CLT local). **La redacción encontró
que no hace falta**: la serie converge con la cota de una línea `|λ_S| ≤ λ_∅`, porque el
propio §2 ya tenía `n_c·√β₂ → 0`. El decaimiento central (BW1, medido plano) queda
recalificado: **margen, no obligación**. Etiquetas: **Probado (BK-W.1, BK-W.2, Teorema
BK-W) / Medido (el decaimiento central, BW1/BW2)**. Verificación: `smooth_bkw_lema.jl`
(BW2, 0 fallas) + `smooth_bkw_test.jl` (BW1). Estado global: `estado_2026-08-09.md`.

## 0. Setting

Modelo puro `p = ½` sobre las `n_c = C(k−1,2) + 2(k−1)` coordenadas internas de `F₀`
(aristas internas + `a`-bits + `b`-bits). `1_adm` el indicador de ventana
(`d̃ ∈ {q,q+1}`, `Σa = α`, `Σb = β`, `L` lows); Fourier uniforme
`λ_S := E[1_adm·χ_S]`, `χ_S = (−1)^{Σ_{i∈S}x_i}`, `λ_∅ = P[ventana]`. La serie de
(S2b-cond) §2: `E = Σ_{S≠∅} (λ_S/λ_∅)·corr_S(host)` con `|corr_S| ≤ β₂^{|S|/2}·(1+o(1))`
a todo orden `≤ n_c` (stack en media, `TRANS_rebanado` §5 — insumo PROBADO, con la
disyunción de índices garantizada por el Lema D).

## 1. Lema BK-W.1 (cota espectral universal) — **Probado, una línea**

> Para todo `S`: `|λ_S| = |E[1_adm·χ_S]| ≤ E[1_adm·|χ_S|] = λ_∅`.  ∎

Es **ajustada**: las paridades determinadas (§2) la alcanzan con igualdad — no hay cota
`< λ_∅` uniforme en `S`. Lo que sí decae es el grueso del espectro (§4), pero no se usa.

## 2. Lema BK-W.2 (paridades determinadas) — **Probado, exacto**

> Sea `Γ := ⟨χ_A, χ_B⟩` con `χ_A = (−1)^{Σa}`, `χ_B = (−1)^{Σb}` (orden 4). Sobre
> `supp(1_adm)` vale `χ_A ≡ (−1)^α`, `χ_B ≡ (−1)^β` ⟹ para todo `S` y `γ ∈ Γ`:
> `λ_{S△γ} = ±λ_S`. En particular `|λ_A| = |λ_B| = |λ_{A△B}| = λ_∅` **exacto**.

**Prueba.** `λ_{S△A} = E[1_adm·χ_S·χ_A] = (−1)^α·λ_S` porque `χ_A` es constante en el
soporte; ídem `χ_B`. ∎ (El handshake no agrega elementos: `Σ_i d̃_i = 2e + α + β` ⟹
`(−1)^{Σd̃} = (−1)^{α+β} = χ_A·χ_B` en el soporte — ya está en `Γ`.)

**Verificado** (`smooth_bkw_lema.jl`, `k=5`, WHT completa): `|λ_A|/λ_∅ = |λ_B|/λ_∅ =
|λ_{A△B}|/λ_∅ = 1,0` exacto. Esto **explica los máximos de BW1**: el `C_s(max) = 4,0` en
`s = 5` es exactamente `1^{2/5}·20/5 = 4,0` — la paridad `χ_A`. El espectro tiene
simetría 4-fold por `Γ`; el cociente por `Γ` queda disponible como refinamiento si
alguna vez hiciera falta (§4) — **para la convergencia no se necesita**.

## 3. Teorema BK-W (la serie) — **Probado**

> Con BK-W.1 y el insumo del stack (`|corr_S| ≤ β₂^{|S|/2}(1+o(1))`):
> ```
> |E|  ≤  Σ_{s=1}^{n_c} C(n_c,s)·β₂^{s/2}  =  (1+√β₂)^{n_c} − 1  ≤  2·n_c·√β₂
> ```
> (la última para `n_c√β₂ ≤ ln 2`). Con `n_c = O(log²m)` y `√β₂ = O(m^{−1/4})`:
> `|E| = O(log²m · m^{−1/4}) = o(1)`.
> ⟹ `Avg_{F₀ adm}[dev²] = Avg[dev²]·(1 + o(1))` — **la pérdida de (S2b-cond) es
> `1+o(1)`**, mejor que el `poly(k)` que (SMOOTH) exige.

**Prueba.** Triángulo sobre la serie, BK-W.1 en cada término, binomio. ∎

Sin sobreventa: la condición real del teorema es **`n_c²·β₂ = o(1)`** (dominante en
`s = 1`). El régimen de la cadena la cumple con `m^{1/2}/polylog⁴` de sobra.

## 4. El decaimiento central, recalificado: de obligación a MARGEN — **Medido**

La cota `|λ_S|/λ_∅ ≤ (Cs/n_c)^{s/2}` (BW1: `C_s(rms) = 0,7–1,4` plano, `k = 5` y `6`)
**ya no es un bookkeeping pendiente de la cadena** — es margen cuantificado:

- Con la cota trivial la serie exige `n_c²·β₂ = o(1)`; con el decaimiento central
  exigiría sólo `n_c·β₂ = o(1)` — un `log²m` entero de holgura extra en `β₂`, disponible
  si algún host peor lo pidiera. Probarla sería el CLT local central (pariente de
  (P1-EQ)); hoy no la consume nadie.
- **BW2** (`smooth_bkw_lema.jl`, criterio prefijado, espectro EXACTO de `k=5`, combo de
  masa máxima `(3,3,3,2)`): `S(x) = Σ_{S≠∅}(|λ_S|/λ_∅)x^{|S|}` contra `(1+x)^{n_c}−1`:

```
x (=√β₂)   S(x) exacto   cota trivial   cota/exacto
0,1        0,705         5,73           8,1
0,03       0,143         0,806          5,6
0,01       0,042         0,220          5,2       ⟹ 0 fallas; margen real 5–8×
```

## 5. Estado propio

**BK-W: Probado** — en la forma que la cadena consume (Teorema BK-W, cota trivial +
stack). El enunciado fino de decaimiento central queda **Medido** (BW1/BW2), registrado
como margen. ⟹ **(S2b-cond) tiene ya sus tres ingredientes cuantitativos probados**
(Lema D + BK-W + stack en media); lo que le queda es la redacción del ensamble (la
expansión §2 de `SMOOTH_S2b_cond`, hoy Esquema fuerte — el calco adversarial). Quedan de
la lista de redacción: **(S3b)** y la cola `Hw` §2. El estado global vive en
`estado_2026-08-09.md`.
