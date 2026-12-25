# 96 · Refutador de la ruta «La escalera de spread»

Autor: Claude Fable 5.2, un agente, sin subagentes. **Sin gate.** 24/12/2026. Sesión retomada tras un corte; la
primera sesión no dejó archivo; lo de abajo es de la segunda (15 minutos) y la tercera (control y citas).
No leí `82_ruta_escalera_de_spread.md`: no está en mi carpeta. `~/howe82` no se usó.

## 1. El núcleo con cuantificadores

`spread(H) = Δ(H) − δ(H)`. `g_s(n)` = el mayor `m` tal que **todo** grafo de `n` vértices tiene un inducido de orden
`≥ m` y spread `≤ s`. El núcleo dice tres cosas:

- (a) `g_0 = F`. Definición. Vale.
- (b) «Se conoce `g_{√n}(n) = Ω(n)`».
- (c) Existen `c, c' > 0` y `n_0` tales que para todo `n ≥ n_0` y todo `1 ≤ s ≤ n`: `g_s(n) ≥ n^c·s^{c'}`.
  En particular `g_1(n) ≥ n^c`.

No es vacuo ni trivial. Tal como está escrito es **falso en la premisa (b)**, y eso acota (c).

## 2. Qué queda probado

**Teorema R (PROBADO en papel, prueba completa abajo, sin gate).** Para todo `n` grande y todo `s ≥ 0`,

`g_s(n) < max( 30·(n² ln n)^{1/3} , √(18·n·s) )`.

Constantes absolutas, sin optimizar. Consecuencias:

- **(b) REFUTADA:** `g_{√n}(n) ≤ √18·n^{3/4}`. Para tener `g_s(n) = Ω(n)` hace falta `s = Ω(n)`.
- **(c) acotada:** con `s = n^σ`, hace falta `c + c'σ ≤ max(2/3, (1+σ)/2)` para todo `σ ∈ [0,1]`; o sea
  `c + c'/3 ≤ 2/3` y `c + c' ≤ 1`. La interpolación «de `F` a lineal en `s = √n`» no existe; lo más que puede
  existir es de `g_1` a lineal en `s = n`.
- (c) con `c` chico **no queda refutada**: a `s = 1` el teorema sólo da `g_1(n) ≤ 30·(n² ln n)^{1/3}`.

**Testigo.** `x_i = 1/2 + i/(2n)`, `i = 1..n`; aristas independientes con `P(ij) = x_i·x_j ∈ [1/4, 1]`
(grafo aleatorio de rango uno, tipo Chung–Lu denso).

**Prueba.** Fijo `S` con `|S| = m ≥ 20`, ordenado por índice. `T` = los `⌊m/4⌋` de índice más alto, `B` = los
`⌊m/4⌋` más bajos. Para `t ∈ T`, `b ∈ B` la diferencia de índices es `≥ m/2`, así que `x_t − x_b ≥ m/(4n)`.
Con `d = d_S` el grado inducido y `Σ = Σ_{j∈S} x_j ≥ m/2`:

`E d(t) − E d(b) = x_t(Σ − x_t) − x_b(Σ − x_b) = (x_t − x_b)(Σ − x_t − x_b) ≥ m(m−2)/(8n) =: Δ ≥ m²/(9n)`.

Supongo `Δ ≥ 2s` (se cumple si `m ≥ √(18ns)`). Si `spread(G[S]) ≤ s`, entonces para todo `t, b`:
`dev(t) − dev(b) ≤ s − Δ ≤ −Δ/2`, con `dev = d − E d`. Luego o bien **todo** `t ∈ T` tiene `dev(t) ≤ −Δ/4`, o bien
**todo** `b ∈ B` tiene `dev(b) ≥ Δ/4` (si no, un `t` y un `b` dan diferencia `> −Δ/2`). En el primer caso
`X = Σ_{t∈T} d(t)` cumple `X − EX ≤ −|T|Δ/4`. `X` es suma de indicadores de aristas independientes, con peso 1
(par `T`–`S∖T`) o 2 (par dentro de `T`), a lo sumo `|T|·m` términos. Hoeffding:

`P ≤ exp(−2(|T|Δ/4)² / (4|T|m)) = exp(−|T|Δ²/(32m)) ≤ exp(−Δ²/160) ≤ exp(−m⁴/(12960·n²))`,

usando `|T| ≥ m/5`. El segundo caso es simétrico. Unión sobre los `≤ exp(m ln n)` conjuntos de tamaño `m`:
la probabilidad de que alguno tenga spread `≤ s` es `≤ 2·exp(m ln n − m⁴/(12960 n²)) ≤ 2·exp(−m ln n)` si
`m³ ≥ 25920·n² ln n`, y `30³ = 27000`. Sumando sobre `m ≥ M := max(30(n² ln n)^{1/3}, √(18ns))` da `o(1)`.
Existe entonces un grafo sin inducido de orden `≥ M` y spread `≤ s`. ∎

