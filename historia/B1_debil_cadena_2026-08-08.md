# La cadena de B1-débil: lo probado, el único nodo abierto, y las predicciones pre-registradas

**2026-08-08.** Continúa `nota_dos_rondas_2026-08-07.md` y `vara_baja_T1_2026-08-07.md`.
Acá se **prueban** todas las flechas de la cadena salvo una, que queda enunciada en su
forma más limpia. Etiquetas: **Probado / Abierto / Predicción**.

```
(EQ)  ⟹  B1-débil  ⟹  T1-débil  ──(+ T2)──⟹  #82
 ↑único Abierto        [Teorema 3]      [vara baja, probada]
```

Convenciones: `G` de orden `m`, spread ≤ 1, grados en `{d, d+1}`, `q = d/m ∈ (c₀, 1−c₀)`.
Objetivo `y = ⌈log^{1+ε} m⌉` con `ε ∈ (0,1)` fijo; `t = |R|`, `T` de tamaño `y − t`.

## Teorema 1 (ronda 1 — PROBADO)

> Sea `t ≥ 2s + 2` con `s = √((y/2)·ln(4y))`. Para `T` uniforme de tamaño `y−t` existe un
> target `r` (que depende sólo de `m, d, y, t`) tal que, con probabilidad `≥ 1/2`,
> **todos** los defectos `def(v) := r − deg_T(v)`, `v ∈ T`, caen en `[1, t−1]`.

*Prueba.* `deg_T(v)` es una suma de `y−t−1` muestras sin reemplazo de indicadoras;
Hoeffding (1963, §6: sus cotas valen sin reemplazo) da
`P(|deg_T(v) − μ_v| > s) ≤ 2e^{−2s²/(y−t)} ≤ 1/(2y)` con la `s` elegida. Unión sobre los
`y−t ≤ y` vértices: con probabilidad `≥ 1/2` todas las desviaciones son `≤ s`. Las medias
`μ_v = d_v(y−t−1)/(m−1)` varían a lo sumo en `(y−t−1)/(m−1) ≤ 1` porque `d_v ∈ {d, d+1}`.
Tomando `r := ⌈μ_min⌉ + ⌈s⌉ + 1`, para todo `v`:
`def(v) = (r − μ_v) + (μ_v − deg_T(v)) ∈ [1, 2s + 2 − 1] ⊆ [1, t−1]`. ∎

Con `y = log^{1+ε} m`: `t = Θ(√(y log y)) = log^{(1+ε)/2 + o(1)} m`.

## Teorema 2 (supersaturación de Ramsey — PROBADO, folklore)

> Todo grafo de orden `M` contiene al menos `C(M,t)/C(R(t),t) ≥ (M/4^t)^t` conjuntos
> monocromáticos (clique o independiente) de tamaño `t`, donde `R(t) ≤ 4^t` es el número
> de Ramsey diagonal.

*Prueba.* Cada subconjunto de tamaño `R(t)` contiene al menos un monocromático de tamaño
`t`; contando pares (mono, superset) y dividiendo:
`#monos ≥ C(M, R)/C(M−t, R−t) = C(M,t)/C(R,t) ≥ (M/R)^t ≥ (M/4^t)^t`. ∎

Aplicado a una clase de defecto `W_j ⊆ V∖T` de tamaño `M = m^{1−o(1)}` con `t = δ·log₂ m`:
al menos `e^{t·(1−2δ−o(1))·ln m} = e^{Ω(log² m)}` monocromáticos.

## El nodo abierto, en su forma más limpia

Para `u ∉ T` sea `χ_u := (1[u ∈ N(v)])_{v∈T} ∈ {0,1}^{y−t}` (la **columna** de `u`). La
ronda 2 es un problema de **suma de vectores sin autorreferencia**:

> **(EQ) — ABIERTO (el único).** Sean `T` y `def ∈ [1, t−1]^{y−t}` como en el Teorema 1,
> `W_j` una clase de defecto central (`|W_j| ≥ m^{1−o(1)}`), y `F_j` la familia de
> monocromáticos de tamaño `t` de `G[W_j]` (Teorema 2). Entonces
>
> ```
> #{ R ∈ F_j : Σ_{u∈R} χ_u = def }  ≥  |F_j| · e^{−C·y·log t}
> ```
>
> para alguna constante `C` (¡no hace falta la constante `1/2` del CLT!).

Dos observaciones que lo hacen más accesible que todo lo anterior:

1. **Sin autorreferencia**: las condiciones son sobre los `v ∈ T`, fijos. Es el régimen
   donde el producto de McKay–Wormald factoriza y donde el análogo no inducido
   (Alon–Friedland–Kalai) es teorema. El patrón `x_v` que cerró círculo/CW/Fourier
   (MAPA §4sexies) **no aparece**.
2. **Sin obstrucción de paridad propia**: la consistencia `Σ_v def(v) = e(T, R)` es
   automática (misma cantidad contada dos veces). La paridad que obstruía a la familia H
   era de la prescripción *sobre sí mismo*; acá se disolvió en la elección de la clase
   `j`. La medición I3 (sin núcleos ralos mod `q`) dice que tampoco hay degeneración
   lineal escondida.

## Teorema 3 (ensamblaje — condicional a (EQ); ⚠ ver corrección)

> ⚠ **Corrección 2026-08-08** (`sublema_i_energia_2026-08-08.md` §6): tal como está
> escrito abajo hay un hueco — la clase `j` no es libre, queda forzada por
> `Σdef = e(T,R) = t(r−j)`, o sea por `e(G[T])`. Reparado con pigeonhole del valor
> popular + offset de `r` + familia plan-B; el resultado queda para `ε ∈ (0, 1/3)`,
> que sigue bastando para #82.

> (EQ) ⟹ T1-débil: todo `G` de spread ≤ 1 y orden `m` tiene `F(G) ≥ log^{1+ε} m`, para
> todo `ε < 1` y `m` grande.

*Prueba.* Elegir `y = ⌈log^{1+ε} m⌉`, `t = ⌈δ log₂ m⌉` con `δ` chico (nótese
`t ≥ 2s+2` del Teorema 1 vale porque `√(y log y) = log^{(1+ε)/2+o(1)} m ≪ log m`).
Por el Teorema 1, hay `T` y `r` con todos los defectos en `[1, t−1]`; los tamaños de las
clases centrales `W_j` son `m^{1−o(1)}` (concentración hipergeométrica de `deg_T(u)` para
`u ∉ T`, misma cota de Hoeffding, y masa `Ω(1/√y)` en cada valor central — con
`y = polylog`, `m/√y = m^{1−o(1)}`). Si `G[R]` es clique, tomar la clase `j = t−1`; si es
independiente, `j = 0`: en ambos casos, para `u ∈ R`:
`deg_S(u) = deg_T(u) + deg_R(u) = (r − j) + j = r`. Para `v ∈ T`:
`deg_S(v) = deg_T(v) + def(v) = r`. Luego todo `R ∈ F_j` con `Σχ_u = def` produce
`S = T ⊔ R` **r-regular de tamaño `y`**. Por (EQ) + Teorema 2 hay al menos
`e^{δ(1−2δ)log²m − C·y·log t}` de ellos, y el exponente es positivo porque
`y·log t = log^{1+ε+o(1)} m ≪ log² m`. ∎

**Corolario (PROBADO, condicional).** (EQ) + T2 (paso de contracción con `p > 1`) ⟹
`f(n) = ω(log n)` ⟹ **#82**, por la vara baja (`vara_baja_T1_2026-08-07.md` §1).

## Nota sobre por qué (EQ) pide menos que un CLT local

El Teorema 3 sólo necesita masa `e^{−C·y·log t}` con `C` **cualquiera** — contra el
`e^{−(y/2)·log t}` exacto del CLT. Hay un factor `log² m / (y·log t) → ∞` de sobra en el
exponente. Todo intento de prueba de (EQ) puede regalar constantes y potencias de `y`
enteras. Es la materialización de la vara baja a nivel de la herramienta.

