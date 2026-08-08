# (RAM) El cierre por switching: de la dinámica al flujo entre niveles

**2026-08-08 (noche).** Continúa N4 (`N4_eviccion_autocota_2026-08-08.md`). El "último
enunciado" de TRAZA_v2 §4 era dinámico: preservar propiedades del `S` corriente a lo largo
de `O(y^{3/2})` pasos, contra el condicionamiento de la trayectoria. **Ese problema se
elimina entero reformulando el steering como un argumento de switching** — conteo estático
de aristas entre conjuntos de nivel, sin trayectoria, sin condicionamiento, sin dinámica.
(Es la técnica clásica de enumeración de McKay, aplicada al problema de McKay.)
Etiquetas: **Probado / Reducción / Abierto**.

## 1. El marco (Probado — es una identidad de doble conteo)

Estado: `S ∈ binom(V, y)`. Potencial `Φ(S) = min_r Σ_{v∈S}(deg_S(v) − r)²` sobre targets
`r` factibles (`y·r` par — la paridad probada). `Φ(S) = 0 ⟺ G[S]` regular.
Niveles: `𝒮_t = {S : Φ(S) = t}` (con el refinamiento de §3 si hace falta un potencial
lexicográfico). El **grafo de switching** `Γ`: aristas = 1-swaps; una arista entre `𝒮_t` y
`𝒮_{t'}` con `t' < t` es una **bajada**.

> **Identidad de flujo.** Para todo par de niveles conectados,
> ```
> |𝒮_{↓}| · avg-subidas(𝒮_{↓}) = #aristas = |𝒮_{↑}| · avg-bajadas(𝒮_{↑})
> ```
> (doble conteo de las mismas aristas). Luego
> `|𝒮_{↓}| = |𝒮_{↑}| · avg-bajadas / avg-subidas` — **promedios sobre niveles, nunca
> peores casos por conjunto**. El problema del `S` individual en un desierto de swaps
> desaparece: sólo importan esperanzas condicionales a nivel.

Telescopando desde el grueso (bulk) hasta `Φ = 0`:

```
|𝒮₀|  ≥  |𝒮_bulk| · Π_t ( avg-bajadas_t / avg-subidas_t )
```

y **la holgura es estructural**: `|𝒮_bulk| = m^{y(1−o(1))}` mientras que la pérdida
acumulada del producto es a lo sumo `e^{O(y)} = m^{O(1)}` en los niveles bajos (ratios
`(t/y)^{O(1)}` telescopando a `e^{−O(y)}`) y `Θ(1)` por nivel en el grueso. Un factor
`m^{O(1)}` contra `m^{y}`: el argumento tolera pérdidas gigantescas.

## 2. Qué piezas alimentan los promedios (todas de hoy)

- **avg-bajadas en el grueso**: es `E[Z·(fracción de pares mismo-signo)]` condicionado a
  nivel típico — niveles del grueso tienen probabilidad `Ω(1/poly(y))`, el
  condicionamiento cuesta constantes. Insumos: Teorema T v2 (`E[Z] = Ω(y²)` o `F ≥ ηm`),
  **dirección por unión** (N4 §2; la excepción es A1), **Corolario E1** (los testigos
  pueden elegirse ricos — acá ni hace falta: no hay trayectoria que preservar).
- **avg-subidas**: `≤ E[Z | nivel]` — cota superior del mismo primer momento, más segundo
  momento de `Z` para niveles no típicos (la estructura del cálculo es la del Prop 4.2 del
  paper: pares de swaps que comparten restricciones de pertenencia).
- **Paridad**: los niveles respetan el subretículo de suma par (probado); `Φ` con targets
  factibles ya lo incorpora (la lección medida de `medir_steering.py`: el potencial ciego a
  paridad se atasca, el factible no).

## 3. El residuo exacto: no-foso ("no-moat") — **Abierto, y es el enunciado final**

El único punto donde el promedio no basta: si un nivel intermedio `t` tiene
`avg-bajadas_t = 0` — un **foso**: ningún `S` con `Φ = t` tiene bajada — el telescopio se
corta. Dos observaciones lo acorralan:

1. **Plateau ≠ foso.** Con `Δ = (+1, −1, 0, …)` no hay par mismo-signo y `Φ` no baja en un
   paso — pero baja en **dos** (subir a `(0,−1,+1)` y cerrar). El grafo de switching debe
   tomarse con caminos de largo `≤ 2` (switchings compuestos, estándar en la técnica); el
   fenómeno es exactamente el "atascado" medido en la primera corrida de
   `medir_steering.py`, y el potencial factible + pasos dobles lo resuelven en la práctica
   (99–100 % de éxito medido).
