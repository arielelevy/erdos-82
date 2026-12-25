# 79 · De «regular menos un vértice» a todo grafo (TR cuantitativa)

Autor: Claude Fable 5.2, un agente, sin gate. Enjambre del 24/12, objetivo `17442acd`. Sesión cortada dos veces por
límite de uso; el tiempo útil fue de unos 20 minutos. `~/howe82` existe; no hizo falta leerlo.

Notación: `q(m) = min F(R − v)` sobre los regulares `R` de `m` vértices y `v ∈ V(R)` (la de
`documentos/objetivo_2026-11-13/B/FILTRO_2.md` §2). `f` es no decreciente (todo grafo de `n+1` vértices contiene uno
de `n`). `F₀(G)` = mayor orden de un inducido de `G` isomorfo a algún `R − v` con `R` regular; `f₀(n) = min F₀`.

## Leído en la fuente / dado por bueno

- Leído (por grep, no entero): `FILTRO_2.md` §2, §7 (TR, REG-ind, hueco de los rectángulos, l. 63, 104, 163–169,
  187–191); líneas de estado de `review/enjambre/07_…` y `36_…`.
- Dado por bueno: la cabecera de `AGENTS.md` (Q₀ probada como corolario de Howe; `f = O(√n)`; `Q_t[G]` sube `F` en
  `≤ 2t`; `F(G ⊔ Ḡ) ≤ 2F(G)`); KSW para `G(n,½)` no se releyó.

## 1. Enunciado preciso del primer lema

**TR(c)** (forma cuantitativa del núcleo): para toda `g: ℕ → ℝ` no decreciente con `g(m) ≤ q(m)` para todo `m`, vale
`f(n) ≥ g(⌈n^c⌉)` para todo `n ≥ n₀(c)`.

**Lema L′(c)** (primer lema): para todo `n ≥ n₀(c)` existen `m ≥ n^c`, un regular `R` de `m` vértices y `v` con
`F(R − v) ≤ f(n)`. Exponente que daría: de `q(m) ≥ m^γ` saldría `f(n) ≥ n^{cγ}`.

**Proposición 1 (PROBADO, elemental, escrita acá).** Para cada `c > 0`: TR(c) ⟺ L′(c).
(⇐) `g(⌈n^c⌉) ≤ g(m) ≤ q(m) ≤ F(R − v) ≤ f(n)`. (⇒) Tomar `g(m) = min_{m′ ≥ m} q(m′)` (mínimo de enteros positivos,
se alcanza); es no decreciente y `≤ q`; TR da `f(n) ≥ q(m′)` con `m′ ≥ n^c`. ∎

O sea: el núcleo no es un teorema de transferencia sino un **enunciado de existencia de regulares con `F(R − v)`
chico**. Que Q₀ sea cierta (Howe) no aporta nada a L′: L′ pide cota *superior* de `q`, y Q₀ es cota *inferior*.

## 2. Qué queda probado

**Proposición 2 (PROBADO).** Si `f(n) ≥ n^a` para todo `n` grande, vale L′(a).
Prueba: `m = ⌊f(n)⌋ + 1 ≥ n^a` y cualquier regular de `m` vértices tiene `F(R − v) ≤ m − 1 ≤ f(n)`. ∎
Es decir: en el régimen potencia, L′ es cierto por una razón que **usa la conclusión**; no sirve como ruta.

**Proposición 3 (PROBADO).** L′(c) sólo devuelve, sin cota inferior nueva de `q`, la trivialidad
`f(n) ≥ q(m) ≥ f(m − 1) ≥ f(⌈n^c⌉ − 1)`. Todo el contenido está en la hipótesis `q ≥ g`.

**Proposición 4 (PROBADO).** `F(G) − 1 ≤ F₀(G)` y `F(G) ≥ q(F₀(G) + 1)`; por lo tanto `f(n) ≥ min_{m ≥ f₀(n)+1} q(m)`.
Prueba: si `U` induce un `d`-regular, `U − u` es `R − v` con `R = G[U]`. Si `H ≅ R − v` es inducido en `G`,
`F(G) ≥ F(H) ≥ q(|H| + 1)`. ∎

