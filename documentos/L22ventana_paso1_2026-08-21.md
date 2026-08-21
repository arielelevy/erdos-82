# ⚠⚠⚠ L2.2-ventana, paso 1: el «cuesta `e^{O(L²)}`, CONSTANTE en `k`» es FALSO — cuesta `e^{O(kL²)}`, y el error es una línea de aritmética

> ⚠ **No confundir con `documentos/L22_ventana_2026-08-15.md`**: ése es el `L2.2` de (RAM)
> (el piso diagonal `2^ℓ/m` del `E_L[Q]`, línea cerrada). **Éste** es la enumeración en
> ventana del paper A (Lemas 4.5/4.6 del `main.tex`). Nombres de archivo casi idénticos,
> objetos distintos — el género de la regla 3 del README.

> ⚠⚠⚠ **CORREGIDO EL 21/08 (tarde), por relectura + script versionado.** La versión de la
> mañana de esta nota afirmaba que el cambio de medida ventana→homogéneo cuesta `e^{O(L²)}`,
> *«una CONSTANTE, no un factor exponencial en `k`»*, y esa afirmación viajó a `CLAUDE.md`,
> `MAPA.md`, `README.md` y al `PLAN_unificado` como «el frente activo, el de mayor valor
> esperado del tablero». **Es falsa.** El paso `k²w²/8 = L²/8` usa `kw = L`, pero la
> hipótesis del lema es `w√k ≤ L`; con ella `k²w² = kL²`, así que el costo es `e^{O(kL²)}` —
> **exponencial en `k`, o sea una constante POR VÉRTICE**. La verificación exhaustiva
> versionada mide exactamente esa ley (`res/L² ∝ k^{0,87–1,04}`, ajuste al 2,7 %), no la
> constancia que la nota declaraba.
>
> **Lo que sobrevive, y no es poco**: la ESTRUCTURA del paso 1 (`RN` es función de `d` salvo
> el único término no aditivo `f_u f_v`) es correcta, y con la constante corregida **cae
> exactamente en la forma del Lema 4.6** —el lema INFERIOR, que ya tolera `e^{−C(L,p₀)k}`—
> pero **no sirve para el Lema 4.5**, el superior, que pide `C` independiente de `k`.
> ⟹ el Teorema 4.8 sigue condicional a 4.5 en pleno, y esto **no** paga el condicional del
> paper type-based.
>
> Etiquetas: **el error de aritmética: Probado (es una sustitución) / la ley lineal en `k`:
> Medido (exhaustivo `k = 5,6,7`, un perfil, `q = ½`) / la consecuencia 4.5-vs-4.6:
> Derivada / los dos lemas ventana: ABIERTOS, como antes.**

---

## 1. El enunciado y la estrategia (sin cambios)

**Objetivo (Lemas 4.5/4.6 del `main.tex`).** Modelo de aristas independientes en `k`
vértices con `p_uv ∈ [q−w/2, q+w/2]`, `q ∈ [p₀, 1−p₀]`, **`w√k ≤ L`**. Para toda secuencia
`d`: `Pr_w[deg-seq = d] ≤ C(L,p₀)·k^{O(1)}·p_k(q)` (4.5, **superior**), y
`Pr_w[d^*-regular] ≥ e^{−C(L,p₀)k}·p_k(q)` (4.6, **inferior**).

**Estrategia: cambio de medida.** Para todo `d`,
```
Pr_w[deg = d]  =  E_q[ RN(A)·1{deg(A) = d} ],
RN(A) = Π_{u<v} (p_uv/q)^{A_uv}·((1−p_uv)/(1−q))^{1−A_uv}
```
⟹ `Pr_w[deg=d] ≤ (max_{A: deg=d} RN(A))·Pr_q[deg=d]`, y el homogéneo lo cierra LW + el
bootstrap de KSW. **Todo el problema es acotar `max RN` sobre la fibra `{deg = d}`.**

## 2. La estructura del paso 1 — esto SÍ vale

Sea el kernel **aditivo** `p_uv = q + (f_u+f_v)/2` con `Σ_u f_u = 0` (centrado libre) y
`|f_u| ≤ w/2` (lo que pone `p_uv` en `[q−w/2, q+w/2]`, como pide el lema). Entonces
```
log(p_uv/q) = (f_u+f_v)/(2q) − (f_u+f_v)²/(8q²) + O(w³),
(f_u+f_v)² = f_u² + f_v² + 2f_u f_v .
```
Los términos `(f_u+f_v)` y `f_u²+f_v²` son **aditivos en los extremos**: al sumarlos sobre
las aristas presentes dan `Σ_u c_u·deg_u`, o sea **una función de `d`** (ídem el lado
`1−A`). **El único término no aditivo es `2f_u f_v`**, así que

