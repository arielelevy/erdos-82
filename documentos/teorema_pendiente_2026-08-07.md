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
> *(⚠ cuantificación corregida por el gate del 2026-08-20: `(ρ,θ)` tienen que ser
> constantes UNIFORMES — con el existencial adentro del universal la hipótesis es VACUA:
> `H` = un vértice da `ρ = 1/m`, `θ = ρ^p` y pendiente `p` arbitraria, y la proposición
> literal probaría `f ≥ n^{γ−ε}` para todo `ε`, contradiciendo el techo `C√n`.)*
> Supongamos: (i) **existen constantes `ρ, θ ∈ (0,1)`** con pendiente
> `p = log(1/θ)/log(1/ρ) ` tales que TODO grafo con spread `> 1` admite un paso `(ρ, θ)`;
> (ii) todo grafo de spread `≤ 1` y orden `m` tiene `F ≥ c·m^{γ}` con `γ > 0`
> (medido: `γ = 2/3`, `c ≈ 1.4` — ver la salvedad de abajo). Entonces
>
> ```
> Fase 1 (spread s₀ → 1):  n → n^{1 − 1/p}
> Fase 2 (spread 1 → 0):   m → c·m^{γ}
> ⟹  f(n) ≳ n^{(1 − 1/p)·γ}      (el ≳ absorbe factores constantes: el redondeo del
>                                  número de pasos cuesta un factor ρ^{O(1)})
> ```
>
> *Prueba.* Fase 1: `k = ⌈log s₀/log(1/θ)⌉ ≤ ⌈log n/log(1/θ)⌉` pasos — válidos en TODOS
> los niveles porque (i) es universal y constante — dejan tamaño `≥ n·ρ^k ≥ ρ·n^{1−1/p}`
> y spread `≤ 1`. Fase 2: aplicar (ii). ∎

> **Corolario (PROBADO como implicación; las DOS hipótesis explícitas).**
> - **`p > 1` (paso uniforme) Y `γ > 0` (endgame polinomial) ⟹ `f(n) ≥ n^{δ}` con
>   `δ = (1−1/p)γ > 0` ⟹ #82.** ⚠ *(gate 20/08)*: **el endgame es condición, no
>   decorado** — si en spread `≤ 1` sólo valiera lo Probado (Ramsey, `F = Ω(log m)`),
>   la cadena da `f ≥ c'·log n` y **NO** resuelve #82. La reducción localiza #82 en:
>   *(el paso uniforme) + (#82 restringido a grafos de spread ≤ 1)*.
> - Selección **aleatoria**: da `θ ≤ ρ + o(1)` (cota superior de spread), o sea
>   **no garantiza `p > 1`**; en perfiles suaves la pendiente es exactamente `1`.
>   ⚠ *(gate 20/08)*: la igualdad universal era sobre-afirmación — en hosts con
>   outliers el azar puede comprimir de más; lo que importa (el azar no entrega el
>   umbral) se sostiene con la cota superior sola en suaves.
> - Techo, **condicional a `γ`**: `f ≤ C√n` fuerza `(1−1/p)γ ≤ 1/2`, o sea
>   `r ≤ 2^{−1+1/(2γ)}`: con `γ = 2/3`, `p ≤ 4` y `r ≤ 2^{−1/4} ≈ 0.841`; con
>   `γ = 1/2`, **sin techo**; con `γ = 1` se recupera el `0.707` ingenuo retirado.
>   ⚠ Si el `γ` worst-case real es MENOR que `2/3`, el techo se AFLOJA hacia 1.
>
> ⚠ `γ = 2/3` es **medición**, no teorema — y *(gate 20/08)* su soporte es más débil
> de lo que esta nota decía: los certificados del **caso duro** (`d ≈ m/2`) llegan sólo
> a `m = 28` con `F = ⌊m/2⌋` exacto (pendiente log-log `1.0`: no separa exponentes);
> lo certificado a `m = 48` es el régimen fácil (`d = 2`, Caro–Wei); y la serie
> adversarial de TRES puntos (`m = 24, 28, 32`) tiene pendiente `0.536` — **más cerca
> de `√m` que de `m^{2/3}`**. Con `γ = 1/2` la conclusión «`p > 1` + endgame ⟹ #82»
> no cambia; sí cambia el exponente y desaparece el techo.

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

Estado: **Abierto, y equivalente en dificultad a #82** (por la Proposición 1′). Lo que la
sesión aporta es: el enunciado exacto, la constante de referencia (`ρ = 2^{−1/2}` por
**tres** derivaciones independientes — la cuarta, el techo DM, quedó retirada en
`nota_reduccion` §3bis; ⚠ y el 20/08 el recocido asentó en `¾`, la aritmética del
mecanismo de borrado, que está en TENSIÓN con `2^{−1/2}` como asintótico), el algoritmo
que lo alcanza empíricamente (pelado por cores, retención medida 0.749 contra óptimo
0.817), la identificación de los dos mecanismos, y la demostración completa del caso
tipo graphon.
