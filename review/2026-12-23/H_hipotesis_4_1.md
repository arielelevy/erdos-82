# H · Hipótesis 4.1 de la v2: prueba corta, por pares `(S, t)`

23/12/2026. Escrita por teorema-A (`claude-opus-5-6`) sobre la vía de `SINTESIS_coordinadora.md` §2.
**Estado: PROBADO, con gate de un agente (`GATE_coordinadora.md`): pasa.** Insumo externo: Barvinok–Hartigan (BH), Teorema 1.4.

## Enunciado
Sea `W` simétrica, con valores en `[p₀, 1−p₀]` y constante de Lipschitz `L` en ℓ¹. Sean `w = n^{−1/4}`,
`y = ⌈n^{1/2−ε}⌉` y `0 < ε < 1/8`. Existe `n₀(p₀, L, ε)` tal que para **todo** `n ≥ n₀`, **toda** realización de
tipos `x`, **todo** `S ⊆ B` con `|S| = y` y **todo** `t` con `yt` par y `|t − μ̄_S| ≤ 2`:

    P(G[S] es t-regular | x) ≥ (2πy)^{−(y−1)/2}.

Es 4.1 con `c = (2π)^{−1/2}` y cualquier `C ≥ 0`, porque el factor de deriva es `≤ 1`. Vale para toda `x`, no sólo a.a.s.

## Prueba
Sean `N = y(y−1)/2`, `v₀ = p₀(1−p₀)`, `p_e` las probabilidades y `q = t/(y−1)`. En la ventana,
`|p_e − p_{e'}| ≤ 2Lw`, así que `|q − p_e| ≤ 2Lw + 2/(y−1)`. Para `y ≥ 1 + 4/p₀`, `q ∈ [p₀/2, 1−p₀/2]`.

**1. Caso homogéneo.** Sea `P_q` el modelo con todas las aristas en `q`, y `A_t` el evento «`t`-regular». La matriz de
máxima entropía es constante por simetría e igual a `q`. La forma cuadrática de BH es `q(1−q)[(y−2)I + J]`, con
determinante exacto `(q(1−q))^y (y−2)^{y−1}(2y−2)`. Como `yt` es par y `q(1−q) ≤ 1/4`, BH da

    P_q(A_t) ≥ (2πy)^{−(y−1)/2} · γ₁ 2^y / (2√(πy)),   con γ₁ = γ₁(p₀) > 0, para y ≥ y₁(p₀).

**2. Cambio de medida.** En `A_t` hay exactamente `qN` aristas, así que `P_q` es constante ahí. Entonces
`P_q(·|A_t)` es uniforme sobre los grafos `t`-regulares y, por simetría, cada arista tiene marginal `q`. Con
`ℓ = dP/dP_q` y Jensen,

    ln[P(A_t)/P_q(A_t)] = ln E_q[ℓ | A_t] ≥ E_q[ln ℓ | A_t] = −Σ_e KL(q‖p_e) ≥ −Σ_e (q−p_e)²/(p_e(1−p_e)).

Con `(a+b)² ≤ 2a² + 2b²`, la suma es a lo sumo `K = (4L²w²y² + 4y/(y−1))/v₀ ≤ (4L²w²y² + 8)/v₀`.

**3. Cierre.** El exponente sobrante es `y ln 2 − ½ln(4πy) + ln γ₁ − K`. A esta escala `w²y² = y·(yw²)` y
`yw² = O(n^{−ε}) → 0`; entonces `K = o(y) + O(1)` y el exponente es positivo para `n ≥ n₀`. ∎

## Controles y alcance
- `controles.py` verifica el paso 2 por enumeración completa para `y = 4, 5, 6`, con seis perfiles al azar y todos los
  grados `1 ≤ t ≤ y−2` posibles.
- Sirve sólo para cotas **inferiores**. No da la LLT de dos lados que usa 4.3.
- No reproduje BH: se cita.
