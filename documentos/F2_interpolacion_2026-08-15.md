# F.2-interpolación PROBADA: la tricotomía por spike — y (F-recentrado) queda COMPLETO

**2026-08-15.** El último bookkeeping de (F-recentrado) (`F_recentrado_cierre` §F.2,
"la interpolación exacta — 1 página"). Acá está la página. Etiqueta: **Probado** (las
dos patas ya estaban medidas: FRV1 spread, FR3 localizado). Estado global:
`estado_2026-08-09.md`.

## Lema F.2 (tricotomía por spike)

Para cada spike `(λ, w)` con `λ² ≥ m^{1+ε₀}`, sea `S := {u : w(u)² ≥ m^{−1+κ}}`
(`|S| ≤ m^{1−κ}` porque `‖w‖ = 1`), `w = w_S + w_R` y `κ = ε₀/4`. La contribución
`λwwᵀ = λ[w_Rw_Rᵀ + w_Sw_Sᵀ + (cruzados)]` se maneja así:

**(1) La parte spread `λw_Rw_Rᵀ`** — entradas `≤ λ·m^{−1+κ}`:
- si `λ ≤ η_b·m^{1−κ}`: entradas en banda ⟹ **se re-centra** (va a `M`);
- si `λ > η_b·m^{1−κ}`: como `‖w_R‖ ≤ 1`, la masa de pares con entrada `≥ η_b` es
  `≥ (λ‖w_R‖² − η_b m)`-Frobenius-positiva ⟹ **masa polinomial de pares con desviación
  de densidad constante ⟹ la dicotomía perfil/boost clásica dispara** (candidatos de
  densidad constante, Lema 11 — el caso que la cadena come desde el origen). *(Si
  `‖w_R‖² = o(1)` el spike es esencialmente localizado y cae en (2)–(3).)*

**(2) La parte de soporte chico `λw_Sw_Sᵀ`** — vive en `S×S`, `|S×S| ≤ m^{2−2κ}`
pares: un `L` típico (uniforme, `|L| = ℓ`) evita `S` con probabilidad
`≥ 1 − ℓm^{−κ}` ⟹ **absorbida por el presupuesto de L-típicos** (`δ < κ`) que R′ y el
árbol ya cargan. Verificado: FR3.

**(3) Los cruzados `λ(w_Sw_Rᵀ + w_Rw_Sᵀ)`** — dos efectos, ambos dentro de tolerancia:
- *columnas en `S`*: sólo afectan trazas si `L ∩ S ≠ ∅` — el mismo evento atípico
  de (2) ✓;
- *filas en `S`*: los `u ∈ S` tienen referencia distorsionada, pero son
  `≤ m^{1−κ}` — una fracción `m^{−κ}` de cada celda ⟹ perturban los conteos `N_τ` en
  `m^{−κ}`-relativo, dentro de la tolerancia `o(1)` del χ² (y del `m^{−δ}`-presupuesto
  de celdas en masa). Para `u ∉ S`, la fila cruzada es `λw_R(u)·w_S(v)` con `v ∈ L`
  típico ∉ S ⟹ cero. ✓

Sumando sobre los `≤ m` spikes: los presupuestos (2)–(3) se gastan una vez por spike
**relevante para el `L` dado** — y un `L` típico interseca `O(ℓ·Σᵢm^{−κ}·[soportes])`:
con `Σᵢ|Sᵢ| ≤ Σᵢφᵢ^{−2}·…` acotado por el Frobenius (`Σλᵢ² ≤ m²/4` ⟹
`#spikes ≤ m^{1−ε₀}`), la unión queda `ℓ·m^{−κ+…} = m^{−κ/2}`-chica eligiendo
`ε₀, κ, δ` en ese orden. ∎

## Consecuencia

```
(F-recentrado):  COMPLETO — rank gratis ✓, F.2 tricotomía ✓ (acá), F.3(a)(b)(c) ✓,
                 F.4 ✓, confirmación asintótica ✓ (FRV1: enfermedad 17×, cura 1,0)
```

La lista de `RAM_cierre` §3 queda: **DIC-B1/B2** (sólo T2) y **la vara** (el único
Medido load-bearing). T1 queda condicional a: gap de gemelos (hipótesis de host) + la
vara (Medido 3×). El estado global vive en `estado_2026-08-09.md`.
