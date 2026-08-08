# El sublema (i), probado en forma de energía — y una corrección al ensamblaje

**2026-08-08.** Prueba el sublema (i) de `B1_debil_cadena_2026-08-08.md` en su forma
correcta (dicotomía de **energía de colisiones**), identifica la degeneración diagonal, y
**corrige un hueco del Teorema 3** encontrado al hacer la cuenta con rigor. Etiquetas:
**Probado / Corrección / Estándar-por-escribir / Abierto**.

Notación: `T` fijo, `k = |T| = y − t`; para `u ∈ W` (clase de defecto, `|W| = M`), la
columna `χ_u = (1[u ∈ N(v)])_{v∈T} ∈ {0,1}^k`. `u` uniforme en `W`,
`ψ(θ) = E_u e(⟨θ, χ_u⟩)`, `e(x) = e^{2πix}`, `θ ∈ 𝕋^k`.

## 1. La identidad de momentos (PROBADO)

> **Lema A.** Para todo entero `s ≥ 1`,
> ```
> ∫_{𝕋^k} |ψ(θ)|^{2s} dθ  =  Q_s  :=  P( χ_{u_1}+…+χ_{u_s} = χ_{u'_1}+…+χ_{u'_s} ),
> ```
> con `u_i, u'_i` iid uniformes en `W`. `Q_s` es la **energía de colisiones de orden `s`**
> de las columnas.

*Prueba.* `|ψ|^{2s} = ψ^s \overline{ψ^s} = E[e(⟨θ, Σχ_{u_i} − Σχ_{u'_i}⟩)]`; el vector
interno es entero, y `∫_{𝕋^k} e(⟨θ, D⟩)dθ = 1[D = 0]`. Fubini. ∎

## 2. Control de arcos menores por la energía (PROBADO)

> **Lema B.** Para `η ∈ (0,1)` y `2s ≤ t`:
> `∫_{\{|ψ| ≤ 1−η\}} |ψ|^t dθ ≤ e^{−η(t−2s)}·Q_s`.

*Prueba.* `|ψ|^t ≤ (1−η)^{t−2s}|ψ|^{2s}` en el dominio; Lema A y `(1−η) ≤ e^{−η}`. ∎

> **Lema C.** `Leb\{θ : |ψ(θ)| ≥ 1−η\} ≤ Q_s / (1−η)^{2s}`.

*Prueba.* Markov aplicado a `|ψ|^{2s}` con el Lema A. ∎

> **Teorema 4 (dicotomía de energía — PROBADO).** Sea `s = ⌊t/4⌋` y
> `η = c·(k log t)/t` con `c` a fijar. Entonces la contribución total fuera de los arcos
> mayores cumple
> ```
> ∫_{menores} |ψ|^t dθ  ≤  e^{−η(t−2s)}·Q_s + Q_s·(1−η)^{−2s}  ≤  2·Q_s·t^{ck/2}.
> ```
> En consecuencia: **o bien** `Q_{⌊t/4⌋} ≤ t^{−(1+δ+c)·k/2}` para algún `δ > 0` — y
> entonces los arcos menores aportan `o(t^{−k/2})`, que es el orden del término principal,
> y (EQ) queda reducida al análisis de arcos mayores (§4) — **o bien** la energía es
> grande, que es el caso estructurado (§5).

*Prueba.* Partir `menores = (menores ∩ \{|ψ| ≤ 1−η\}) ∪ (menores ∩ \{|ψ| > 1−η\})`; la
primera parte por el Lema B, la segunda por el Lema C con `|ψ|^t ≤ 1`;
`(1−η)^{−2s} ≤ e^{2ηs+O(η²s)} ≤ t^{ck/2}·O(1)` con los parámetros elegidos. ∎

**Por qué esto ES el sublema (i).** El umbral `t^{−k/2}` es exactamente la escala del CLT
local (`e^{−(k/2)log t}`): Parseval fuerza que la energía genérica esté **justo** en el
umbral, y el margen `δ` es el determinante:

```
Q_s ≈ (4πs)^{−k/2} · det(Σ̃)^{−1/2},     Σ̃ = covarianza por columna (codegrees)
```

o sea: **la dicotomía de energía es la no-degeneración del determinante de codegrees** —
la misma cantidad de la fórmula `(*)` (MAPA §4octies), calibrada contra conteo exhaustivo
con sd 0.160. El círculo se cierra: lo que el proyecto midió como "el conteo lo gobierna
un determinante" es, vía el Lema A, el enunciado riguroso que controla los arcos menores.

## 3. La degeneración diagonal (PROBADO, y es la de siempre)

Sobre una clase de defecto, `|χ_u| = |N(u) ∩ T|` es **constante** (`= r − j`). Luego toda
diferencia de columnas es ortogonal a `1` y `ψ(θ + β·1) = e(β(r−j))·ψ(θ)`: `|ψ| = 1`
sobre toda la recta `\{β·1\}`. No es un enemigo nuevo: refleja que `Σ_v def(v) = e(T,R)`
está **determinado** para `R ⊆ W_j` (`= t(r−j)`), así que la integral correcta vive en el
toro cociente `𝕋^k/⟨1⟩` (dimensión `k−1`) y el target `def` debe ser **compatible**. Es
la dirección `J` de la covarianza `(σ²−ρ)(I+J)` de `(*)` — conocida y contabilizada. Los
Lemas A–C valen sin cambio (las diferencias son enteras y el argumento no usa la recta).

## 4. Lo que queda de la parte analítica (Estándar-por-escribir)

