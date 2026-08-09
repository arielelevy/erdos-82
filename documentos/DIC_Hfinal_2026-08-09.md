# (DIC): el ataque incondicional a (H̄-final) — re-scoping + el lema del centroide

**2026-08-09 (noche).** Decisión: (RAM) **incondicional** — la versión condicional no
sirve como método. La vía es P27b/no-step convertida en dicotomía: las fallas de
(H̄-final) deben implicar `hom` grande (y el host post-AKS es C-Ramsey: `hom ≤ C·log m`
o `F ≥ max(ω,α)` y listo). Dos resultados de esta pasada: un **re-scoping** que achica
LA hipótesis (sólo importan sesgos a escala constante), y el **Lema DIC-C** (centroide),
probado y verificado, que es el primer eslabón del boost. Etiquetas: **Probado /
Re-scoping / Esquema / Abierto**.

## 1. Re-scoping: sólo los sesgos a escala CONSTANTE cargan — **Re-scoping (a validar contra el bookkeeping de H-cola)**

En el layer-cake de H-cola, un `J` con balance `β̃_J` contribuye `≈ β̃_J^ℓ` con
`ℓ = Θ(y) = Θ(log m)`. Para **cualquier** `β̃ ≤ m^{−α}` (α > 0 constante):
`β̃^ℓ = m^{−α·Θ(log m)}` — **cuasi-polinomialmente chico, gratis, sin hipótesis**. Y
para `β̃ = t` constante: `t^ℓ = m^{−Θ(c·log₂(1/t))}` — polinomial: acá es donde la
fracción de `J`'s tiene que ser `≤ m^{−C}`.

> ⟹ **(H̄-const)**: existe `ε₁ = ε₁(r,c) > 0` constante tal que
> `P_{|J|=j}(β̃_J > ε₁) ≤ m^{−C}` para `j ≤ 2r` par, `r = O(1)`.
>
> Es (H̄-final) con el umbral `m^{−γ'}` reemplazado por una **constante** — más débil.
> ⚠ Validar contra el bookkeeping fino del layer-cake (la pared del peor caso y la
> tipicidad de `Hcola_bootstrap` §2: el rango `β̃ ∈ [típico, ε₁]` debe repartirse con
> las potencias `t^ℓ`, que a escala constante son `m^{−Θ(1)}` con exponente creciente
> en `log(1/t)` — la cuenta cierra si `ε₁ ≤ 2^{−2r/c}`; escribirla).

**Por qué esto habilita la dicotomía**: fallas a escala `m^{−γ'}` no llevan estructura
utilizable (correlaciones `m^{−γ'}` no mueven `hom`); fallas a escala **constante** sí.

## 2. Qué es una falla de (H̄-const) — y la vara de la rama estructural

Falla en `j`: `≥ m^{j−C}` conjuntos `J` de `j` filas cuyo XOR está `ε₁`-desbalanceado.
Para `j = 2`: `≥ m^{2−C}` pares con `|D(u,v) − m/2| ≥ ε₁m/2` — pares con vecindades
**constantemente** correlacionadas (o anticorrelacionadas; complemento simétrico).

**La vara**: el host es C-Ramsey post-AKS; la rama estructural sólo necesita
`hom > (½+δ)·log₂ m` — **no** `F ≥ ηm`. O sea: la falla debe dar un **boost del
mecanismo de Erdős–Szekeres**, el mismo género que CGMS/GNNW explotan (books/densidad
desviada ⟹ mejor que `½` por paso). La consistencia es exacta: los grafos que saturan
Ramsey son cuasi-aleatorios; masa polinomial de pares constantemente sesgados es
anti-cuasi-aleatoriedad.

## 3. Lema DIC-C (centroide): del cluster al patrón fijo — **Probado + verificado**

