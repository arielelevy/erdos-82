# 60 · `tilt_window`: cambiar la ventana, no las escalas

Autor: un agente (Fable 5.2), sin gate. Sesión cortada una vez por límite de uso; este archivo es el guardado
intermedio y se actualiza abajo. `~/howe82` existe y se leyó en sólo lectura.

## Leído en la fuente (Lean, `~/howe82/Conjectures/Erdos/P82/`)

- `Part003:616` `raw L p = L/(log L)^p`; `:619` `tol A L = A·L/(log(A·L))^80`; `:622` `senders L = 2⌈raw L 24/2⌉`;
  `:644` `senders_low: raw L 24 ≤ senders L`.
- `Part008:1032–1045` `tilt_window`: para `A ≥ 1`, `η > 0`, `∀ᶠ L`, `∀ h`, `|h − senders/2| ≤ 3·tol A L →
  |2h/senders − 1| ≤ η`. La cuenta es `2·3·tol/senders ≤ 6A·raw L 80/raw L 24 = 6A/(log L)^56 ≤ η`, con el filtro
  `log_power_large 56 (6A/η)`.
- Consumidores (`grep tilt_window`): `Part008:1054` (`moment_window`, dos veces: `η = e^{−R}/480` y `η = 1/2`),
  `Part009:1845` (con el `η` de `choose_width`), `Part013:28` (`envelope`, con `ρ`).
- La hipótesis `|h − senders/2| ≤ 3·tol A L` aparece 17 veces, en Part008, 009, 010, 013 y 014.

## Qué queda probado

**Lema O (obstrucción de la ventana polilogarítmica). PROBADO (cuenta de dos líneas, abajo).**
Sean `t(L) > 0` y `W(L) > 0` y supongamos `W(L)/t(L) ≥ (log L)^{−p}` para todo `L ≥ L₁`, con `p > 0` fijo. Si para
un `L ≥ L₁` vale «`∀ h`, `|h − t/2| ≤ W → |2h/t − 1| ≤ η`», entonces `log L ≥ (2/η)^{1/p}`.
*Prueba.* Tomar `h = t/2 + W`: `|2h/t − 1| = 2W/t ≤ η`, luego `(log L)^{−p} ≤ η/2`. ∎

Consecuencia (lectura, PARCIAL como toda la tabla de 16): en el Lean `W = 3·tol`, `t = senders`, `p = 56` (salvo
constantes `A`). Si `1/η` tiene altura 2 (`exp₂`, lo que dice 16 con los recortes 02 + 03), el umbral en `L` es
`exp((2/η)^{1/56})`, altura 3, y `n = e^L` altura 4. **La raíz 56-ésima no baja la altura**: cambiar
`log_power_large` por la cota fina, o cambiar los exponentes 24/80 de las escalas, deja `exp₄`. Esto reprueba por
otra vía el entierro de 01 («sólo escalas») y lo extiende a toda ventana con cociente `W/t` polilogarítmico.

**Lema S (qué ventana alcanzaría). PROBADO como aritmética; su uso en la prueba es ABIERTO.**
Si `W(L)/t(L) ≤ exp(−(log L)^c)` con `c ∈ (0,1]` fijo, entonces la implicación de `tilt_window` vale para todo `L`
con `log L ≥ (log(2/η))^{1/c}`. Con `1/η = exp₂(X)`: `L ≥ exp(exp(X/c)·O(1))`, altura 2, o sea `n ≥ exp₃`.
En particular alcanza `W = t^{1−c}` (y la ventana natural binomial `W = t^{1/2+ε}`).

## Productor de la ventana (leído en el Lean, segunda parte de la sesión)

- `tol` no es una escala libre de `tilt_window`: es `δ·K` con `K = A·L` y `δ = (log(A·L))^{−80}`, la tolerancia
  de `Trials` (`Part007:1368`: `∀ n, distance M n ≤ δ·K → (a n).Safe (lawAt base n) (2/(δ/10000)) …`;
  `Part007:1040` `tol_exact`; `Part012:148` `hd : δ = (log(A·L))^(−80)`; `Part012:178`, `:1571`).
  `distance M n = Σ_i |n_i − M|` (`Part007:749`), sobre las celdas `Bool × Fin N`, con `M = A·L/(2N)`.
