# Síntesis: la cadena hacia (RAM) y hacia #82 — estado al 2026-08-08

**Documento de entrada de esta línea de trabajo.** Consolida trece notas de las sesiones del
2026-08-07 (tarde) y 2026-08-08 en un solo lugar: **qué está probado, qué está abierto, y qué
está cerrado con su razón**. Las notas incrementales están en `historia/` (índice al final).
Etiquetas: **Probado / Reducción / Abierto / Cerrado**.

---

## 0. Las dos metas, y por qué se separaron

| meta | enunciado | estado |
|---|---|---|
| **#82** | `f(n)/log n → ∞` | lejos: dos piezas abiertas del tamaño del problema |
| **(RAM)** | `f(n) ≥ (½+δ)log₂ n` | **el blanco alcanzable**: primera cota inferior de `f` no heredada de Ramsey |

⚠ Encuadre corregido (**v2, 2026-08-09 — verificado contra los papers**,
`documentos/piso_GNNW_2026-08-09.md`): `f ≥ ½log₂ n` es **corolario automático** de
`R(k,k) ≤ 4^k` y **ya no es el piso**: CGMS (Annals 203:3, 2026) dio `(4−ε)^k`, y
Gupta–Ndiaye–Norin–Wei 2024 (arXiv 2407.19026) lo optimizó a `R(k,k) ≤ 3.8^{k+o(k)}`
⟹ `f(n) ≥ (0.5192−o(1))·log₂n` **gratis** (el `o(k)` del exponente hace el piso
asintótico, sin constante explícita a `n` finito). Vara de (RAM): para superar también
el número hace falta `δ > 0.0192` — ventana publicable `δ ∈ (0.02, 0.131)`. Lo valioso
sigue siendo el **mecanismo no-Ramsey**; y el argumento a favor: la ruta Ramsey entera
tiene techo `(2+o(1))·log₂n` (Erdős 1947) — ni una cota de Ramsey perfecta resuelve #82.

---

## 1. La reducción de #82 (probada), y por qué la vara es baja

> **Vara baja (Probado).** Con **(T2)** = todo grafo de spread `> 1` admite un paso `(ρ,θ)` de
> pendiente `p > 1`, y **(T1-débil)** = todo grafo de spread `≤ 1` y orden `m` tiene
> `F ≥ g(m)` con `g = ω(log)` cualquiera, entonces `f(n) ≥ g(n^{1−1/p}) = ω(log n)`: **#82**.
>
> *Prueba*: Fase 1 (iterar el paso, `k = log s₀/log(1/θ)` veces) deja orden `n^{1−1/p}` y
> spread `≤ 1`; Fase 2 aplica T1-débil; `log(n^{1−1/p}) ≍ log n`. ∎

⟹ **La vara de T1 es `ω(log)`, no `m^{2/3}`.** El `2/3` queda para la optimalidad.
Pendiente medida: `p ∈ [1.8, 5.2]` en todo el trayecto con spread `≥ 2`; T2 sigue **Abierto**
y evaluado como comparable en dificultad a #82.

## 2. La arquitectura de dos rondas (probada, con un solo nodo)

`S = T ⊔ R`, `|T| = k`, `|R| = t`. Todas las condiciones duras se mueven a **vértices fijos**
(los de `T`), esquivando el factor autorreferencial `x_v` que cerró círculo,
Chevalley–Warning y Fourier.