## La ruta de ataque a (EQ) (esbozo dirigido, no prueba)

Con `R` uniforme (la versión estructurada después), el conteo es una integral en el toro
de dimensión `y−t`:

```
#{R : Σχ_u = def} = C(M,t) · ∫ φ(θ) e^{−2πi⟨θ,def⟩} dθ,     φ(θ) ≈ ψ(θ)^t,
ψ(θ) = (1/M) Σ_{u∈W} e^{2πi⟨θ, χ_u⟩}
```

- **Arcos mayores** (`θ` chico): el desarrollo gaussiano de `ψ^t` reproduce el
  determinante de codegrees de `(*)` — el término principal ya está calibrado contra
  conteo exhaustivo (sd 0.160).
- **Arcos menores — el único enemigo**: `|ψ(θ)|` cerca de 1 lejos de 0 exige que
  `⟨θ, χ_u⟩` sea casi constante mod 1 sobre `u ∈ W`, o sea que **alguna combinación real
  de las filas `{N(v)}_{v∈T}` de `A` sea casi constante sobre `W`**: una condición de
  regularidad ponderada, fuertemente estructural. Es la dicotomía RLCD de KSSS aterrizada
  **sin autorreferencia** (acá el producto sí factoriza — la razón por la que el círculo
  murió en la versión de una ronda no aplica).
- Lo medido empuja a favor: I3 no encontró núcleos mod `q` ralos (las degeneraciones
  racionales groseras no existen ni en los adversariales), y el piso de B1 medido es la
  sombra numérica de que los arcos menores no dominan en los hosts reales.
- **Los dos sub-lemas que cerrarían (EQ)**: (i) arcos menores ⟹ combinación casi
  constante ⟹ estructura de casi-gemelos ponderados ⟹ Caso A (Lema A2) — la dicotomía se
  cierra por el otro lado; (ii) el traslado de `R` uniforme a `R ∈ F_j` (monocromáticos):
  o bien mostrar que `F_j` es un conjunto de densidad `e^{−o(t·log m)}` con la misma
  transformada a primer orden, o bien plan B (familia de `R` internamente regulares, más
  rica; la medición P7 da 17–43 % entre los válidos).

## Predicciones pre-registradas (antes de que lleguen los datos)

Escritas **ahora**, con las computaciones corriendo. Criterios de lectura fijados antes
de medir, como en `m=64`.

1. **Certificación `m=64`** (VM, 9 puntos densos): los `F` sólo pueden subir (son cotas
   inferiores con testigo). *Predicción*: el mínimo denso certificado queda en
   `{20, 21}`, ratio `F/m^{2/3} ∈ [1.25, 1.32]`; ningún punto revienta el presupuesto
   con `F > 23`. Si varios puntos no certifican ni con 5 h, se anota como límite de
   presupuesto, **no** como evidencia de decaimiento.
2. **B1 en `m=32` (`y=14`) y `m=36` (`y=15`)** (VM, tras la certificación): *predicción*:
   en el target central, `c_j·√y ∈ [0.85, 1.40]` para todo `j ≤ y−1`, sin deriva
   monótona en `j`, y salto final `∈ [1.6, 3.3]`. Si `N_y = 0` en el central de alguna
   instancia certificada con `F ≥ y`, es fallo del target (probar `r ± 1`), no del piso.
   **Kill de B1**: una deriva decreciente clara de `c_j·√y` con `j` (condicionamiento
   destructivo) en ≥ 2 instancias.
3. **P7 en `m=24`** (`y=12`, `t=4`, local): *predicción*: identidad exacta en todos los
   casos; tasa de ronda 1 en `[0.5, 1.0]` para targets centrales; fracción de `R`
   internamente regulares `≥ 15 %`. **Kill del plan B estructurado**: fracción `< 5 %`
   sostenida.
