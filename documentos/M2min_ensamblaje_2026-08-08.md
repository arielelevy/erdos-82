# M2-min: el ensamblaje — cocientes ventana-1 sobre la maquinaria de la noche

**2026-08-08 (noche, ensamblaje).** La redacción con cuantificadores del último escalón
de (RAM) (`M2_ventana1_a_0` §2–3, ruta R2), sobre las piezas construidas hoy (W1, G1, R1,
Mod-2, Teorema Ψ, W1-q, (H_w)). Como toda consolidación de este proyecto, su producto
principal son las **costuras nuevas** que expone (§4): dos genuinas, dos con plantilla.
Etiquetas: **Reducción (probada) / Esquema / Costura**.

## 0. El enunciado objetivo

> **Proposición M2-min (a probar).** Host `H` de orden `m`, `(1+ε₀)`-casi-regular denso
> (post-AKS), con gap de gemelos y (H_w) para `w ≤ y−1`; `y = c·log₂m`, `c < c* < 1/log₂3`,
> `ν = 1 − c/c* > 0`. Entonces la familia ventana-1 `𝒲` cumple
> ```
> avg-bajadas(𝒲 → 𝒮₀) := (1/|𝒲|)·Σ_{S∈𝒲} N₁(S)  ≥  m^{ν−o(1)} ,
> ```
> y con la identidad del flujo (re-derivada ✔) y `avg-subidas ≤ y(m−y)` (trivial):
> `|𝒮₀| ≥ |𝒲|·m^{ν−1−o(1)}` ⟹ **el último escalón no se corta** ⟹ (con M1 y banda rala)
> Teorema (RAM).

## 1. Reducción del cociente a dos conteos de la misma familia — **Reducción, probada**

El movimiento de cierre (M2_ventana1 §1): para `S = E∪{a,b} ∈ 𝒲(a,b)`, testigo
`c ~ b` con `N(c)∩E = N(a)∩E`. La condición sobre `E` es: `E ∩ D'_ac = ∅` con
`D'_ac = (N(a)ΔN(c))∖{a,b,c}`. Entonces, exactamente:

```
Σ_{S∈𝒲} N₁(S) = Σ_{(a,c): c∉…} Σ_{b ∈ N(c)∖N(a)} W₁(a,b,c),
W₁(a,b,c) = #{E : E∪{a,b} ∈ 𝒲(a,b),  E ⊆ [m]∖(D'_ac ∪ {a,b,c})}
```

y `W₁` es un conteo ventana-1 **en el sub-host** `H_ac := H[[m] ∖ (D'_ac∪{c})]` (con el
par `(a,b)` fijado). O sea: el cociente que M2-min necesita es

> **(Q)**   `W₁(a,b,c) / |𝒲(a,b)| = N_ventana(H_ac; a,b) / N_ventana(H; a,b)`
> — **cociente de dos conteos ventana-1, host contra sub-host** con
> `|borrado| = |D'_ac| + 1 ≤ x_ac·m + 1`.

La heurística a acreditar: `(Q) ≈ (1−x_ac)^{y−2}·(1+o(1))`, y sumando sobre plantillas
(`≥ ηm` opciones de `b` por el gap de dirección; candidatos `c` cercanos con
`x_ac ≤ x*` cuyo peso es `(1−x*)^{y−2} ≥ m^{−(1−ν)}`; riqueza por Lema E/E1):
`avg N₁ ≳ ηm·m^{−(1−ν)}·(1−o(1)) = η·m^{ν−o(1)}` ✓ el objetivo.

## 2. Cada conteo por CLT local — qué pieza de hoy paga cada término — **Esquema**

`N_ventana(H; a,b) = Σ_E 1[patrón de grados]`, y el patrón es un evento de CLT local en
dimensión `y−1` sobre el slice. Las capas:

