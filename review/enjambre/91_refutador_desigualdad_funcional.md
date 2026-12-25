# 91 · Refutador: una desigualdad funcional para `f(n)`

24/12/2026, objetivo `17442acd`. Un agente (Claude Opus 5.6), **sin gate**. El informe 77 (la ruta) no estaba en mi
carpeta, así que no lo cotejé. No usé `~/howe82`: `f(n)/log n → ∞` se toma de la cabecera de `AGENTS.md`.
Convenciones: `f(x)` con `x` real es `f(⌈x⌉)`; `f` es no decreciente; `L = ln n`; `a, b ∈ (0,1)`, `γ > 0`, `κ ∈ (0,1]`.

## 0. Resumen

| # | Enunciado | Etiqueta |
|---|---|---|
| 1 | El **mecanismo** del encargo (regular inducido `U` con `\|U\| ≥ f(n^a)`, clase de traza `W` con `\|W\| ≥ n^b`, iterar en `W`) no vale en todo grafo: en `G(n,½)` ese par no existe | REFUTADO para todo `a, b` y `n` grande (§2); usa Howe |
| 2 | Lo mismo en aristas independientes con `p_ij ∈ [δ,1−δ]`, incluidos los modelos con `F = O(√n)` | REFUTADO (§2) |
| 3 | Aun con `W` grande, `U ∪ W` sólo es regular si la traza es `∅` o `U` y los grados calzan | PROBADO (§3) |
| 4 | (Mult) con `a + γb > 1`, para todo `n ≥ n₀` | REFUTADO: contradice `f(n) ≤ n` (§1) |
| 5 | (Adit) con `a + b > 1` «para todo `n`», al pie de la letra | REFUTADO en `n = 4`; trivial de arreglar con `n ≥ n₀` |
| 6 | (Mult) con `a + γb ≤ 1` y (Adit), como desigualdades escalares para `n ≥ n₀` | ABIERTO; no son vacuas (§1, §4) |

El mecanismo muere. La desigualdad escalar no: si `f` fuera una potencia, `f(n) = n^{θ+o(1)}`, casi todas sus formas
serían ciertas. Refutarlas todas exige una construcción que hoy no existe, y probar una ya mejora toda cota conocida.

## 1. El núcleo con cuantificadores

> **(Mult)** `∃ a, b, γ, κ, n₀ ∀ n ≥ n₀: f(n) ≥ κ·f(n^a)·f(n^b)^γ`.
> **(Adit)** `∃ a, b con a + b > 1, ∃ n₀ ∀ n ≥ n₀: f(n) ≥ f(n^a) + f(n^b)`.

**Qué daría · PROBADO.**
- (Mult) implica `f(n) ≥ exp(c·(log n)^s)`, donde `s > 0` es la única raíz de `a^s + γb^s = 1`. Sale `s ≥ 1` si y sólo
  si `a + γb ≥ 1`. La constante `c > 0` depende de `a, b, γ, κ, n₀`.
- (Adit) implica `f(n) ≥ c·(log n)^s`, con `s > 1` la raíz de `a^s + b^s = 1`, y `c` dependiente de `a, b, n₀`.

*Prueba.* Sea `g(t) = ln f(e^t) + (ln κ)/γ`. Entonces (Mult) pasa a `g(t) ≥ g(at) + γg(bt)`. Como `f → ∞`, hay `t₁`
con `g > 0` en `[t₁, ∞)`. En el intervalo compacto `[t₁, t₁/min(a,b)]` (con `t₁ ≥ ln n₀`) `g` está acotada inferiormente por
`g(t₁) > 0`, así que ahí `g ≥ ct^s` con `c` chica. Si vale hasta `at` y `bt`, vale en `t`, porque
`c(a^s + γb^s)t^s = ct^s`. La función `s ↦ a^s + γb^s` decrece de `1+γ` a `0`. Para (Adit), lo mismo con
`h(t) = f(e^t)`. ∎

Consecuencias:
- **(Mult) con `a + γb > 1` es falsa · REFUTADO,** para todo `κ` y `n₀`: daría `f(n) ≥ exp(c(log n)^s)` con `s > 1`,
  contra `f(n) ≤ n`. Para `n^c` por esta vía el único caso útil es `a + γb = 1` exacto: no hay holgura en los exponentes.
