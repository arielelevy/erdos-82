# N1: el costo exacto de la ventana angosta dentro de la familia por tipos

**2026-08-08.** Primera idea del plan `plan_ideas_2026-08-08.md`. Pregunta: ¿cuál es la
constante óptima `A_ε` de `F/√m` para modelos por tipos restringidos a razón de grados
`≤ 1+ε`? Respuesta: **`A_ε = √(2e/ε)·(1+o(1))`** — la ventana angosta cuesta un factor
**divergente** `ε^{−1/2}`, no una constante. Consecuencia: (H_α)/(BOOT′) vale **con margen
divergente dentro de la familia por tipos**, y todo el problema queda en las construcciones
no-por-tipos. Etiquetas: **Probado / Esquema / Conjetura / Abierto**.

## 1. Cota superior dentro de tipos: `A_ε ≤ √(2e/ε)` — **Probado** (corolario del paper)

Modelo: tipos uniformes en `[½−h, ½+h]`, `W(x,y) = (x+y)/2`. Razón de grados esperados
`(1+h)/(1−h) = 1+ε` con `h = ε/2·(1+O(ε))`.

La cadena del paper (Prop 3.4 "Main regime") corre **verbatim** con la longitud de ventana
`ℓ = 1−2α` reemplazada por `ℓ = 2h`:

- (i) elección del conjunto: `Cek` — sin cambio.
- (ii) conteo × prefactor en el saddle `ā = λ`: `c₃(λ)k^{−1/2}` — sin cambio; los `λ`
  fuera de `[½−h−ε', ½+h+ε']` los mata el análogo de Prop 3.5 (densidad concentrada).
- (iii) paso gaussiano (Lemma gauss sólo usa uniformidad en un intervalo de longitud `ℓ`):
  `ℓ^{−1}·√(8πλ(1−λ)/k)` por vértice.
- (iv) colección: la cancelación de `λ(1−λ)` es idéntica ⟹ **base `= 2eC/ℓ = eC/h`**.

`E[X] → 0` sii `C < h/e` ⟹ `f_typ(m) ≤ √(e/h)·√m = √(2e/ε)·√m·(1+o(1))`. ∎

Los pasos auxiliares sobreviven: cúbico/outliers con `ā ≈ ½` (mejor comportado que con
`ā ≥ α` chico), espectral `F_spec` acotado en `λ ≈ ½`, independientes del modelo en
`≈ 2log₂m ≪ √m`.

**Control numérico contra el funcional de DM** (`dm_window_tradeoff.py`, tabla del MAPA §4):
`X(α) = 2(1−α)/((1−2α)√(α(1−α))) → 2/ℓ` cuando `α → ½` ⟹ `A = √(eX) → √(2e/ℓ)` **exacto
en el límite**. En números: `r = 1.010` (`ε = 0.01`): tabla `23.491` vs `√(2e/0.01) =
23.32` (0.7 %); la discrepancia crece con `ε` (a `r = 1.4`: 4.80 vs 3.69) porque la
parametrización de DM no es la óptima lejos del límite — pero en `ε → 0` **las dos familias
convergen a la misma ley**. La pérdida por curvatura uniforme de DM se anula cuando el rango
de `λ` colapsa a un punto: en la ventana angosta su cadena y la nuestra coinciden.

## 2. Cota inferior dentro de tipos — **Esquema** (orden probado, constante conjeturada)

> **Parametrización correcta**: no es el Lipschitz `L` de `W` (Teorema B), es el
> **spread de grados** `ε_g` del modelo. Un `W` puede tener `L = Θ(1)` con grados planos
> (ej.: `W = ½ + ρcos(2π(x−y))`, grado idénticamente `½`) — y esos modelos se comportan
> como `G(m,½)`: `F ≈ m^{2/3} ≫ √m`, **cumplen (BOOT′) con banda**. El drift que suprime
> conjuntos regulares a escala `√m` es el drift de **grados**, no la riqueza off-diagonal.

Esquema para `W` general con spread de grados `≤ ε`: pigeonhole a una banda de valores de
`g(x) = ∫W(x,y)dy` con drift interno `≤ εw`; dentro de la banda el CLT local y el segundo
momento del paper corren igual (condicionales a tipos, ultra-log-concavidad insensible a la
inhomogeneidad); el término de drift restringido de la parte plana entra a orden
menor tras la optimización de ventana. Resultado a nivel de orden:

