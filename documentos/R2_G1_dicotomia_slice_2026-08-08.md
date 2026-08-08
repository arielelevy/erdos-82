# R2: Lema G1 (sesgo del slice vía perfil de gemelos) y la reparación del motor

**2026-08-08 (noche, apertura del frente Gauss-rango).** Primera pasada sobre la pieza
central de R2 (`R2_gauss_rango_2026-08-08.md` §5.1). Dos resultados: (1) la **primera cota
rigurosa del sesgo cuadrático en el slice** — Lema G1, construido enteramente sobre W1,
con el perfil de diferencias de filas como parámetro; (2) el **último eslabón de la cadena
registrada del motor está refutado con certificado** — "gemelos-entre-clases ⟹ A1 ⟹ F
lineal" es falso, y la reparación correcta ya tiene forma (las frecuencias degeneradas se
tratan como la paridad: modulación constante en el conteo, no cota inferior de F).
Etiquetas: **Probado / Refutado / Medido / Abierto**.

## 1. Lema G1 — Probado

> **Lema G1.** Sea `B` un grafo en `[m]`, `S` uniforme de tamaño `y ≤ m/9`,
> `M' = m−y+1`, y para cada par `u ≠ v` sea `D'_uv = (N_B(u) Δ N_B(v)) ∖ {u,v}` y
> `W1_uv` la cota del Lema W1 para `Hyp(m−2, |D'_uv|, y−1)`. Entonces
>
> ```
> |E[(−1)^{e_B(S)}]|²  ≤  1/M'  +  (1/M'²)·Σ_{u≠v} min(1, W1_uv) .
> ```

*Prueba.* Muestreo ordenado sin reemplazo: `S = T ∪ {v}` con `T` uniforme de tamaño `y−1`
y `v` uniforme en `[m]∖T` (esto genera `S` uniforme). Como
`e_B(S) = e_B(T) + deg_B(v,T)`, pelando **un** paso (válido — es el paso único, no la
iteración que refutó a S2):

```
|E[(−1)^{e_B(S)}]| ≤ E_T[ |E_v[(−1)^{deg_B(v,T)} | T]| ] =: E_T[g(T)] ,
g(T) = (1/M')·|Σ_{v∉T} (−1)^{deg_B(v,T)}| .
```

Por Cauchy–Schwarz, `E[g]² ≤ E[g²]`, y al expandir el cuadrado:

```
E[g²] = (1/M'²)·Σ_{u,v} E_T[ 1_{u,v∉T} · (−1)^{deg_B(u,T)+deg_B(v,T)} ] .
```

Los términos diagonales suman `Σ_u P(u∉T) = M'`, o sea `1/M'`. Para `u ≠ v`:
`deg_B(u,T) + deg_B(v,T) ≡ |T ∩ D'_uv| (mod 2)` (los vecinos comunes cuentan dos veces,
y `T` evita `u, v`), y condicionado a `u,v ∉ T`, `|T ∩ D'_uv| ~ Hyp(m−2, |D'_uv|, y−1)`:
**el Lema W1 aplica verbatim**. ∎

Verificado exacto (`codigo/verificar_G1.py`): 9 casos (`G(m,½)`, `G(m,0.2)`, bloque
completo; `m = 16, 18`), **0 violaciones**. ⚠ A `m ≤ 18` el RHS es `> 1` (los factores
frontales de W1) — la cota es asintótica: a `m = 1000`, `y = 14`, con perfil genérico
(`|D| ≈ m/2`) el RHS es `≈ m^{−1/2}`.

> **Corolario G1′ (forma de dicotomía).** Si a lo sumo `δm²` pares tienen
> `|D'_uv| ∉ [εm, (1−ε)m]`, entonces
> `|E[(−1)^{e_B(S)}]| ≤ √δ + O(m^{−1/2}) + poly(y)·(1−2ε)^{(y−1)/2}`.
> Y los pares malos son **transitivos**: `D_vw = D_uv Δ D_uw` (identidad exacta de
> grupos), así que `δm²` pares malos ⟹ algún vértice con `δm` compañeros `ε`-cercanos
> (o `ε`-anti-cercanos) ⟹ `δm` filas de `B` **mutuamente `2εm`-cercanas** en Hamming.

O sea: **o el sesgo decae, o el bloque tiene una clase grande de casi-gemelos de fila**.
Esto prueba el lado "spread" de la pieza central — lo que queda es qué hacer con la
clase de casi-gemelos, y ahí está el hallazgo (2).