| pieza | enunciado | estado |
|---|---|---|
| **Teorema 1** | con `t ≥ 2s+2`, `s = √((y/2)ln 4y)`, existe target `r` con todos los defectos en `[1,t−1]` con prob. `≥ ½` (Hoeffding sin reemplazo + unión) | **Probado** |
| **Teorema 2** | supersaturación de Ramsey: `≥ (M/4^t)^t` monocromáticos de tamaño `t` en un conjunto de tamaño `M` | **Probado** (folklore) |
| **Lema E1** | la familia tripartita `R = C ⊔ M ⊔ I` (clique ⊔ matching inducido ⊔ independiente, partes no adyacentes, construidas por peeling) **cubre todo `2e(R)` par** y conserva entropía `e^{Ω(t log m)}` | **Probado** |
| **Lema E2** | el offset compatible del target es `o ≈ qt` | **Probado** |
| **Lema E3′** | **no hace falta steering de `e(G[T])`**: el barrido de `o ∈ [s,t−s]` aterriza la restricción `2e(R) = 2e(T) − (y−2t)r` dentro de la ventana `[0,t(t−1)]`, porque el **ancho `t²` supera al paso `y`** ⟺ `ε < 1` | **Probado** |
| **Lema F** | tamaños de clase de defecto: la esperanza es hipergeométrica estándar; la concentración cierra por **dicotomía A2** (`dist = d_u+d_v−2codeg` ⟹ covarianza alta ⟺ Hamming baja ⟹ `F ≥ Ω(m/σ)` directo) | **Probado** el puente; CLT local 2-dim estándar |
| **(EQ)** | equidistribución de la ronda 2 en el target central | **ABIERTO** |
| **Teorema 3 v3** | **(EQ) ⟹ T1-débil para todo `ε < 1/2`** ⟹ (con T2) #82 | **Probado condicional** |

El parámetro bajó de `ε<1` a `ε<1/2` al contabilizar el costo real (§3).

## 3. Lo que gobierna (EQ): gran desviación, no CLT local (probado)

`deg_T(v) = μ + ξ_v` con `|ξ_v| ≍ √y`; la ronda 2 debe **absorber** esa fluctuación, o sea
producir desviaciones de `√(y/t)` sigmas por coordenada:

```
costo  ≈ e^{−Θ(y²/t)} = e^{−Θ(log^{1+2ε}m)}     contra    entropía ≈ t·log m = δ log²m
⟹  cierra sii  ε < 1/2
```

Y ese costo **domina** al del CLT local (`e^{−(y/2)log log m}`): el enemigo no es clavar el
punto, es la gran desviación — que es mucho más robusta de probar (no pide retículos ni RLCD).

## 4. Por qué (EQ) resistió: el régimen `t ≪ k` (tres cierres probados)

`t = O(log m)` está **forzado**: en un grafo `C`-Ramsey todo inducido de grado máximo acotado
tiene orden `O(log m)`, y la familia estructurada lo es. Luego `k = y ≫ t`, y ahí:

1. **Arcos menores/energía**: la identidad de momentos `∫|ψ|^{2s} = Q_s` (energía de
   colisiones) da el **Teorema 4** — arcos menores `≤ Q_{t/4}·t^{ck/2}` — pero batir el
   término principal pide `η ≳ k/t → ∞` con `η ≤ 1`: **imposible**. El Teorema 4 es correcto y
   **vacío en este régimen**. ⚠ Y la medición de energía que lo apoyaba era **coincidencia de
   `k=8`**: el control al crecer `k` (`energia_vs_k.py`) da `Q₁·M = 1.00` exacto desde `k ≥ 12`
   (columnas todas distintas) mientras la razón al gaussiano va 9 → 79.
2. **Inclinación (tilting)**: identidad exacta
   `N(def) = Z_λ·e^{−⟨λ,def⟩}·P_λ(Σχ = def)` — paga el costo de gran desviación **sin
   pérdida**, pero deja una masa **puntual en el centro**: el mismo CLT local en dim `k` con
   `t ≪ k`. No da positividad.
3. **Greedy/absorción**: en los últimos pasos harían falta `(1−q)^{−z}` columnas con `z → k`,
   contra `M = m^{1−o(1)}`: **muerto por conteo**. Coincide con "los testigos son genéricos".

⟹ Para #82 por esta vía hace falta una idea nueva **en el régimen `t ≪ k`**.

## 5. ★ El teorema de umbral: los movimientos locales existen sii `y < log₂ m` (probado y medido)

Un **1-swap** de `S` es un par `(u ∈ S, v ∉ S)` cuyas vecindades dentro de `S∖{u}` difieren en
**exactamente un** vértice `w`.