Dónde buscar el error: (i) la cota `|T| ≥ m/5` pide `m ≥ 20`; (ii) Hoeffding con rangos `≤ 2` y `≤ |T|m`
términos; (iii) el paso «todo `t` o todo `b`». Los revisé una vez; no hay segunda lectura ajena.

En ese mismo grafo la cota es del orden correcto para `s ≥ n^{1/3}`: una ventana de `√(ns)` índices consecutivos
tiene spread esperado `O(s)` (no lo escribí con desviaciones: PARCIAL).

**Alcance numérico del Teorema R.** La rama `30(n² ln n)^{1/3}` es menor que `n` recién desde `n ≈ 3,6·10⁵`;
la rama `√(18ns)` con `s = √n` es menor que `n` desde `n > 324`. Es un enunciado asintótico.

**Cota inferior trivial (PROBADO, una línea).** `g_s(n) ≥ max(F(n), min(n, s+1))`: cualquier conjunto de `s+1`
vértices tiene spread `≤ s`. O sea que la interpolación con `c = 0, c' = 1` es trivial y todo el contenido del
núcleo es `c > 0`. Para `n^{1/3} ≤ s ≤ n` queda la ventana `s + 1 ≤ g_s(n) ≤ √(18ns)`.

**Lo que el repo sí tiene en lugar de (b)** (leído en `documentos/factory_2026-11-13/P/INFORME.md`, P4 y P5; la
fuente AKS Thm 1.2 **no la leí acá**): para `η > 0` fijo hay `Y` con `|Y| ≥ c(η)n` y `spr ≤ η|Y|`, es decir
`g_{ηn}(n) ≥ c(η)·n`. Es compatible con el Teorema R (`g_{ηn} ≤ √(18η)·n`) y es el extremo correcto de la
escalera: **spread lineal, no `√n`**. P5 ya dice que por debajo de `s ≈ √(m ln m)` «no hay herramienta», y P4 que
#82 equivale al endgame en spread lineal. `MAPA.md` (bloque OBJETIVO 13/11): «La técnica de AKS es un halving
unilateral de `Δ`; no cruza al spread (P1; barrera `H_r`)».

**Control chico (MEDIDO, no prueba nada asintótico).** En el testigo, un pelado codicioso (saca el vértice de
grado más lejano a la mediana) sobre ventanas de índices consecutivos. Da una cota **inferior** del mayor inducido
de spread `≤ s` en ese host; no certifica el máximo. Python puro, 3,9 s, un núcleo, semilla 96.

| `n` | `s` | codicioso | codicioso / `√(n(s+1))` |
|---|---|---|---|
| 400 | 0 / 1 / 7 / 20 / 80 | 27 / 29 / 79 / 144 / 294 | 1,35 / 1,03 / 1,40 / 1,57 / 1,63 |
| 800 | 0 / 1 / 9 / 28 / 40 / 160 | 36 / 42 / 120 / 245 / 298 / 597 | 1,27 / 1,05 / 1,34 / 1,61 / 1,65 / 1,66 |
| 1600 | 0 / 1 / 12 / 40 / 80 / 320 | 33 / 39 / 191 / 412 / 611 / 1168 | 0,82 / 0,69 / 1,32 / 1,61 / 1,70 / 1,63 |

Lectura: para `s ≥ n^{1/3}` el codicioso sigue la forma `≈ 1,6·√(ns)` en los tres tamaños, que es la forma de la
cota superior del Teorema R (cuya constante `√18 ≈ 4,24` no se alcanza). A estos `n` la cota del teorema supera `n` en todas las filas (2958, 4870 y 7989 contra 400, 800 y 1600), así
que el control **no** verifica el teorema: sólo muestra que la forma `√(ns)` no es un artefacto de la prueba.
Las filas `s = 0, 1` no dicen nada (codicioso débil).

```python
import random, math
random.seed(96)
def host(n):
    x=[0.5+i/(2*n) for i in range(1,n+1)]
    adj=[set() for _ in range(n)]
    for i in range(n):
        xi=x[i]
        for j in range(i+1,n):
            if random.random()<xi*x[j]: adj[i].add(j); adj[j].add(i)
    return adj
def peel(adj,idx,s):
    # greedy: saca el vertice de grado mas lejano de la mediana hasta spread<=s.
    # Da una cota INFERIOR del mayor inducido de spread<=s en este host; no certifica el maximo.
    S=set(idx); d={v:len(adj[v]&S) for v in S}
    while True:
        vals=sorted(d.values())
        if vals[-1]-vals[0]<=s: return len(S)
        med=vals[len(vals)//2]
        v=max(S,key=lambda u:abs(d[u]-med))
        S.remove(v); del d[v]
        for u in adj[v]:
            if u in d: d[u]-=1
for n in (400,800,1600):
    adj=host(n)
    for s in (0,1,int(round(n**(1/3))),int(n**0.5),n//20,n//5):
        best=0
        for c in (0.5,1,2,4):
            m=min(n,max(8,int(c*math.sqrt(n*max(s,1)))))
            for st in (0,(n-m)//2,n-m):
                best=max(best,peel(adj,range(st,st+m),s))
        best=max(best,peel(adj,range(n),s))
        print(f"n={n} s={s:4d} greedy={best:5d} greedy/sqrt(n(s+1))={best/math.sqrt(n*(s+1)):.2f} n^(2/3)={n**(2/3):6.1f} cotaR={max(30*(n*n*math.log(n))**(1/3),math.sqrt(18*n*s)):8.1f}",flush=True)
```

