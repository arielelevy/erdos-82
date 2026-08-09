# La rendija Poisson: vacuidad finita, una falla que paga, y el marco correcto (𝓗-conteo)

**2026-08-09 (tarde).** Continúa `banda_rala_2026-08-09.md` §3. Tres resultados: la
rendija es **microscópica a toda escala concebible** (aritmética); el marco
"CLT-Poisson por coordenada" que la nota de la mañana proponía está **REFUTADO por
medición prefijada** (CR2 falla 8.8×, autopsia limpia); y el marco correcto es el
**conteo de patrones regulares `|𝓗(y,r)|`** — el territorio de McKay–Wormald 1991, la
misma cita que el paper ya usa — validado fresco (CR2′: ratio 1.014). Etiquetas:
**Probado / Medido / Refutado / Esquema**. Código: `medir_rendija.py` (v1, la falla),
`medir_rendija_v2.py` (el marco correcto, criterio prefijado antes de la corrida).

## 1. La rendija es un filo — **Probado (aritmética)**

La rendija `m/y < d < m·ln y/(2y)` tiene ancho multiplicativo `(ln y)/2`:

- **Existe recién en `y ≥ 8`** (`ln y > 2`): en la ventana de (RAM) eso es
  `m ≥ 2^{8/c} ≈ 6.700` (a `c = 0.63`) hasta `m = 65.536` (a `c = ½`).
- En `y = 8` el ancho es **4 %** (`ln 8/2 = 1.04`). Ancho 1.5 pide `y ≥ 20`
  (`m ≈ 2^{32}`); ancho 2 pide `y ≈ 55` (`m ≈ 2^{87}`).

⟹ Ninguna medición del proyecto la vio ni la va a ver; es una costura 100 % asintótica.
Hay que cubrirla para el teorema (el enunciado es asintótico y el ancho → ∞, despacio),
pero su prioridad práctica es la mínima de la cuatricotomía.

## 2. El marco de la mañana, refutado con criterio prefijado — **Refutado + Medido**

Validación en `G(4096, 0.1457)` (`y = 8`, `λ = 1.02`, la escala de la rendija;
`c = 0.667`, apenas sobre la ventana — test de marco, no de teorema), 300.000 muestras:

```
CR1 (átomo por coordenada, TV vs Bin(y−1,p) ≤ 0.02):   CUMPLE   TV = 0.0004
CR2 (producto por coordenada × paridad, ratio ∈ [⅓,3]): FALLA    ratio = 8.816
```

**Autopsia (dos líneas).** A `λ ≈ 1`, `P(Φ=0)` está dominado por `S` independiente:
`(1−p)^{C(y,2)}` — **28 indicadores de par compartidos**. El modelo
producto-por-coordenada cuenta `y(y−1) = 56` medios-lados como independientes: para
`r = 0` es exactamente el **cuadrado** de la probabilidad verdadera (error 81×). La
dependencia por pares compartidos — que en el caso denso es la covarianza `ρ` del
determinante `(*)` — a `λ = O(1)` **es todo el fenómeno**, no una corrección.

## 3. ★ El marco correcto: conteo de patrones `|𝓗(y,r)|` — **Medido clavado + Esquema**

Para host `G(m,p)`, `G[S] ~ G(y,p)` exacto, y

```
P(Φ = 0) = Σ_r |𝓗(y,r)| · p^{yr/2} (1−p)^{C(y,2)−yr/2}
```

(`|𝓗(8,r)| = 1, 105, 3507, 19355, …` simétrico por complemento; **sin** factor de
paridad — la duplicación ×2 era un artefacto del modelo marginal, el conteo por patrón
ya es exacto). **Validado con criterio prefijado y semilla fresca (CR2′)**: ratio
medido/predicho = **1.014** ∈ [0.8, 1.25] ✓ (a mano: `0.01212 (r=0) + 0.00108 (r=1) +
0.00003 (r=2) = 0.01323` vs `0.01342` medido en v1, `0.01346` en v2).

**La reparametrización que esto dicta (Esquema).** En la rendija, `r = λ = O(ln y)`:

1. La **entropía** del conteo la da `|𝓗(y,r)|` — asintótica **CITADA**:
   McKay–Wormald 1991 cubre `r = o(√y)`, y `O(ln y) ≪ √y` con margen enorme. Es la
   misma primera fila de la tabla de citas del paper (Lemma 2.1 de DM).
2. Para **host determinístico**, las probabilidades de patrón dejan de ser
   `p^{e}(1−p)^{…}` exactas y pasan a ser pesos de ventana con correcciones — el
   **mismo kernel (Q)/S1** del ensamblaje, con `S1` uniforme en régimen ralo (el Lema
   S1 es dimension-free: `λ_S1 = ‖A−p𝟙ᵀ‖² = Θ(d)` y `κ₀ ≈ d/m` dan la misma cota
   `m/t²` que en denso).
3. **Bonus**: `MW 1991` cubre hasta `r = o(√y)`, o sea `d = o(m/√y·…)` — el 𝓗-conteo
   no sólo tapa la rendija: **absorbe el tramo bajo de la banda CLT-rala** con la misma
   cuenta, y Liebenau–Wormald toma el relevo arriba — la misma unión de tres citas que
   el paper ya verificó por rangos. La cuatricotomía tiende a volver a tricotomía, con
   la banda rala entera parametrizada por conteo de patrones.

## 4. Cuatricotomía, actualizada

```
d ≤ m/y                     INDEPENDENCIA (Turán)          PROBADO
m/y < d < m·ln y/(2y)       RENDIJA (filo, vacía si y ≤ 7) marco 𝓗-conteo VALIDADO (CR2′);
                                                           reduce a citas MW + kernel (Q)
m·ln y/(2y) ≤ d < η₁m       CLT-RALO                       PROBADO el umbral; tramo bajo
                                                           absorbible por 𝓗-conteo (§3.3)
η₁m ≤ d ≤ m/2               DENSO BALANCEADO               el caso principal (M2-min)
```

**Lectura.** El patrón del proyecto una vez más: el criterio prefijado falló, y la
autopsia valió más que el plan — el "CLT-Poisson por escribir" de la mañana no existe
como pieza: en su lugar hay una cita de 1991 más el kernel de siempre. Ninguna pieza
nueva; una costura menos.
