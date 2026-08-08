# (EQ): el régimen es `t ≪ k`, la ruta de Fourier no sirve, y el costo real es una gran desviación

**2026-08-08.** Análisis del único nodo abierto de la cadena
(`ensamblaje_v2_2026-08-08.md` v3). Contiene **dos correcciones a resultados propios de
hoy** y el mecanismo cuantitativo correcto. Etiquetas: **Probado / Medido / Abierto**.

Parámetros: `y = ⌈log^{1+ε} m⌉`, `t = |R|`, `k = |T| = y − t`, `q = d/m`,
`s = √((y/2)ln 4y)` (Teorema 1), `M = |W_j| = m^{1−o(1)}`.

## 1. `t = Θ(log m)` está FORZADO (Probado)

La familia tripartita `R = C ⊔ M ⊔ I` (Lema E1) tiene grados internos en `{0, 1, c−1}`.
Para que el argumento de defectos funcione, `R` debe tener **grados internos
controlados**, o sea `G[R]` de grado máximo acotado (o `R` regular, que es circular).
Pero en un grafo `C`-Ramsey todo inducido de grado máximo `Δ₀` tiene tamaño
`O(Δ₀ · log m)`: un inducido con `Δ₀` acotado contiene un independiente de tamaño
`|R|/(Δ₀+1)`, y `α ≤ C log m`.

> **Consecuencia.** `t = O(log m)` para **cualquier** familia estructurada usable, y por
> lo tanto `k = y − t = log^{1+ε}m·(1−o(1)) ≫ t`. **El régimen de (EQ) es `t ≪ k`:
> más condiciones que sumandos.** No es una elección de parámetros: es el techo de
> Ramsey actuando sobre la ronda 2.

## 2. ⚠ Corrección 1: la ruta de arcos menores NO puede cerrar acá (Probado)

El Teorema 4 (`sublema_i_energia`) acota los arcos menores por
`e^{−η(t−2s)}·Q_s + Q_s(1−η)^{−2s}`. Para que eso sea menor que el término principal de
arcos mayores (`≈ (2πt)^{−(k−1)/2}det^{−1/2}`), con `Q_s ≈ (4πs)^{−k/2}det^{−1/2}` y
`s = t/4`, hace falta

```
e^{−ηt/2} ≪ (s/t)^{k/2}·√t·O(1)^k = 4^{−k/2}·√t·O(1)^k    ⟹    η ≳ k/t.
```

Como `k/t ≈ log^ε m/δ → ∞` y `η ≤ 1`, **la condición es imposible**. La razón
estructural: un CLT local en dimensión `k` necesita `t ≫ k` sumandos, y acá `t ≪ k`.

> **El Teorema 4 es correcto pero su hipótesis operativa es vacía en el régimen que la
> arquitectura fuerza.** Queda como herramienta para el problema de una ronda
> (`t = y ≫ k` no aplica ahí tampoco) y como identidad de momentos, no como ruta a (EQ).

## 3. ⚠ Corrección 2: la medición de energía era una coincidencia de `k` chico (Medido)

`medir_energia.py` se corrió sólo a `k = 8` y ahí los dos modelos de `Q_1` coinciden.
Control al crecer `k` (`energia_vs_k.py`, `m = 64`, host duro y control):

| `k` | 4 | 6 | 8 | 10 | 12 | 14 | 16 | 20 |
|---|---|---|---|---|---|---|---|---|
| `Q₁·M` (modelo distinctness) | 4.33 | 1.93 | 1.32 | 1.11 | 1.04 | **1.00** | **1.00** | **1.00** |
| `Q₁/Q^{gauss}` | 0.69 | 0.85 | 1.69 | 3.97 | 9.3 | 20.9 | 42.5 | 79.1 |

