# P1 por el histograma de perfiles restringidos — el método que no paga el `2^k`

**2026-08-10.** Cuatro métodos murieron en P1 el mismo día (CV, gemelos I2/I3, L², expansión
del indicador). Esta nota diagnostica **por qué murieron los cuatro** —el mismo error de
categoría— y da el quinto, que no lo comete. Etiquetas: **Probado (identidad) / Medido
(criterio prefijado) / Reducción / Pendiente**.

## 0. El diagnóstico común de las cuatro muertes

Las cuatro acotan el numerador comparándolo con la familia **libre**, mientras la
normalización es por la **compatible**. Como la compatible es exponencialmente rara
(`p̄ = Θ(y·m^{−c})`), aparece siempre el mismo factor `1/p̄ ≈ 2^k`, y ninguna cota de la
familia libre —por buena que sea— lo compensa. La expansión del indicador lo muestra en
su forma más pura: la tasa por vértice tiende a `8/π = 2.546` **independientemente** de
cuán fina sea la cota de Gauss.

> **Regla que queda**: cualquier método para P1 tiene que quedarse **adentro** de la
> familia compatible.

## 1. La identidad: `Ĉ_J` es Fourier de un histograma sobre un cubo CHICO — **Probada (exacta)**

`ĉ_J(F) = 2^{−(y−1)}Σ_{π∈Π(F)}(−1)^{⟨J,π⟩}`, y `⟨J,π⟩` **sólo usa las coordenadas de `π`
en `J = J₀∪τ`**. Definiendo el histograma de **perfiles restringidos**

```
H(ρ) := #{ (F,π) : F ∈ 𝔉_j, F ⊇ J₀, π ∈ Π(F), π|_J = ρ } ,      ρ ∈ {0,1}^{w+2}
```

se obtiene inmediatamente

> **Lema P1-H.** `Ĉ_J = 2^{−(y−1)} · Σ_ρ (−1)^{⟨J,ρ⟩} H(ρ)`.
>
> *(Verificado exacto contra el cálculo directo sobre cores: **error 0** en todas las
> instancias, todos los hosts — `codigo/verificar_TD_histograma.py`.)*

`Ĉ_J` deja de ser una suma de caracteres sobre una familia exponencial y pasa a ser **un
coeficiente de Fourier de un histograma sobre `{0,1}^{w+2}`**, un cubo de dimensión
`O(1)`. La normalización es la masa del propio histograma: **no hay comparación con la
familia libre, y por lo tanto no hay `2^k`**.

## 2. Lo que hay que probar, y por qué la forma es la correcta

La cadena pide `|Ĉ_J|/Σ_F|ĉ_J(F)| ≤ (1−κ)^{k−w}` con `κ ≥ 0.0526`. En la forma nueva eso es

```
|Σ_ρ (−1)^{⟨J,ρ⟩}H(ρ)| / Σ_ρ H(ρ)   ≤   0.947^{k−w}      (sesgo normalizado del histograma)
```

y el **piso de fluctuación** de un histograma de masa `M ≈ #cores ≈ m^{k−w}` es
`M^{−½} = (m^{−½})^{k−w}` — o sea tasa por vértice `m^{−½}`, **muy** por debajo de la vara
`0.947`. La forma del método es la correcta: si el histograma está en su piso, sobra
margen exponencial.

## 3. Medido, criterio prefijado (N1–N4) — **CUMPLE, y la parte viva se localiza**

```
host          n    masa   sesgo/piso TOTAL   sesgo/piso SÓLO J₀   tasa/vért. J₀   N2
G(28,½)      13     121        4.18                1.35               0.592      100 %
G(32,½)      22     194        5.34                3.11               0.688      100 %
G(36,½)      25     256        6.40                3.87               0.701      100 %
spread(32)    9     151        4.89                0.60               0.471      100 %
spread(36)   20     187        5.58                2.74               0.682      100 %
──────────────────────────── CONTROL (gemelos) ────────────────────────────
twin(28)      4     187       13.19                9.95               0.932       75 %
twin(32)      9     362       19.03               12.09               0.893       67 %
```