## 3. Qué no

- **`g_1(n) ≥ n^c`: ABIERTO.** No lo refuté ni lo vi probado. De la prueba de Howe sólo sale `g_1 ≥ F = ω(log n)`.
  Tampoco sé si `g_1(n) = O(n^{1/2+o(1)})`: el Teorema R da `n^{2/3}` y no revisé qué da la construcción de AKS
  para spread 1.
- **Los otros candidatos del encargo no matan nada, y digo por qué en vez de correrlos** (argumentos de una línea,
  PROBADO salvo donde se indica):
  - `G ⊔ Ḡ`: un inducido de `G` lo es de `G ⊔ Ḡ`, así que `g_s` del host no baja respecto de `G`. Sirve para
    diluir densidad, no para bajar `g_s`.
  - `Q_t[G]` (sustitución): contiene a `G` y a `Q_t` como inducidos; misma razón.
  - Paley y circulantes primos: regulares, `g_s = n`.
  - `G(n,½)`: el primer momento da a lo sumo orden `(n(s+1))^{2/3}` (cuenta heurística mía, **PARCIAL**), peor
    que el testigo de rango uno para `s ≥ n^{1/3}`. «`F(G(n,½)) ≈ n^{2/3}`» es cita de memoria (KSW), sin leer acá.
  - Incidencia y código-ventana: **no hechos**.
- **Lo que la escalera no da aunque valiera:** `g_1 ≥ n^c` no implica `F ≥ n^c`. Falta el endgame (Q) en spread
  `≤ 1`, que `AGENTS.md` llama «#82 localizado», con techo `F ≤ m^{2/3+o(1)}` para el uniforme de spread `≤ 2`
  (`MAPA.md`, Teorema A, gate de un agente). Y el caso mínimo Q₀ (`R − v` tiene spread 1) recién quedó probado como
  corolario cualitativo de Howe, sin tasa.
- `historia/PARA_EL_QUE_SIGA_archivo_2026-10-08.md`: su cabecera del 21/08 presenta la reducción por spread como
  «puerta no capeada» (paper A). No encontré ahí un entierro de la interpolación en `s`; busqué `spread` y leí sólo
  las primeras coincidencias.

## 4. Primer paso que falla

La premisa (b). El inducido con spread `√n` y orden lineal no existe en general: en el testigo, `m` vértices
obligan a una diferencia de grado esperado `≈ m²/(8n)`, y compensarla con fluctuaciones cuesta `exp(−m⁴/n²)`
contra `exp(m ln n)` elecciones. Si quien propuso la ruta usaba otra noción de spread (por ejemplo respecto del
grado en el host, o un desvío cuadrático medio), (b) hay que reenunciarla: con `Δ − δ` es falsa.

## 5. Forma más débil que todavía daría `n^c`

`g_1(n) ≥ n^c` **más** el endgame (Q): todo grafo de `m` vértices con spread `≤ 1` tiene `F ≥ m^γ`. Las dos
están abiertas; la segunda es la que el repo ya identificó como el problema localizado. La interpolación en `s`
no aporta nada a eso: todo el contenido está en `s ∈ {0, 1}`.

## 6. Siguiente paso concreto

1. Gate del Teorema R por otro modelo (son 15 líneas).
2. Reenunciar la escalera con el extremo que el repo sí tiene, `g_{ηn}(n) ≥ c(η)n` (P4), y la restricción
   `c + c'σ ≤ max(2/3, (1+σ)/2)`. El encargo 82 trae (b) en su enunciado, sin fuente.
3. Pregunta nueva y concreta que deja el Teorema R: ¿vale `g_s(n) ≥ c·√(ns)` para `n^{1/3} ≤ s ≤ n`? Hoy la
   ventana es `[s+1, √(18ns)]`. A `s = ηn` es P4; para `s = o(n)` no hay nada. No la ataqué.

ESTADO: REFUTADO — la premisa `g_{√n} = Ω(n)` es falsa (`g_{√n} ≤ √18·n^{3/4}`, testigo de rango uno, prueba escrita sin gate) y la interpolación queda acotada por `c + c'/3 ≤ 2/3`; el caso `g_1 ≥ n^c` sigue ABIERTO, no refutado.
