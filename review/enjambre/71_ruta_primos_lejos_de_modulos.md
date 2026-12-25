# 71 · Ruta hacia `n^c`: grafos primos lejos de toda estructura modular

Autor: un agente (Fable 5.2), sin subagentes, **sin gate**. Enjambre del 24/12, objetivo `17442acd`.
Sesión cortada una vez por límite de uso; plazo total ~30 min. `~/howe82` no se consultó (el encargo no lo necesita).

Notación. Para `M ⊂ V(G)`, `s = |M|`, `d_M(v) = |N(v) ∩ M|`:

    cost_G(M) := Σ_{v ∉ M} min(d_M(v), s − d_M(v)).

**Hecho 0 (PROBADO, una línea).** `cost_G(M)` es exactamente la distancia de edición de `G` al conjunto de grafos
sobre `V` en los que `M` es módulo: las ediciones dentro de `M` o fuera de `M` no influyen, y cada `v ∉ M` se
uniformiza hacia `M` de forma independiente, pagando el mínimo de las dos opciones.

Hipótesis **H(δ, a, b)**: `cost_G(M) ≥ δn²` para todo `M` con `a ≤ |M| ≤ b`.
El núcleo del encargo es: `G` primo ∧ H(δ, n^ε, n − n^ε) ⟹ `F(G) ≥ n^c`.

---

## Qué queda probado

### P1. El núcleo, tal como está escrito, es VACUO (PROBADO)

**Enunciado.** Sean `0 < ε < 1`, `δ > 0`. Para todo `n` con `n^{1−ε} > 1/δ` (y `n^ε ≥ 1`), **ningún** grafo de `n`
vértices cumple H(δ, n^ε, n − n^ε).

**Prueba.** Para todo `G` y todo `M` de tamaño `s`: `min(d, s−d) ≤ s/2`, luego `cost_G(M) ≤ s(n−s)/2`.
Con `s = ⌈n^ε⌉ ≤ 2n^ε`: `cost ≤ n^ε · n = n^{1+ε} < δn²`. ∎

**Consecuencia.** El núcleo literal es verdadero por vacuidad para `n > n₀(δ,ε) = δ^{−1/(1−ε)}`, y para `n ≤ n₀`
vale con `c = log 2 / log n₀` (todo grafo con `n ≥ 2` tiene `F ≥ 2`). O sea: **PROBADO y sin contenido**; no dice
nada de #82. Ni `G(n,½)` cumple la hipótesis. La lejanía `δn²` sólo es alcanzable frente a módulos de tamaño
**lineal**: `cost ≤ s(n−s)/2` obliga a `s(n−s) ≥ 2δn²`.

### P2. Variante mínima no vacua: ventana lineal

**H_lin(δ, ε)** := H(δ, εn, (1−ε)n), con `0 < ε ≤ 1/3`, `0 < δ ≤ ε(1−ε)/2`.

**Núcleo-lin:** `G` primo ∧ H_lin(δ,ε) ⟹ `F(G) ≥ n^c`, `c = c(δ,ε) > 0`.

### P3. Lema 1 (PROBADO): la sustitución sobre un cociente primo fijo cumple H_lin

**Enunciado.** Sea `Q` un grafo primo de `k ≥ 4` vértices y `1/k < ε ≤ 1/2`. Existe `δ = δ(Q, ε) > 0` tal que para
todo `m ≥ 1` y todos los grafos `G_1, …, G_k` de `m` vértices cada uno, `G = Q[G_1, …, G_k]` (`n = km`) cumple
H_lin(δ, ε). `δ` depende sólo de `Q` y `ε`; no de `m` ni de los `G_i`.

**Prueba.** Bloques `B_i`, `M_i = M ∩ B_i`, `x_i = |M_i|/m ∈ [0,1]`. Para `v ∈ B_i ∖ M`:
`d_M(v) ≥ m·a_i` con `a_i = Σ_{j ~_Q i} x_j`, y `|M| − d_M(v) ≥ m·b_i` con `b_i = Σ_{j ≁ i, j ≠ i} x_j`
(el grado interno `d_{M_i}(v) ∈ [0, x_i m]` sólo suma a uno u otro lado). Entonces

    cost_G(M) ≥ m² · Φ(x),   Φ(x) := Σ_i (1 − x_i) · min(a_i, b_i).

