# Gate de la Rama D: el mecanismo de bancos PASA; el "δ′ incondicional" se REBAJA a condicional al frente espectral; y los bancos no suben δ*

**2026-08-15.** La pasada adversarial que `ramas_Hfinal_2026-08-15.md` exigía antes de
tomar el `δ′ ≈ 0,021` de la Rama D como resultado. Veredicto en tres partes: **(1) el
mecanismo está bien** (aritmética, constantes, anidamiento, amortización — todo
verificado); **(2) el "incondicional" estaba sobrevendido**: existe un régimen — spike
espectral difuso — que pasa TODOS los tests de la dicotomía de D sin dar bancos, y que
rompe la cadena por la constante `B_spec` ⟹ δ′ queda **condicional al frente espectral**
(el mismo frente de clase ya en cola); **(3) los bancos NO suben `δ*`**: la estructura
min-max del crossover da `δ′ < δ` siempre — suben el piso hacia `δ*`, nunca el techo.
Etiquetas: **Verificado (mecanismo) / CORRECCIÓN (el claim) / Cuenta (crossover) /
⚠ dos criterios prefijados fallados por calibración, registrados**. Código:
`ramaD_gate_test.jl`. Estado global: `estado_2026-08-09.md`.

## 1. Lo verificado del mecanismo ✓

- **Aritmética del crossover** (a mano): `σ* = 0,0317 ⟹ δ′ = 0,0210` con `δ = δ*`;
  `σ* = 0,0018 ⟹ δ′ = 0,0194` con `δ = 0,0202`. Las tasas: costo `1−log₂(1+t)` por
  vértice bancado (0,8625 a `t = 0,1`), ganancia marginal `½ − 0,5193·0,8625 = 0,0521`
  (el ½ es el split adversarial de colores) — consistentes.
- **Constantes del Lema 8**: `R(k, m_{L8}) ≤ k^{m_{L8}} ≤ m^{1−C}` con
  `m_{L8} = ⌈5μ^{−1}b²⌉` ⟹ `b = Θ(√((1−C)log m / log log m))` — funciona para todo
  `C < 1` ✓; `|X| ≥ 5m_{L8}²` trivial ✓; el seed `X := B∪W` mete a `B` en `X` sin
  perder densidad (`|B| = o(|W|)`) ✓.
- **Anidamiento** (DIC-B2): `S_j ⊆ T_i` para `j > i` ⟹ los bancos del mismo color
  concatenan en clique con el terminal ✓; **amortización**: overhead `O(log(2/t))` por
  paso contra `b = ω(1)` bancados ✓.

## 2. ⚠ El agujero del "incondicional": el spike difuso

Host `p_{uv} = ½ + η·v_uv_w` (`v = ±1` spread, `η` constante chica). Balance exacto:

- **pasa la dicotomía de D entera**: normalización ✓ (desvíos de grado `η√m`, z ≈ 0,16);
  gemelos ✓; (H̄) ✓ (`β̃_J ≈ (2η)^j + ruido` — la masa bancable asintótica es
  `e^{−Θ(m)}`, no `m^{−C}`); ⟹ **ni bancos ni boost disparan**;
- **y rompe la cadena**: `B_spec = 4η²m = Θ(m)` — la constante de (S2b) queda `O(2^k)` y
  la de L2.2 queda `m^{1,13c+}`: ambas divergen.

⟹ el `δ′` de la Rama D es **condicional a `B_spec ≤ m^{ε₀}` tras normalización** — el
mismo frente espectral del que ya cuelga (RAM). Lo positivo: **D redujo la
condicionalidad de δ′ al MISMO único frente** (gemelos y (H̄) los come el banco), así
que el teorema condicional y el companion incondicional comparten UNA condición externa.
Salida constructiva señalizada: el spike difuso es una **modulación de densidad global
(rank bajo)** — el candidato natural es re-centrado por perfil de densidad en el lado
AKS (preprocesamiento tipo regularidad): exactamente el contenido del frente de clase.

**⚠ Dos criterios prefijados fallados por calibración (registrados, género (C1))**:
RD1(ii) pedía `max|corr| ≤ 0,1` y el RUIDO de gnp(1024) ya da 0,148 (el host nulo lo
fallaba — criterio defectuoso); RD1′(ii) pedía fracción bancable `≤ 3×` gnp y a `m`
finito la cola gaussiana desplazada da 22× (`P(2,46σ) = 0,7%` — exactamente lo medido,
0,0073). Ninguna de las dos fallas toca el argumento asintótico (señal fija `< t*` ⟹
cola `e^{−Θ(m)}`), y la parte medible del régimen se confirmó: `B_spec` salta **13×**
(4,1 → 54,2) con señal 0,026, debajo de la banda bancable.

## 3. ¿Los bancos suben `δ*`? — NO (cerrado con la estructura del crossover)

La cuenta min-max es concluyente: el adversario presenta la escala buena cuando le
conviene, y el valor garantizado es `min_σ max(piso + tasa·σ, (½+δ)(1−costo·σ))` — el
máximo interno se alcanza SIEMPRE por debajo de `½+δ` (la rama buena ES el caso que
define `δ`). ⟹ los bancos **suben el piso incondicional hacia `δ*`** (las palancas:
monocromatizar el banco `⟹ δ′ → δ`; componer banco con terminal-F), pero no pueden
superar el techo de la conjunta. La vía "bancos como levante de `C_boost`" muere por lo
mismo: el binding de la conjunta vive en el caso bueno, donde no hay falla que bancar.

## 4. Estado propio

```
Mecanismo de bancos (DIC-B1/B2 + crossover)   VERIFICADO (gate pasado)
δ′ ≈ 0,021 "incondicional"                    REBAJADO ⟹ condicional al frente espectral
                                              (B_spec ≤ m^{ε₀} post-normalización) —
                                              la MISMA condición única de (RAM)
Bancos ⟹ subir δ*                             NO — suben el piso, no el techo (min-max)
Frente espectral                              EL único frente externo del programa entero;
                                              candidato: re-centrado por perfil de densidad
                                              (rank bajo) en el lado AKS
```

El estado global vive en `estado_2026-08-09.md`.