2. **Un foso es estructura fuerte.** "Ningún `S` de un nivel tiene par mismo-signo
   disponible" exige que la disponibilidad de swaps esté correlacionada con los signos de
   las deficiencias **uniformemente sobre todo el nivel** — el tipo de rigidez que huele a
   gemelos/blow-up (el caso `F ≥ ηm` de T v2). Conjetura de trabajo: **foso ⟹ A1**, en la
   línea de "toda excepción de este proyecto terminó teniendo dueño".

> **Reducción (estado final de (RAM) hoy).** `f(n) ≥ (½+δ)log₂n` para `δ < 0.13` queda
> reducido a: **(M1)** cotas de primer/segundo momento de `Z` condicionadas a niveles del
> grueso [técnico, maquinaria existente], y **(M2)** no-foso en los niveles bajos, o
> foso ⟹ `F ≥ ηm` [el enunciado final; candidato natural: vía A1/T v2].

## 4. Por qué esto es mejor que lo que reemplaza

| antes (dinámico) | ahora (switching) |
|---|---|
| preservar riqueza a lo largo del camino | sin camino: conteo estático |
| condicionamiento de la trayectoria | identidad de doble conteo, exacta |
| peor caso por `S` en cada paso | sólo promedios por nivel |
| unión sobre `m^{o(T)}` trayectorias | un producto de `O(y^{3/2})` ratios |
| cascada de niveles de riqueza (N4 §3) | innecesaria (queda como plan B) |

La cascada de N4 §3 y el análisis dinámico quedan como **plan B** documentado; el camino
principal es el flujo. Empíricamente todo ya estaba verde; la teoría queda a dos lemas
(M1 técnico, M2 estructural) de **Teorema (RAM)**.

## 5bis. Medición de fosos (`medir_fosos.py`, misma noche)

2.100 ensayos sobre los grafos certificados de `m = 36, 40`, `y ∈ {4,5,6}`, greedy
estricto de 1 paso + rescate exhaustivo de 2 pasos. Criterio prefijado: P1 (rescate 2p
≥ 95 %), P2 (fosos verdaderos < 1 %).

```
ensayos 2100   exitos 2040   atascados-1p 1230   rescatados-2p 1170   FOSOS-2p 60
P1: CUMPLE  [95.1 %]
P2: FALLA   [2.86 %]
```

**P2 falló como se fijó** — y la autopsia de los 60 fosos dice exactamente por qué, y es
la mejor noticia posible para M2:

1. **Los 60 fosos están en `Φ = 2`** — sin excepción. Ninguno en niveles intermedios: el
   único punto frágil del flujo es **el último escalón** (otra vez "la última ventana",
   ahora en su forma más nítida).
2. **Los 60 tienen el mismo patrón**: `Δ` = exactamente **dos deficiencias unitarias del
   mismo signo** (vector de grados constante salvo dos coordenadas a distancia 1). El
   descenso que falta es UN movimiento `(+,+)` (o `(−,−)`) sobre ese par concreto: un
   testigo `c` que "sea `u` pero además vecino de `w`".
3. **Cero fosos en `y = 4`** — todos en `y = 5, 6`, que a `m = 36–40` son `c ∈ [0.94, 1.16]`:
   **el borde y el lado malo del umbral**, fuera de la ventana de (RAM). A `c ≈ 1` los
   testigos por par son `Θ(1)` y a veces no están; en la ventana de (RAM) (`c < 0.63`) el
   conteo por par es `m^{ν} → ∞`. Los fosos medidos son la sombra a tamaño finito del
   umbral, no evidencia contra M2 en la ventana relevante — pero P2 se fijó sobre todos
   los `y` y **se reporta como falla**; el corte estratificado por `c` es lectura
   posterior, no criterio.

**M2, forma final tras la autopsia**: basta probar que la familia de conjuntos "ventana 1"
(grado constante salvo dos coordenadas `−1` del mismo signo) — que es enorme — no puede
tener **todos** sus miembros sin testigo de cierre cuando el conteo por par diverge
(`c < c* < 1/log₂3`). Es un enunciado de anticoncentración mucho más débil que T1: dos
valores de grado evaden la única degeneración conocida (la paridad), y el primer momento
del cierre sobre la familia es `|familia|·m^{ν−o(1)}`.

## 5. Próximos pasos concretos

1. **M2 primero** (es el que puede matar): intentar "foso ⟹ estructura": un nivel sin
   bajadas fuerza, para todo `S` del nivel, que los testigos de pares mismo-signo no
   existan; promediar esa no-existencia sobre el nivel con el primer momento de T v2 y ver
   qué estructura de host obliga (la esperanza es que caiga en `Σsouthψ = o(...)` ⟹ gemelos ⟹ A1).
2. **M1 después**: el segundo momento de `Z` (calco del Prop 4.2 del paper con
   ultra-log-concavidad; sin CLT local).
3. Redactar **Teorema (RAM)** si M1+M2 cierran; el enunciado con `c* < 1/log₂3` y la
   ventana `δ < 0.13` explícita.