`Φ` es continua en el compacto `K = {x ∈ [0,1]^k : εk ≤ Σx_i ≤ (1−ε)k}`, que contiene a todo `x` proveniente de
`εn ≤ |M| ≤ (1−ε)n`. Afirmo `Φ > 0` en `K`. Si `Φ(x) = 0`: para todo `i` con `x_i < 1`, `a_i = 0` o `b_i = 0`.
Sea `S = sop(x)`. `|S| ≥ 2` porque `Σx ≥ εk > 1`. Hay algún `i` con `x_i < 1` porque `Σx ≤ (1−ε)k < k`.
- Si `S ≠ V(Q)`: todo `i ∉ S` tiene `x_i = 0 < 1`, luego `N_Q(i) ∩ S = ∅` o `S ⊂ N_Q(i)`: `S` es módulo de `Q`
  con `2 ≤ |S| < k`. Contradice que `Q` es primo.
- Si `S = V(Q)`: un `i` con `x_i < 1` es aislado o dominante en `Q`; entonces `V(Q) ∖ {i}` es módulo de tamaño
  `k − 1 ≥ 3`, no trivial. Contradicción.
Luego `μ := min_K Φ > 0` y `cost ≥ μ m² = (μ/k²) n²`. `δ := μ/k²`. ∎

(`δ(Q,ε)` no está calculada en general; el control de abajo la evalúa en dos casos chicos.)

### P4. Lema 2 (PROBADO): `F(Q[G_1..G_k]) ≤ Σ_i F(G_i) ≤ k·max_i F(G_i)`

Si `U` induce un regular en `Q[G_1..G_k]`, los vértices de `U_i = U ∩ B_i` tienen todos el mismo grado hacia
`U ∖ U_i` (`B_i` es módulo), luego `G_i[U_i]` es regular y `|U_i| ≤ F(G_i)`. ∎
(Coincide con el «F crece ≤ 2t» de AGENTS.md, B §11, para `Q_t[G]`.)

### P5. Corolario (PROBADO): sin «primo», Núcleo-lin EQUIVALE a `f(n) ≥ n^{c}` — el filtro del injerto otra vez