> **Álgebra (Probado).** El swap deja **intactos** todos los grados salvo dos: sube (o baja)
> en 1 el de `w` y el del cupo de `u` (el recién llegado hereda `deg_S(u)±1`). Luego los
> movimientos generan `⟨e_i+e_j⟩` = el **subretículo de suma par**, que es *exactamente* el
> permitido por `Σ deg = 2e(S)`. **La granularidad coincide con la paridad**: a diferencia de
> la familia H (donde la paridad obstruía), acá la paridad **describe** el espacio alcanzable.

> **Umbral (Probado).** `#1-swaps ≈ y²·m^{1−c}` con `y = c log₂ m` ⟹ **umbral en `c = 1`**:
> abundantes debajo, cero arriba. **Unifica cuatro negativos sueltos del proyecto**: greedy
> muerto en (EQ) (`c → ∞`), "los testigos son genéricos" (`m^{2/3}`), A2 inútil en hosts
> densos, y el `t/d = 0.50` de spread 1. Es la misma cuenta las cuatro veces.

**Medido** (`medir_swaps.py`, 200 muestras/punto): error `≤ 7 %` en `c ≤ 1.25`; swaps medios
185 → 2.6 al mover `c` de 0.5 a 2.0; fracción de `S` **sin** movimientos: 0 % en `c ≤ 1`,
10.5 % en `c = 2`; los minimizadores duros quedan 5–25 % **debajo** de la predicción arriba del
umbral (el adversario empeora la disponibilidad justo donde ya escasea).

⟹ **(RAM) pide `c = ½+δ < 1`: el primer blanco del proyecto del lado constructivo del umbral.**

## 6. La dicotomía de la traza (probada), y el hueco exacto

Steering: partir de `S` cualquiera y llevar el vector de grados a constante con 1-swaps.
Requiere que los swaps existan en el **peor caso**. Lo que se probó:

> **Lema D (Probado, dos líneas).**
> `Σ_{(a,c)} D(a,c) = 2Σ_j deg(j)(m−deg(j)) ≤ m³/2`, o sea la **distancia de Hamming media
> entre filas de `A` es `≤ m/2`**, con igualdad **sólo** en los `m/2`-regulares.
> *(Reemplaza a la cota de **Plotkin** — que también sirve y da `≤ 2` vértices mutuamente
> lejanos — con mejores constantes y sin teoría de códigos. Plotkin queda como herramienta
> complementaria, nueva en el catálogo del proyecto.)*

> **Teorema T v2 (Probado).** Para todo `c < 1` y `y = c log₂ m`: **o** `F(G) ≥ ηm` (extremo
> gemelo, vía **Lema A1**), **o** `E_S[#1\text{-swaps}] = Ω(y²)`.
> *Mecanismo*: el conteo de swaps **sí tiene primer momento** (es suma sobre pares, a
> diferencia de "¿`S` es regular?"): `E[Z] = (y²/m)Σψ(x_{uv})`, `ψ(x) = x(1−x)^{y−2}`, que se
> anula en los dos extremos — y cada extremo tiene dueño (Lema D el lejano, Lema A1 el cercano).

> **Vértices ricos (Probado).** `E_a[γ(a)] ≥ 1/3` con `γ(a)` = fracción de vértices a distancia
> `< x_f m` de `a`; luego `≥ m/5` vértices tienen `≥ m/6` testigos cercanos.

> **Steering = b-matching (Reformulación correcta).** Con `Δ_v = r − deg_S(v)` y `𝔄` el grafo de
> disponibilidad, el steering llega a la regularidad ⟺ `Δ` se realiza como grados de un
> multigrafo soportado en `𝔄` (Erdős–Gallai / Gale–Ryser). `Σ Δ_v` par ya es la paridad probada.

