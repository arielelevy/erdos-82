# Gate adversarial de N · solapamiento lineal y `Ω(√n)` · 23/12/2026

**Gate:** `teorema-A-2` (Claude Sonnet 5.6). Autor de N: `teorema-A` (Claude Opus 5.6). Un agente; **no es gate multiagente.**
**Leído:** N, I, K, H, la v2 (l. 440–750) e Isaev–McKay (Teor. 4.4 y Lema 4.9).

## Dictamen: PASA

No encontré un paso que falle. N1 y N2 quedan **probados con gate de un agente**, condicionados a sus insumos (abajo).

## Cuantificadores verificados

- **N1.** Existen `c₀ ∈ (0,1/32]`, `C₀`, `K₀` (sólo de `p₀`) e `y₀(p₀,L)` tales que para todo `y ≥ y₀`, todo `x`, toda
  ventana de ancho `w = ω y^{−1/2}` con `ω² ≤ v₀/(8L²)`, todos `S, S′` de tamaño `y` en ella y `2 ≤ κ ≤ c₀y`:
  `P(A_S ∩ A_{S′}|x) ≤ K₀ e^{C₀κ²/y} P(A_S|x) P(A_{S′}|x)`.
- **N2.** Para todo `W` de la Definición 1.2 con `L > 0` existen `c, c′ > 0` (de `p₀, L`) con
  `P(F(G) ≥ c√n) ≥ 1 − e^{−c′n^{1/4}}` para `n` grande.

## Por paso

| Paso | Dictamen | Motivo |
|---|---|---|
| H con `w = ωy^{−1/2}` | pasa | `K ≤ (4L²ω²y+8)/v₀ ≤ y/2+8/v₀`, y `ln 2 > 1/2` |
| (1) K1 en `κ = Θ(y)` | pasa | K1 ya se enuncia para `κ ≤ y/32`. Rehíce las hipótesis de 4.9: `d_min ≥ (7/16)v_*y`, `r = 2/(7v_*)`, `γ = 3v_*`, piso `(y−2κ)`. En 4.4, `ρ₁ ≍ log y` y ninguna cota usa `κ` chico. La cola usa `2κ+2m ≤ 5y/16` |
| (2) K2 con `κ/y` constante | pasa | `Σ\|Δp\| ≤ Cκ²`, `‖ΔQ‖_∞ ≤ Cκ`, `‖ΔΣ‖_∞ ≤ Cκ/y²`, `Σ_f\|ΔC_ef\| ≤ Cκ/y`. Da `\|ΔΞ\| ≤ Cκ/y ≤ C/32`, uniforme en `H` y en los grados |
| Determinante | pasa | Concavidad en el sentido correcto: `(det Q_j/det Q′)^{1/2} ≤ e^{Cκ²/y}` |
| (3) K3, segunda inclinación | pasa | `g` tiene soporte en `I` y `\|g_u\| ≤ κ−1 ≤ c₃y`. Las cotas por entradas de `δ` salen con términos `κ²/y²`, menores |
| Identidad y peso de `H` | pasa | La identidad es exacta; `Σ_H p¹p²/p ≤ e^{Cκ²R₁R₂}` |
| Suma sobre grados, centro | pasa | El extra `(κ/y)²log²y` **no** tiende a 0; es `o(κ²/y)` y entra en `C₀`, como dice N |
| Intermedio | pasa | `C(κ/y)² ≤ 1/8` y `\|Ση⁰\| ≤ C(1+yR²)` acotado, porque `L²ω² ≤ v₀/8` |
| Extremo | pasa | Hoeffding `e^{−δ₁²y²}` contra `(2πy)^{y−1}` |
| (4) Cancelación de `ln y` | pasa | `ln ρ̄ ≤ (κ/2)ln y + C₂y` y `ln h ≤ κ[ln(8ec²/(gc₀)) − ½ln y]`. Con la elección de `c` queda `≤ −y` |
| Rangos medios de N2 | pasa | `μ̃²/y ≤ 1`, `Aμ̃ ≪ c₀y`; el término es `≤ K₀e^{−κ}` |
| (5) Constantes sin `L` | pasa | `L` entra sólo por `Lω ≤ √(v₀/8)`. `y₀` sí depende de `L`. No hay circularidad `c₀ → C₂ → c` |
| (6) Ventanas disjuntas | pasa | Dado `x`, los eventos «`G[B_i]` tiene un regular de orden `y`» usan aristas disjuntas: son independientes. `m = Θ(n^{1/4})`; el fallo de tipos es `e^{−Ω(n^{3/4})}` |
| Lemas `bigoverlap` y `hyp` de la v2 | pasa | Releídas las pruebas; `M ≥ 3y` vale |

## Control propio

`gate_n_controles.py` (no importa nada del autor), segundos en local. Con `y = 32, 64, 96` y `κ` hasta `y/4`, inclinando
de nuevo con `H` vacío, completo y al azar:
- `\|ΔΞ\|·y/κ ≤ 0,21` y `Δ ln det·y/κ² ≤ 1,93`, estables en `y` a igual `κ/y`;
- `‖δ‖` en `I` por `y/κ` `≤ 3,8` y afuera por `y²/κ²` `≤ 2,1`;
- el piso `(y−2κ)` se cumple, y la suma del último rango da 0 fallas (con constantes inventadas).

No prueba los órdenes; sólo que no aparece un crecimiento en el régimen lineal.

## Condicionado a

- K1 (su prueba la releí en los puntos de arriba; no la rehíce entera) y H.
- Barvinok–Hartigan 1.4 e Isaev–McKay 4.4 y 4.9 como citas. No reproduje sus pruebas; de BH no releí el enunciado.

## Menores (no afectan el resultado)

- §1: «`c` del orden de `e^{−O(1/c₀)}`» omite un logaritmo: sale `e^{−O(ln(1/c₀)/c₀)}`, porque `C₂` incluye `½ln(1/c₀)`.
- N usa `yLw` y K usa `2Lwy` para la deriva. La v2 da `yLw`; no cambia nada.
- La atribución del `Ω(√n)` al borrador de Charroin (§8) debe quedar; este gate no la comparó.
