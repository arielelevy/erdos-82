# Auditoría de (P-1): sobrevive — y mi predicción del costo de la heterogeneidad era falsa

> **Qué es esto.** `(P-1)` está etiquetada **HECHA**, y su derivación usa covarianza
> **exchangeable** con media `μ𝟙`, diciendo explícitamente *«para el host **puro** `σ² = (y−1)/4`
> y `ρ = 1/4` exacto»*. O sea: derivada para el host **homogéneo**, mientras los extremales
> conocidos (AKS, la logística de Dyson–McKay) son **perfiles heterogéneos**. Yo predije que eso
> mataba el primer momento en `y = Θ(log m)`.
>
> **Medido: no lo mata, y mi predicción falló por 3–18×.** El costo de la heterogeneidad es
> `e^{−Θ(y)}` —un factor constante por vértice— no `e^{−Θ(y²)}`.
>
> Etiquetas: **Medido / Refuta una predicción propia / (P-1) sobrevive la auditoría**.

---

## 1. Lo que predije, y por qué parecía fatal

Con `d_u ≈ Bin(y−1, ·)`, pedir que **todos** los grados valgan `r` cuesta, por desviaciones
grandes, `exp(−c·y²·var(p))`. Contra un presupuesto `C(m,y) ≈ e^{y·ln(m/y)}` eso da
`y ≲ ln(m/y)/(c·var(p))`, o sea **`y = Θ(log m)` si `var(p) = Θ(1)`** — y `aks`, que **es**
`C`-Ramsey, tiene `var(p) = 1/48`. Habría sido un techo del mismo género que el que capeó a (RAM).

## 2. Medido (`m = 64`, muestreo directo; `y = 6`: `10⁶` muestras, `y = 8`: hasta `1,2·10⁷`)

```
host       y   var(p)   tasa_full    tasa_banda   full/gnp   mi pred   error
gnp        6   0        5,387e−03    5,137e−03      1,000      1,000     —
aks        6   0,02083  4,494e−03    5,773e−03      0,834      0,287    2,91×
hetero09   6   0,05332  3,904e−03    4,044e−03      0,725      0,041   17,77×
gnp        8   0        1,735e−04    1,860e−04      1,000      1,000     —
aks        8   0,02083  1,155e−04    1,534e−04      0,666      0,097    6,86×
```

- **(A-1) control ✓**: `gnp` contra el `p_eq` del CLT da razón `1,424` y `1,365` — dentro del
  factor 2 declarado, así que el estimador es legible.
- **(A-2) VEREDICTO: mi predicción FALLA**, por `2,91×`, `6,86×` y `17,77×`. Declarado antes de
  medir: *«si no coincide, mi derivación del costo de la heterogeneidad está mal»*. Está mal.
- ★ **Y el escalado es la parte que importa**: `aks` va `0,834 → 0,666` de `y=6` a `y=8`, o sea
  **`0,894` por unidad de `y`** ⟹ el costo es `≈ e^{−0,112·y}`. Mi modelo `e^{−c y²}` predecía
  `0,58` por unidad de `y`. ⟹ **el costo es exponencial en `y`, no en `y²`**, y `e^{−Θ(y)}` contra
  un presupuesto `e^{y·ln(m/y)}` es **un factor constante por vértice: gratis.**

## 3. Por qué falló: el primer momento se AUTO-SELECCIONA

`E_S[e^{−c·var_S(p)}] ≫ e^{−c·E[var_S(p)]}` (Jensen), y la diferencia no es un detalle: **la masa
del promedio la aportan los `S` atípicamente homogéneos**, no los típicos. Yo evalué el exponente
en un `S` **típico**, que es exactamente lo que el promedio no hace.

Optimizando el compromiso entropía/exponente (elegir `S` en una banda de `p` de ancho `w`:
entropía `(w/W)^y`, exponente `e^{−Θ(y²w²)}`) el óptimo cae en `w ≈ √(12/y)` y el costo total
queda `e^{−Θ(y·log y)}` en el peor caso — **de la misma forma que la tasa base `y^{−y/2}`**, no una
catástrofe aparte.

> ⟹ **la banda no hace falta: el promedio la encuentra solo.** Y eso es medible: la banda compra
> apenas **`1,28×`, `1,04×` y `1,33×`** (`banda/full`), no el `≥5×` que `(A-3)` pedía. **(A-3)
> también falla, y por la buena razón: no había casi nada que recuperar.**

