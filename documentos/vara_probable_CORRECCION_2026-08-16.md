> ★ **SUPERADA EN PARTE (misma noche)**: `vara_enunciado_minimo_2026-08-16.md` muestra que
> los `w` extremos **se regalan gratis**, y que la tasa→1 del DFT está medida en `w = 1`,
> o sea **dentro de la franja regalable**. La alarma no toca la vara. Lo que queda es
> probar `ϱ_eff(w) ≤ 0,91` en la franja media.

# ⚠ Corrección a `vara_probable_2026-08-16.md` §1: la ruta que cité está **retirada por el propio repo**

**2026-08-16 (noche, misma sesión).** Hace unas horas escribí que la vara *"está reducida a
dos condiciones, y (b) —una cota de cola con exponente `2δ ≈ 0,04`— es la más barata de
todo el programa"*. **Esa reducción es de `TD_cierre` (09/08) y el repo la retiró el
13/08.** Estado global: `estado_2026-08-09.md`.

---

## 1. Qué cité y por qué está superado

`TD_cierre` §3.2 reduce la vara vía un **layer-cake por vértice**:

```
Σ ≤ (1+ϱ₀)^k + Σ_{capas u ≥ ϱ₀} √(q_w(u))·(1+u)^k
(a) zona libre: ϱ₀ ≤ 0,94739 — las capas por debajo se pagan solas
(b) zona alta:  q_w(u) ≤ m^{−C_TD(u)},  C_TD(1) = 2δ ≈ 0,04
```

Eso descansa en que **la masa típica de `ϱ` esté por debajo de `0,947`**. Y el 13/08, con
la DFT de la transferencia hasta `k = 80` (`P1_puro` §10, log en
`resultados_funsearch/p1_rho_dft.log`), el proyecto midió lo contrario:

```
k      24     28     32     40     48     60     80
tasa  0,862  0,877  0,889  0,907  0,919  0,932  0,945    pendiente ln-ln ≈ −0,9
```

**El ratio decae POLINOMIALMENTE (`~k^{−0,9}`), así que la tasa → 1 y cruza `0,947` en
`k ≈ 80`.** La extrapolación geométrica previa (`ρ∞ ≈ 0,90`, con su "margen 28 %") quedó
**retirada explícitamente**: los incrementos mod-4 decaían como `1/k`, que en ventanas
cortas se disfraza de geométrico.

⟹ **la zona libre (a) se vacía asintóticamente**: no hay masa por debajo de `ϱ₀`, y con
`ϱ₀ → 1` el layer-cake da `Σ^{1/k} → 2`, por encima de la vara. **La ruta que cité no
prueba la vara.**

## 2. Lo que NO se cae — y es importante no exagerar

**La vara agregada sigue intacta, y el repo lo dice con la cuenta:** el fenómeno `ϱ → 1`
vive en los **`w` bajos**, y ahí el aporte es despreciable —

```
w = 1:  C(k,1)·√Λ₁ ≈ k · k^{−0,45} = k^{0,55}      contra  1,947^k
```

— polinomial contra exponencial. **El agregado medido (`1,61–1,88`) vive en los `w`
altos**, y el perfil medido de `Λ_w` lo muestra: para `k = 7`,
`0,26 · 0,01 · 0,00 · 0,00 · 0,02 · 0,21 · 0,67 · 1,00`. Los valles del medio son
exactamente donde `ϱ^{2(k−w)}` aplasta, y las puntas altas son `w ≈ k`, donde `k−w` es
chico y no hay nada que aplastar.

⟹ **lo que murió es la ruta de prueba por vértice, no la vara.**

## 3. La ruta viva: **agregada**, no por vértice

El propio veredicto del 13/08 lo formula: *"muere la vara geométrica por vértice, prospera
**P1-frac**… **la cancelación es agregada, no par a par**"*. Y P1-frac tiene una forma
mucho mejor que la que cité:

```
(P1-frac)   E_{(a,c)}[s²]  ≤  κ₁  <  t² = 0,646        ← barra CONSTANTE, no k-dependiente
medido      E[s²] = 0,081–0,134                         ← margen 5×
tendencia   E[s²] ~ k^{−1,8}                            ← el margen CRECE con k, para siempre
deducción   "Markov solo ya alcanza"
```

**Es una cota sobre un PROMEDIO (una energía), no sobre un máximo**, y ésa es la diferencia
que la hace viable: el máximo por vértice tiende a 1, el promedio decae como `k^{−1,8}`.

## 4. Entonces, ¿se puede probar la vara?

Respuesta corregida, en tres partes:

1. **La ruta por vértice (layer-cake de `TD_cierre` §3.2): NO.** Retirada por cómputo
   propio hasta `k = 80`. Y no es reparable subiendo `ϱ₀`: `ϱ₀ → 1` da `Σ^{1/k} → 2`.
2. **La ruta agregada: es la que hay, y su análoga en P1 ya funciona** — barra constante,
   margen medido 5× y **creciente** en `k`. Lo que falta para (TD) es el enunciado
   agregado equivalente: una cota sobre el **perfil `Λ_w` completo**, no sobre `ϱ` puntual.
   El perfil medido (valles en `w` medios) es exactamente la forma que haría falta probar.
3. **Y una advertencia de método**: el "margen 28 % sobre la vara" que circuló venía de
   extrapolar geométricamente seis puntos (`k ≤ 8`). La DFT a `k = 80` mostró que era una
   ley `1/k` disfrazada. ⚠ **Cualquier margen de la vara que se cite tiene que decir hasta
   qué `k` está medido**, porque la extrapolación en este objeto ya falló una vez.

## 5. Lo que sigue en pie de la nota original

La §2 de `vara_probable_2026-08-16.md` —que **la vara depende de `δ`**, que `1,947` es la de
`δ = 0,0202`, y que los márgenes reales son `0,79 %` (T1) y `2,45 %` (T2) en `Σ`, o `1,18×`
y `1,88×` en `δ`— **no está afectada**: es aritmética de la condición de cierre y sigue
valiendo. Lo que se retira es sólo la §1, la ruta de prueba.