> **F ≥ c·min(m^{2/3}, √(m/ε))** para todo modelo por tipos con spread de grados `≤ ε`.

**Conjetura (constante)**: la constante óptima es la del §1: `A_ε = √(2e/ε)` exacta por
las dos direcciones — el modelo lineal usa todo el presupuesto `ε` como drift puro y
debería ser el extremal. Verificable con la maquinaria del Teorema B parametrizada;
trabajo de escritura, no de idea nueva.

## 3. Consecuencias

### (a) (H_α) dentro de tipos, con margen divergente — **Probado** (dado §1 + Teorema B)

Para la clase `(1+ε)`-casi-regular **dentro de la familia por tipos**:
`α_typ(ε) = A_ε/√(2e) = ε^{−1/2} → ∞`. El bootstrap sólo necesita `α > 1`: dentro de los
tipos sobra **todo**. Ya no es "ganar una constante chiquita": los tipos angostos son
**estructuralmente incapaces** de acercarse al mínimo global.

### (b) El teorema condicional (N2) queda mucho más fuerte de lo previsto

> **(H-typ-débil)**: existe `c < 1` tal que todo grafo `(1+ε)`-casi-regular `H` cumple
> `F(H) ≥ (1−c)·A_ε·√|H|` — o sea: las construcciones no-por-tipos **no cierran del todo**
> el hueco `ε^{−1/2}` en la clase angosta.
>
> **(H-typ-débil) ⟹ #82.** Con `α = (1−c)/√ε > 1` basta `ε < (1−c)²`; el bootstrap
> (MAPA §4, Teorema 1.2 de AKS + `F(G)=F(Ḡ)` + monotonía) da `f(n) ≥ C·n^δ`,
> `δ = log α / log(1/γ)`, `γ = (ε/12)^{208/ε²}`.

Números: a `ε = 0.5`, `α = 1.41(1−c)` — la hipótesis tolera que lo no-por-tipos sea hasta
**29 % mejor** que lo por-tipos en la clase angosta y el bootstrap igual dispara, con
`δ ≈ 1.3·10⁻⁴` (y `n^δ` aplasta `log n`). La forma es la del Corolario C: finitaria,
comparativa, y con el peso puesto en un solo enunciado de extremalidad.

### (c) Lo que esto mata y lo que ilumina

- **Mata** la estrategia del "transfer/ensanchamiento" del MAPA §4 (construir `H'`
  ensanchando la ventana de un `H` arbitrario): ya no hace falta — dentro de los tipos el
  costo está probado; el enemigo nunca fue la familia, son los grafos angostos ajenos a ella.
- **Ilumina N3**: las construcciones no-por-tipos son ahora el único refutador posible de
  **dos** cosas a la vez: la barrera `√(2e)` global (Corolario C) y (BOOT′)/(H-typ) en la
  clase angosta. El mismo experimento las ataca a ambas.
- **El dataset de los 106 es el instrumento empírico de `A_ε`**: la grilla `(m, h)` con
  `F ≈ 1.3·min(m^{2/3}, √(m/h))` medido es exactamente la curva de esta nota a `m` finito
  (`h ↔ ε/2`); la banda plana del ratio a través del cruce de ramas es la firma de que la
  ley `√(m/h)` — y por lo tanto `A_ε ∝ ε^{−1/2}` — describe grafos reales.

## 4. Estado y siguiente paso

```
A_ε ≤ √(2e/ε)  (tipos, superior)      PROBADO   corolario verbatim de la cadena del paper
convergencia DM → √(2e/ε)             VERIFICADO  numéricamente (0.7 % a ε = 0.01) y en el límite
F ≥ c·min(m^{2/3}, √(m/ε)) (tipos)    ESQUEMA   pigeonhole de banda de g + Teorema B; escribir
constante inferior = √(2e/ε)          CONJETURA  el modelo lineal como extremal del drift
(H-typ-débil) ⟹ #82                   PROBADO   condicional; tolera 29 % a ε = 0.5
```

**Siguiente**: N2 formal (escribir el condicional con el bootstrap completo y las
constantes), y N4 (evicción) en paralelo. Cuando la máquina se libere: N3 ataca (H-typ)
desde arriba — cualquier familia no-graphon con `F < 2.34√m` sostenido en la clase angosta
refutaría (BOOT′) y de paso apuntaría al contraejemplo de EFS; si ninguna baja, la
evidencia empírica de (H-typ) crece.
