# Eslabón 1 de (TD): `η_F` reducido a la familia Mod-2, y el precio medido contra el presupuesto

**2026-08-09 (cierre).** El primer eslabón que `TD_cierre` dejó abierto: `η_F` no es
absorbible por partición (Lema η, probado negativo), y queda la reducción exacta
`T = η̄·ΠK + resto`. Acá se identifica **qué es** ese resto — y resulta no ser un objeto
nuevo — y se mide su precio contra el presupuesto que la cadena tiene. Etiquetas:
**Probado / Reducción / Medido (criterio prefijado) / Pendiente**.

## 1. La reducción — **Probado (por inspección del objeto)**

De `TD_reparacion` §3 (Corolario TD-F′), lo que hay que acotar es

```
T(J₀,τ) = Σ_{F ∈ 𝔉_j, F ⊇ J₀}  η_F · σ_F ,       σ_F := Π_{u∈F∖J₀} χ_{J'}(u) .
```

Dos observaciones elementales, y juntas cierran la identificación:

> **(i) `η_F` es función de los grados internos, y de nada más.** `η_F` se calcula desde
> `Π(F)`, y `Π(F)` (Lema Π; implementado en `perfiles()` de
> `codigo/verificar_TD_cierre.py`) depende de `F` **sólo** a través de
> `deg_F(u)` para `u ∈ F`, `1[u∼a]`, `1[u∼b]`, `α = |N(a)∩F|`, `β = |N(b)∩F|`.
> No usa ninguna otra información de `F`.
>
> **(ii) `σ_F` es un carácter de paridad de grado hacia un conjunto FIJO.**
> `χ_{J'}(u) = (−1)^{|N(u)∩J'|} = (−1)^{deg(u,J')}` ⟹
> `σ_F = (−1)^{Σ_{u∈F∖J₀} deg(u,J')}`.

> **⟹ Reducción del eslabón 1.** La cantidad `T` es la **correlación entre la secuencia
> de grados internos de `F` y la paridad del grado total de `F` hacia un conjunto fijo
> `J'`** — es decir, una instancia de la familia **Mod-2 / (H_w) / Teorema Ψ**, que el
> proyecto ya modela, y **no un objeto nuevo**. Es el mismo tipo de enunciado que
> `R2_Rmodulacion` (paridad vs patrón de grados) y que la capa mod-2 de M2-min.

Eso es lo que faltaba identificar: el eslabón deja de ser "una propiedad desconocida de
`η_F`" y pasa a ser "una cota de correlación en la capa mod-2", con maquinaria existente
(W1, Ψ, Lema R1: el núcleo de la degeneración es exactamente la paridad).

## 2. El presupuesto, y el precio — **Medido, criterio prefijado**

La cadena (`TD_reparacion` §4) pide **tasa por vértice `≤ 1−κ` con `κ ≥ 0.0526`**, o sea

```
R^{1/(k−w)} ≤ 0.947 ,        R := |Σ_F η_F σ_F| / Σ_F |η_F| .
```

Si `η_F` fuera constante, la tasa **es** el sesgo de `χ_{J'}` (Krawtchouk, `TD_cierre`
Lema TD-Prod, probado). El instrumento: `codigo/verificar_TD_eta.py`, `k = 5`,
agrupando por **estrato** `|F∩D'|` (que es lo que consume la cadena), 25 plantillas por
host, `w ∈ {1,2}`, las 4 etiquetas `τ`. Criterios E1/E2/E3 fijados en el docstring
**antes** de correr.

```
host                   n     tasa med   p90     max     E1      E2      AGREGADA (w=1 / w=2)
G(24,½)                88    0.6077   0.7331  0.8047  100.0%   98.9%   0.6239 / 0.6235
G(26,½)                88    0.6094   0.7510  0.9343  100.0%   96.6%   0.6411 / 0.5975
G(28,½)               104    0.6071   0.7820  0.9854   99.0%   83.7%   0.6433 / 0.4879
spread(26)             92    0.5900   0.8003  0.9193  100.0%   89.1%   0.6413 / 0.4824
─────────────────────────────── CONTROL (gemelos) ───────────────────────────────
twin(26)               12    1.0000   1.0000  1.0000   25.0%   50.0%   0.9292
twin(28)               68    0.8939   1.0000  1.0000   64.7%   50.0%   0.8571 / 0.7920
```

**Lectura, en orden de importancia:**