**Lema D (arcos mayores).** El desarrollo gaussiano de `ψ^t` alrededor de `θ = 0` (en el
cociente) da el término principal `(2πt)^{−(k−1)/2}·det(Σ̃')^{−1/2}·(1+o(1))` en el target
compatible central. Es la cuenta clásica de CLT local (McKay–Wormald); no tiene ideas
nuevas, tiene constantes. **Por escribir.**

**De iid a sin reemplazo.** Los lemas están enunciados para `t` extracciones iid; `R` es
un `t`-subconjunto. Con `t ≪ √M` la corrección es `1 − O(t²/M) = 1 − o(1)`, estándar.

## 5. El caso estructurado: qué da la energía grande (PROBADO para `s = 1`; ABIERTO general)

> **Proposición (extracción, `s = 1` — PROBADO).** `Q_1 = Σ_χ p_χ²` con
> `p_χ = P(χ_u = χ)`, y `max_χ p_χ ≥ Q_1`. Luego `Q_1 ≥ x` ⟹ existe una clase de
> **T-gemelos** (vértices de `W` con columna idéntica: misma vecindad dentro de `T`) de
> tamaño `≥ x·M`.

*Prueba.* `Q_1 = Σp_χ² ≤ (max p_χ)·Σp_χ = max p_χ`. ∎

Para `s ≥ 2`, `Q_s` grande significa muchas coincidencias de sumas de `s` columnas —
multiconjuntos T-grado-equivalentes. El paso inverso general ("`Q_{t/4}` grande ⟹
estructura de casi-gemelos ponderados utilizable por el Caso A") es **el único Abierto**
que queda en esta rama, y ahora tiene forma de inverse Littlewood–Offord **para
colisiones de sumas de columnas 0/1** — más angosto que el problema original, sin
autorreferencia, y con el objeto (`Q_s`, el determinante de codegrees) ya medido.

## 6. ⚠ Corrección al Teorema 3 de `B1_debil_cadena` (hueco encontrado y reparación)

**El hueco.** El ensamblaje decía "si `G[R]` es clique tomar `j = t−1`, si es
independiente `j = 0`". Pero `j` **no es libre**: sumando (a) sobre `v ∈ T`,
`Σ_v def(v) = e(T,R) = t(r−j)`, y `Σ_v def(v) = (y−t)r − 2e(G[T])` está determinado por
`T` y `r`. Luego `j` queda **forzado** por el conteo de aristas de `T`:
`j = r − ((y−t)r − 2e(T))/t`, que debe además ser entero y caer en `{0, t−1}` (o en
`[0, t−1]` con la familia plan-B de `R` internamente regulares). Es la única restricción
global — la heredera del conteo `e(S) = yr/2` — y el Teorema 3 tal como estaba la
pasaba por alto.

**La reparación (esbozo con cuentas, por escribir fino).** Tres grados de libertad la
absorben:

1. **Pigeonhole del valor popular**: `e(T)` condicionado a "ronda 1 OK" toma `O(y·polylog)`
   valores en su ventana típica; algún `e*` con la **residuo correcto mod `t`** tiene
   probabilidad `≥ 1/(t·ventana) ≥ y^{−3}` — invisible contra los márgenes
   `e^{Θ(log²m)}` del conteo.
2. **El offset de `r`** (Teorema 1 lo deja libre en una ventana de ancho `≈ t`): mover
   `r` en 1 mueve el `j` requerido en `(y−2t)/t`, y la cuenta muestra que se puede
   centrar el `j` forzado dentro de `[0, t−1]` cuando `ε < 1/3` (el offset necesario es
   `Θ(log^{1−ε} m)`, dentro de la ventana permitida `[√(y log y), t]` justamente para
   `ε < 1/3`).
3. **La familia plan-B** (`G[R]` `j`-regular con `j` arbitrario, no sólo mono) da los
   `t` valores de `j`, no dos; la supersaturación de Ramsey cubre `j ∈ {0, t−1}` y los
   `j` intermedios se pueblan con `R` regulares chicos (la medición P7: 17–43 % de los
   válidos ya son regulares internos).

**Estado resultante**: T1-débil queda demostrable para `ε ∈ (0, 1/3)` condicional a (EQ)
— que sigue alcanzando de sobra para #82 vía la vara baja (`ω(log)` con cualquier
`ε > 0`). La cadena pierde generalidad en `ε`, no pierde el objetivo.

> ⚠ **Superado el mismo día por `ensamblaje_v2_2026-08-08.md`**: la reparación de arriba
> era incompleta (el offset compatible es `≈ qt`, no `O(1)`, y hace falta steering de
> `e(G[T])`). La v2 tiene la aritmética entera: Lemas E1/E2 probados, E3 abierto con
> esbozo, y el resultado mejora a `ε < 1`.

## 7. Resumen del estado de la cadena

```
Teor. 4 (dicotomía de energía)   PROBADO      arcos menores ≤ energía
Lema A/B/C                       PROBADOS     identidad de momentos + Markov
Degeneración diagonal            PROBADO      = dirección J de (*), se cocienta
Lema D (arcos mayores)           ESTÁNDAR     CLT local gaussiano, por escribir
Extracción s=1 (T-gemelos)       PROBADO      Q₁ grande ⟹ clase de T-gemelos
Inverso s ≥ 2                    ABIERTO      el único nodo real que queda
Ensamblaje (Teor. 3 corregido)   REPARADO     esbozo con cuentas, ε < 1/3
```

El problema quedó comprimido en: **"o la energía de colisiones de las columnas está en el
nivel genérico (⟹ (EQ) ⟹ T1-débil ⟹ #82 con T2), o hay multiconjuntos
T-grado-equivalentes en exceso"** — y el exceso es el objeto que hay que convertir en
gemelos ponderados para el Caso A.
