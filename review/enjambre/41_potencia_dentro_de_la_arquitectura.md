# Encargo 41 · Hacia `F(n) ≥ n^c` desde adentro: qué certifica el banco exacto

24/12/2026. Frente 41 (Fable 5.2), una sesión de 45 minutos, sin subagentes. **Sin gate.** Todo es en papel salvo el
control de §5. `~/howe82` existe y se leyó en sólo lectura.

Notación: `k = |X|`, `t = |Y|`, `s = |S|`, `L = log n`, `e(X)` = aristas de `G[X]`. Citas `PartNNN:línea`.

## 0. Resumen

| # | Afirmación | Etiqueta |
|---|---|---|
| C0 | Todo `Ready` (Part000:623) cumple `−k(t+1) ≤ 4e(X) − k(k−1) ≤ k(t+3)` y `G[X]` tiene dispersión de grados `≤ t`. | PROBADO (dos campos leídos; §1) |
| C1 | **Techo de la interfaz en un grafo concreto.** Para `p ∈ (0,1)`, `p ≠ ½` fijo, a.a.s. en `G(n,p)` todo `Ready ∧ CanCorrect` tiene `k ≤ C(p)·log n`. No usa `Sample`. | PROBADO en papel, apoyado en T1(ii) del informe 05 (revisado por el gate 17, no por mí) (§2) |
| C2 | Por lo tanto ningún lema de selección sobre `Ready` tal como está da `(log n)^{1+c}` en todo grafo: tiene que usar la hipótesis «`F` chico» para fabricar densidad ½, o cambiar el banco. | consecuencia de C1 |
| L41 | Lema propuesto (§3): bajo `F(G) < L^{1+c}`, existe un casi-regular centrado, reparable por `t ≤ L/8` emisores y con banco instalado, de orden `≥ L^{1+c}`. | **ABIERTO**; la implicación L41 ⇒ `F(n) ≥ L^{1+c}` es PROBADA (por `Assembly.finish`) |
| S1 | Primer sublema que no sé hacer: el casi-regular centrado y reparable, sin banco. | ABIERTO |
| P1 | En `G(n,½)` el primer momento de las configuraciones `(X,Y)` de tipo `Ready` con banco constante es positivo hasta `k ≈ n^{2/3}`. | PARCIAL (heurística de grados independientes; control exacto a `k ≤ 7`) |

No hay tasa nueva. El techo de C1 es de la interfaz `Ready`, no de `F(n)`.

## 1. C0: `Ready` obliga a densidad ½ en `X`. PROBADO

Leído: `ordinary : ∀ i, total G (join x y) (x i) = d`; `center : |2d − (k+t)| ≤ 2`; `xi`, `yi`, `xy` (inyectividad y
disjunción); `total G x v = Σ_i edge G v (x i)` (Part000:215).

*Prueba.* Para cada `x`: `deg_X(x) + deg_Y(x) = d` y `0 ≤ deg_Y(x) ≤ t`, así que `deg_X(x) ∈ [d−t, d]` (dispersión `≤ t`).
Sumando, `2e(X) ∈ [k(d−t), kd]`. Con `(k+t−2)/2 ≤ d ≤ (k+t+2)/2` queda `k(k−t−2) ≤ 4e(X) ≤ k(k+t+2)`. ∎

Verificado al cierre: `edge G v w = if G.Adj v w then 1 else 0` (Part000:176), con `G : SimpleGraph` (sin lazos);
`Vertex S = S × State × Bool` (Part000:312) y `state_card = 108` (Part000:330), de donde salen los `108s` por lado de §2.

## 2. C1: en `G(n,p)`, `p ≠ ½`, `Ready ∧ CanCorrect` certifica `O(log n)`. PROBADO en papel