## 2. El eslabón "⟹ A1 ⟹ F lineal" es FALSO — Refutado con certificado

La cadena registrada (`R2_gauss_rango` §2) termina: "pocas filas distintas del bloque ⟺
clases grandes de gemelos-entre-clases ⟹ Lema A1 ⟹ F lineal". Pero **A1 exige gemelos de
fila completa**, y los gemelos-entre-clases sólo igualan la fila **restringida a la otra
clase**. La brecha es real:

**Contraejemplo** (`codigo/contraejemplo_motor_F.py`, `codigo/verificar_G1.py`):
`G` con bloque cruzante **completo** `A₀ × Y` (`|A₀| = m/2`, `|Y| = m/4`) y aristas
`G(·,½)` **dentro** de cada clase (matan los gemelos plenos). Entonces:

- el bloque `B = K_{A₀,Y}` tiene rango 1 y todas las filas de `A₀` iguales sobre `A₁`
  — degeneración máxima entre clases;
- **sesgo medido `+0.50`, constante** en `m = 24…40` y `y = 5…10` (MC 400k;
  `P(|S∩A₀| impar ∧ |S∩Y| impar) ≈ ¼` ⟹ sesgo `≈ ½`, y no decae);
- **`F` exacto certificado: 10, 10, 11** (tres semillas, `m = 24`) — escala Ramsey
  (`2log₂24 ≈ 9.2`), contra el control de bloque puro (gemelos plenos, A1 aplica):
  `F = 18 ≥ m/2 = 12` ✓.

**Concentración sin `F` lineal existe.** El motor no puede cerrar por la vía
"degeneración ⟹ F grande".

## 3. La reparación: las frecuencias degeneradas se tratan como la PARIDAD — Abierto, con forma

La paridad es exactamente una frecuencia degenerada (`θ = ½·𝟙`, sesgo ±1) y el conteo
`(*)` de §4octies no la elimina: la **absorbe como factor constante** (el `[y par]·log 2`,
demostrado). La reparación del motor es la misma jugada en general:

> **(R-mod)** Para un host dado, el conjunto de frecuencias `a` con sesgo `≥ σ` no
> necesita estar vacío — necesita ser **chico y estructurado** (la transitividad de G1′
> empuja a que las degeneradas formen algo tipo subgrupo/coset de `F₂^m`, como en el
> contraejemplo: `a = 1_{A₁}` y sus trasladados por el núcleo del bloque). El CLT local
> corre sobre las frecuencias buenas (G1) y las malas entran como **modulación constante
> del conteo**, como la paridad — no como obstrucción.

Trabajo concreto que esto deja (reemplaza el orden §5 de `R2_gauss_rango`):

1. **Contar las frecuencias malas por host**: probar que `{a : sesgo(B_a) ≥ σ}` tiene
   estructura de coset y tamaño `2^{O(1)}`/`poly(m)` para hosts sin gemelos plenos
   (la transitividad de G1′ + la identidad `D_vw = D_uv Δ D_uw` son la herramienta).
2. **El factor de modulación**: mostrar que `O(1)` frecuencias malas cambian el conteo
   de ventana-1 en un factor `Θ(1)` (calco del término de paridad en `(*)`).
3. **Marginalización de localizadas** (sin cambios, `R2_gauss_rango` §3).
4. Ensamblar M2-min con G1 (spread) + 1–3.

## 4. Estado del frente tras la apertura

```
Lema G1 (sesgo ≤ perfil de diferencias, vía W1)   PROBADO   verificado 0/9 exacto
Corolario G1′ (dicotomía cuantificada, transitiva) PROBADO   δm² malos ⟹ clase 2εm-cercana
"gemelos-entre-clases ⟹ A1 ⟹ F lineal"            REFUTADO  sesgo ½ con F = 10 certificado
Reparación (R-mod): malas = coset chico ⟹ factor   ABIERTO   la paridad es el caso resuelto
Marginalización de frecuencias localizadas         ESQUEMA   sin cambios
```

**La foto**: la pieza analítica de R2 (el lado spread) quedó probada en su primera forma
rigurosa (G1, parado sobre W1 — la cadena W1 → G1 aguantó la noche de las refutaciones
porque cada paso se peló una sola vez). El lado estructural cambió de destino: la
degeneración no compra `F` grande (refutado), compra **pocas frecuencias malas**, y el
conteo las absorbe como constantes — el mismo mecanismo, ya demostrado, del término de
paridad. R2 pasa de "dicotomía sesgo/estructura" a "CLT con defecto de coset acotado".