```
log RN(A) = g(d) − (1/(4q²))·Σ_{u<v} A_uv f_u f_v + (término análogo del lado 1−A)
            + O(k²w³) .
```

**Eso es correcto y es el contenido real del paso 1**: la dependencia de `RN` en `A` más
allá de `d` está concentrada en **una sola forma cuadrática**, `f^T A f`.

## 3. ★ EL ERROR: `k²w²` no es `L²`, es `kL²`

La nota de la mañana seguía así:

> «y como `Σ_u |f_u| ≤ kw/2`, `|Σ_{u<v} A_uv f_u f_v| ≤ (Σ_u|f_u|)²/2 ≤ k²w²/8 = L²/8`»

La última igualdad es la falsa. Sustituyendo la hipótesis `w = L/√k`:

```
k²w²/8  =  k²·(L²/k)/8  =  k·L²/8         ← lo correcto
          ≠  L²/8                          ← lo que la nota escribió
```

`k²w² = L²` requeriría **`kw = L`** (ventana que se cierra como `1/k`); la hipótesis del
lema es **`w√k = L`** (ventana que se cierra como `1/√k`, que es la escala donde la deriva
por vértice y la fluctuación de grado se balancean — y es la que el Teorema 4.8 usa:
`w' = O(Lm^{−1/5})`, `y = m^{2/5−ε}`, `w'√y = O(L)`). Con la hipótesis correcta:

```
max_{A: deg=d} RN(A)  ≤  e^{g(d)} · e^{O(kL²/p₀²)}
```

⟹ **el costo de salir de la ventana es `e^{O(L²)}` POR VÉRTICE, no una constante global.**

*(El `O(k²w³) = O(L³√k)` que la nota declaraba «aún más chico» tampoco es `o(1)`: con
`w = L/√k` vale `k²w³ = L³√k → ∞`. Es más chico que `kL²` sólo si `L = o(√k)`.)*

## 4. ★ Y la verificación exhaustiva mide la ley CORREGIDA, no la afirmada

`codigo/l22ventana_paso1.py` (nuevo, versionado; determinista y exhaustivo — enumera los
`2^{C(k,2)}` grafos y agrupa por secuencia de grados **etiquetada**; sin RNG, así que la
línea de comando es el artefacto). Observable: la **amplitud** de `log RN` sobre cada fibra,
`max_d [ max_{A∈fibra} − min_{A∈fibra} ]`, que es exactamente lo que el paso 1 acota.

```
python codigo/l22ventana_paso1.py --ks 5 6 7 --Ls 0.5 1.0 1.5     (q=0.5, |f_u| <= w/2)

  k      L       w    grafos   fibras    amplitud   amp/L^2   desviacion  desv/L^2
  5   0.50  0.2236      1024      533  4.2864e-03    0.0171   2.4455e-03    0.0098
  5   1.00  0.4472      1024      533  3.6758e-02    0.0368   2.0868e-02    0.0209
  5   1.50  0.6708      1024      533  1.4101e-01    0.0627   7.9336e-02    0.0353
  6   0.50  0.2041     32768     6944  4.9906e-03    0.0200   3.2706e-03    0.0131
  6   1.00  0.4082     32768     6944  4.2311e-02    0.0423   2.7868e-02    0.0279
  6   1.50  0.6124     32768     6944  1.5884e-01    0.0706   1.0558e-01    0.0469
  7   0.50  0.1890   2097152   111850  6.0963e-03    0.0244   3.7651e-03    0.0151
  7   1.00  0.3780   2097152   111850  5.1266e-02    0.0513   3.1734e-02    0.0317
  7   1.50  0.5669   2097152   111850  1.8938e-01    0.0842   1.1772e-01    0.0523

ley ajustada (mínimos cuadrados en log):   L=0,5:  0,00318·k^1,04    error máx 2,6 %
                                           L=1,0:  0,00748·k^0,98    error máx 2,7 %
                                           L=1,5:  0,01527·k^0,87    error máx 2,7 %
```