★ **Control cruzado que sí valida el modelo**: la predicción **para la banda** acierta —
`banda/gnp` medido `1,07 · 0,75 · 0,88` contra `pred_banda = 0,86` (`1,02×` a `1,24×`). ⟹ el
modelo gaussiano-independiente **es correcto condicionado a homogeneidad**; lo que estaba mal era
aplicarlo a un `S` típico del host entero.

## 4. ⚠ Y una corrección de aritmética que había cometido antes

Dije que la banda tenía que tener ancho `1/√y` («el desparramo de medias `y·w` por debajo de la
fluctuación `√y`»). **Está mal por un factor `√y`**: el costo se acumula sobre los `y` vértices,
`2y²·var_banda = y²w²/6`, y pedirlo `O(1)` obliga **`w = O(1/y)`** — con `1/√y` queda `y/6`, que es
`Θ(y)`. La banda tiene entonces `Θ(m/y)` vértices y cuesta `y·ln y`, no `y·ln√y`. *(Sigue siendo
gratis contra `y·ln(m/y)`, y de todos modos el §3 dice que no hace falta.)*

## 5. Veredicto

```
(P-1)  etiqueta HECHA          SOBREVIVE la auditoría
       lo que hay que enmendar: la derivación es exchangeable (host puro) y para hosts
       heterogeneos hay un factor extra e^{-Theta(y)} — CONSTANTE POR VERTICE, medido
       ⟹ los extremales conocidos NO rompen (P-1); no hace falta restringir a una banda
```

⚠ Es **Medido**, no Probado: el enunciado limpio sería *«para todo perfil con `p₀ ≤ p ≤ 1−p₀`, el
término principal pierde a lo sumo `e^{−C(p₀)·y}`»*, y eso hay que derivarlo (es el cálculo de
Laplace del §3, no una idea nueva). ⚠ Y está medido a `y ≤ 8`, `m = 64`: dos hosts heterogéneos y
un control. El `hetero09` a `y=8` **no se corrió** (tasa `~2,6·10⁻⁷`, harían falta `2·10⁸`
muestras) — declarado antes, no omitido después.

## 6. Y sobre Prömel–Rödl: el certificado de entierro es ESPECÍFICO DE CLIQUES

El certificado (`estado_2026-08-09` §): *«universal en `c₂log n` incluye `K_N` ⟹ `hom ≥ c₂log n`,
con la hipótesis de rama queda `c₂ ≤ c₁`, así que la ruta nunca certifica más que su propio
umbral»*.

> **Ese argumento usa que la universalidad incluye el clique.** El objetivo relajado —*algún* grafo
> **regular** en `y` vértices— **no** incluye `K_N`, así que el auto-límite no se le aplica.
> ⟹ el certificado entierra **P–R como caja negra** y **no toca P–R como maquinaria con objetivo
> relajado.**

Y hay una segunda razón, independiente y cuantitativa, de que la grieta sea real —**el conteo de
información**:

```
universalidad en y     pide  ~y²/2 bits          presupuesto  log C(n,y) ≈ y·log(n/y)
   ⟹ y²/2 ≤ y log(n/y)  ⟺  y ≤ 2log(n/y) = Θ(log n)            ← EL CAP DE P-R, Y ES TIGHT
regularidad en y       pide  ~(y/2)·log y bits
   ⟹ (y/2)log y ≤ y log(n/y)  ⟺  log y ≤ 2log(n/y)             ← no ata hasta y ≈ n^{2/3}
```

⟹ **el cap de `log n` es exactamente el contenido de información del enunciado de P–R, y el
objetivo de #82 está exponencialmente por debajo de ese umbral.** El entierro sigue en pie para lo
que cubre; lo que queda abierto es si la **maquinaria** (el lema de vértice separador y el árbol de
clases) da algo cuando el objetivo pasa de uno a `2^{C(y,2)}·y^{−y/2}`.
⚠ Sigue **sin instrumento**, y con un límite duro que hay que respetar: a `y ≫ log n` un grafo
**específico** no puede aparecer (`C(n,y) ≪ 2^{C(y,2)}`), así que el enunciado tiene que ser
existencial sobre la familia desde el arranque.

## 7. Código

```
codigo/R1_p1_banda.py   (A-1)…(A-4): tasa por host, con y sin banda, contra la predicción
```