**Corolario (PROBADO).** El **Lema I(c)**: «todo grafo de `n` vértices tiene un inducido de `≥ n^c − 1` vértices con
sucesión de grados `(d^{k−1−d}, (d−1)^{d})` (o sea `≅ R − v`)» implica L′(c) y por lo tanto TR(c). Y I(c) es
*necesario* para `f ≥ n^c` (Prop. 4). I(c) es la única forma no vacua que encontré: es el paso (P) de paper A
(bajar a spread ≤ 1) con conteo exacto de grados, seguido del endgame (Q) restringido a la clase `R − v`.

## 3. Qué no

- **L′(c) incondicional: ABIERTO.** En el régimen que importa (si `f` fuera `n^{o(1)}`), L′(c) dice
  `q(m) ≤ f(m^{1/c})`; para `f` de crecimiento lento esto es `q(m) ≤ D·f(m)`: es exactamente REG-ind/TR de
  `FILTRO_2.md` (l. 63), cuyo regularizador **no está construido** (§7 de esa nota: «falta elegir un cruce con los
  márgenes prescritos que impida todos los rectángulos grandes capaces de cancelar las dos secuencias de grados»).
  La versión cuantitativa no esquiva ese hueco: lo hereda tal cual.
- **I(c): ABIERTO.** No lo probé ni lo refuté. No leí Alon–Krivelevich–Sudakov («nearly regular induced
  subgraphs»); no afirmo que lo dé ni que no.
- La frase del encargo «TR se puede probar ahora en forma cuantitativa»: **no se sostiene** con lo que hay. Lo que
  Howe da es A y B ciertas, luego `A ⇔ B` trivialmente; eso no produce ningún `c`.

## 4. Testigos, uno por uno (contra L′ y contra I)

| testigo | qué exige | estado |
|---|---|---|
| `G(n,½)` | `F ≍ √n` (dado por bueno) ⟹ L′(½) trivial por Prop. 2; I(c) necesita `c ≤ ½` | sobrevive, sin contenido; **fija `c ≤ ½` para I** (PARCIAL: depende de KSW sin releer) |
| `G ⊔ Ḡ` | `n → 2n`, `F ≤ 2F(G)` | sobrevive: L′ con pérdida constante `D = 2` es invariante (PROBADO dado el dato de cabecera) |
| `Q_t[G]` | `F` sube `≤ 2t`, `n` se multiplica | sobrevive con pérdida `D = D(t)`; con `t` creciente la pérdida no es constante: **ABIERTO** |
| Paley, circulantes primos | son regulares: `F = n`, no son testigos de `f` chico sino candidatos a `R` | como `R` son **inútiles**: `F(R − v) ≥ (m−1)/2` (SRG, candidata de cabecera) y `≥ √m` en transitivos de orden potencia de primo (07, gate 36). Ningún `R` conocido baja de `√m` |
| «código-ventana» | host en clase (H2); su `F` no está medido en el repo que leí | **ABIERTO**, no evaluado |

Observación (PARCIAL): todas las familias de `R` con cota conocida dan `F(R − v) ≥ √m`, y `f(n) ≤ C√n`. Para que
L′(c) no sea la trivialidad de la Prop. 2 haría falta un `R` con `F(R − v) < √m`, o sea `q(m) = o(√m)`: eso es
más fuerte que lo que hay (07: `√m` en transitivos; cabecera: `q(m) ≤ m^{2/3+o(1)}` condicional).

## 5. Primer paso que falla o falta

El **regularizador**: dado `G` de `n` vértices, construir `R` regular de `m ≥ n^c` vértices y `v` con
`F(R − v) ≤ D·F(G)`. Falla en el mismo punto que `FILTRO_2.md` §7: al completar `G[S]` (con `|S| = n^c`, grados
casi iguales) con un gadget `T`, un inducido regular `U = U_S ∪ U_T` sólo obliga a que `G[U_S]` tenga spread
`≤ |T|`-controlado, y de spread acotado a regular es el endgame (Q) abierto. Variante por inducidos (Lema I): falta
el paso (P) con conteo exacto.

## 6. Control chico