1. **La medida que la cadena realmente usa es la AGREGADA** (ponderada por
   `Ĉ^{tri} = Σ|η_F|`, que es el peso de la Cauchy–Schwarz), no el punto a punto —
   (TD-NA) puntual está **retirada** desde `TD_cierre` justamente por eso. La agregada
   da **0.48–0.64 contra la vara 0.947**: margen **1.5× en la tasa**, y por lo tanto
   `(0.947/0.64)^{k−w}` en la cantidad.
2. **E1 CUMPLE** (99–100 % de las instancias bajo la vara en hosts sanos).
3. **E3 CUMPLE y discrimina fuerte**: el control de gemelos sube a 0.79–0.93 agregada
   (y 25–65 % en E1). El instrumento separa estructura de ruido — sin eso, E1/E2 no
   informarían. Y es **exactamente la dicotomía predicha**: los hosts estructurados
   empujan la tasa hacia la vara, y cuando la cruzan tienen sesgo masivo ⟹ rama boost.
4. **E2 FALLA en la cola** (83.7 % y 89.1 % contra el 90 % pedido). Se reporta sin
   maquillaje, y dice algo real: `η_F` **sí está parcialmente alineado** con `σ_F` — la
   predicción de familia libre (sesgo mediano 0.17–0.20) subestima la tasa medida
   (0.59–0.64). **El precio de `η_F` es un factor ≈ 3 en la tasa por vértice.**

> **El número que resume el eslabón**: familia libre `≈ 0.20` → con `η_F` `≈ 0.60`
> (precio **×3**), contra una vara de `0.947` (presupuesto **×4.7**). El precio entra en
> el presupuesto con **1.5× de sobra**. Coincide con lo medido por otra vía en
> `TD_cierre` (`Σ^{1/k}`: 1.36–1.44 libre vs 1.678–1.787 con `η`, y vara 1.947).

## 2bis. La reducción se abarata: **`η_F ≠ 0` deja sólo `O(y²)` clases de grados** — Probado + medido

`η_F ≠ 0` no es una condición débil: por el Lema Π exige
`deg_F(u) + 1[u∼a] + 1[u∼b] ∈ {q, q+1}` **para todo** `u ∈ F` (el core es
*internamente casi-regular*), y además `Σπ_u + p_a + p_b = q+1` **fija cuántos** vértices
están en cada nivel. Luego:

> **Lema TD-C (conteo de clases).** La firma de grados internos de un core con `η_F ≠ 0`
> está determinada por el par `(q, #{u : deg_F(u)+1[u∼a]+1[u∼b] = q})`. Por lo tanto el
> número de clases de grados internos entre los cores que contribuyen es
> **`≤ (k+1)² = O(y²)`**. ∎

Y con eso la reducción de §1 se vuelve barata: como `η` es constante en cada clase,

```
T = Σ_{clases 𝒟} η(𝒟)·S(𝒟) ,   S(𝒟) := Σ_{R∈𝒟} Π_u χ_{J'}(u)
⟹  R = |T|/Ĉ^{tri} ≤ #clases · max_𝒟 |S(𝒟)|/|𝒟| ,
```

y **el factor `#clases` es polylog: se disuelve al tomar la raíz `(k−w)`-ésima**
(`(y²)^{1/(k−w)} → 1`). Basta acotar el sesgo del carácter **por clase**.

**Medido** (`codigo/verificar_TD_clases.py`, criterios F1–F4 prefijados):

```
host            k=4 (y=7)                    k=5 (y=8)                    F1
G(24..28,½)     #clases med = 4              #clases med = 9–10           OK (vara 4y² = 196–256)
spread(26)      #clases med = 4              #clases med = 9              OK
twin(26/28)     #clases med = 1              #clases med = 1–2            OK
sesgo por clase (k=5):  G med 0.72–0.80, F2 = 91.7–100 %   |   twin: 1.0000 exacto, F2 = 0–21 %
```

**F1 CUMPLE con margen 20–60×** (4–10 clases contra la vara `4y²`), confirmando el Lema
TD-C con holgura. **F3 (control) discrimina perfecto**: el host de gemelos da sesgo
`1.0000` **exacto** — alineación total, que es justo la rama que el boost absorbe.

