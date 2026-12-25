# 68 · La inversión `N(C)` → tasa, con todos los pasos

Encargo 68, tandas 5 a 8, objetivo `17442acd`, 24/12/2026. Autor: un agente (Fable 5.2), **sin gate**. La sesión se
cortó una vez; este archivo se escribió en la segunda mitad, con unos 20 minutos.

**Alcance.** Esto es una implicación de cálculo: «hipótesis de umbral ⟹ tasa». **No** prueba la hipótesis. Que
`N(C) ≤ exp₄(K·C⁵log⁶C)` salga de la prueba de Howe sigue siendo lectura candidata (informe 16, `GATE_L.md`), no
teorema. `log` es el natural; `log_k` y `exp_k` son los iterados `k` veces; `exp₀(x) = x`, `log₀ n = n`.

## Qué queda probado

### Hipótesis `H_k(K, C₀)` (para `k ≥ 1` entero, `K > 0`, `C₀ ≥ 1` reales)

> Para todo real `C ≥ C₀` y todo entero `n ≥ exp_k(K·C⁵·log⁶C)` vale `F(n) ≥ C·log n`.

Notación: `g(C) := K·C⁵·log⁶C` en `C ≥ 1`; `a := 5^{6/5}·K^{−1/5}`; `φ(y) := y^{1/5}/(log y)^{6/5}` en `y > 1`.

### Teorema 1 (la inversión) — PROBADO en papel, condicional a `H_k`

Para todo `k ≥ 1`: si vale `H_k(K, C₀)`, entonces existe `n₀ = n₀(k, K, C₀)` tal que para todo `n ≥ n₀`

> `F(n) ≥ a·log n·(log_k n)^{1/5}/(log_{k+1} n)^{6/5}`, con `a = 5^{6/5}·K^{−1/5} = (15625/K)^{1/5}`.

La constante `c = a` depende sólo de `K`. `n₀ = exp_k(y₀)`, con `y₀` definido en el paso 2; depende de `k`, `K`, `C₀`.

**Prueba.**

1. *`φ` es creciente en `y ≥ e⁶` y tiende a infinito.* `(log φ)'(y) = 1/(5y) − 6/(5y·log y) = (log y − 6)/(5y·log y) ≥ 0`
   si y sólo si `log y ≥ 6`. Y `log φ(y) = (1/5)log y − (6/5)log log y → ∞`.
2. *Elección de `y₀`.* Por el paso 1 existe `y₁ ≥ e⁶` con `a·φ(y₁) ≥ C₀`, y entonces `a·φ(y) ≥ C₀` para todo
   `y ≥ y₁`. Sea `y₀ := max(y₁, exp(a^{5/6}))`. Para `y ≥ y₀` valen a la vez:
   (i) `log y ≥ 6 > 0`; (ii) `a·φ(y) ≥ C₀ ≥ 1`; (iii) `(log y)^{6/5} ≥ a`.
3. *Elección de `C`.* Dado `n ≥ n₀ := exp_k(y₀)`, sea `y := log_k n` (bien definido y `≥ y₀`, porque `exp_k` es
   creciente y `log_k` es su inversa en la imagen). Sea `C := a·φ(y) = a·y^{1/5}/(log y)^{6/5}`. Por (ii), `C ≥ C₀ ≥ 1`.
4. *Cota de `log C`.* Por (iii), `C = y^{1/5}·a/(log y)^{6/5} ≤ y^{1/5}`, así que `log C ≤ (1/5)·log y`. Por (ii),
   `log C ≥ 0`. Luego `0 ≤ log C ≤ (log y)/5` y, como `t ↦ t⁶` es creciente en `t ≥ 0`, `log⁶C ≤ (log y)⁶/5⁶`.
5. *El umbral se cumple.* `C⁵ = a⁵·y/(log y)⁶ = (5⁶/K)·y/(log y)⁶`. Con el paso 4:
   `g(C) = K·C⁵·log⁶C ≤ K·(5⁶/K)·(y/(log y)⁶)·((log y)⁶/5⁶) = y`.
   Entonces `exp_k(g(C)) ≤ exp_k(y) = n`.
6. *Conclusión.* `C ≥ C₀` y `n ≥ exp_k(g(C))`: por `H_k`, `F(n) ≥ C·log n = a·log n·(log_k n)^{1/5}/(log_{k+1} n)^{6/5}`,
   porque `log y = log_{k+1} n`. ∎

**Variante con `C` entero** (PROBADO, misma cuenta). Si `H_k` sólo se supone para `C` entero `≥ C₀`: se usa
`C' := ⌊C⌋` con el `C` del paso 3. Pidiendo además `a·φ(y) ≥ C₀ + 1` y `≥ 2` en el paso 2, queda `C' ≥ C₀`,
`C' ≥ 1`, `g(C') ≤ g(C) ≤ y` (`g` es creciente en `C ≥ 1`: producto de dos crecientes no negativas), y
`C' ≥ C − 1 ≥ C/2`. Tasa: la misma con `c = a/2`; y con `c = (1−ε)a` para cualquier `ε > 0`, subiendo `n₀`.