**Enunciado.** Sea `p ∈ (0,1)`, `p ≠ ½`, `δ = |p − ½|`, `a₀ = ⌈2 log n / log(1/p)⌉ + 1`,
`k₁ = 2 + ⌈(32/9)·log n/δ²⌉`. Con probabilidad `→ 1`, `G = G(n,p)` cumple: para todo `S, q, D, x, y, a, o, w, d, m, U, R`
con `Ready G D x y a o w d m U R` y `CanCorrect D m t`,
`k < max( 2a₀, 2 + 2(t+3)/δ, k₁ )` y, si `k ≥ 2a₀`, `t ≤ max(16, a₀/10)`. En particular `k ≤ C(p)·log n`.

*Prueba.* Dos sucesos de primer momento:
(a) no hay `P, Q` disjuntos, completos entre sí, con `|P| = |Q| = a₀`: la esperanza es
`≤ n^{2a₀}p^{a₀²} = exp(a₀(2 log n − a₀ log(1/p))) ≤ p^{a₀} → 0`;
(b) para todo `k ≥ k₁`, ningún `k`-conjunto tiene `|e(X) − p·C(k,2)| ≥ (3δ/4)·C(k,2)`: por Hoeffding y cota de unión,
`≤ Σ_{k≥k₁} 2·exp(k[log n − (9/16)δ²(k−1)]) ≤ Σ_k 2n^{−k} → 0`.
Supongamos (a), (b) y `k ≥ max(2a₀, 2 + 2(t+3)/δ, k₁)`.
- Algún `u ∈ Bool` tiene `≥ k/2 ≥ a₀` vértices `x_i` con `o_i = u`. Por `xedge` (Part000:581) son todos adyacentes a
  los `108s` vértices `a(r)` con `r.2.2 = u` (cuenta del gate 17, T2′). Por (a), `108s < a₀`.
- T1(ii) del informe 05 (`C(t,⌊t/2⌋) ≤ 108^s`, de `CanCorrect` y `radius`; pasa el gate 17 §2): `t ≤ 6,76s + log₂(t+1)`.
  Si `t ≥ 16`, `log₂(t+1) ≤ t/3` y `t ≤ 10,2·s < a₀/10`.
- Por C0, `|e(X)/C(k,2) − ½| ≤ (t+3)/(2(k−1)) ≤ δ/4`, o sea `|e(X) − p·C(k,2)| ≥ (3δ/4)·C(k,2)`: contradice (b). ∎

**Qué dice.** En `G(n,¼)` (donde `F` es polinomial) la mitad «muestra + banco» de la prueba no puede certificar más de
`C·log n` vértices con `C` fijo (`≈ 57` en `p = ¼`: es `k₁` con `δ = ¼`). Es coherente con el Lean: `exclude` (Part001:1378) sólo
llama a `SampleConstruction` bajo `Pool.Conclusion`, que sale de `PoolLemma` con la hipótesis «todo regular
`≤ C log`»; y `SplitLemma` (Part000:543) es una dicotomía «regular directo de `⌈A log n⌉` o `RefSplit`». En `G(n,¼)` la
rama directa tiene que hacer el trabajo. Leí esos tres enunciados, no sus pruebas.

**Qué no dice.** No es techo de la rama directa (`Plan.finish`), ni de un banco con otro centrado. `center` es forzado
por *este* diseño: cada vértice de banco ve un lado entero de `X` (`≈ k/2`), y la segunda cláusula de `Correct`
(Part000:430) le pide grado `d + s`. Un banco con `r > 2` lados podría centrar en `p ≠ ½`: no lo estudié (ABIERTO).

**Diferencia con el gate 17.** `no_bound` muestra que `Ready ∧ CanCorrect` no acota `k` *en algún grafo*. C1 muestra
que sí lo acota, en `O(log n)`, *en `G(n,p)` con `p ≠ ½`*. Las dos cosas son compatibles: `X` tiene que ser un conjunto
de densidad ½, y eso existe o no según el grafo.

## 3. El lema propuesto (punto 1 del encargo)

> **Lema L41(c)** (ABIERTO). Sea `c ∈ (0,1)`. Existe `n₀(c)` tal que para todo `n ≥ n₀` y todo grafo `G` de `n`
> vértices con `F(G) < L^{1+c}` existen tipos finitos `S, X, Y`, `q, m ∈ ℕ`, `D : Design q S` con
> `CanCorrect D m |Y|`, y `x, y, a, o, w, d, U, R` con `Ready G D x y a o w d m U R` y `|X| ≥ L^{1+c}`.

