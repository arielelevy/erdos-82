# H-cola, el bootstrap del régimen medio: es UNA ronda, la pared del peor caso, y la forma final de (H̄)

**2026-08-09.** La inducción pendiente de `Hcola_momentos_2026-08-09.md` §3. Resultado de
la pasada: la estructura es **más simple de lo temido** (una sola ronda de momentos, sin
recursión), aparece una **pared real** si se usa el gap de gemelos como peor caso (pediría
`ε₀ > 3/8`), la salida es **tipicidad + capa por niveles**, y el precio queda todo en la
forma final de (H̄) — que es medible y **ya está parcialmente medida a favor**.
Etiquetas: **Probado / Esquema / Hipótesis-final / Medido**.

Notación: nivel `ℓ ≥ y/2` (el lado grande del side-swap); `β_R` = desbalance del conjunto
impar de un `R` uniforme de tamaño `ℓ`; `β̃_J = |1 − 2·wt(A·1_J)/m|` (balance estático);
`γ₀ := cκ̃/4`, `κ̃ = log₂ 1/(1−2ε₀)`.

## 1. La estructura: una sola ronda — **Probado**

`E[β_R^{2r}] = (m−ℓ)^{−2r}·Σ_{tuplas} E[(−1)^{|R∩D_J|}]`, agrupando por el conjunto impar
`J` de la tupla (`|J| = j ≤ 2r`, par):

```
E[β_R^{2r}]  ≤  C_r·[ m^{−r}  +  max_{j ≤ 2r} E_{|J|=j}[ min(1, W1(β̃_J; ℓ)) ] ] .
```

Los términos apareados dan `m^{−r}` (crudo, `|σ| = 1`). Los de `J ≠ ∅` piden el balance
estático `β̃_J` a **orden constante** `j ≤ 2r` — y ahí NO se recursa: es hipótesis del
host. **Una ronda**: hipótesis constante → momentos al nivel `ℓ` → Markov → la cola que
el Teorema Ψ necesita (que es sólo polinomial, `2^y = m^c`).

## 2. ⚠ La pared del peor caso — y por qué la tipicidad la esquiva

Si el término de tuplas se acota con el **peor caso** del gap (`β̃_J ≤ 1−2ε₀`), su
contribución es `(1−2ε₀)^ℓ = m^{−2γ₀}` — **a la primera potencia, independiente de `r`**.
Markov con umbral `B = m^{−γ₀}` la amplifica a `m^{2rγ₀}·m^{−2γ₀} → ∞`: cerrar así
exigiría `κ̃ ≥ 2 ⟺ ε₀ > 3/8` — inaceptable como hipótesis de host.

**La salida**: el colapso a nivel constante (probado ayer) da el valor **típico**
`β̃_J ≲ (1−2ε₀)^{j/2}` — y elevado a `ℓ`, el término típico es `m^{−jγ₀·(...)}`: la
potencia `r`-ésima se recupera **por tipicidad, no por peor caso**. La capa por niveles
(layer-cake sobre `β̃_J`) reparte: los `J` típicos pagan potencias altas; los atípicos
los paga (H̄). El peor caso era el enemigo; la distribución es la amiga.

## 3. La forma final de (H̄) — **Hipótesis-final, medible, parcialmente medida**

Lo que la capa por niveles necesita exactamente:

> **(H̄-final)**: existen `r = r(c, ε₀) = O(1)`, `γ' > 0` y `C > c` tales que para todo
> `j ≤ 2r` par:  `P_{|J|=j}( β̃_J > m^{−γ'} ) ≤ m^{−C}`.

Umbral **polinomial** y fracción **polinomial**, a órdenes constantes — más débil que
cualquier versión anterior en el orden (`j ≤ 2r`, no `2y`), más fuerte en el umbral
(cola a `m^{−γ'}`, no a constante). Sus fallas son XOR-módulos de orden constante con
masa polinomial ⟹ estructura aditiva (Cayley-like) ⟹ la rama del arsenal modular /
C-Ramsey (`hom` grande) — el dueño estructural existe.

**Medido a favor** (colas de anoche, `medir_hw_colas.py`, `j ≤ 6`, `m = 36–40`):
`P(β̃ > 3·piso ≈ 0.4) = 0.010–0.043` en hosts reales, contra `m^{−1} = 0.025–0.028` —
**consistente con `C ≈ 1`** ya a `m = 40`; el contraejemplo (que tiene XOR-módulos) da
`0.43–0.48`: el estadístico separa. La verificación fina (escala de `m`, umbral
`m^{−γ'}`) es una medición concreta pendiente [CL].

## 4. Estado del bootstrap

```
Estructura de una ronda (sin recursión)         PROBADO    §1: constante → ℓ → Markov
Pared del peor caso (ε₀ > 3/8) identificada     PROBADO    y esquivada por tipicidad
Capa por niveles (layer-cake) con constantes    ESQUEMA    el bookkeeping final de H-cola
(H̄-final): cola polinomial a orden constante    HIPÓTESIS  la forma definitiva; medida
                                                           consistente con C ≈ 1 (j ≤ 6)
Escalamiento de (H̄) en m                        [CL]       medición pendiente: P(β̃ > m^{−γ'})
                                                           vs m en la grilla certificada
```

**La foto**: H-cola quedó a un solo bookkeeping (la capa por niveles con constantes) de
Probado-condicional-a-(H̄-final) — y (H̄-final) es un enunciado medible, con sus fallas
adjudicadas a la rama estructural, y con la primera medición a favor. El programa (RAM)
entero cuelga ahora de: **este bookkeeping + M1 + CLT-Poisson (rendija) + (H̄-final)** —
tres plantillas y una hipótesis con dueño.
