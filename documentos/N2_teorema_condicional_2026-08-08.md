# N2: el teorema condicional — bootstrap lineal con cuantificadores completos

**2026-08-08 (noche).** Formalización de N2 (`plan_ideas_2026-08-08.md` §A), sobre N1
(`N1_ventana_angosta_2026-08-08.md`). Estructura modular: un **motor** (Teorema N2, el
bootstrap por reducción lineal de AKS) y las hipótesis como corolarios enchufables.
Incluye el análisis del corte prefijado (relación lógica con (BOOT′)): **no se dispara**.
Etiquetas: **Probado / Condicional**.

Notación: `f(n) = min_{|G|=n} F(G)`; "H es `(1+ε)`-casi-regular" ⟺ `Δ(H) ≤ (1+ε)·δ(H)`;
`γ(ε) := (ε/12)^{208/ε²}` (la constante del Teorema 1.2 de AKS con `p = ½`).

## 1. Ingredientes (todos con dueño)

- **(I1) AKS Teorema 1.2** (arXiv:0710.2106): todo grafo de orden `n` y densidad `≥ ½`
  tiene un subgrafo inducido `(1+ε)`-casi-regular de orden `≥ γ(ε)·n`.
- **(I2) Invariancia**: `F(G) = F(Ḡ)`, y `G` o `Ḡ` tiene densidad `≥ ½`.
- **(I3) Monotonía**: `f(n+1) ≥ f(n)` (si `|G| = n+1`, `F(G) ≥ F(G−v) ≥ f(n)`).
- **(I4) Teorema A** (nuestro, arXiv `submit/7926821`): `f(m) ≤ (√(2e) + η(m))·√m` con
  `η(m) → 0`.
- **(I5) N1 §1**: dentro de la familia por tipos con ventana `≤ 1+ε`, el mínimo de
  `F/√m` es `A_ε = √(2e/ε)·(1+o(1))` (cota superior probada; inferior en orden, Esquema).

## 2. El motor

> **Teorema N2 (bootstrap lineal).** Sean `ε ∈ (0,1)`, `α > 1` y `m₀ ∈ ℕ` tales que
>
> **(Hyp)** todo grafo `H` `(1+ε)`-casi-regular con `|H| ≥ m₀` cumple `F(H) ≥ α·f(|H|)`.
>
> Entonces existe `C = C(ε, α, m₀) > 0` con
>
> ```
> f(n) ≥ C·n^δ ,     δ = ln α / ln(1/γ(ε)) > 0 ,
> ```
>
> y en particular `f(n)/log n → ∞`: **#82**.

*Prueba.* **(Paso único.)** Sea `n ≥ n₁ := ⌈m₀/γ(ε)⌉` y `G` con `|G| = n`, `F(G) = f(n)`.
Por (I2), WLOG (pasando a `Ḡ`, que no cambia `F`) la densidad es `≥ ½`. Por (I1) hay `H`
inducido `(1+ε)`-casi-regular con `m := |H| ≥ γn ≥ m₀`. Entonces

```
f(n) = F(G) ≥ F(H) ≥ α·f(m) ≥ α·f(⌈γn⌉)        (Hyp; luego (I3), m ≥ γn)
```

**(Iteración.)** Definir `n_0 = n`, `n_{k+1} = ⌈γ·n_k⌉`. Mientras `n_k ≥ n₁`, el paso
único da `f(n) ≥ α^k·f(n_k)`. Como `n_{k+1} ≤ γn_k + 1`, vale
`n_k ≤ γ^k n + 1/(1−γ)`, así que el primer `K` con `n_K < n₁` cumple

```
K ≥ ln(n / n₂) / ln(1/γ)      con  n₂ := (n₁ + 1/(1−γ)) / γ   (constante).
```

Con `f ≥ 1` trivial: `f(n) ≥ α^K ≥ (n/n₂)^{ln α / ln(1/γ)} = C·n^δ`. ∎

Observaciones de cuantificadores: (i) la hipótesis se usa **una vez por escala**, sobre el
`H` que AKS extrae de un grafo *arbitrario* de esa escala — no hace falta que la clase
casi-regular sea cerrada bajo la reducción; (ii) `γ` sólo entra en el **exponente** `δ`,
nunca en su signo: cualquier `α > 1` fijo alcanza; (iii) todos los `o(1)` viven en los
corolarios, no en el motor.

## 3. Los dos enchufes