> **Lema DIC-C.** Sean `x_1,…,x_M ∈ {±1}^m` con `⟨x_u,x_v⟩ ≥ 2ρm` para todo par
> (⟺ distancias `≤ (½−ρ)m`). Sea `s = Σx_v`, `z = sign(s)`. Entonces
> ```
> Σ_v ⟨x_v, z⟩ = ‖s‖₁ ≥ ‖s‖²/M ≥ (M−1)·2ρm ,
> ```
> y por Markov, **al menos `ρM` de los `v` cumplen `⟨x_v, z⟩ ≥ ρm`**: una fracción
> constante del cluster está `(½+ρ/2)`-alineada con un patrón fijo `z`. ∎
>
> *(Verificado numérico: identidad `Σ⟨x,z⟩ = ‖s‖₁` exacta; cota de Gram con margen;
> en el test, el 100 % del cluster alineado.)*

Con `≥ m^{2−C}` pares sesgados, el grafo auxiliar de pares tiene un vértice con
`≥ m^{1−C}` compañeros, pero DIC-C pide correlación **pairwise** del cluster — la
extracción correcta: Ramsey/densidad en el grafo auxiliar (un cluster pairwise de
tamaño `M ≥ m^{1−C'}` sale de densidad + triángulo con pérdida `ρ → ρ/2`, o
directamente todos los compañeros de un pivote están pairwise `≥ ...` no — **escribir
esta extracción**; la herramienta natural: la desigualdad de triángulo en correlación
falla en general, usar el segundo momento del solapamiento o pasar por DIC-C con el
pivote mismo como testigo: los compañeros de `u₀` están todos `2ρ`-correlacionados
**con `x_{u₀}`**, y eso ya da el patrón fijo `z = x_{u₀}` sin centroide: `B = ρ`-...
— ✓ más simple: **los `m^{1−C}` compañeros de un pivote están `(½+ρ)`-alineados con
el patrón fijo `N(u₀)`**, DIC-C queda para el caso `j ≥ 4`).

## 4. El eslabón restante: alineación ⟹ boost de ES — **Abierto (el único)**

Con `B` (`|B| ≥ m^{1−C}`) alineado a patrón fijo `z` (cada `v ∈ B`: acuerdo
`≥ (½+ρ)m` con `z`): correr Erdős–Szekeres eligiendo pivotes en `B`: el lado
"acuerdo" del pivote tiene densidad `½+ρ` en la dirección de `z` ⟹ pérdida
`log₂(1/(½+ρ)) < 1` bit por paso boosteado. La contabilidad de dos lados (cuántos
pasos boosteados sobreviven mientras `B ∩ conjunto-corriente` no se agota; el adversario
puede alejar la recursión de `B`) es **el eslabón abierto** — el mismo género que el
mecanismo de books de CGMS, sobre un objeto más fuerte (alineación a patrón fijo, no
sólo un book). Para `j ≥ 4`: el XOR sesgado da el alineamiento de las **sumas** de
`j/2` pares; DIC-C aplica al cluster de `J`'s vía sus vectores XOR — reducir a `j=2`
por desdoblamiento (escribir).

## 5. Estado del ataque

```
Re-scoping (sólo escala constante)     RE-SCOPING  validar contra layer-cake (cuenta corta)
(H̄-const) como hipótesis achicada      ENUNCIADA   más débil que (H̄-final) en umbral
Falla j=2 ⟹ alineación a patrón fijo   PROBADO     pivote (trivial) / DIC-C (clusters, j≥4)
Alineación ⟹ hom > (½+δ)log₂m          ABIERTO     el boost de ES — el único eslabón
                                                   idea-sized que queda para (RAM)
                                                   incondicional
j ≥ 4 ⟹ caso j=2                        ESQUEMA     desdoblamiento por DIC-C
```

**La foto**: "(RAM) incondicional" quedó comprimido en UN enunciado de tipo
Erdős–Szekeres-con-ventaja: *si `m^{1−C}` vértices están `(½+ρ)`-alineados con un
patrón fijo, entonces `hom > (½+δ)log₂m`*. Es exactamente el género de mecanismo que
CGMS 2023 volvió estándar — y es la primera vez que el programa reduce su hipótesis a
un enunciado del lado Ramsey clásico, donde hay literatura fresca para calcar.