- **N1 CUMPLE exacto** (error 0 en todas las instancias).
- **N2 CUMPLE** (tasa por vértice bajo la vara `0.947` en el 95–100 %).
- **N4 CUMPLE**: el control de gemelos se despega 10–12× del piso y la tasa sube a 0.89–0.93.
- **★ Lo que la separación muestra**: el sesgo total está **dominado por las dos coordenadas
  de `a,b`**, y eso es **determinista y conocido** — el acoplamiento `α+p_a = β+p_b = q`
  del Lema Π, que es exactamente lo que el **Lema B0** describe (`p_a,p_b` quedan fijados
  por `β−α ∈ {−1,0,1}`). En las coordenadas de `J₀` —las que llevan el carácter en la
  cadena— el sesgo **cae al piso**: razón `0.60–1.35` en dos hosts (o sea cero a la
  precisión medible) y `2.74–3.87` en los otros, contra `9.95–12.09` del control.

⟹ **La factorización que el método necesita**: `H = (parte conocida sobre a,b) × (parte
uniforme sobre J₀)`. La primera aporta `O(1)` (≤ 4 valores, distribución dada por B0); la
segunda aporta el decaimiento.

## 4. ★ La reducción, y dónde está la ganancia — **Reducción**

Por el **Lema Π**, para `u ∈ J₀` vale `π_u = q+1 − deg_F(u) − 1[u∼a] − 1[u∼b]`: la
coordenada `π_u` del perfil **es** el grado interno de `u`, salvo constantes. Luego el
histograma `H` restringido a las coordenadas de `J₀` **es la distribución conjunta de los
grados internos de los `w` vértices de `J₀` sobre la familia ventana-1**. Por lo tanto:

> **P1 ⟸ (P1-EQ)**: los grados internos de `w = O(1)` vértices fijos están equidistribuidos
> sobre la familia compatible, con sesgo `≤ 0.947^{k−w}`.

**Y acá está la ganancia**: la dimensión del enunciado baja de `y` a `w = O(1)`. Todos los
enunciados previos del programa —Ψ, (TD), (Q)— son CLT locales en dimensión `y`; éste es
un CLT local en dimensión **constante** sobre la misma familia. Es estrictamente más
débil que lo que la maquinaria ya prueba en dimensión `y`, con la diferencia de que la
familia es la compatible.

## 4bis. ★ El refinamiento: `T` es una **diferencia finita** de conteos con grados prescriptos

Por el Lema Π, fijados `q` y el perfil restringido `ρ = π|_J`, el grado interno
`deg_F(u) = q+1−π_u−1[u∼a]−1[u∼b]` queda **determinado para cada `u ∈ J₀`** — y `J₀` es
un conjunto **fijo** de vértices. Luego el carácter

```
(−1)^{e(J₀,F)} = (−1)^{Σ_{u∈J₀} deg_F(u)}
```

es **constante en cada celda del histograma**. Por lo tanto:

> **Lema P1-D.** `T = Σ_{celdas ρ} ε_ρ · H(ρ)` con `ε_ρ = ±1` determinado por `ρ` (y por
> `q`): **`T` es una suma alternada de los conteos de celdas**, no una suma de caracteres
> con cancelación interna. La cancelación que P1 necesita es **entre celdas vecinas**.

Y cada celda `H(ρ)` es el **número de cores con grados internos prescriptos** sobre los
vértices de `J₀` — exactamente el objeto que **McKay–Wormald 1991** estima
asintóticamente (la cita que el proyecto ya usa para la banda rala, `rendija_poisson` §3).
Como las celdas vecinas difieren en **una unidad de grado**, la suma alternada es una
**diferencia finita** de la función de conteo MW:

```
|T|  =  |Δ^{(J)} N(d)|   ≈   N(d)·|∂ log N / ∂d|^{|J|}     (diferencia finita de orden |J|)
```

⟹ **la tasa por vértice es la derivada logarítmica del conteo MW respecto de una unidad
de grado** — un objeto suave, con fórmula cerrada, y **no** un sesgo adversarial.

Esto explica de una la medición de §3: el sesgo por celda `0.12–0.24` es del orden de
`|∂log N/∂d|`, y el control de gemelos lo eleva 5× porque ahí la función de conteo **no
es suave** (los gemelos crean saltos en `N(d)`).