**L41(c) ⇒ `F(n) ≥ (log n)^{1+c}` para `n ≥ n₀(c)`. PROBADO:** `Assembly.finish` (Part000:647, compilado) da un
regular inducido de `k + t + 2s ≥ L^{1+c}` vértices, contra la hipótesis. No pasa por `HasSample`, así que no lo toca
la cota `k < (s+1)^{4/3}` del gate 17. Primer blanco razonable: `c = 1/4`; **ningún valor de `c` está sostenido por
una prueba**.

Por qué con esta forma y no otra:
- Enunciado sobre `G` y no sobre `Pool.Conclusion`: la cadena `Rich.reservoir → PoolLemma` usa `Bad C` con `C`
  constante, y con `g = L^{1+c}` sus `ρ, σ` caen como potencias de `L` (informe 05, R1) y los `∀ᶠ` no son uniformes
  (cabecera de `AGENTS.md`: lectura `exp₄`). Un lema que entre después de esa cadena hereda ese cuello.
- La hipótesis `F(G) < L^{1+c}` no se puede quitar (C1: `G(n,¼)`).
- No se puede probar eligiendo `X` sin mirar las aristas hacia el pool de `Y`: en `G(n,½)` eso da `k = O(tL/log t)` (gate
  17 §4.1, PROBADO allí) con `t ≤ max(16, a₀/10)`, o sea `k = O(L²/log L)`: alcanza para `c < 1`, no para `n^c`.

Condiciones necesarias de L41 (PROBADAS, de C0, T1(ii) y T2′): `X` tiene densidad `½ ± (t+3)/(2(k−1))` y dispersión
`≤ t`; `t ≤ 6,76s + log₂(t+1)`; `G ⊇ K_{⌈k/2⌉,108s}`; `|Σ_y z_y| ≤ ts` (gate 17 §3).

## 4. Primer paso que no sé hacer (punto 2) y qué falta para `n^c` (punto 3)

> **Sublema S1(c)** (ABIERTO). Existe `n₀` tal que todo `G` de `n ≥ n₀` vértices con `F(G) < L^{1+c}` contiene `X, Y`
> disjuntos y `d` par con `k = |X| ≥ L^{1+c}`, `2 ≤ t = |Y| ≤ L/8`, `|2d − (k+t)| ≤ 2`,
> `deg_{X∪Y}(x) = d` para todo `x ∈ X`, y, con `z_y = d − deg_{X∪Y}(y)` y `z̄` su media,
> `|z̄| ≤ 4t` y `Σ_y (z_y − z̄)² ≤ (L/100)²`.