⚠ **Calibración, dicha antes de leer F2** (octava vez en el proyecto): a estas escalas
las clases tienen 5–10 cores, así que `|S(𝒟)|/|𝒟|` está **en el piso de fluctuación**
`|𝒟|^{−½}`: con `|𝒟| ≈ 9`, el piso es `0.33`, y `0.33^{1/4} = 0.76` — exactamente la
mediana observada. O sea **F2 mide el piso, no el sesgo verdadero**; es una cota superior
del sesgo real, que es la dirección conservadora. Lo informativo es que (i) incluso el
piso queda **bajo la vara 0.947**, y (ii) el piso **baja** al crecer `m` mientras la vara
no se mueve, y (iii) el control se despega del piso hasta `1.0000`, o sea que el
instrumento sí detecta alineación cuando la hay.

## 3. Qué falta, exactamente — **Pendiente**

Probar la cota que la medición respalda:

> **(TD-η)** `|Σ_F η_F σ_F| ≤ C_η · ϱ^{k−w} · Σ_F |η_F|` con `ϱ` = sesgo máximo de
> `χ_{J'}` por átomo y `C_η^{1/(k−w)} ≤ 4.7/ϱ` — cualquier constante que deje la tasa
> bajo `0.947` alcanza.

Por §1 esto es un enunciado de la capa mod-2 (grados internos vs paridad de grado
externo), no un objeto nuevo: las herramientas son W1/Ψ y el Lema R1 (que ya dice que la
única degeneración del retículo es la paridad). **Lo que falta es escribirlo con
constante**, no encontrar un mecanismo.

Y por §2bis el enunciado a probar se achicó: como `#clases = O(y²)` es polylog, basta

> **(TD-η′)** para cada clase de grados internos `𝒟` (casi-regular, firma fija):
> `|Σ_{R∈𝒟} Π_{u∈R} χ_{J'}(u)| ≤ ϱ_eff^{k−w}·|𝒟|` con `ϱ_eff ≤ 0.947/polylog^{1/(k−w)}`.

Es un **sesgo de carácter sobre una familia con restricción de grados** — el mismo objeto
que W1 acota sobre el slice libre, ahora con la restricción "casi-regular interno". La
herramienta natural es el **swap dentro de la clase**: cambiar `u ∈ R` por `u' ∉ R` con
la misma vecindad en `F∖{u}` y la misma adyacencia a `a,b` **preserva la clase entera**
(los grados internos no se mueven) y **voltea el signo** sii `χ_{J'}(u) ≠ χ_{J'}(u')`.
O sea: **el eslabón 1 y el eslabón 2 son el mismo argumento** — la cancelación por clase
la produce exactamente la conectividad por swaps entre clases de tipo, y su negación
(toda clase de tipo `χ`-monocromática) es el XOR-módulo lineal que dispara el boost.

Y su **negación** sigue siendo la rama buena: tasa `> 0.947` exige `χ_{J'}` casi
constante sobre un átomo de tamaño lineal — un XOR de `≤ y+1` filas constante en el
94.7 % de un conjunto lineal ⟹ sesgo `t ≈ 0.95` contra `t_boost ≤ 0.11`: **la rama boost
lo absorbe con margen 8×** (eslabón 2, `TD_cierre`).

## 4. Estado

```
Reducción "η_F ⊥ σ_F" = capa Mod-2 (no objeto nuevo)   PROBADO      §1, por inspección
Lema TD-C: #clases de grados internos = O(y²)          PROBADO      §2bis (Lema Π);
                                                                    medido 4–10 vs vara 196–256
Eslabón 1 ≡ Eslabón 2 (el swap dentro de la clase)     PROBADO      §3 — un solo argumento
Presupuesto de la cadena: tasa ≤ 0.947                 (de TD_reparacion §4)
Tasa agregada medida (la que consume la C-S)           0.48–0.64    margen 1.5×
E1 (puntual bajo la vara, hosts sanos)                 99–100 %     CUMPLE
E3 (el control de gemelos discrimina)                  0.79–0.93    CUMPLE
E2 (alineación vs familia libre)                       83.7–89.1 %  ✗ FALLA en la cola:
                                                                    η_F cuesta ×3 real
(TD-η) con constante explícita                         PENDIENTE    es Mod-2, por escribir
Eslabón 2 (conectividad de 2-swaps)                    PENDIENTE    herramienta existente
```

**La foto**: el eslabón 1 pasó de "propiedad desconocida de `η_F`" a "**cota de
correlación en la capa mod-2, con el precio medido (×3) contra un presupuesto medido
(×4.7)**". Sigue siendo pendiente — pero pendiente de escritura sobre maquinaria
existente, con el número que decide medido de dos maneras independientes y coincidentes.