> ⚠ **El hueco, cuantificado (y es una autocorrección de la misma sesión).** Para que el
> steering no se salga del conjunto donde vale la abundancia, los testigos que entran a `S`
> deben ser ricos también, y eso pide `γ₀ + (1/3−γ₀)/(1−γ₀) > 1`, cuyo **máximo es 0.37**.
> **Falta un factor ≈3**, y no se recupera con Markov más fino: el Lema D es **ajustado**
> (igualdad en los `m/2`-regulares) y el umbral `x_f ≈ 3/4` sale del primer momento.
> ⟹ Cerrar (RAM) por esta vía necesita **estructura**: un vértice pobre fuerza `f(a)·m` filas
> dentro de una bola de Hamming de radio `m/4`, y hay que convertir ese conglomerado en algo
> utilizable — el Lema A2 no sabe (pierde el factor `s`).

## 7. Cerrado con razón (no reabrir)

| ruta | por qué |
|---|---|
| **Prömel–Rödl** (no-Ramsey ⟹ `c log n`-universal) | **VACUO**: `k`-universalidad incluye `K_k` ⟹ `c₂ ≤ c₁` ⟹ nunca supera la cota trivial. **14.ª herramienta descartada**, y la más engañosa |
| **Exhibir una forma fija** (matching inducido, `C_y`, `K_{a,a}`) | capado en `≈ hom`: en `G(n,½)` una forma fija de orden `y` aparece sólo si `y ≲ 2log₂n`. La semilla debe salir de un **conteo** |
| **VC dimension / shattering** | demasiado débil: con Nguyen–Scott–Seymour (`hom ≥ n^{η_d}`, `η_d ≥ (Cd)^{−d}`), `hom = O(log m)` sólo fuerza `d ≳ loglog m/logloglog m` |
| **Clique máxima + conjunto genérico** | imposible: `r ∈ {c−1,c}` fuerza `k = 1` (saturación de grado) |
| **Pigeonhole de `S`-gemelos solo** | da `½(1−c)log₂m + hom(A)`: cierra para `c < 1/3`, no para `½+δ` |
| **Los tres accesos a (EQ)** | §4: los tres fallan por `t ≪ k` |

## 8. Estado en una tabla

```
PROBADO   vara baja · Teoremas 1,2 · E1,E2,E3',F · álgebra de swaps (retículo de suma par)
          umbral c<1 (probado y medido) · Lema D · Teorema T v2 · vértices ricos
          Teorema 4 (correcto, vacío en t≪k) · identidad de inclinación
ABIERTO   (EQ) en t≪k  ·  T2 (paso de contracción)  ·  clausura del steering (factor ≈3)
CERRADO   7 rutas con razón (§7), tres accesos a (EQ) (§4)
MEDIDO    B1 en 5 escalas (m=20..36, bandas planas) · P7 identidad exacta 6/6
          swaps vs predicción (≤7% en c≤1.25) · retículo sin degeneración rala
```

**El camino corto**: (RAM) por §5+§6, con el hueco del factor 3 como único obstáculo.
**El camino largo**: #82 = (EQ) en `t ≪ k` + T2, dos piezas abiertas del tamaño del problema.

---

## Índice de las notas consolidadas acá

Vigentes en `documentos/`: `plan_iteraciones_2026-08-07` (plan de 27 propuestas),
`vara_baja_T1_2026-08-07`, `nota_latice_degeneracion_2026-08-07`,
`nota_dos_rondas_2026-08-07`, `ensamblaje_v2_2026-08-08`,
`EQ_regimen_covering_2026-08-08`, `EQ_R1_tilting_y_pivote_2026-08-08`,
`RAM_umbral_swaps_2026-08-08`, `SEED_algebra_swaps_y_tres_topes_2026-08-08`,
`TRAZA_v2_distancia_media_2026-08-08`.

Movidas a `historia/` (superadas, contenido cargado acá): `B1_debil_cadena_2026-08-08`
(Teorema 3 corregido dos veces), `sublema_i_energia_2026-08-08` (Teorema 4 y la corrección
§6), `TRAZA_plotkin_2026-08-08` (Plotkin, reemplazado por el Lema D).

Código nuevo: `latice_degeneracion.py`, `medir_B1.py`, `medir_B1_par.py`, `medir_P7.py`,
`medir_energia.py`, `energia_vs_k.py`, `medir_swaps.py`, `certify_boot64.py`.