Corrido (Python 3, biblioteca estándar, un núcleo, segundos): enumeración exhaustiva de todos los grafos
etiquetados de `n ≤ 7` vértices. Calcula `f(n)`, `f₀(n)` y `q(n+1)` (mínimo de `F` sobre los grafos de `n` vértices
que son `R − v`), y cuenta violaciones de `F₀ ≥ F − 1`. **No prueba nada asintótico**; sólo controla las
definiciones y las desigualdades de la Prop. 4 y `q(m) ≥ f(m−1)`.

| `n` | `f(n)` | `f₀(n)` | `q(n+1)` | violaciones de `F₀ ≥ F−1` |
|---|---|---|---|---|
| 1 | 1 | 1 | 1 | 0 |
| 2 | 2 | 2 | 2 | 0 |
| 3 | 2 | 3 | 2 | 0 |
| 4 | 2 | 3 | 2 | 0 |
| 5 | 3 | 3 | 4 | 0 |
| 6 | 3 | 3 | 4 | 0 |
| 7 | 4 | 4 | 4 | 0 |

Lectura (MEDIDO, `n ≤ 7`): `q(m) ≥ f(m−1)` sin fallas (el `assert` final pasa); `q(6) = q(7) = 4 > f = 3`, o sea
que a estos tamaños los `R − v` **no** son extremales; `f₀` no se despega de `f` (`f₀ = f` en `n = 5, 6, 7`), así
que el control no muestra ninguna ventaja del Lema I sobre el problema original. A `n ≤ 7` no se puede leer
exponente alguno. No se cotejó contra el censo de `B/TABLAS.md` (`q(13) = q(14) = 5`), que queda fuera del alcance.

```python
import itertools,sys
def graphs(n):
    pairs=[(i,j) for i in range(n) for j in range(i+1,n)]
    for mask in range(1<<len(pairs)):
        adj=[0]*n
        for b,(i,j) in enumerate(pairs):
            if mask>>b&1: adj[i]|=1<<j; adj[j]|=1<<i
        yield adj
def stats(adj,n):
    F=0;F0=0
    for U in range(1,1<<n):
        k=bin(U).count("1")
        if k<=F and k<=F0: continue
        ds=[bin(adj[i]&U).count("1") for i in range(n) if U>>i&1]
        mn,mx=min(ds),max(ds)
        if mn==mx: F=max(F,k)
        # R-v con R d-regular: k vertices, d de grado d-1 y k-d de grado d
        if (mn==mx and mx in (0,k-1)) or (mx-mn==1 and ds.count(mn)==mx) :
            F0=max(F0,k)
    return F,F0
N=int(sys.argv[1]); f={};f0={};q={}
for n in range(1,N+1):
    f[n]=n;f0[n]=n;q[n+1]=None;bad=0
    for adj in graphs(n):
        F,F0=stats(adj,n)
        f[n]=min(f[n],F);f0[n]=min(f0[n],F0)
        if F0<F-1: bad+=1
        ds=[bin(a).count("1") for a in adj]; mn,mx=min(ds),max(ds)
        isRv = (mn==mx and mx in(0,n-1)) or (mx-mn==1 and ds.count(mn)==mx)
        if isRv: q[n+1]=F if q[n+1] is None else min(q[n+1],F)
    print(n,"f",f[n],"f0",f0[n],"q(n+1)",q[n+1],"viol F0<F-1:",bad,flush=True)
for n in range(1,N+1):
    assert q[n+1]>=f[n]
```

Invocación: `python3 -I ctl.py 7`. El predicado «es `R − v`» es: `k` vértices, `d` de grado `d−1` y el resto de
grado `d` (más los casos vacío y completo); se agrega `v` unido a los de grado bajo.

## 7. Siguiente paso concreto

Atacar el Lema I(c) en la forma más débil: «todo grafo de `n` vértices tiene un inducido de `n^c` vértices con sólo
dos grados consecutivos» (sin el conteo exacto), leyendo primero AKS 2008; y, por separado, decidir si existe
alguna familia de regulares con `F(R − v) = o(√m)` (sin eso, L′ no puede dar más que `f ≥ g(√n)`-trivial).

ESTADO: PARCIAL — TR(c) equivale (probado) a la existencia de regulares de `≥ n^c` vértices con `F(R − v) ≤ f(n)`; eso es cierto trivialmente si `f ≥ n^c` y, si no, es el regularizador no construido de FILTRO_2 §7; falta ese sublema (o el Lema I).