Desde `k ≥ 12` **todas las columnas son distintas y `Q₁ = 1/M` exacto**, mientras el
modelo gaussiano se desploma (razón 9 → 79 y creciendo). O sea: `Q_s` **no** está en
"nivel genérico gaussiano"; está en el nivel trivial de distinctness, y el cruce ocurre
justo en `k ≈ 8`, donde se había medido. **La conclusión "energía genérica ⟹ arcos menores
controlados" queda retirada** (era un artefacto de escala), consistente con §2.

Idéntico en el host duro y en el control: no es un fenómeno de los enemigos, es la escala.

## 4. ★ El mecanismo correcto: `R` absorbe las fluctuaciones de la ronda 1 (Probado, cuenta)

Escribiendo `deg_T(v) = μ + ξ_v` (`|ξ_v| ≤ s`, típico `|ξ_v| ≍ √y`) y `r = μ + o` con
`o ≈ qt` (Lema E2), la condición (a) pide

```
|N(v) ∩ R| = def(v) = o − ξ_v ,        y para R aleatorio:  E = tq,  sd = √(tq(1−q))
```

o sea una desviación requerida `Δ_v ≈ −ξ_v` de tamaño típico `√y`, medida en unidades de
`√t`: **`√(y/t)` desviaciones estándar**. Costo por coordenada `e^{−Θ(y/t)}`, y sobre las
`k ≈ y` coordenadas

```
costo total  ≈  exp(−Θ(y²/t))  =  exp(−Θ(log^{1+2ε} m / δ))
entropía     ≈  t·log m        =  δ·log² m
```

> **Balance (Probado).** El ensamblaje cierra sii `1 + 2ε < 2`, o sea **`ε < 1/2`**.

**Y esto reordena la jerarquía de costos**: el término de CLT local (`t^{−k/2}`, o sea
`e^{−(y/2)log log m}`) es **más chico** que el de gran desviación
(`e^{−Θ(log^{1+2ε}m)}`) para todo `ε > 0`. Luego **el costo dominante de (EQ) no es clavar
el punto (anticoncentración), es absorber la fluctuación de la ronda 1 (gran
desviación)** — y las grandes desviaciones son mucho más robustas de probar que los CLT
locales: no necesitan retículos, ni RLCD, ni arcos menores.

Corrección de parámetro respecto de v3: `ε < 1/2`, no `ε < 1`. Sigue siendo cualquier
`ε > 0`, o sea sigue bastando para #82 vía la vara baja.

## 5. (EQ) reformulada en forma de gran desviación (el enunciado a probar)

> **(EQ-LD) — ABIERTO.** Sea `W` una clase de defecto central (`|W| = m^{1−o(1)}`),
> `F ⊆ \binom{W}{t}` la familia tripartita del Lema E1, y `def ∈ [1,t−1]^k` con
> `|def(v) − tq| ≤ s` para todo `v`. Entonces
> ```
> #{R ∈ F : Σ_{u∈R} χ_u = def}  ≥  |F| · exp(−C·y²/t)
> ```
> para alguna constante `C` (y no hace falta la constante óptima).

Reformulación equivalente, útil para atacarla: **existe un `t`-subconjunto de `W` cuyo
perfil de grados hacia `T` es exactamente `def`** — un problema de **grados prescriptos
bipartito**, sin autorreferencia (los objetivos son los `v ∈ T`, fijos). Es la versión
buena de la familia H que el proyecto cerró: ahí la prescripción era sobre el propio
conjunto (autorreferencial, y chocaba con paridad); acá es de un lado sobre el otro, y la
paridad es automática (`Σ_v def(v) = t(r−j)`, la misma cantidad contada dos veces).

## 6. Tres rutas de ataque, con corte

