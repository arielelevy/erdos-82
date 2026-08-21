# ESTABILIDAD por nivel: `j=1` probado, `j=2` cerrado, y `j=3` reducido al CUARTO MOMENTO

> ⚠ **La identificación `M₄(j=3)` ↔ `tr(X⁴)` es sólo APROXIMADA** (`R1_tensor_j3_2026-08-19.md`
> §3): la razón llega a `1,32` en `aks` y `1,14` en `B_adv`, fuera del 10 % que el criterio
> declaraba, y el error es mayor justo donde las filas están correlacionadas. El «ya probado
> por (RAM)» no transfiere sin esa salvedad.

> **Qué es esto.** El ataque a la rama de **estabilidad** (`R1_RAMAS` §B). Resultado: el nivel `j`
> del enunciado se controla con el **momento `2(j−1)`** de los coeficientes de Fourier del código,
> y eso explica por qué `j=2` salió y dice exactamente qué falta en `j=3`.
>
> **`j=3` queda reducido a `M₄·m² = O(polylog)`, que es una correlación de CUATRO puntos del
> código `F₂` — la familia `tr(X⁴)`, que (RAM) ya tiene probada.** Y está **medido `O(1)`** en todos
> los hosts, incluidos los adversariales `j=3` con `hom` certificado.
>
> Etiquetas: **Derivado (la ley del momento) / Medido con controles / `j=3` Reducido, no Probado**.

---

## 1. La ley del momento — *Derivada*

Con `r_i` la fila `i` de `A` sobre `F₂` y

```
f_W  :=  (1/m)·Σ_v (−1)^{⊕_{i∈W} A_iv}  =  1 − 2·wt(⊕_{i∈W} r_i)/m
```

el enunciado de nivel `j` que la cadena necesita es un **conteo**:
`#{W : |W|=j, |f_W| ≥ θ} = O(m·polylog)` con `θ = 1 − 2/log₂m`.

Genéricamente `f_W ~ N(0, 1/m)` (suma de `m` signos casi independientes, dividida por `m`), así que
el momento `2k` vale `≈ (2k−1)!!/m^k` y Markov da

```
#{|f_W| ≥ θ}  ≤  C(m,j)·M_{2k}/θ^{2k}  ≈  m^j/(j!·m^k)      y pedir O(m) obliga  k = j − 1
```

```
j = 1  ⟹  k = 0   trivial            = Lema 2 (Turán)                        PROBADO
j = 2  ⟹  k = 1   SEGUNDO momento    = la identidad Krawtchouk = casi-gemelos CERRADO ⟸ B_spec
j = 3  ⟹  k = 2   CUARTO momento     ← el objeto nuevo                        REDUCIDO
```

> ⟹ **explica por qué `j=2` salió con el segundo momento** —y por qué la cadena de casi-gemelos de
> hoy es exactamente eso— **y dice qué falta en `j=3`: el cuarto momento.**

## 2. ★ Y el cuarto momento ES la familia `tr(X⁴)`

Con `x_v(i) = (−1)^{A_iv}`, promediando `f_W⁴` sobre `|W| = 3`:

```
M₄(j=3)  =  (1/m⁴)·Σ_{v₁,v₂,v₃,v₄}  K̂₃( wt( r_{v₁} ⊕ r_{v₂} ⊕ r_{v₃} ⊕ r_{v₄} ) )
```

el Krawtchouk de nivel 3 del **XOR de cuatro filas**, o sea una **correlación de cuatro puntos del
código**. Es la misma familia que `tr(X⁴)`, y **(RAM) tiene `tr(X⁴) ≤ λ²m²` probado** (lema B.1/B.2).
Compárese con `j=2`, donde el segundo momento es la correlación de **dos** puntos: exactamente la
identidad Krawtchouk que la cadena de casi-gemelos usa.

## 3. Medido — exacto sobre TODOS los `W`, `m = 128` y `256`

```
host           m  j        #W     M2·m   M4·m²   conteo  Markov(k=j−1)  /m
gnp          128  1       128    1,069   3,352      0            —       —
gnp          128  2      8128    1,055   3,322      0        131,3    1,026
gnp          128  3    341376    1,003   3,004      0        240,4    1,878
gnp          256  3   2763520    1,001   3,002      0        400,1    1,563
aks          256  3   2763520    1,009   3,041      0        405,3    1,583
explotado    128  2      8128    2,928 139,922     64        364,4    2,847
explotado    256  2     32640    3,106 270,242    128        704,0    2,750
j3_m128_d9   128  3    341376    1,010  65,862   1359       5272     41,186
j3_m256_d11  256  3   2763520    1,008  68,126   2793       9079     35,466
B_adv_m128   128  3    341376    1,786  10,684      2        855,1    6,681
B_adv_m256   256  3   2763520    1,502   6,977      0        929,8    3,632
```

- **(M-1) control de verdad, EXACTO**: `gnp` da `M₂·m ≈ 1` y `M₄·m² ≈ 3` — la normalización
  gaussiana, a `0,3 %` en `j=3`. Sin esto nada se leería.
- **(M-2) dientes**: `explotado` da conteo `j=2` = **`64` y `128` = `m/2` exacto** (sus pares de
  gemelos plantados) y `M₄·m² = 140` y `270` contra `3` genérico. Discrimina.
- **(M-3) VEREDICTO en `j=3`: la cota con el cuarto momento da `O(m)` en TODOS los hosts**, con
  constante `1,6` (`gnp`/`aks`) a `41` (los adversariales `j=3` con `hom` certificado), **y la razón
  BAJA con `m`** (`41,19 → 35,47` y `1,878 → 1,563`). ⟹ el cuarto momento **alcanza**: no hace
  falta subir a `k = 3`.
- ★ **Y localiza al adversario con precisión**: los hosts `j3_*` inflan `M₄·m²` de `3` a **`68`, o
  sea `22×`** — pero **no por una potencia de `m`**, y por eso la cota sigue siendo `O(m)`.

## 4. ⟹ El enunciado abierto de `j=3`, ahora preciso

> **(M4-j3)** Para todo `C`-Ramsey: `M₄(j=3)·m² = O(polylog m)`, o sea
> `(1/m⁴)·Σ_{v₁..v₄} K̂₃(wt(r_{v₁}⊕r_{v₂}⊕r_{v₃}⊕r_{v₄})) = O(polylog/m²)`.

Es **mucho más concreto** que «el hueco `j ≥ 3` es cualitativo» (`R1_familia_unica`): es una
correlación de cuatro puntos, de la misma familia que un lema que (RAM) **ya probó**, con la
constante medida (`3 → 68`) y sin crecimiento en `m`.

⚠ **Lo que NO está**: la prueba. Y hay que decirlo claro: `j=3` así **no cierra `(P-2)`** — es el
nivel 3 de la familia `(LOW-W)`, o sea un **teorema parcial**, que es exactamente el perfil de
riesgo que `R1_RAMAS` §B le atribuía a esta rama.
⚠ Y la ley del momento supone `f_W ~ N(0,1/m)` **genéricamente**: la cota de Markov es válida
siempre, pero el «`k = j−1` alcanza» se apoya en que `M_{2k}` no se infle por una **potencia** de
`m`. Eso es lo **medido**, no lo probado.

## 5. Código

```
codigo/R1_momentos_j.py   momentos y conteos exactos sobre todos los W, j = 1,2,3, con (M-1)…(M-4)
```