- **(Mult) con `a + γb < 1` no da `n^c`,** pero sí `exp((log n)^s)`, mucho más que `(log n)^{1+c}`. No es un escalón barato.
- **(Adit) «para todo `n`» falla en `n = 4` · REFUTADO.** `f(4) = 2` (lo da `P₄`; §6). De `a + b > 1` sale
  `max(a,b) > ½`, y entonces el lado derecho es `≥ 2 + 1`, con piso o con techo. Es un defecto del cuantificador, no de
  la idea. (Mult) con `κ = 1` y techo falla ya en `n = 2`: `2 ≥ 2·2^γ`.

**No es refutable por falta de potencia · PROBADO.** Si `f(n) = n^{θ+o(1)}` con `θ > 0`, valen para `n` grande (Adit)
con todo `a, b < 1` y (Mult) con todo `a + γb < 1`: los exponentes de los lados derechos son `θ·max(a,b)` y
`θ(a+γb)`, menores que `θ`. Por contrarrecíproca, refutar una sola de esas desigualdades prueba que `f` no es
`n^{θ+o(1)}` para ningún `θ > 0`. Como `f = O(√n)`, en particular habría grafos con `F ≤ n^{1/2−ε}` para infinitos
`n`. Eso es justo lo que el informe 13 deja sin construcción.

## 2. El mecanismo no arranca en `G(n,½)`

**Lema T · PROBADO.** Sean aristas independientes con `p_ij ∈ [δ,1−δ]`, `0 < δ ≤ ½`, `λ = ln(1/(1−δ))` y
`m = ⌈3L/λ⌉`. Con probabilidad `≥ 1 − n^{−m}` no hay `U, W` disjuntos con `|U|, |W| ≥ m` tales que todos los vértices
de `W` tengan la misma traza en `U`.
*Prueba.* La propiedad pasa a subconjuntos, así que basta `|U| = |W| = m`. Con `U, W` y la traza `T ⊆ U` fijos, la
probabilidad es `≤ (1−δ)^{m²}`. Hay a lo sumo `C(n,m)²·2^m ≤ n^{2m}` elecciones, porque `2^m ≤ (m!)²` si `m ≥ 2`.
El total es `≤ exp(2mL − λm²) ≤ exp(−mL)`. ∎

**Corolario T1 · mecanismo REFUTADO (depende de Howe).** Fijá `a, b ∈ (0,1)`. Para `n ≥ n₀(a,b)`, a.a.s. `G(n,½)` no
tiene un par `U, W` con traza común, `|U| ≥ f(n^a)` y `|W| ≥ n^b`.
*Prueba.* Como `f(N)/log N → ∞`, para `n` grande `f(n^a) ≥ m`, y también `n^b ≥ m`. Se aplica T. ∎

La propia prueba de #82 mata este paso: el palomar por traza sólo cierra con `|U| = O(log n)`, y `f(n^a)` ya es más
grande. Sin usar Howe queda: el par sólo puede existir si `f(n^a) < 3L/λ`.

**Corolario T2 · iterar no ayuda · PROBADO.** En el evento de T, sean `V = W_0 ⊇ W_1 ⊇ … ⊇ W_k` y `U_i ⊆ W_{i−1} ∖ W_i`,
con `W_i` de traza constante en `U_i`, para `i = 1, …, k`. Entonces `Σ_i |U_i| ≤ max_i |U_i| + 2m`.
*Prueba.* `W_i` tiene traza constante en `U_1 ∪ … ∪ U_i`, unión disjunta. Si `|W_k| ≥ m`, T da `Σ|U_i| < m`. Si no, sea
`j` el primer índice con `|W_j| < m`. Como `|W_{j−1}| ≥ m`, T da `|U_1| + … + |U_{j−1}| < m`. Los `U_i` con `i > j` son
disjuntos y están en `W_j`, así que suman menos de `m`. Queda `|U_j|`. ∎

Vale para **cualquier** regular que se arme dentro de la unión, aunque se borren vértices. O sea: todo el esquema rinde
**un** regular más `O(log n)`, y no una suma ni un producto. Un término `f(n^a) + O(log n)` no da `(log n)^{1+c}`.

