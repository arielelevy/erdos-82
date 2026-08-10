# ⛔ Lema TD-S — **REFUTADO POR VACUIDAD el 2026-08-10** (se conserva por trazabilidad)

> **RETRACTACIÓN, con certificado.** El Lema TD-S de §2 es **vacuo**: su hipótesis
> (`|μ_u| ≤ ρ < 1`, o sea que alguna clase de tipo no sea `χ`-monocromática) **no se
> cumple nunca**. Argumento, de dos líneas:
>
> `J' ⊆ J₀ ∪ {a}` (Corolario TD-F′) y `J₀ ⊆ F∖{u}` — porque `u ∈ R = F∖J₀` es disjunto
> de `J₀`. Pero la clase de tipo `T(R,u)` exige acuerdo de `v` con `u` en **toda** la
> vecindad sobre `F∖{u}` y sobre `a,b`. Luego `|N(v)∩J'| = |N(u)∩J'|` para todo
> `v ∈ T(R,u)`: **`χ_{J'}` es constante en cada clase de tipo, siempre**. Entonces
> `μ_u = χ(u)`, `χ(u)μ_u = 1`, `Pσ = σ`: la caminata **no contrae nada**.
>
> **Verificado** (`codigo/refutar_TD_S.py`): fracción de clases de tipo monocromáticas =
> **1.0000** en `G(24/28/32,½)`, `spread(28)` y `twin(28)` — 40/40 muestras, sin una sola
> excepción. Décima vez que un enunciado del proyecto muere al testearlo (precedente:
> Lema S2, refutado con `C₅`).
>
> **Qué sobrevive.** (i) La **cancelación medida es real** — en hosts sanos el sesgo por
> clase no se separa del piso de fluctuación (`TD_piso`, razón 0.71–1.63 vs control de
> gemelos 10.25–10.72). Lo que estaba mal era el *mecanismo* propuesto, no el hecho.
> (ii) El Lema TD-C (`#clases = O(y²)`) y la reducción a "sesgo por clase" de
> `TD_eslabon_eta` **no dependen de TD-S** y siguen en pie.
>
> **Dónde vive el mecanismo verdadero (lo que el control indica).** La clase `𝒟` está
> definida por la **firma ordenada** de grados internos, no por los grados individuales.
> Los movimientos que preservan la firma **sin** preservar los grados individuales son
> mucho más ricos, y ahí el signo **sí** se voltea: en la clase relajada (acuerdo sólo en
> el *grado* de `u` sobre `F∖{u}`, no en la vecindad) la fracción monocromática cae a
> **0.14–0.60**, o sea que el 40–86 % de esas clases contiene ambos signos. La caminata
> correcta es la que actúa sobre la firma; escribirla es el ítem que reemplaza a §3.

---

# Lema TD-S: la caminata de swaps mata el carácter — (TD-η′) con mecanismo exacto

**2026-08-09.** Continúa `TD_eslabon_eta_2026-08-09.md` §3. El enunciado que faltaba,
**(TD-η′)** — el sesgo del carácter `σ` sobre una clase de grados internos `𝒟` — tiene un
mecanismo exacto y no una estimación: la caminata de swaps sobre `𝒟` es **simétrica** y
**contrae** `σ` en cada paso. La consecuencia es más fuerte de lo que la cadena pide.
Etiquetas: **Probado / Cuenta / Pendiente (el conjunto malo)**.

## 1. La caminata, y por qué es simétrica — **Probado**

Fijada la clase `𝒟` (firma de grados internos fija; Lema TD-C: hay `O(y²)` clases), para
`R ∈ 𝒟` y `u ∈ R` definimos la **clase de tipo**

```
T(R,u) := { v ∈ Ω : N(v)∩(F∖{u}) = N(u)∩(F∖{u}),  1[v∼a] = 1[u∼a],  1[v∼b] = 1[u∼b] }
```

(`F = J₀∪R`; nótese `u ∈ T(R,u)`, así que nunca es vacía). **Tamaño típico**
`|T| ≈ m·2^{−(k+1)} = Θ(m^{1−c})` — polinomial, la misma cuenta que las clases `T_π` del
switching de R1.