**(R1) `[la mejor]` Ruta de gran desviación por inclinación (tilting).** Reemplazar `R`
uniforme por `R` de una medida **inclinada** que ya tenga el perfil `def` en esperanza:
pesos `w_u = exp(⟨λ, χ_u⟩)` con `λ ∈ ℝ^k` resuelto por dualidad convexa
(`∇ log Z(λ) = def`). Bajo la medida inclinada el objetivo pasa a ser el **centro**, el
costo de gran desviación se paga una sola vez como `log Z(λ) − ⟨λ, def⟩` (que es
exactamente `Θ(y²/t)` por la cuenta de §4), y lo que queda es un CLT local **en el
centro** — pero eso es de nuevo dimensión `k > t`. *Lo que hace viable esta ruta*: no
hace falta CLT local, alcanza **positividad** del conteo inclinado, y para positividad se
puede usar el segundo momento sobre la medida inclinada, donde el término de solapamiento
está controlado por la distinctness de columnas (§3: `Q₁ = 1/M` exacto, medido). *Corte*:
si el segundo momento inclinado se domina por solapamiento (`Q₁`-término mayor que el
cuadrado del primero), la ruta muere; es una cuenta de un día.

**(R2) Existencia por flujo entero / Gale–Ryser.** El problema de §5 es una prescripción
bipartita de grados: existe un `t`-subconjunto con perfil `def` si el politopo
correspondiente tiene punto entero. Vía Hoffman/flujo entero, la fraccionaria **siempre**
existe (tomar `x_u = t/M` da el perfil medio, y el perfil `def` se alcanza
fraccionariamente porque está en el interior del politopo de perfiles). *La dificultad es
sólo integralidad* — el mismo cuello que la Rama 9 del proyecto, pero acá en un politopo
bipartito, donde hay teoría (Gale–Ryser, Hoffman, redondeo iterativo de
Lau–Ravi–Singh) que **no** existe en el caso autorreferencial. *Corte*: si el redondeo
iterativo pierde más de `O(1)` por coordenada, no alcanza (necesitamos exacto), y hay que
volver a (R1).

**(R3) Absorción con reserva.** Reservar `t/2` elementos de `R` como "absorbedores"
elegidos al final: construir `R₀` de tamaño `t/2` que acerque el perfil a `def` salvo
error `O(1)` por coordenada, y absorber el residuo con un conjunto pre-reservado que
tenga columnas ricas. *Corte*: el residuo tiene `k ≫ log m` coordenadas y cada
absorbedor corrige `O(1)` de ellas ⟹ harían falta `Ω(k)` absorbedores contra `t ≪ k`
disponibles: **muere por conteo salvo que un absorbedor corrija muchas coordenadas a la
vez**, que es la misma dificultad. Anotada para no volver a intentarla.

## 7. Estado, corregido

```
Cadena hasta (EQ)            PROBADA (Teor. 1, 2; E1, E2, E3'; Lema F con dicotomía A2)
Parámetro                    ε < 1/2  (corregido desde ε < 1; sigue bastando para #82)
Costo dominante              gran desviación e^{−Θ(y²/t)}, NO el CLT local     ← nuevo
Teorema 4 / energía          correctos, pero VACÍOS en el régimen t ≪ k        ← corregido
(EQ-LD)                      ABIERTO, con tres rutas y (R1) preferida
```

**Lo que se ganó hoy en el nodo abierto**: dejó de ser "un CLT local multidimensional en
el filo" (que es tecnología KSSS, dura) y pasó a ser "una gran desviación bipartita con
positividad" (que es tecnología de inclinación + segundo momento, elemental) — con el
precio de bajar `ε` de `< 1` a `< 1/2`, que no cuesta nada porque #82 sólo pide `ε > 0`.

**La ruta a `ε < 1` (anotada, no urgente)**: un lema **(BAL)** — existe `T` de tamaño `k`
con `spread(deg_T) = O(√t)` — haría el costo de §4 igual a `e^{−Θ(y)}` y devolvería
`ε < 1`. (BAL) es autorreferencial (es "casi-regular a escala `y`"), así que no está
gratis; pero es estrictamente más débil que T1 y podría recursar la misma arquitectura.