Sea (N′): «todo grafo con H_lin(δ,ε) tiene `F ≥ n^c`», para algún par `(δ,ε)` realizado por un `Q` primo fijo
como en el Lema 1 (p. ej. `Q = P_4`... ver control; cualquier `ε > 1/k`).
- (N′) ⟹ para todo `G` de `m` vértices, `F(G) ≥ F(Q[G,…,G])/k ≥ (km)^c/k`, o sea `f(m) ≥ k^{c−1} m^c`.
- `f(n) ≥ n^c` ⟹ (N′) trivialmente.
Luego **la hipótesis de lejanía modular, sola, no simplifica nada**: es #82-potencia con otra ropa. Es la misma
conclusión que el «filtro del injerto» (AGENTS.md, 07/10: enunciados puntuales bajo operaciones que conservan F
chico equivalen a #82) y que la dilución de F-DENS (05/09). **Toda la fuerza de la ruta tendría que salir de la
palabra «primo»**, y la primalidad es frágil (se gana o se pierde con `O(n)` ediciones) mientras H_lin es robusta
a `o(n²)` ediciones.

---

## Qué no

- **Núcleo-lin con «primo»: ABIERTO.** No lo pruebo ni lo refuto. Refutarlo exigiría un grafo con `F = n^{o(1)}`
  (refutaría la conjetura de potencia, abierta); probarlo, por P5 + el sublema S de abajo, sería #82-potencia.
- **Sublema S (ABIERTO; es el que falta para cerrar la equivalencia también con «primo»).** Existe una
  «primización» con control de `F`: para todo `G` de `n` vértices hay `G′` primo con `|V(G′)| ≤ n^{O(1)}`,
  a distancia `o(|V(G′)|²)` de una sustitución `Q[G,…,G]`, y `F(G′) ≤ F(G)·n^{o(1)}`.
  Primer paso que no cierra: romper cada bloque-módulo `B_i` pide editar adyacencias de `Ω(1)` vértices por bloque
  (o agregar vértices), y `F(G + v)` vs `F(G)` es exactamente el problema «regular menos un vértice» (Q₀; frente
  07 del enjambre, gate 36), probado sólo cualitativamente (`Q0.lean`), sin tasa. No tengo cota `F(G+v) ≤ g(F(G))`
  con `g` polinomial. (P) de `documentos/caminos_nuevos_2026-12-14.md` (primo `n^{1−o(1)}` robusto a `o(n²)`
  ediciones, gate de un agente) va en la dirección contraria —extrae un primo grande— y no la leí completa en
  este plazo: **no la doy por equivalente a S**.
- **Exponente.** Si Núcleo-lin valiera, `c ≤ 2/3` por `G(n,½)` (cota superior de `F(G(n,½))` citada de memoria,
  Krivelevich–Sudakov–Wormald; **fuente sin leer acá**), y `c ≤ 1/2` si el modelo del techo `C√n`
  (Dyson–McKay, AGENTS.md) cumple H_lin y es primo (**no verificado**).

## Testigos, uno por uno (para H_lin; para el núcleo literal todos fallan la hipótesis por P1)

| Testigo | ¿primo? | ¿H_lin? | F | Lectura |
|---|---|---|---|---|
| `G(n,½)` | sí a.a.s. (estándar, no escrito acá) | sí con `δ = ε(1−ε)/2 − o(1)`: PARCIAL (Chernoff + unión sobre `2^n` conjuntos, desvío `O(n^{3/2})`; esbozo, no escrito en detalle) | `n^{1/2..2/3}` (cita sin leer) | sobrevive; fija `c ≤ 2/3` |
| `G ⊔ Ḡ` | no | no (`V(G)` es módulo de tamaño `n/2`, cost 0) | `≤ 2F(G)` | excluido por la hipótesis; pero vuelve a entrar por `Q[G, Ḡ, …]` (Lema 1) |
| `Q_t[G]`, `Q_t` primo, `t > 1/ε` | no | **sí** (Lema 1, PROBADO) | `≤ t·F(G)` (Lema 2) | sólo lo excluye «primo»; es el testigo que hace P5 |
| Paley `P_p`, circulantes primos | Paley: sí (estándar, no escrito) | Paley: sí, PARCIAL (mixing espectral: `Σ_v (d_M(v) − s/2)² = O(ps)` ⟹ salvo `O(1/ε)` vértices, `min(d, s−d) ≥ s/4`; no escrito en detalle) | `= n` (son regulares) | sobreviven trivialmente y **no informan**; lo informativo es `R − v` (frente 07) |
| «código-ventana» (`COLAe_A1_segundo_momento_2026-09-02.md`) | no decidido (ver nota) | PARCIAL, heurístico (ver nota) | sin dato | ABIERTO: no hay medición de `F` ni de `cost` en este host |

**Nota sobre el código-ventana** (leída la construcción en `COLAe_A1…` §4: `|W| = m/2`; `G[W]` y `G[V∖W]` son
gnp(½); cada fila `u ∉ W` ve `W` por una palabra de un coset de un código lineal aleatorio de `s/g` palabras, con
signo aleatorio `ε_u`, `g` filas por palabra). Lo que puedo decir sin cuenta escrita: (i) las `g` filas de una
misma palabra y signo son gemelas **sólo hacia `W`**; hacia `V∖W` son gnp, así que no forman módulo: la
estructura del host es de sesgo XOR de orden alto, no modular. (ii) `cost(W) ≈ (m/2)·(s/2) = m²/8` porque el coset
fuerza peso `≈ s/2` en todas las palabras (lo dice la fuente); `cost(V∖W) ≈ m²/8` si las columnas son balanceadas,
que es lo esperable por los signos `ε_u` (**no verificado**). (iii) Para `M` general de tamaño lineal, la parte
gnp de cada lado da `cost = Ω(m²)` por el mismo esbozo que en `G(n,½)`, salvo cuando `M` es casi exactamente `W`
o `V∖W`, que es (ii). Conclusión: **nada indica que H_lin falle**, y entonces este host no separa la hipótesis
modular de `G(n,½)`: H_lin es una condición de orden 2 (densidades de pares `(v, M)`), ciega a los sesgos de orden
`≥ 4` que el host planta. Es un límite de la ruta, no del host: **la lejanía modular no ve el código-ventana.**

## Búsqueda de antecedentes en el repo

- `documentos/caminos_nuevos_2026-12-14.md` l. 50 y 61: **E₁ (lejanía modular)** y **(P)** ya probados con gate
  de un agente (`RAMA_E.md`, `GATE_B2_E1.md`); AGENTS.md los resume y deja como faltante exactamente este núcleo
  («F grande en grafos primos lejos de toda estructura modular»). No es un entierro: es el abierto declarado.
- Filtro del injerto (07/10) y F-DENS-dilución (05/09): entierran los enunciados puntuales que no sobreviven a
  sustitución/copia. P5 muestra que H_lin **sin** primalidad cae en ese entierro.
- No leí 06, 07 ni 13 del enjambre en detalle (plazo); 07/36 es donde vive el obstáculo del sublema S.

## Control chico

Ver sección «Control» al final (script y salida). No prueba nada asintótico.

## Primer paso que falla o falta

El sublema S: primizar `Q[G,…,G]` con `F(G′) ≤ F(G)·n^{o(1)}`. Sin S, Núcleo-lin (con «primo») podría ser
estrictamente más débil que #82-potencia; con S, es equivalente. En ningún caso hay una prueba de Núcleo-lin.

## Siguiente paso concreto

1. Reescribir el núcleo de la ruta con ventana lineal (H_lin); el literal es vacuo (P1).
2. Decidir S: leer `RAMA_E.md` §3 ((P)) y ver si su extracción de primo robusto, aplicada a `Q[G,…,G]`, devuelve
   un primo que **siga** cumpliendo H_lin; si sí, «primo ∧ H_lin» ⟺ #82-potencia y la ruta es CORTADA por el
   filtro del injerto. Si no, el hueco es Q₀ cuantitativo (frente 07).
3. Revisar el host código-ventana contra H_lin.

## Control (hecho; segundos, un núcleo, Python estándar)

Qué mide: sobre `Q[G_1..G_k]` con `G_i` al azar, (a) el mínimo **exhaustivo** de `cost(M)` sobre todos los `M` de
la ventana `[εn, (1−ε)n]` contra la cota `m²·min Φ` del Lema 1 evaluada en la grilla `x_i ∈ {0,1/m,…,1}`;
(b) `F` exacto por fuerza bruta contra `Σ F(G_i)` (Lema 2); (c) `cost ≤ s(n−s)/2` (P1) en 2000 `M` al azar.

```
P4 m=3 n=12 ventana[4,8] min cost=3 >= cota Phi=3: True | F(G)=7 <= sum F(G_i)=10: True | cost<=s(n-s)/2: True
P4 m=3 n=12 ventana[4,8] min cost=3 >= cota Phi=3: True | F(G)=7 <= sum F(G_i)=10: True | cost<=s(n-s)/2: True
P4 m=3 n=12 ventana[4,8] min cost=3 >= cota Phi=3: True | F(G)=5 <= sum F(G_i)=9: True | cost<=s(n-s)/2: True
P4 m=4 n=16 ventana[5,11] min cost=4 >= cota Phi=4: True | F(G)=7 <= sum F(G_i)=11: True | cost<=s(n-s)/2: True
P4 m=4 n=16 ventana[5,11] min cost=4 >= cota Phi=4: True | F(G)=6 <= sum F(G_i)=12: True | cost<=s(n-s)/2: True
P4 m=4 n=16 ventana[5,11] min cost=4 >= cota Phi=4: True | F(G)=7 <= sum F(G_i)=12: True | cost<=s(n-s)/2: True
C5 m=3 n=15 ventana[4,11] min cost=6 >= cota Phi=6: True | F(G)=10 <= sum F(G_i)=10: True | cost<=s(n-s)/2: True
C5 m=3 n=15 ventana[4,11] min cost=6 >= cota Phi=6: True | F(G)=10 <= sum F(G_i)=11: True | cost<=s(n-s)/2: True
C5 m=3 n=15 ventana[4,11] min cost=6 >= cota Phi=6: True | F(G)=10 <= sum F(G_i)=11: True | cost<=s(n-s)/2: True
```

Lectura (MEDIDO, 9 casos, 0 fallas; no prueba nada asintótico):
- La cota `m²Φ` se alcanza con igualdad en los 9 casos.
- ⚠ En `P4` el mínimo de grilla es `m` (3 a `m=3`, 4 a `m=4`), es decir `Φ = 1/m` en la grilla: **no** contradice
  el Lema 1. El minimizador es `x = (1, t, 0, 0)` con `t = εk − 1` (un bloque entero más una fracción del vecino),
  donde `Φ = t`; la grilla redondea `t` hacia arriba a `1/m`. Hecho a mano: `min_K Φ ≤ εk − 1 = 0,2` para
  `(P4, ε = 0,3)`, luego `δ(P4; 0,3) ≤ 0,2/16`. En general `δ(Q,ε) → 0` cuando `ε ↓ 1/k`: la constante del Lema 1
  se degrada cerca del tamaño de un bloque. (Que el mínimo sea exactamente `εk − 1` es PARCIAL: sólo cota superior.)
- `C5`, `m=3`: `F = 10 = Σ F(G_i)` en un caso: el Lema 2 es ajustado.

Script (se corrió desde un archivo temporal, ya borrado):

```python
import itertools, random
random.seed(71)

def subst(Q, k, Gs, m):
    n = k * m
    adj = [0] * n
    for i in range(k):
        for a in range(m):
            for b in range(m):
                if Gs[i][a] >> b & 1:
                    adj[i*m+a] |= 1 << (i*m+b)
        for j in range(k):
            if Q[i] >> j & 1:
                for a in range(m):
                    adj[i*m+a] |= ((1 << m) - 1) << (j*m)
    return adj

def rnd(m):
    g = [0] * m
    for a in range(m):
        for b in range(a):
            if random.random() < .5:
                g[a] |= 1 << b; g[b] |= 1 << a
    return g

def cost(adj, n, M):
    s = bin(M).count('1'); c = 0
    for v in range(n):
        if not M >> v & 1:
            d = bin(adj[v] & M).count('1'); c += min(d, s - d)
    return c

def F(adj, n):
    best = 0
    for U in range(1, 1 << n):
        s = bin(U).count('1')
        if s <= best: continue
        ds = {bin(adj[v] & U).count('1') for v in range(n) if U >> v & 1}
        if len(ds) == 1: best = s
    return best

def phi_min(Q, k, m, lo, hi):
    best = None
    for x in itertools.product(range(m+1), repeat=k):
        if not (lo <= sum(x) <= hi): continue
        t = 0
        for i in range(k):
            a = sum(x[j] for j in range(k) if Q[i] >> j & 1)
            b = sum(x[j] for j in range(k) if j != i and not Q[i] >> j & 1)
            t += (m - x[i]) * min(a, b)
        if best is None or t < best: best = t
    return best  # = m^2 * min Phi sobre la grilla

def path(k):
    Q = [0]*k
    for i in range(k-1): Q[i] |= 1 << (i+1); Q[i+1] |= 1 << i
    return Q
def cyc(k):
    Q = path(k); Q[0] |= 1 << (k-1); Q[k-1] |= 1; return Q

for name, Q, k, m, eps in [("P4", path(4), 4, 3, 0.3), ("P4", path(4), 4, 4, 0.3), ("C5", cyc(5), 5, 3, 0.25)]:
    n = k*m
    lo = -(-int(eps*n*1000)//1000); lo = int(eps*n) if eps*n == int(eps*n) else int(eps*n)+1
    hi = int((1-eps)*n)
    pm = phi_min(Q, k, m, lo, hi)
    for trial in range(3):
        Gs = [rnd(m) for _ in range(k)]
        adj = subst(Q, k, Gs, m)
        mc = min(cost(adj, n, M) for M in range(1, 1 << n) if lo <= bin(M).count('1') <= hi)
        Fs = [F(g, m) for g in Gs]
        FG = F(adj, n)
        # P1: cota cost <= s(n-s)/2
        ok1 = all(2*cost(adj, n, M) <= bin(M).count('1')*(n-bin(M).count('1')) for M in random.sample(range(1, 1 << n), 2000))
        print(name, "m=%d n=%d ventana[%d,%d]" % (m, n, lo, hi), "min cost=%d" % mc, ">= cota Phi=%d:" % pm, mc >= pm > 0,
              "| F(G)=%d <= sum F(G_i)=%d:" % (FG, sum(Fs)), FG <= sum(Fs), "| cost<=s(n-s)/2:", ok1, flush=True)
```

ESTADO: PARCIAL — el núcleo literal es vacuo (PROBADO, P1); en la variante lineal, la lejanía modular sin primalidad equivale a #82-potencia (PROBADO, Lemas 1–2), y falta el sublema S (primización con control de `F`) para decidir si «primo» agrega algo.