> **(a) El swap preserva la clase.** Si `v ∈ T(R,u)` y `R' = R−u+v`, entonces
> `deg_{F'}(x) = deg_F(x)` para todo `x ∈ F∖{u}` (porque `A_{xv} = A_{xu}`) y
> `deg_{F'}(v) = |N(v)∩(F∖{u})| = |N(u)∩(F∖{u})| = deg_F(u)`. Con `1[v∼a],1[v∼b]`
> iguales, la **firma completa** (y `α`, `β`, `q`) no se mueve: `R' ∈ 𝒟`. ∎
>
> **(b) La caminata es simétrica.** `T(R,u) = T(R',v)` **como conjuntos** (las condiciones
> son las mismas: acuerdo con `F∖{u} = F'∖{v}` y con `a,b`). Luego la transición
> `R → R'` (elegir `u` uniforme en `R`, `v` uniforme en `T(R,u)`) y la inversa `R' → R`
> tienen la **misma** probabilidad `1/((k−w)|T|)`: `P` es simétrica, doblemente
> estocástica, y `P𝟙 = 𝟙`. ∎
>
> **(c) `σ` se transforma por un escalar.** `σ(R') = σ(R)·χ(u)χ(v)`, luego
> ```
> Pσ(R) = σ(R) · (1/(k−w)) Σ_{u∈R} χ(u)·μ_u(R) ,     μ_u(R) := avg_{v∈T(R,u)} χ(v) .
> ```

## 2. Lema TD-S — **Probado (caso uniforme)**

> **Lema TD-S.** Si existe `ρ < 1` tal que `|μ_u(R)| ≤ ρ` para **todo** `R ∈ 𝒟` y todo
> `u ∈ R`, entonces
> ```
> | Σ_{R∈𝒟} σ(R) |  ≤  ρ^t · |𝒟|      para todo t ≥ 0 ,     y por lo tanto  = 0 .
> ```
>
> *Prueba.* Por (c), `|Pσ| ≤ ρ|σ| ≤ ρ` puntual, luego `‖P^tσ‖_∞ ≤ ρ^t`. Por (b), `P` es
> simétrica con `P𝟙 = 𝟙`, así que
> `⟨σ,𝟙⟩ = ⟨σ,P^t𝟙⟩ = ⟨P^tσ,𝟙⟩ ≤ |𝒟|·‖P^tσ‖_∞ ≤ |𝒟|ρ^t`. Vale para todo `t`. ∎

**Lectura.** No es "el carácter decae a tasa `ρ` por vértice": es que **el carácter no
tiene componente sobre las constantes**, o sea cancelación *exacta*, con tal de que
ninguna clase de tipo sea `χ`-monocromática. La cadena sólo pedía tasa `≤ 0.947`; el
mecanismo, cuando aplica, da `0`.

**Y explica la medición** (`TD_eslabon_eta` §2bis): en hosts sanos el sesgo por clase
quedó *exactamente en el piso de fluctuación* `|𝒟|^{−½}` — que es lo que se observa
cuando el valor verdadero es **cero** y sólo se ve el ruido del muestreo finito. La
medición y el lema dicen lo mismo.

**Medición a escala grande** (`codigo/verificar_TD_piso.py`, clases con `|𝒟| ≥ 100`,
criterios G1–G4 prefijados), que es el test diseñado para separar sesgo verdadero de piso:

```
host            m    clases  |𝒟|med   sesgo    piso    razón   tasa med   G2
G(m,½)          36      9      117    0.0683  0.0925   0.87     0.5113   100 %
G(m,½)          40     14      136    0.1429  0.0867   1.63     0.6148   100 %
spread          36      1      161    0.0559  0.0788   0.71     0.4862   100 %
─────────────────────────── CONTROL (gemelos) ───────────────────────────
twin            32      1      105    1.0000  0.0976  10.25     1.0000     0 %
twin            36      6      124    1.0000  0.0913  10.72     1.0000    33 %
```