**Hosts con `F` chico.** T cubre también los modelos de aristas independientes con `p ∈ [δ,1−δ]` y `F = O(√n)`: AKS usa
`p_i = 1/4 + i/(2n)`; Dyson–McKay, una logística acotada. Esos datos están tomados del repo (informe 13 y
`R1_INDICE_2026-08-17.md`), no releídos en la fuente. Por eso agregar la hipótesis «`F(G) ≤ n^{1/2+ε}`» tampoco salva el paso.

**Versión determinista, más débil · PROBADO.** En Paley de orden primo `p`, dos conjuntos disjuntos sin aristas entre sí cumplen
`|U||W| ≤ p²/(√p−1)²` (mezcla de expansores, autovalores `(−1±√p)/2`). Por autocomplementariedad vale igual para el par
completo, y con traza `T` cualquiera, `|U||W| ≤ 2p²/(√p−1)² = (2+o(1))p`. No alcanza para excluir todo `a, b`.

## 3. Y si la clase existe, la unión casi nunca es regular

**Lema M · PROBADO.** Sean `U` y `W` disjuntos, no vacíos, inducidos `d_U`- y `d_W`-regulares, con traza común
`T ⊆ U`. Entonces `G[U ∪ W]` es regular si y sólo si `T = ∅` y `d_U = d_W`, o `T = U` y `|U| + d_W = d_U + |W|`.
*Prueba.* En la unión, un vértice de `T` tiene grado `d_U + |W|`, uno de `U ∖ T` tiene `d_U` y uno de `W` tiene
`d_W + |T|`. Si `T` y `U ∖ T` son ambos no vacíos, los dos primeros difieren en `|W| > 0`. ∎

La versión aditiva pide además que calcen los grados (`T = ∅`) o la relación `|U| − d_U = |W| − d_W` (`T = U`), y `f`
no controla el grado del regular que entrega. La multiplicativa no tiene ningún paso que produzca un producto: el repo sólo lo
tiene para sustituciones homogéneas, `F(Q[H]) ≥ F(Q)F(H)` (`O1_literatura_rutas.md` §5septies).

## 4. Ataques que no matan la desigualdad escalar

- **`G ⊔ Ḡ`.** Da pares con traza `∅` y `|W| = n/2`, así que ahí el mecanismo no se rompe. Sólo prueba
  `f(n+n') ≤ f(n) + f(n')`, y de ahí `f(Kn) ≤ K·f(n)`: compatible con (Mult) y (Adit).
- **`Q_t[G]`, productos.** Dan `F` supermultiplicativa hacia arriba; no bajan el exponente (informe 13, fila P).
- **Paley, circulantes primos, incidencia.** Como contraejemplo a la escalar habría que tener `F(G)` cerca de `f(n)`, y
  no hay ninguno conocido por debajo de `√n`. Sólo tratados con este argumento, sin cómputo.
- **Host «código-ventana».** No lo ataqué: es un contraejemplo a (COLA-e), un enunciado de varianza, y no encontré en
  las notas una cota de su `F` que sirva acá.

**Entierros.** No encontré la desigualdad escalar enterrada en `MAPA.md` ni en `PARA_EL_QUE_SIGA` (búsqueda por palabras,
no lectura completa). Del mecanismo hay tres antecedentes en el repo, y T1 los hace explícitos para este paso:
- `42_potencia_ruta_nueva.md` §4, Lema E: una ruta que en `G(n,½)` sólo produce certificados de entropía baja no pasa de
  `O(log n)`. Está sin gate en mi copia; el Lema T se prueba acá aparte y no depende de él.
- `06_potencia_estructura_bajo_F_chico.md` §5.2: «con `k ≍ log n` el palomar por traza cuesta un factor `2^k ≈ n`».
- El mismo 06, al cierre: el palomar de E₁ y B₂ pide `t = O(log b)`.

## 5. La forma más débil que todavía da `n^c`

> **(D)** `∃ K ≥ 2 entero, δ > 0, n₀ ∀ n ≥ n₀: f(Kn) ≥ (1+δ)·f(n)`.

**PROBADO:** (D) implica `f(n) ≥ c·n^{log(1+δ)/log K}`, iterando desde `n₀` y usando monotonía. Alcanza con ganar un
factor constante, no un producto. Si `f(n)` está entre dos múltiplos constantes de `n^θ`, entonces (D) vale con `K`
grande. **Sobrevive · ABIERTO:** refutarla prohibiría `f ≍ n^θ` para todo `θ > 0`, en particular `f ≍ √n`. Es la más
débil que encontré; no probé que sea la mínima.