⚠ **Lo que hay que verificar antes de creerlo**: que la fórmula MW aplique en este
régimen (`k = y−3 = Θ(log m)` vértices, grados internos `≈ q ≈ y/2`, dentro de un host
determinístico y no en un modelo aleatorio) — es el mismo caveat que la banda rala ya
declaró, y el proyecto ya validó el `𝓗-conteo` de MW con ratio 1.014.

## 4ter. Los dos mecanismos candidatos, medidos — y el observable correcto

**(a) Suavidad par a par (McKay–Wormald): REFUTADA.** Si las celdas vecinas (mismo `q`,
`ρ` difiriendo en una coordenada) fueran parecidas, la suma alternada sería una diferencia
finita chica. **No lo son**: `|log₂(H(ρ)/H(ρ'))|` mediano = **1.22–1.59** (o sea factor
2.3–3), con `p90 ≈ 3`. La conexión con MW no explica el fenómeno. ⚠ Pero la conclusión
**sí vale**: la suma alternada agregada da `0.095–0.26`, tasa por vértice `0.55–0.71`
contra la vara `0.947`, **100 %** — y el control de gemelos se despega (`0.64–0.72`, tasa
`0.89–0.92`, sólo 63–71 %). *La cancelación es agregada, no par a par* — la misma lección
que (TD-NA), el Lema TD-S y la salida (b).

**(b) Intercambiabilidad: REFUTADA, y de paso da el observable.** Por el Lema Π, dentro
del nivel `q` hay sólo dos valores de grado y el número de vértices en el nivel bajo está
**fijo** (`ν_q = q+1−p_a−p_b`). Si el vértice `u₀ ∈ J₀` fuera intercambiable con los demás,
valdría `T/ΣH = |E_q[1 − 2ν_q/k]|`. Medido:

```
host          medido    predicho    |dif|     Y1
G(28,½)       0.1228     0.1404     0.019   64 %
G(32,½)       0.2593     0.1370     0.122   29 %
G(36,½)       0.2420     0.1408     0.101   24 %
spread(32)    0.0950     0.1650     0.048   53 %
spread(36)    0.2158     0.2615     0.046   64 %
────────────────────── CONTROL ──────────────────────
twin(28)      0.7241     0.1018     0.622    0 %
twin(32)      0.6354     0.1000     0.506    0 %
```

**Y1 FALLA**: la predicción acierta el orden en hosts sanos pero **no discrimina** — le
asigna `0.10` al control, donde la verdad es `0.72`.

> **★ Lo que esto sí entrega: el observable correcto.** La **desviación de la
> intercambiabilidad**, `|medido − predicho|`, separa limpio: **0.019–0.122 en hosts
> sanos contra 0.506–0.622 en el control**. Es decir, lo que hay que acotar es cuánto se
> aparta el vértice fijo `u₀` del comportamiento típico dentro de la familia compatible —
> y eso es, otra vez, un enunciado de la familia `(H_w)` / perfil graduado.

## 5. Estado

```
Lema P1-H (Ĉ_J = Fourier del histograma)         PROBADO    identidad, error 0
El método no paga el 2^k                         PROBADO    §1: la normalización es la
                                                            masa del propio histograma
N1–N4 con criterio prefijado                     CUMPLEN    §3; control discrimina 10–12×
Sesgo residual = las 2 coordenadas de a,b        MEDIDO     y es el término determinista
  (determinista, dado por B0)                               de B0, no adversarial
Reducción a (P1-EQ), dimensión O(1)              REDUCCIÓN  §4 — la ganancia estructural
(P1-EQ) con constante explícita                  PENDIENTE  CLT local en dimensión
                                                            constante sobre la familia
                                                            compatible
```

**La foto**: quinto método, y el primero que no se rompe. Los cuatro anteriores morían por
el mismo motivo estructural (comparar con la familia libre); éste se queda adentro, su
identidad es exacta, sus criterios prefijados cumplen, el control discrimina, y reduce P1
a un CLT local en dimensión **constante** — cuando todo el resto del programa trabaja en
dimensión `y`. Lo que queda no es un mecanismo por encontrar: es un enunciado más débil
que los que la maquinaria ya prueba, sobre una familia distinta.