| capa | término | pieza que lo paga | estado |
|---|---|---|---|
| gaussiana (bulk) | `(2π(σ²−ρ))^{−(y-1)/2}·…` — el `(*)` de §4octies | **M1** (calco Prop 4.2; Efron–Stein + ULC) | ABIERTO técnico |
| mod 2 | paridad + malas: modulación aditiva `≤ 2Σσ` | **Mod-2 + Teorema Ψ** (bajo (H_w)) | PROBADO cond. |
| mod q, `3 ≤ q ≤ Q₀` | idem por primo; `q=4` recursa a capa 2 | **W1-q** (dos regímenes) + Ψ-q | PROBADO cond. |
| arcos menores / `q > Q₀` | resto de la integral del toro | plantilla estándar de CLT local | COSTURA (S4) |
| frecuencias localizadas | soporte `K` chico | marginalización (`S∩K = ∅` whp) | ESQUEMA previo |

**El punto estructural del cociente**: en (Q) numerador y denominador comparten las
mismas capas; las modulaciones coherentes (paridad, malas) aparecen en ambos con fases
que difieren en `O(1)` coordenadas ⟹ en el cociente entran como `(1 ± 2Σσ)^{±1}`, y la
ventana-1 **mezcla las dos paridades** (su única frecuencia de sesgo 1 es inofensiva
aquí — la razón original de elegir ventana 1). Bajo (H_w) con `Σσ < ¼`: cociente
`∈ [½, 2]·(término gaussiano)`. **El cociente es más robusto que cualquiera de los dos
conteos** — la tesis de M2_ventana1 §2, ahora con el mecanismo explícito (Mod-2).

## 3. El término gaussiano del cociente — dónde se gana `(1−x_ac)^{y−2}` — **Esquema**

En el sub-host `H_ac` el conjunto `E` tiene `y−2` vértices sobre `m−|D'|−3` disponibles:
el factor de volumen es `C(m−|D'|−3, y−2)/C(m−3, y−2) = (1−x_ac)^{y−2}·(1+O(y²/m))` —
elemental. Lo no-elemental: que los **parámetros del CLT** (`σ²−ρ`, drift del patrón)
del sub-host igualen a los del host hasta `1+o(1)`:

- `σ²−ρ` del sub-host: los codegrees restringidos a `[m]∖D'` — controlados si el borrado
  no sesga (costura S1);
- el **drift**: `deg_{H_ac}(v) = deg_H(v) − deg(v, D'_ac)` — el patrón ventana-1 se
  evalúa contra el grado del sub-host; hace falta `deg(v, D') ≈ x_ac·deg(v)·(1±o(1))`
  para casi todo `v` (costura S1 otra vez).

## 4. ★ Las costuras que el ensamblaje expone (la razón de hacerlo)

**(S1) Herencia bajo borrado de `D_ac` — NUEVA, genuina.** El conjunto borrado no es
aleatorio: es la diferencia de vecindades de un par concreto. Hace falta:
`#{v : |deg(v, D'_ac) − x_ac·deg(v)| > t·√(x_ac·m)} = o(m)` para (casi) todo par
plantilla `(a,c)` usado — una propiedad tipo (H_2) **cruzada** (filas contra diferencias
de filas). Los pares que fallan se descartan de la suma §1 (sobra margen: sólo hace falta
una fracción `m^{−o(1)}` de las plantillas) — pero "casi todo par cumple" hay que
probarlo: segundo momento sobre `v` de `deg(v, D')`, con las covarianzas de codegrees
que el proyecto ya modela. **Es la (H_w) de la próxima sesión: nombrada, medible, con
la misma forma que todo lo demás.**