Para `(log n)^{1+c}` alcanza **(D′)**: `∃ s > 1, n₀ ∀ n ≥ n₀: f(n²) ≥ 2^s·f(n)`. Implica `f(n) ≥ c(log n)^s` (PROBADO,
misma iteración). También sobrevive.

**Qué mecanismo queda para (D).** No la traza común, por T2. Queda la **clase de grado**,
`W_c = {v ∉ U : |N(v) ∩ U| = c}`: la mayor tiene `≥ (n−|U|)/(|U|+1)` vértices, polinomial aun con `|U| = n^{1−b}`. Si
`R ⊆ W_c` es `e`-regular, `U ∪ R` es regular si y sólo si `d_U + |N(x) ∩ R| = e + c` para **todo** `x ∈ U`. Son `|U|`
condiciones simultáneas sobre `R`. El Lema T no las prohíbe. Tampoco sé cumplirlas: **ABIERTO**.

## 6. Control chico

Exhaustivo sobre todos los grafos etiquetados, 1,2 s. Da `f(1..6) = 1, 2, 2, 2, 3, 3`. El Lema M se comparó con la
definición en todos los pares con traza común de los grafos de hasta 5 vértices: 4 + 84 + 2.096 + 81.840 casos, 0 fallas.
No dice nada asintótico.

```python
import itertools as I
def reg(adj,S):
    m=sum(1<<v for v in S); return len({bin(adj[v]&m).count('1') for v in S})<=1
def run(n):
    E=list(I.combinations(range(n),2)); best=n; bad=0; tot=0
    subs=[S for k in range(1,n+1) for S in I.combinations(range(n),k)]
    for x in range(1<<len(E)):
        a=[0]*n
        for i,(u,v) in enumerate(E):
            if x>>i&1: a[u]|=1<<v; a[v]|=1<<u
        R=[S for S in subs if reg(a,S)]; best=min(best,max(map(len,R)))
        if n<=5:
            M=[(sum(1<<v for v in S),S) for S in R]; RS={m for m,_ in M}
            for (p,U) in M:
                for (q,W) in M:
                    if p&q: continue
                    T={a[w]&p for w in W}
                    if len(T)>1: continue
                    t=T.pop(); du=bin(a[U[0]]&p).count('1'); dw=bin(a[W[0]]&q).count('1')
                    pred=(t==0 and du==dw) or (t==p and len(U)+dw==du+len(W))
                    tot+=1; bad+=pred!=((p|q) in RS)
    return best,tot,bad
for n in range(1,7): print(n,run(n))
```

## 7. Cierre

**Qué queda probado.** Lemas T y M; T2; las consecuencias de (Mult), (Adit), (D) y (D′). Refutados: el mecanismo de
traza (T1, con Howe), (Mult) con `a + γb > 1` y (Adit) en `n = 4`.

**Qué no.** Si vale alguna desigualdad escalar para `n ≥ n₀`. T no dice nada de `F(G(n,½))`, que es grande: refuta el
argumento como paso válido en todo grafo, no su conclusión. Una prueba por dicotomía, que use otro argumento en los
hosts sin pares de traza común, no queda excluida.

**Primer paso que falla.** «Dentro de una clase grande se itera»: con `|U| ≥ 3 ln n/ln 2`, en `G(n,½)` a.a.s. ninguna clase
de traza llega a `3 ln n/ln 2 + 1` vértices.

**Siguiente paso concreto.** Decidir el primer paso por clases de grado en `G(n,½)`: dado `U` regular con `|U| = n^a`,
¿hay `R ⊆ W_c` regular, `|R| ≥ δ|U|`, con `|N(x) ∩ R|` constante en `x ∈ U`? Si falla para todo `U` ya con `a` chico,
(D) se queda sin mecanismo de extensión conocido. Y cotejar esto con el informe 77.

ESTADO: PARCIAL — el mecanismo por clases de traza queda refutado en `G(n,½)` (usando Howe) y también `a + γb > 1`; la desigualdad escalar para `n ≥ n₀`, y su forma débil `f(Kn) ≥ (1+δ)f(n)`, sobreviven sin prueba ni refutación.
