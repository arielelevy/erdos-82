# R2 (R-mod): las frecuencias malas son una bola de una norma de grupo, y su conteo son los casi-módulos

**2026-08-08 (noche, continuación de G1).** Segunda pasada del frente Gauss-rango
(`R2_G1_dicotomia_slice_2026-08-08.md` §3): la estructura del conjunto de frecuencias
degeneradas. Resultado: el conjunto malo tiene **estructura lineal exacta** (Lema R1,
probado y verificado), su centro es literalmente la paridad, y su conteo queda reducido a
un objeto que el proyecto ya tenía nombrado: **los casi-módulos del host** (N5).
Etiquetas: **Probado / Medido / Conjetura / Abierto**.

## 1. Lema R1 — Probado (y verificado exacto)

Para `a ∈ F₂^m` y host `G` con adyacencia `A`, el bloque cruzante es
`(M_a)_{uv} = A_{uv}·(a_u ⊕ a_v)`, o sea **`M_a = D_aA + AD_a` sobre F₂: lineal en `a`**.

> **(a) Norma de grupo.** `M_{a+b} = M_a + M_b` ⟹ `‖a‖ := rank_{F₂}(M_a)` cumple
> `‖a+b‖ ≤ ‖a‖ + ‖b‖`, `‖a‖ = ‖𝟙+a‖` (complemento). El núcleo `{‖a‖ = 0}` son las
> frecuencias constantes en cada componente conexa; **para `G` conexo es `{0, 𝟙}`: la
> paridad**. Las frecuencias de rango bajo forman una **bola centrada en la paridad**.
>
> **(b) Sesgo en el cubo.** Para `x` uniforme en `F₂^m`, por Weyl differencing
> (`Q(x)+Q(x+h) = Q(h) + x^T M_a h` en char 2):
> ```
> |E[(−1)^{Q_a(x)}]|² = E_{h∈ker M_a}[(−1)^{Q_a(h)}]·2^{−rank(M_a)}  ⟹  |E| ≤ 2^{−rank(M_a)/2}.
> ```
> Dos líneas, exacto; el factor del kernel es 0 o ±1 (Q lineal sobre el radical).

Verificación (`codigo/verificar_Rmod.py`): fórmula del kernel contra fuerza bruta, error
máximo **0.00e+00** en 30 frecuencias; 0 violaciones de `2^{−r/2}`; núcleo = `{0, 𝟙}`
exacto en host conexo.

## 2. El puente al slice: malas ⟹ casi-módulo — Probado el puente, Conjetura el conteo

G1′ dice: `σ_slice(a) ≥ σ₀` ⟹ existe clase `C` (wlog `⊆ A₀`), `|C| ≥ δm`, con las filas
de `B_a` mutuamente `2εm`-cercanas. Pero para `u, v` del mismo lado,
`N_{B_a}(u) Δ N_{B_a}(v) = D_uv ∩ supp(a)`: la frecuencia es mala sólo si su soporte
**esconde todas las diferencias** de una clase grande:

> `|D_uv ∩ supp(a)| ≤ 2εm` para todo `u,v ∈ C` ⟹ los vértices de `C` tienen filas casi
> iguales **fuera** de `[m] ∖ supp(a)`... es decir, `C` es un **casi-módulo** del host
> (filas idénticas salvo un conjunto controlado). El conjunto de frecuencias malas de un
> host está **indexado por sus casi-módulos**: `supp(a)` debe evitar (salvo `2εm`) la
> unión `∪_{u,v∈C} D_uv` de algún casi-módulo `C`.

**Medido — el ejemplo canónico se comporta exacto** (blow-up de estrella, `k = 4` bloques
de 5, aleatorio dentro de bloques ⟹ sin gemelos plenos): las 7 frecuencias constantes por
bloque con `α₀ = 0` dan

```
T=001..110 (6 frecuencias): rank(M_a) = 2, sesgo slice +0.49..+0.50   ← malas, familia coset
T=111 (partición completa): rank(M_a) = 2, sesgo slice −0.012        ← rango bajo pero NO mala
control (a aleatorias):     rank(M_a) = 8..16                          ← genéricas, buenas
```

Dos lecturas: (i) las malas vienen en **familias coset** dictadas por la estructura de
bloques (los casi-módulos), tantas como `2^{k−1}`, con `k` acotado por el gap de
casi-gemelos del host; (ii) ⚠ **mala-en-slice ⊊ rango-bajo**: `T=111` es la partición
completa y ahí el acople `|S∩A₀| + |S∩A₁| = y` mata el sesgo — el slice es más benigno
que el cubo, no menos.

> **Conjetura (R-count).** Host con gap de gemelos (`|D_uv| ≥ ε₀m` para todo par) y sin
> casi-módulos de tamaño `≥ δm`: `#{a : σ_slice(a) ≥ σ₀} ≤ f(ε₀, δ, σ₀)` — finito,
> independiente de `m`. Hosts **con** casi-módulos grandes van a la rama N5
> (casi-blow-up ⟹ recursión), que ya está nombrada. La dicotomía vive a nivel de host.

## 3. Lo que queda del programa (R-mod)

```
Lema R1 (estructura lineal, norma, paridad=centro)   PROBADO    verificado exacto
Puente G1′ ⟹ casi-módulo                             PROBADO    la identidad D∩supp(a)
(R-count): #malas ≤ f(ε,δ,σ₀) sin casi-módulos       CONJETURA  el ejemplo la cumple
(R-modulación): malas ⟹ factor Θ(1) en el conteo      ABIERTO    calco del término de
                                                                paridad de (*)
Marginalización de localizadas                        ESQUEMA    sin cambios
```

**La foto**: la cadena de R2 quedó así — G1 (spread, probado) + R1 (estructura de las
malas, probado) + casi-módulos como índice de las malas (puente probado, conteo
conjeturado con el ejemplo a favor) + modulación (abierto, con plantilla: la paridad).
El enemigo de M2-min ya no es una dicotomía difusa: es **contar casi-módulos y calcar el
término de paridad**. Y los hosts con casi-módulos grandes son exactamente la rama N5 —
la arquitectura converge en vez de ramificarse.
