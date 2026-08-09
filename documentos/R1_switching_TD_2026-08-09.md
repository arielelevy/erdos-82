# R1 (switchings de cociente): el gaussiano de (Q) reducido EXACTO a (TD)

**2026-08-09 (tarde).** La ruta R1 de M2-min (`M2_ventana1_a_0` §3: "sin ideas nuevas,
sólo trabajo") ejecutada sobre el término gaussiano del cociente (Q) — el que ayer quedó
como ESQUEMA en el ensamblaje §3 y hoy a la tarde quedó **medido = 1** (`medir_Q.py`).
Resultado: el switching correcto factoriza por cores y **no deja residuo** — (Q)
gaussiano queda reducido exactamente a un enunciado de equidistribución de una letra,
**(TD)**, cuya expansión de Fourier son los sesgos cruzados de la familia (H_w).
Etiquetas: **Probado / Probado condicional / Reducción / Medido**.

## 0. Objetivo

Plantilla fija `(a,b,c)`: `a ≁ b`, `c ∼ b`, `D' = D'_ac`, `x = |D'|/m`. Clases
`𝒲_j = {E : E∪{a,b} ∈ 𝒲(a,b), |E∩D'| = j}` (`|E| = y−2`). M2-min necesita

```
|𝒲_0| ≥ (1−x)^{y−2}·|𝒲|·(1−o(1))        (W₁ = |𝒲_0|)
```

o sea que la distribución de `|E∩D'|` sobre `𝒲` sea la hipergeométrica.

## 1. El switching: gemelos exactos sobre el core — **Probado (la identidad)**

Movimiento entre `𝒲_j` y `𝒲_{j−1}`: `E = F + v` con `v ∈ E∩D'`, `E' = F + v'` con
`v' ∉ D'`, donde `v'` tiene **el mismo perfil que `v` sobre `F∪{a,b}`**
(`N(v')∩(F∪{a,b}) = N(v)∩(F∪{a,b})`). El patrón ventana-1 se preserva
automáticamente: cada `u ∈ F` conserva su grado (`v'∼u ⟺ v∼u`), `a` y `b` conservan
los suyos, y `deg(v') = deg(v) = r` por el matching del perfil. Para core `F`
(`|F| = y−3`) y perfil `π` sobre `F∪{a,b}`, sea `T_π ⊆ V∖(F∪{a,b,c})` la clase de tipo.
**Toda** pareja `(v, v') ∈ (T_π∩D') × (T_π∖D')` es una arista del switching. Doble
conteo, descomponiendo cada `E` por su `v` (`j` maneras del lado `𝒲_j`, `y−1−j` del
lado `𝒲_{j−1}`):

```
j·|𝒲_j|       = Σ_{F: |F∩D'|=j−1} Σ_{π ∈ Π(F)} |T_π ∩ D'|
(y−1−j)·|𝒲_{j−1}| = Σ_{F: |F∩D'|=j−1} Σ_{π ∈ Π(F)} |T_π ∖ D'|
```

con `Π(F)` = perfiles compatibles con el patrón. **Las dos sumas corren sobre el MISMO
conjunto de pares `(F,π)`** — no hay residuo de tamaños medios de clase entre los dos
lados. (Correcciones por exclusiones `v' ∉ E∪{a,b,c}` y `T_π∩F`: `O(y)` ítems por
clase — bookkeeping.)

## 2. (TD) ⟹ ratio hipergeométrico ⟹ (Q) gaussiano — **Probado condicional**

> **(TD) (equidistribución de tipos a través de `D'`).** Para (casi todo, ponderado por
> `|T_π|`) par `(F, π)` que aparece en §1:
> `|T_π ∩ D'| = x·|T_π|·(1 ± ε)`.

Con (TD), dividiendo las dos identidades de §1:

```
|𝒲_j|/|𝒲_{j−1}| ≤ [(y−1−j)/j] · [x/(1−x)] · (1+O(ε))
```

— el ratio hipergeométrico exacto — y telescopando,
`|𝒲_0| ≥ |𝒲|·(1−x)^{y−2}·(1−O(yε))`. ∎

**El umbral otra vez.** `E[|T_π|] ≈ m·2^{−(y−1)} = 2·m^{1−c}`: las clases de tipo son
no-vacías y grandes **exactamente cuando `c < 1`** — el mismo umbral del teorema de
swaps (un gemelo-exacto-sobre-`S` es un 1-swap con `w = 0`). El lado constructivo del
umbral es lo que hace denso el grafo de switching. Y la fluctuación genérica de
`|T_π∩D'|` es `√(x(1−x)|T_π|) ≈ m^{(1−c)/2}` ⟹ `ε ≈ m^{−(1−c)/2} → 0`: (TD) genérica
da `ε` polinomialmente chico, mucho más que el `o(1)` requerido.

## 3. Qué es (TD) por dentro: Fourier ⟹ sesgos cruzados (H_w) — **Reducción**

Con `ξ_v = 1_{v∈D'} − x` (indicador centrado de `D'`), la desviación de clase se
expande sobre los caracteres de las `y−1` coordenadas de `F∪{a,b}`:

```
|T_π∩D'| − x|T_π| = 2^{−(y−1)} Σ_{∅≠J ⊆ F∪{a,b}} ±(π)· Σ_v ξ_v·(−1)^{Σ_{u∈J} A_vu}
```

— los términos son **sesgos W1/(H_w) cruzados con `D'`**: la correlación entre el XOR
de filas indexado por `J` y la pertenencia a `N(a)ΔN(c)`. La falla de (TD) exige que
algún XOR de `≤ y−1` filas prediga la diferencia de vecindades de un par concreto —
**el objeto casi-módulo/XOR-módulo de siempre** (R1-lema, N5, (H_w)). Cauchy–Schwarz +
`‖ξ‖² = x(1−x)m` + W1 dan la versión "para casi todo `F`"; la cola ponderada es el
mismo layer-cake de H-cola. **Ninguna pieza nueva: (Q)-gaussiano ⟸ (TD) ⟸ la familia
(H_w)/H-cola en versión cruzada.**

## 4. Cadena actualizada de M2-min

```
(Q) reducción a cocientes host/sub-host      PROBADA   (ensamblaje §1, identidad)
(Q) capas mod-2 / mod-q                      PROBADAS  cond. (H̄-final) (Ψ, W1-q, H-cola)
(Q) gaussiano ⟸ (TD)                         PROBADO   cond. §2 (switching de gemelos, exacto)
(TD) ⟸ (H_w)-cruzada                         REDUCCIÓN §3 (Fourier; Cauchy–Schwarz + W1)
(TD) medida                                  CUMPLE    CT1/CT2 prefijados: media z² =
                                             0.985–1.03 en G(256/512,½), 0 clases con
                                             |z|>4 (n = 2400–4800 clases por punto);
                                             contraejemplo ELEVADO 3× (z² = 2.7–3.2,
                                             max|z| = 4.7) — la predicción
                                             discriminante del §3, confirmada
S1 (parámetros del sub-host)                 PROBADA   (Lema S1, hoy)
(Q) medido punta a punta                     = 1       (medir_Q.py, CQ1/CQ2 10/10)
```

La dureza de M2-min quedó comprimida en (TD) + (H̄-final) — dos enunciados de la misma
familia espectral, uno medible hoy y el otro medido en escalamiento ayer.