- La ventana llega a `tilt_window` por `Tilt.Selected` (`Part007:1396–1404`: `|deg G X j − |Pos n|/2| ≤ tol`),
  `Tilt.window` (`Part007:1440`), y `Part014:1605` (`|req … − senders/2| ≤ 3·tol`).
- Restricciones sobre `δ` que leí: (i) `Part012:225` `density : 2/(δ/10000) ≤ ξ·L`; (ii) `Part007:1046`
  `tolerance_width : tol ≤ width L` (cota superior, no molesta); (iii) `Part013:14` `1 + tol ≤ 3·tol`, o sea
  `tol ≥ 1/2`; (iv) `Part003:1280` usa `M·tol ≤ mult·width`.

**Propuesta (ventana nueva). PARCIAL — sólo cotejada contra (i)–(iii), no contra los 17 consumidores.**
Reemplazar `δ = (log K)^{−80}` por `δ_c = exp(−(log K)^c)`, `c ∈ (0,1)` fijo (o `K^{−c}`, `c < 1/2`), y
`tol_c = δ_c·K`. Entonces `tol_c/senders ≤ A·(log L)^{24}·exp(−(log L)^c)` y, por el Lema S, `tilt_window` pide
`log L ≥ C·(log(A/η))^{1/c}`: altura de `L` igual a la de `1/η`, es decir `n ≥ exp₃` si `1/η` es `exp₂`.
- (i) se vuelve `20000·exp((log AL)^c) ≤ ξ·L`: vale desde `L ≥ (1/ξ)^{1+o(1)}`, sin subir altura. PROBADO (aritmética).
- (ii) y (iii): valen para `L` grande sin depender de `η` ni `ξ`. PROBADO (aritmética).
- **No cotejado:** el productor de `distance M n ≤ δ·K` y de `|deg − |X|/2| ≤ tol` (los `Safe`/`good` de
  `Part007` y la construcción `Part035–036` de `Trials`).

## Qué no

- **ABIERTO, y es el riesgo real de la propuesta:** `distance` suma `2N` celdas. Si la prueba toma `N` con
  `2N ≥ δ_c·K` (celdas de tamaño `M ≤ 1/δ_c`), la hipótesis `distance M n ≤ δ_c·K` deja de ser alcanzable por
  redondeo o fluctuación (`Σ|n_i − M| ≳ √(N·K)` para conteos de muestreo), y la ventana estrecha queda vacía.
  No leí cuánto vale `N` frente a `K`. Con `N ≤ K^{1−2c'}` y `c < c'` la cuenta de fluctuación cabe; con
  `N ≥ K/(log K)^{O(1)}` hay obstrucción y el cociente polilogarítmico sería forzado (y con él `exp₄`, Lema O).
- Idem para los grados: `|deg G X j − |X|/2| ≤ tol_c` pide precisión relativa `δ_c` en grados de un grafo
  arbitrario sobre el conjunto elegido; no leí si `Safe` la entrega por concentración (admitiría `K^{−1/2+ε}`) o
  por una hipótesis estructural con pérdida polilogarítmica.
- No se recompiló nada: ninguna fila pasa a «compila».
- Aun con esto, 16 dice que `prior_density` y `pattern_uniform` siguen en `exp₄`: la propuesta sola no baja la lectura global.

## Primer paso que falla o falta

Leer el tamaño de `N` (número de celdas de `Bool × Fin N`) en la instancia que usa `Part012:1571` y el lema que
produce `Selected`; ahí se decide si `δ_c` es alcanzable. Es el primer paso sin cotejar; no encontré uno que falle.

## Siguiente paso concreto

1. `grep -n "Fin N\|card (Bool × Fin" Part012.lean Part035.lean Part036.lean` y fijar `N(L)`.
2. Si `N ≤ K^{1−ε}`: copiar `tol`, `tilt_window`, `Envelope` y `Part012:148–225` con `δ_c` y compilar fuera de
   `~/howe82` (como `Flat03`). Si `N ≥ K/polylog`: escribir la obstrucción (Lema O + redondeo) como REFUTADO.

ESTADO: PARCIAL — toda ventana con `W/senders` polilogarítmico fuerza `exp₄` en `tilt_window` (Lema O, probado); la ventana `δ = exp(−(log K)^c)` bajaría esa llamada a `exp₃` y pasa las tres restricciones leídas, pero falta cotejarla contra el productor (`Trials`/`Selected`, tamaño de `N`) y no se compiló.