**G1 CUMPLE** (razón medido/piso `0.71–1.63`, vara ≤ 2.0): en hosts sanos el sesgo **no se
separa del piso** — consistente con valor verdadero **cero**, que es lo que TD-S predice.
**G2 CUMPLE 100 %** (todas las clases bajo la vara 0.947). **G3 CUMPLE con factor ~10**:
el control de gemelos da `1.0000` exacto y razón `10.25–10.72` — el instrumento separa
monocromía de ruido sin ambigüedad, que es justo la dicotomía de §3.

⚠ **G4 (escalamiento) no informa, por diseño mío** — novena vez que se registra una barra
mal puesta. De `m=36` a `m=40` el piso sólo se mueve un 6 % (`|𝒟|` crece de 117 a 136),
así que el brazo de palanca es minúsculo y el cociente de pendientes (`−11.5`) es ruido
amplificado con `n = 9` y `14` clases. Un test de escalamiento útil necesita `|𝒟|`
variando ~10×, o sea `m ≳ 60` o `k` mayor: **caro, y no es el camino crítico** — G1 y G3
ya dan la lectura que importa.

## 3. El caso realista: el conjunto malo — **Cuenta + Pendiente**

`ρ < 1` uniforme es demasiado pedir: hay pares `(R,u)` cuya clase de tipo es
`χ`-monocromática (`|μ_u| = 1`), y ahí no hay contracción. Sea

```
𝔅 := { (R,u) : |μ_u(R)| > ρ } ,        b := P_{R,u}( (R,u) ∈ 𝔅 ) .
```

Descomponiendo la caminata por el primer paso que toca `𝔅` (argumento estándar de
acoplamiento/parada):

```
|Σ_{R∈𝒟}σ(R)| / |𝒟|   ≤   ρ^t  +  t·b        para todo t ≥ 1 ,
```

y optimizando `t ≈ log(1/b)/log(1/ρ)`: **la tasa es `O(b·log(1/b))`**. Con la vara de la
cadena (`≤ 0.947` por vértice, o sea `0.947^{k−w}` en la cantidad) hay margen enorme:
basta `b·log(1/b) ≤ 0.947^{k−w}`, y de hecho basta **`b = O(1)` estrictamente menor
que 1** para pasar la vara con `t` constante.

> **Lo que queda por escribir**: la cota sobre `b` — la fracción de clases de tipo
> `χ`-monocromáticas. Y su negación es, otra vez, la rama buena: `b` grande significa que
> muchas clases de tipo (de tamaño `Θ(m^{1−c})` cada una, definidas por `k+1` condiciones
> de vecindad) son constantes para `χ_{J'}` — o sea que un XOR de `≤ y+1` filas es
> constante sobre una unión de clases de tamaño lineal: **XOR-módulo a escala lineal**,
> sesgo `t ≈ 0.95` contra `t_boost ≤ 0.11`, que el boost absorbe con margen 8×.

## 4. Estado

```
Caminata de swaps preserva la clase              PROBADO   §1(a)
Caminata simétrica / doblemente estocástica      PROBADO   §1(b) — T(R,u) = T(R',v)
σ se transforma por escalar; |Pσ| ≤ ρ|σ|         PROBADO   §1(c)
Lema TD-S (ρ uniforme ⟹ cancelación EXACTA)      PROBADO   §2
Consistencia con la medición (sesgo = piso)      ✓         lo predicho por TD-S es 0
Cota sobre b (clases de tipo monocromáticas)     PENDIENTE §3 — el único ítem que queda
Negación de esa cota ⟹ rama boost                CUENTA    XOR-módulo lineal, margen 8×
```

**La foto**: (TD-η′) dejó de ser "acotar un sesgo" y pasó a ser "**acotar la fracción de
clases de tipo monocromáticas**", con un lema que, donde no hay monocromía, da
cancelación **exacta** en vez de una tasa. Es el mismo patrón de dicotomía de todo el
programa, y el ítem restante (`b`) es una propiedad de `χ_{J'}` sobre clases de vecindad
— la familia (H_w) de siempre.