> **Corolario N2.1 — (H-typ-débil) ⟹ #82.** Supongamos que existen `c ∈ (0,1)` y
> `ε < (1−c)²` tales que, para todo `H` `(1+ε)`-casi-regular suficientemente grande,
>
> **(H-typ-débil)**   `F(H) ≥ (1−c)·√(2e/ε)·√|H|`
>
> (es decir: en la clase angosta, las construcciones ajenas a los tipos no cierran el
> hueco divergente `ε^{−1/2}` de N1 más que en un factor `1−c`). Entonces (Hyp) vale con
> `α = (1−c)/((1+τ)√ε)` para todo `τ > 0` y `m₀ = m₀(τ)`, porque el Teorema A da
> `f(m) ≤ (1+τ)√(2e)·√m` para `m ≥ m₀(τ)`. Con `ε < (1−c)²` es `α > 1`: **#82**. ∎

> **Corolario N2.2 — (BOOT′ v2) ⟹ #82.** Si existe `A > √(2e)` fijo y `ε₀ > 0` tal que
> todo `H` `(1+ε₀)`-casi-regular grande cumple `F(H) ≥ A·√|H|`, el mismo argumento da
> `α = A/((1+τ)√(2e)) > 1`: **#82**. ∎

Números (con `τ → 0`; `ln(1/γ)` de la tabla del MAPA §4):

```
 corolario      parámetros            α          ln(1/γ)      δ = ln α / ln(1/γ)
 N2.1        ε = 0.5,  c = 0        1.414        2644         1.3·10⁻⁴
 N2.1        ε = 0.5,  c = 0.29     1.004        2644         1.5·10⁻⁶
 N2.1        ε = 0.2,  c = 0.5      1.118       21291         5.2·10⁻⁶
 N2.2        A = 2.34 (ε₀ = 0.5)    1.0036       2644         1.4·10⁻⁶
```

`δ` es ridículo y **positivo** — `n^δ` aplasta `log n`; #82 no pide más.

## 4. El corte prefijado: ¿(H-typ-débil) ≡ (BOOT′) sin ángulo nuevo? — NO se dispara

Relación lógica sobre la misma clase `(1+ε)`-casi-regular:

- **(H-typ-débil) ⟹ (BOOT′ v2)** cuando `(1−c)√(2e/ε) ≥ A`: la hipótesis comparativa es
  **estrictamente más fuerte** como cota (pide `≍ ε^{−1/2}√m`, no `2.34√m`).
- **(BOOT′ v2) ⇏ (H-typ-débil)**: una cota absoluta en `2.34√m` no dice nada del hueco
  `ε^{−1/2}`.
- **El ángulo nuevo es la forma, y es real**: (BOOT′ v2) exige ganar un margen fino
  (`2.34` contra `2.3316`, un 0.36 %) **uniformemente**; (H-typ-débil) tolera perder
  hasta un **29 %** contra el óptimo por tipos (a `ε = 0.5`) y #82 igual sigue. Además es
  la forma que N1 hace *plausible*: dentro de los tipos el hueco no sólo no se cierra —
  diverge. La hipótesis pone toda la carga en un enunciado de extremalidad finitario
  ("los tipos son cuasi-óptimos en la clase angosta"), el mismo molde del Corolario C.

Se registra: **no son equivalentes, el ángulo existe, N2 se sostiene como avance.**

## 5. Estado y qué lo ataca

```
Teorema N2 (motor, bootstrap lineal)      PROBADO       incondicional, cuantificadores completos
Corolario N2.1 ((H-typ-débil) ⟹ #82)      PROBADO       condicional; tolera c ≤ 29 % a ε = 0.5
Corolario N2.2 ((BOOT′ v2) ⟹ #82)         PROBADO       condicional; α = 1.0036
(H-typ-débil) en sí                        ABIERTO       peso #82; lo ataca N3 por refutación
                                                        (una familia no-graphon con
                                                        F < (1−c)√(2e/ε)·√m la mata) y la
                                                        evidencia empírica de la grilla
                                                        (A_ε ∝ ε^{−1/2} medido en los 106)
Cota inferior de tipos (N1 §2, orden)      ESQUEMA       siguiente pieza de escritura de la ruta
```

**Lectura**: la Ruta B queda empaquetada — un teorema incondicional limpio más una
hipótesis única, finitaria, comparativa y con margen. Publicable como programa junto con
N1. El experimento que la ataca (N3) es el mismo que ataca la barrera `√(2e)` del
Corolario C: dos pájaros, una cola de cómputo.