> **`res/L²` es LINEAL en `k`** (exponente `0,87–1,04`, ajuste al 2,7 % en tres puntos) —
> exactamente la forma de la cota corregida `kL²/8`, y **no** la constancia que la nota
> afirmaba. La cota afirmada (`L²/(8q²)`) no se viola en `k ≤ 7` sólo porque tiene `6–29×`
> de holgura ahí; la ley dice que se cruza a `k` moderado.

**Y la tabla de la mañana no reproduce.** Sus valores (`res/L² = 0,0089 / 0,0188 / 0,0307`
en `k=5` y `0,0086 / 0,0178 / 0,0284` en `k=6`) están en el orden de la columna
`desviacion` de acá —el observable «desvío a la media de la fibra», que es ~la mitad de la
amplitud— pero **con la tendencia en `k` al revés**: la nota reportaba `k=6` levemente
**abajo** de `k=5` y el script mide `k=6` un `30 %` **arriba**. Sin script no se puede
saber de dónde salió esa tabla; con script, la constancia no está.
⚠ Y aun si reprodujera: **dos puntos (`k = 5,6`) no pueden sostener «no crece con `k`»** —
es la regla del repo (*un criterio por constante no separa hipótesis asintóticas; las separa
el escalado*) aplicada a la nota que la cita.

## 5. Consecuencia exacta para el paper — a qué lema llega y a cuál no

```
Lema 4.6 (INFERIOR)  Pr[d*-regular] >= e^{-C(L,p0)·k}·p_k(q)
                     ⟹ YA TOLERA e^{-O(k)}: el paso 1 corregido tiene la forma CORRECTA
                        y es un avance real sobre 4.6 (para kernels aditivos).
                        Y es lo que el Thm 4.8 consume de 4.6: el propio main.tex dice
                        «a per-vertex cost e^{-O(L^2)}, absorbed by the omega(1)^y growth».
Lema 4.5 (SUPERIOR)  Pr[deg = d] <= C(L,p0)·k^{O(1)}·p_k(q)
                     ⟹ pide C INDEPENDIENTE de k. e^{O(kL^2)} es la forma EQUIVOCADA:
                        no lo avanza en nada. Y 4.5 es el que alimenta el bootstrap de
                        KSW Lema 2.2 y por ahí el 2º momento del Thm 4.8.
```

⟹ **El Teorema 4.8 sigue condicional a 4.5 en pleno.** Y la frase del repo *«si sale, el
teorema de tipos deja de ser condicional ⟹ #82 vale con cota polinomial para todos los
extremales conocidos, y además paga el condicional del paper type-based»* **no aplica al
paso 1**: aplicaba a un enunciado que no es el que se probó.

## 6. Lo que queda vivo, y dónde está la tensión real

- **El paso 1 corregido, como avance sobre 4.6**: escribible ya, con la constante honesta.
  Es medio lema, no el lema.
- **El paso 2**, tal como estaba enunciado (`max_d [e^{g(d)}·Pr_q[deg=d]] ≤ C·k^{O(1)}p_k(q)`),
  **no cambia**: sigue abierto y sigue siendo «lectura de LW + álgebra». Pero ya no es «la
  mitad que falta de un lema casi cerrado»: con el paso 1 en `e^{O(kL²)}`, cerrar el paso 2
  deja el producto en `e^{O(kL²)}` ⟹ **no cierra 4.5**.
- **Dónde está la pérdida, dicho con precisión.** La cota `|f^T A f| ≤ (Σ|f_u|)²/2` **no usa
  el centrado `Σf = 0`**, y el centrado es fuerte: para `A` completo,
  `Σ_{u<v} f_u f_v = −Σf²/2 = O(kw²) = O(L²)` — constante. O sea que **para `A` particulares
  el costo SÍ es `O(L²)`**; lo que la medición dice es que el **peor `A` de la fibra** cuesta
  `Θ(kL²)`. ⟹ el camino a 4.5 por esta ruta pide un argumento que explote el centrado
  uniformemente sobre la fibra, o restringir la clase de `d`. Eso es una idea nueva, no
  álgebra.
- ⚠ La ley lineal está medida en `k = 5,6,7`, un solo perfil (equiespaciado) y `q = ½`.
  Podría saturar. Pero el ajuste al 2,7 % coincide con la cota corregida, así que la carga
  de la prueba está del lado de quien afirme constancia.

## 7. Código

```
codigo/l22ventana_paso1.py    exhaustivo, determinista, sin RNG (la línea de comando es el
                              artefacto). Dos observables: amplitud de fibra (lo que el
                              paso 1 acota) y desvío a la media (lo que la tabla vieja
                              parece haber medido). Ajusta la ley en k.
```