**Variante con el `∀ᶠ` del Lean.** El teorema compilado tiene la forma «para todo `C`, eventualmente `F(n) ≥ C log n`»
(lectura; ver «Qué no»). `H_k` es esa forma **más** una cota explícita del «eventualmente». El Teorema 1 no usa nada
más de la prueba.

### Teorema 2 (el exponente `6/5` es exacto relativo a la hipótesis) — PROBADO en papel

`g` es continua, estrictamente creciente en `[1, ∞)`, `g(1) = 0`, `g → ∞`; sea `g⁻¹: [0,∞) → [1,∞)` su inversa.

**(a) Forma óptima.** Bajo `H_k`, para `n ≥ exp_k(g(C₀))`: `F(n) ≥ g⁻¹(log_k n)·log n`. *Prueba:* con `y = log_k n ≥ g(C₀)`,
`C := g⁻¹(y) ≥ C₀` y `exp_k(g(C)) = n`. ∎

**(b) Asintótica de la inversa.** `g⁻¹(y) = (1+o(1))·a·φ(y)` cuando `y → ∞`. *Prueba:* sea `C = g⁻¹(y)`, que tiende a
infinito. `log y = log K + 5·log C + 6·log log C`, así que `log y/(5·log C) → 1`. Y
`C⁵ = y/(K·log⁶C) = (5⁶/K)·(y/(log y)⁶)·(log y/(5 log C))⁶`, cuyo último factor tiende a 1. ∎
Más fino: `g⁻¹(y) = a·φ(y)·(1 + (6/5)·(6·log log y)/log y·(1+o(1)))`: la ganancia sobre el Teorema 1 es un factor
`1 + O(log log y/log y)`, de orden inferior (PARCIAL: el segundo orden no lo escribí con resto).

**(c) No se mejora desde `H_k` sola.** Sea `Φ(n) := ⌈g⁻¹(log_k n)·log n⌉` para `n ≥ exp_k(g(C₀))` (y cualquier valor
antes). `Φ` es no decreciente y cumple `H_k(K, C₀)`: si `C ≥ C₀` y `n ≥ exp_k(g(C))`, entonces `log_k n ≥ g(C)` y
`g⁻¹(log_k n) ≥ C`. Por (b), `Φ(n) ≤ (1+o(1))·a·log n·(log_k n)^{1/5}/(log_{k+1} n)^{6/5} + 1`. Luego **ningún
argumento que use sólo `H_k`** (aunque agregue que `F` es entera y no decreciente) da:
un exponente `b < 6/5` en `log_{k+1} n`, un exponente mayor que `1/5` en `log_k n`, ni una constante mayor que `a`. ∎

Lectura: `6/5 = q/p` con `p = 5`, `q = 6` los exponentes del umbral. En general, con umbral
`exp_k(K·C^p·log^q C)` (`p > 0`, `q ≥ 0`) la misma cuenta da `C = (p^q/K)^{1/p}·y^{1/p}/(log y)^{q/p}`
(PROBADO sólo para `p=5, q=6`; el caso general es la misma cuenta con `5 → p`, `6 → q`, y pide `log y ≥ q` en el
paso 1; **no la escribí aparte**). El `6/5` sólo baja si baja el `log⁶C` del umbral; el `1/5` sólo sube si baja `C⁵`.
`H_k` no dice nada de eso: es cuestión de `D/σ ≍ C⁵log⁶C` en la prueba (informe 16; dado por bueno, sin releer).

### Corolario 3 (umbrales `exp₃`, `exp₂`, `exp₁`) — PROBADO en papel, cada uno condicional a su `H_k`

El Teorema 1 vale para todo `k ≥ 1` con la misma `a = 5^{6/5}K^{−1/5}` y `n₀ = exp_k(y₀)`, mismo `y₀`:

| Umbral supuesto `n ≥ …` | Tasa para `n ≥ exp_k(y₀)` |
|---|---|
| `exp₄(K·C⁵log⁶C)` | `F(n) ≥ a·log n·(log₄ n)^{1/5}/(log₅ n)^{6/5}` |
| `exp₃(K·C⁵log⁶C)` | `F(n) ≥ a·log n·(log₃ n)^{1/5}/(log₄ n)^{6/5}` |
| `exp₂(K·C⁵log⁶C)` | `F(n) ≥ a·log n·(log₂ n)^{1/5}/(log₃ n)^{6/5}` |
| `exp₁(K·C⁵log⁶C)` | `F(n) ≥ a·(log n)^{6/5}/(log₂ n)^{6/5}` |