S1 es `ordinary + center + scatter` con `R = L/50`. No incluye el banco (S2: `216s` vértices con las trazas de
`Installed` y `CanCorrect D m t`; `Bank.universal`, Part004:1303, da el diseño, y falta encontrarlo instalado en `G`).
Por qué no lo sé hacer: no conozco ningún mecanismo que, de «`F` chico», saque un `k`-conjunto de densidad ½ con
dispersión `≤ L/8 ≪ √k`. La prueba formal lo consigue a escala `k = A·L` por la vía de rango bajo (`RefSplit`), y elige
`ω` por segundo momento, que da déficits `≈ √k` (gate 17 §3). En el repo es el mismo objeto que el endgame (Q) de
`AGENTS.md` («spread ≤ 1 = #82 localizado») con holgura `t` en vez de 1: **no es más fácil que nada conocido**.
No encontré en `MAPA.md` ni en `review/enjambre/06_…` (hojeados, no leídos enteros) un intento con esta forma exacta.

**Para `n^c`.** Hace falta `K_{⌈k/2⌉,108s} ⊆ G` con `k = n^c`. En grafos sin `K_{a₀,a₀}`, `a₀ = O(L)`, eso fuerza
`108s < a₀` y `t ≤ a₀/10`: un `X` de `n^c` vértices con dispersión `O(log n)` y densidad ½, reparado exactamente por
`O(log n)` emisores. Se rompe en dos lugares: (i) elegir `X` primero es imposible (`k = O(L²/log L)`), hay que elegir
`X` mirando a `Y`, y la prueba formal no tiene herramienta para eso (`Comparison` controla medias y pares, no una
condición exacta sobre `n^c` filas a la vez); (ii) en `G(n,p)`, `p ≠ ½`, es falso (C1), así que la rama directa tendría
que dar `n^c`, y el informe 05 (T5, sobre `Pretrial`) la topa en `(L/15000)^{64/63}` con los exponentes escritos.
En `G(n,½)` el conteo no lo prohíbe (§5): el obstáculo es de método, no de existencia.

## 5. Control (punto 4)

**(a) Exacto, `k ≤ 7`.** Probabilidad de que los `k` vértices de `X` tengan el mismo grado en `X ∪ Y` (aristas `XX` y `XY`
uniformes), por enumeración de `G[X]`, contra `Σ_d (C(k+t−1,d)/2^{k+t−1})^k` (grados independientes). El cociente queda
en `1,23–1,33`; la columna «centrada» pide además `|2d−(k+t)| ≤ 2`. C0 se comprobó en todas: 0 violaciones.
(La primera corrida dio violaciones porque codifiqué la cota superior como `k(t+1)`; la correcta es `k(t+3)`.)

```
k t  P_exacta  P_centrada  aprox_indep  cociente  violaciones_C0
3 2 1.0938e-01 7.8125e-02 8.4473e-02 1.295 0
4 2 2.6855e-02 2.4109e-02 2.0267e-02 1.325 0
5 2 5.8231e-03 4.1790e-03 4.4092e-03 1.321 0
6 2 1.1557e-03 1.0466e-03 8.7500e-04 1.321 0
4 4 1.5533e-02 1.3721e-02 1.2647e-02 1.228 0
5 4 3.2031e-03 2.2555e-03 2.5617e-03 1.250 0
6 4 6.1115e-04 5.4698e-04 4.8350e-04 1.264 0
7 2 2.1299e-04 1.5555e-04 1.6260e-04 1.310 0
```

**(b) Primer momento en `G(n,½)`, heurístico.** Con banco constante (el de `no_bound`: `t = 2`), los pools tienen `Θ(n)`
vértices. `log₂ E ≈ log₂C(n,k) + log₂C(n,t) + (k/2)log₂(2/(π(k+t−1))) + t·log₂(min(1,(2s+1)√(2/(π(k+t−1)))))`.
Positivo hasta `k ≈ n^{2/3}` y negativo después (a `n = 2^{20}` el cruce todavía no se ve: tamaño finito):

```
n=2^40 k=n^0.25 log2E=2.681e+04     n=2^80 k=n^0.25 log2E=5.360e+07
n=2^40 k=n^0.50 log2E=1.166e+07     n=2^80 k=n^0.50 log2E=2.322e+13
n=2^40 k=n^0.66 log2E=1.343e+08     n=2^80 k=n^0.66 log2E=1.503e+16
n=2^40 k=n^0.70 log2E=-2.370e+08    n=2^80 k=n^0.70 log2E=-2.077e+17
```

No prueba existencia (falta segundo momento, y la aproximación de independencia sólo está controlada a `k ≤ 7`). El
exponente `2/3` coincide con lo que recuerdo de Krivelevich–Sudakov–Wormald para `G(n,½)`: **cita de memoria, no
leída acá**. L41 tendría que cumplir esto y lo cumple: no hay obstrucción de conteo en `p = ½`; en `p ≠ ½` sí (C1).

Script (Python 3, biblioteca estándar, 5 s, un núcleo):

```python
import itertools, math
from math import comb, log, pi
def exacto(k,t):
    pares=list(itertools.combinations(range(k),2)); M=len(pares)
    tot=0; totc=0; viol=0
    for mask in range(1<<M):
        deg=[0]*k
        for b,(i,j) in enumerate(pares):
            if mask>>b&1: deg[i]+=1; deg[j]+=1
        e=sum(deg)//2
        for d in range(0,k+t):
            w=1
            for x in range(k):
                h=d-deg[x]
                if h<0 or h>t: w=0; break
                w*=comb(t,h)
            if w:
                tot+=w
                if abs(2*d-(k+t))<=2:
                    totc+=w
                    if not (-k*(t+1) <= 4*e-k*(k-1) <= k*(t+3)): viol+=1
    return tot/2**(M+k*t), totc/2**(M+k*t), viol
def indep(k,t):
    m=k-1+t
    return sum((comb(m,d)/2**m)**k for d in range(m+1))
for k,t in [(3,2),(4,2),(5,2),(6,2),(4,4),(5,4),(6,4),(7,2)]:
    p,pc,v=exacto(k,t); a=indep(k,t)
    print(k,t,"%.4e %.4e %.4e %.3f %d"%(p,pc,a,p/a,v))
def lg2E(n,k,t=2,s=6):
    lc=lambda N,r: (r*log(N)-math.lgamma(r+1))/log(2)   # log2 de N^r/r!, cota superior de C(N,r)
    P1=0.5*math.log2(2/(pi*(k+t-1)))
    Py=math.log2(min(1.0,(2*s+1)*math.sqrt(2/(pi*(k+t-1)))))
    return lc(n,k)+lc(n,t)+k*P1+t*Py
for e in (20,40,80):
    n=2**e
    for a in (0.25,0.5,0.6,0.66,0.7):
        print("n=2^%d k=n^%.2f log2E=%.3e"%(e,a,lg2E(n,int(n**a))))
```

## 6. Formato pedido

**Qué queda probado.** C0 (densidad ½ y dispersión `≤ t` en todo `Ready`). C1 (techo `O(log n)` de `Ready ∧ CanCorrect`
en `G(n,p)`, `p ≠ ½`), en papel y dependiendo de T1(ii) del informe 05. La implicación L41 ⇒ `F(n) ≥ L^{1+c}`.

**Qué no.** L41 y S1, para ningún `c`. Que la rama directa pueda pasar de `L^{64/63}`. Que un banco con otro centrado
evite C1. La existencia en `G(n,½)` (sólo primer momento heurístico). No hay techo para «la arquitectura» entera.

**Primer paso que falla o falta.** S1: sacar de «`F(G) < L^{1+c}`» un `k`-conjunto de densidad ½ y dispersión
`≤ L/8` con reparación exacta. La selección por segundo momento del Lean da dispersión `√k`.

**Siguiente paso concreto.** (1) Gate de C1: buscar si `edge`, `Vertex S` y `xedge` dicen lo que usé (leí `xedge` y
`side`; el `108s` por lado lo tomé del gate 17). (2) Leer `Plan.finish` (Part016:1967) y decidir si la rama directa
tiene un análogo de `center`; si no lo tiene, el camino a `L^{1+c}` en grafos sin estructura pasa por ahí y no por
el banco. (3) Diseñar un banco de `r` lados que centre en densidad `p` y repetir C1 contra él.

**Fuentes.** *Leído en el Lean:* Part000:201–220, 319, 418–432, 500–560, 573–587, 623–649; Part001:1348–1410;
Part004:1303–1306. *Leído en el repo:* gate 17 entero; informe 05 hasta §3.2. *Dado por bueno:* T1(ii), T5 y R1 del
informe 05; `product_bound`, `no_bound` y la cota de conteo del gate 17; `Assembly.finish`. *No leído:* informes A–L de
`review/2026-12-23/`, `MAPA.md` y el archivo histórico (sólo la cabecera de `AGENTS.md`), por el plazo. *Mío:* C0, C1,
L41, S1 y el control.

ESTADO: PARCIAL — el lema L41 queda enunciado y su sublema S1 abierto; lo probado es un techo parcial: `Ready` obliga a densidad ½ en `X`, y en `G(n,p)` con `p ≠ ½` la interfaz `Ready ∧ CanCorrect` certifica sólo `O(log n)`.
