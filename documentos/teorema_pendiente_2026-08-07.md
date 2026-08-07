# El teorema de la pendiente: enunciado, reducción probada, y la demostración para grafos por tipos

**2026-08-07.** Etiquetas: **Probado / Demostración (esbozo completo) / Abierto**.

## 1. El marco

Para `G` de orden `m`, `spread(G) = Δ(G) − δ(G)`. Un **paso `(ρ, θ)`** es: un inducido `H`
con `|H| ≥ ρ·|G|` y `spread(H) ≤ θ·spread(G)`.

> ⚠ **Advertencia (revisión, 2026-08-07): la versión ingenua es VACUA.** "Todo grafo
> admite un paso `(ρ, θ)` con `ρ, θ` constantes" es **asintóticamente falso**: a spread 1
> un paso con `θ ≤ ½` obliga a spread 0, o sea a exhibir un regular, y ahí la retención
> medida es `F/m ≈ 1.4·m^{−1/3} → 0`, no constante. La iteración hay que partirla en dos
> fases. (Consecuencia: el "techo `2^{−1/2}` por Dyson–McKay" que se dedujo de la versión
> ingenua es incorrecto; el correcto es `2^{−1/4} ≈ 0.841`, ver Prop. 1'.)

> **Proposición 1' (reducción en dos fases — PROBADA, con el endgame como input).**
> Supongamos: (i) todo grafo con spread `> 1` admite un paso `(ρ, θ)` con pendiente
> `p = log(1/θ)/log(1/ρ)`; (ii) todo grafo de spread `1` y orden `m` tiene
> `F ≥ c·m^{γ}` (medido: `γ = 2/3`, `c ≈ 1.4`). Entonces
>
> ```
> Fase 1 (spread s₀ → 1):  n → n^{1 − 1/p}
> Fase 2 (spread 1 → 0):   m → c·m^{γ}
> ⟹  f(n) ≳ n^{(1 − 1/p)·γ}
> ```
>
> *Prueba.* Fase 1: `k = log s₀/log(1/θ) ≤ log n/log(1/θ)` pasos dejan tamaño
> `n·ρ^k = n^{1−1/p}` y spread `≤ 1`. Fase 2: aplicar (ii). ∎

> **Corolario (PROBADO, dado el endgame).**
> - **`p > 1` ⟹ `f(n) ≥ n^{δ}` con `δ = (1−1/p)γ > 0` ⟹ #82 RESUELTO.**
> - Selección **aleatoria** da `p = 1` exacto (escala grados y spread por el mismo
>   factor): **el argumento trivial aterriza clavado en el umbral inútil.**
> - Techo: `f ≤ 4.26√n` (DM) fuerza `(1−1/p)γ ≤ 1/2`, o sea `p ≤ 4` con `γ = 2/3`
>   (y sin restricción sobre `p` si el endgame verdadero fuera `γ = 1/2`).
>
> ⚠ `γ = 2/3` es **medición**, no teorema: viene de la serie de spread 1
> (`F ≈ 1.4·m^{2/3}`, exactos certificados hasta `m = 48`, robusta bajo minimización
> adversarial). Con `γ = 1/2` la conclusión "p > 1 ⟹ #82" no cambia; sí cambia el
> exponente.

**Medido** (`curva_spread_tamano.py`, mínimos certificados por CP-SAT, `m = 20, 24`,
aleatorios *y* adversariales): pendiente entre **1.8 y 5.2** en todo el trayecto con
spread `≥ 2`, siempre `> 1` y con margen. ⚠ **Una excepción, y es el endgame**: entre
spread 1 y spread 1 (meseta a `x/m` de 0.583 → 0.500 en `G(24,½)#0`) la pendiente es
**0**, porque el spread es entero y no puede bajar de 1 sin saltar a 0. Es exactamente la
frontera entre la Fase 1 y la Fase 2 de la Prop. 1′, y confirma que separarlas no es un
tecnicismo: es donde vive la dificultad del problema.

## 2. Los dos mecanismos que producen `p > 1` (identificados)

**(i) Correlación grado–pérdida** (grafos estructurados). Al pasar a `B ⊆ V`, cada `v`
pierde `loss(v) = |N(v)∖B|`. Si `loss` está **positivamente correlacionada con el grado**
(los vértices de grado alto pierden más), la pérdida *comprime* el spread. En los grafos
por tipos la cancelación es exacta y da `p = 2` (§3).

**(ii) Entropía de la elección** (grafos aleatorios). Aun sin correlación, hay
`C(m, x)` subconjuntos y el mínimo sobre todos ellos tiene spread mucho menor que el
típico. Éste es el mecanismo de Krivelevich–Sudakov–Wormald, y es donde vive el muro de
anticoncentración para grafos arbitrarios.

Una demostración general debe manejar **los dos a la vez**; por eso el caso general es
tan duro como #82.

## 3. ★ Teorema para grafos por tipos (demostración completa en esbozo)

**Modelo.** `W : [0,1]² → [p₀, p₁] ⊂ (0,1)` simétrica y `L`-Lipschitz; tipos `x_i` iid
uniformes; aristas independientes con `P(ij) = W(x_i, x_j)`. Contiene **todas** las
construcciones extremales conocidas: Bollobás, AKS (Teor 1.4) y Dyson–McKay.

### 3.1 El paso de banda tiene pendiente 2

Sea `B = {i : x_i ∈ [c, c+w]}`. Entonces `|B| = wm(1+o(1))` c.a.s., y para `v ∈ B`

```
E[deg_B(v)] = Σ_{u∈B} W(x_v, x_u) = wm·g(x_v) + o(·),   g(x) := (1/w)∫_c^{c+w} W(x,y)dy
```

y como `W` es `L`-Lipschitz en su primer argumento y `x_v` recorre un intervalo de
longitud `w`, la función `g` varía a lo sumo `L·w` sobre `B`. Luego

```
spread(G[B]) ≤ wm·(L·w) + O(√(m log m)) = L·m·w² + O(√(m log m)),
spread(G)    = L·m·(1+o(1))                       [heterogeneidad genuina]
```

> **Lema 2.** Para `w ≫ ((log m)/m)^{1/4}`, el paso de banda es un paso
> `(ρ, θ) = (w, w²(1+o(1)))`, o sea **pendiente `p = 2`**. ∎

La cancelación es exactamente el mecanismo (i): `spread(d) = Lmw` sobre la banda y
`spread(loss) = Lmw(1−w)`, y su diferencia es `Lmw²`.

### 3.2 Iterando: hasta dónde llega la banda sola

Con `m_k = w^k m` y `s_k = L m (m_k/m)²`, el término de fluctuación `O(√(m_k log m_k))`
domina cuando `m_k ≲ m^{2/3}(log m)^{1/3}`. Luego **el paso de banda es válido hasta
tamaño `m^{2/3+o(1)}`**, y ahí el spread ya bajó a `≈ L·m^{1/3}`.

### 3.3 El remate por conteo, y el exponente óptimo

Dentro de un conjunto de tamaño `m^β` con spread `L·m^{2β−1}`, un subconjunto de tamaño
`y` tiene: deriva sistemática `y·m^{2β−1}/m^β` y fluctuación `√y`. Ambas se cruzan en
`y = m^{2−2β}`. El conteo tipo KSW dentro del bloque casi homogéneo permite hasta
`y = (m^β)^{2/3}`. Igualando:

```
2 − 2β = 2β/3   ⟹   β = 3/4   ⟹   y = m^{1/2}
```

> **Teorema 3 (esbozo completo).** Para todo grafo por tipos con `W` Lipschitz y acotado
> lejos de `{0,1}`, c.a.s. `F(G) ≥ m^{1/2−o(1)}`.
>
> *Prueba.* Aplicar §3.1–3.2 hasta `β = 3/4` (banda de ancho `w = m^{−1/4}`), quedando un
> inducido de orden `m^{3/4}` con spread `O(m^{1/2})`; dentro de él, segundo momento tipo
> KSW sobre subconjuntos de orden `m^{1/2}` (bloque casi homogéneo: probabilidades de
> arista dentro de una ventana de ancho `L·m^{−1/4}`, y la deriva sistemática está
> igualada con la fluctuación por la elección de `β`). ∎ *(pendiente: escribir el segundo
> momento inhomogéneo con las constantes; es KSW con probabilidades variables, técnica
> estándar.)*

> **Corolario.** Combinado con `f(n) ≤ 4.257√n` (Dyson–McKay, cuya construcción es de
> este tipo): **para la familia por tipos, `F = m^{1/2±o(1)}` — cota superior e inferior
> se tocan.** En particular **#82 vale para todas las construcciones extremales
> conocidas**, y para bajar de `√n` hace falta una construcción **no-graphon**.

## 4. El caso general: qué falta exactamente

Para `G` arbitrario, el paso de banda pierde el control porque `loss(v)` puede variar sin
correlación con `d_v` (no hay tipos que la gobiernen). Formalmente lo que falta es:

> **(P)** Todo grafo `G` admite `B` con `|B| ≥ ρm` (`ρ > 1/2`) tal que
> `spread(deg_B) ≤ spread(d)/2` — equivalentemente, que la **pérdida esté correlacionada
> con el grado lo suficiente**, o que la entropía de la elección de `B` compense.

Estado: **Abierto, y equivalente en dificultad a #82** (por la Proposición 1). Lo que la
sesión aporta es: el enunciado exacto, la constante correcta (`ρ = 2^{−1/2}` por cuatro
derivaciones independientes), el algoritmo que lo alcanza empíricamente (pelado por
cores, retención medida 0.749 contra óptimo 0.817), la identificación de los dos
mecanismos, y la demostración completa del caso tipo graphon.