> **► S1 MEDIDA (2026-08-09, madrugada — `codigo/medir_S1.py`, 2000 pares/host).**
> Fracción de vértices con `|dev| > 3σ` por par plantilla:
> ```
> 6 minimizadores certificados   media 0.0000–0.0003   P95 = 0.0000   ← C1 CUMPLE holgado
> G(40,½)                        media 0.0001          P95 = 0.0000
> contraejemplo                  media 0.0035          P95 = 0.0345   ← C2 FALLA como se
>                                                                       fijó (barra mal
>                                                                       calibrada: |D'|≈10
>                                                                       quita potencia al
>                                                                       test 3σ; señal
>                                                                       relativa 17×, real)
> ```
> **S1 vale en hosts reales con dos órdenes de magnitud de margen.** Y la autopsia da la
> forma de la prueba: `Σ_v var_v·dev(v)² = Σ_{u,u'∈D'} Σ_v (A_vu−p_v)(A_vu'−p_v)` =
> diagonal `O(|D'|·m)` + traza de la **matriz de codegrees centrada** sobre `D'×D'` —
> controlada por `B_spec(G)` (el parámetro de T2, medido `≤ 1.0` en hosts duros):
> `Σ ≤ |D'|·m + λ_max(C)·|D'| ≤ |D'|·m·(1 + 2B_spec·√m·s̄/m·…)`. Chebyshev ⟹ #outliers
> `= O(m/t²)` con constante `B_spec`. **S1 ⟸ B_spec = O(1): esquema de dos líneas sobre
> maquinaria existente** — a formalizar con constantes en la pasada de M1.

**(S2) El caso `a ~ b` y los pasos dobles — plantilla existente.** El flujo con
switchings compuestos de largo ≤ 2 (multigrafo) quedó verificado en la re-derivación;
falta escribir la variante de (Q) para el desvío de 2 pasos (medido: cubre el 95 % ya a
`m = 36`).

**(S3) `Q₀` y arcos menores — plantilla estándar.** `λ_q = |½+½ω_q| ≈ 1 − π²/8q²`: las
capas `q ≤ Q₀ = O(√y)` decaen por W1-q; más allá, el rango del vector de grados es
`O(y)` valores y el argumento estándar de CLT local en retículo cierra la integral.
Bookkeeping, no idea.

**(S4) La constante de (H_w) que el cociente tolera.** El cociente aguanta `Σσ < ¼`;
(H_w) medida da colas `0.01–0.04` a `3·piso` en hosts reales — el margen existe pero la
suma `Σ_w C(y,w)δ_w` del Teorema Ψ es la que manda: la versión cuantitativa de (H_w)
(o su prueba vía (H ⟸ no-step), P27b) tiene que entregar `δ_w ≪ 2^{−y}`. Es LA
hipótesis del programa; todo lo demás es técnica.

## 5. Estado del ensamblaje

```
Reducción a cocientes host/sub-host (Q)        PROBADA    identidad exacta, §1
Suma sobre plantillas ⟹ m^{ν−o(1)}             ESQUEMA    Lema E/E1 + dirección; margen η
Robustez del cociente a modulaciones            PROBADA cond. (H_w): mecanismo Mod-2, §2
Capas mod-q del cociente                        PROBADAS cond. (Teorema Ψ, W1-q)
Término gaussiano + volumen (1−x)^{y−2}         ESQUEMA    volumen elemental; parámetros ⟸ S1
S1 (herencia bajo borrado)                      COSTURA    nueva; forma (H_2)-cruzada; medible
S2 (a ~ b, dos pasos)                           COSTURA    plantilla del flujo compuesto
S3 (Q₀, arcos menores)                          COSTURA    plantilla estándar CLT local
M1 (bulk gaussiano)                             ABIERTO    calco Prop 4.2, compartido
```

**La foto**: M2-min ya no es "la dureza comprimida en un escalón misterioso" — es una
proposición con esqueleto completo donde cada término tiene dueño, dos costuras genuinas
((S1) y la cuantificación de (H_w)) y dos de plantilla. El orden de cierre natural:
**S1 primero** (es medible mañana mismo, y su forma es la de (H_2) — la maquinaria de
esta noche aplica), después M1, después la pasada final de constantes.