En `k = 1`: `y = log n`, y `log n·y^{1/5} = (log n)^{6/5}`. La prueba no usa `k` salvo en «`exp_k` creciente con
inversa `log_k`». El Teorema 2 vale igual para cada `k`. Ninguna fila toca una potencia `n^c`: eso pediría `k = 0`
(`n ≥ K·C⁵log⁶C`), que no está en el encargo.

## Qué no

- **ABIERTO / lectura candidata:** que `H₄` valga para la prueba de Howe con los recortes 02 y 03. Lo afirma el
  informe 16 como lectura; aquí no se revisó. Tampoco `H₃`, `H₂`, `H₁`: son hipotéticas (⛔ «piso `exp₃`» según la
  cabecera de `AGENTS.md`).
- **Cotejo con el Lean: sólo el enunciado final.** Leído en la fuente: `~/howe82/Conjectures/Erdos/P82/Part036.lean:261`,
  `theorem target : Filter.Tendsto (fun n : ℕ => (Erdos82.F n : ℝ) / Real.log n) Filter.atTop Filter.atTop`.
  Es cualitativo: equivale a «∀ `C`, ∀ᶠ `n`, `F(n) ≥ C·log n`» y **no expone `N(C)`**. La inversión no tiene
  contraparte en Lean contra la cual cotejar línea por línea; no abrí ningún otro archivo del proyecto.
  `Real.log` es el natural, como acá.
- **Control numérico chico (no es prueba).** Script abajo, menos de un segundo. Para `K ∈ {1, 10, 10⁴}` e
  `y ∈ {10⁶, 10¹², 10³⁰, 10¹⁰⁰, 10³⁰⁰}`: `g(C)/y ≤ 1` en los 14 casos con `C ≥ 1` (de `0,0007` a `0,77`, creciente
  en `y`), y `g⁻¹(y)/(a·φ(y))` baja de `3,5` a `1,05`. Coincide con los Teoremas 1 y 2(b), y muestra que la
  convergencia a 1 es lenta (orden `log log y/log y`): a `y` moderado la forma óptima 2(a) gana un factor 1,5 a 2,5.
  El caso `K = 10⁴`, `y = 10⁶` da `C < 1`: está fuera del rango `y ≥ y₀`, como debe.
- `K` y `C₀` no están calculados en ninguna parte; por lo tanto `a` y `n₀` tampoco.
- Base del logaritmo: si la hipótesis viniera con `log₂` en `C·log n` o dentro de `log⁶C`, cambia `K` (y `a`) por
  una constante absoluta; los exponentes no.

## Primer paso que falla o falta

En la implicación, ninguno que yo vea: los seis pasos están escritos. Lo que falta para `ESTADO: PROBADO` según el
criterio del encargo es el cotejo con el Lean, y no es posible tal como está pedido: el Lean prueba el enunciado
cualitativo y no expone `N(C)`. El primer eslabón sin prueba de la cadena completa es `H₄` misma.

## Siguiente paso concreto

1. Formalizar el Teorema 1 en Lean como lema independiente
   (`(∀ C ≥ C₀, ∀ n ≥ exp_k (K*C^5*log C^6), C*log n ≤ F n) → ∀ᶠ n, a*log n*(log_k n)^(1/5)/(log_{k+1} n)^(6/5) ≤ F n`):
   son los pasos 1 a 6, sin nada de grafos.
2. Gate de otro modelo sobre los pasos 2 (iii) y 4, que es donde se usa `C ≥ 1` y `a ≤ (log y)^{6/5}`.
3. El trabajo real sigue siendo extraer `N(C)` explícito del Lean (umbrales `∀ᶠ`, informes 20 a 33 y 45).

## Script del control

```python
import math
def g(C,K): return K*C**5*math.log(C)**6
for K in (1,10,1e4):
    a=5**1.2*K**-0.2
    for y in (1e6,1e12,1e30,1e100,1e300):
        C=a*y**0.2/math.log(y)**1.2
        lo,hi=1.0,1e61
        for _ in range(300):          # bisección de g^{-1}(y)
            mid=(lo+hi)/2
            if g(mid,K)<=y: lo=mid
            else: hi=mid
        print(K,y,"C=%.4g"%C,"g(C)/y=%.4f"%(g(C,K)/y if C>=1 else float('nan')),"ginv/C=%.4f"%(lo/C))
```

ESTADO: PARCIAL — la inversión está probada en papel para `exp₄`, `exp₃`, `exp₂` y `exp₁` con `c = 5^{6/5}K^{−1/5}`, y el `6/5` es exacto relativo a la hipótesis; no hay cotejo con el Lean (que no expone `N(C)`) ni gate, y la hipótesis `H_k` sigue siendo lectura.
