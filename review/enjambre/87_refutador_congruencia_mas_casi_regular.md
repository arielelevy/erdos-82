# 87 · Refutador: Regular = casi regular + grados congruentes

24/12/2026, objetivo `17442acd`. Un agente, sin gate. El informe 73 no estaba en la carpeta: no se leyó.

Notación: `s(H) = Δ(H) − δ(H)`; `M_q(G)` es el mayor `|U|` con los grados de `G[U]` congruentes entre sí mod `q`.

## 1. El núcleo, con cuantificadores

- **(N)** Para todo `H` y todo `q > s(H)`: si los grados de `H` son congruentes mod `q`, `H` es regular.
  **PROBADO, trivial:** dos grados difieren en un múltiplo de `q` de valor absoluto menor que `q`, o sea 0.
- **(R)** «Tomar `H ⊆ G` inducido, casi regular y de orden `≥ c₀n`; tomar en `H` un `U` de grados congruentes mod
  `q`, con `q > s(H)`; entonces `H[U]` es regular.» **REFUTADO** (§2): (N) pide `q > s(H[U])`, no `q > s(H)`.
- **(R′)** «Para todo `G` hay `H` como en (R), en `G` o en `Ḡ`, y `U ⊆ V(H)` con `|U| ≥ n^c`, grados de `H[U]` congruentes mod `q` y
  `q > s(H[U])`.» **Circular** (§3): equivale a `F(n) ≥ c'n^c`.

## 2. Qué mata la combinación

**Lema 1 (PROBADO).** Para todo grafo `U₀` de orden `m` hay un grafo `(m−1)`-regular `H` de orden `2m` que contiene a
`U₀` como inducido.
*Prueba.* Dos copias de `U₀`, `v` y `v'`; se une `v` con `w'` si y sólo si `v ≠ w` y `vw` no es arista de `U₀`. El
grado de `v` es `d(v) + (m−1−d(v)) = m−1`, y lo mismo el de `v'` por simetría. ∎

Entonces que `H` sea casi regular, y aun regular, **no restringe en nada** a sus inducidos de la mitad del orden.

**Contraejemplo a (R) (PROBADO).** Para todo `q ≥ 1` y `t ≥ 1`, sea `H` la unión disjunta de `t` copias de
`K_{q+1,q+1}`: es regular, `s(H) = 0 < q`. En cada copia, `U` toma un vértice de un lado y todo el otro lado, o sea una
`K_{1,q+1}` inducida. Los grados de `H[U]` son `q+1` y `1`, congruentes mod `q` y distintos. Además
`|U| = t(q+2) > |V(H)|/2`. Vale con `q` tan grande como `|V(H)|/2 − 1` (`t = 1`), en particular en `q ≈ √n`.

*Alcance.* Refuta la implicación, no la existencia de otro `U` bueno: ese `H` es regular. No refuta `F(n) ≥ n^c`.

## 3. La versión corregida es el problema mismo

**Qué dice AKS (leído en arXiv:0710.2106v2, págs. 1–2).** Teor. 1.2: para `ε > 0` chico y `p ∈ (0,1)` fijos y `n`
suficientemente grande, todo `G` de densidad `≥ p` tiene un inducido con `Δ ≤ (1+ε)δ` de orden `≥ c₀n`, `c₀ = c₀(ε,p) > 0`.
- ⚠ **Sin hipótesis de densidad, «orden lineal» es falso:** su Prop. 1.5 da `f(n,K) ≤ 7Kn/log n` para `K ≥ 2`
  constante. La cita del encargo omite esa hipótesis.
- **Se arregla con el complemento:** `G` o `Ḡ` tiene densidad `≥ ½`, y `F`, `M_q` y `s` no cambian al complementar.
  Vale entonces `c₀ = c₀(ε,½)` para `G` o para `Ḡ`.
- «Casi regular» es ahí un **cociente**: sólo garantiza `s(H) ≤ ε·δ(H)`, que puede ser lineal en `n`. Con `q ≈ εn`,
  todo `U` congruente con `|U| ≤ q` ya es regular (§4) y el paso de congruencia no aporta nada.

**Proposición 2 (PROBADO, con AKS 1.2 para la vuelta).** Sean `c ∈ (0,1)` y `ε` fijo como en AKS. (R′), con `H` inducido
en `G` o en `Ḡ`, vale con cota `|U| ≥ a·n^c` para algún `a > 0` si y sólo si `F(n) ≥ a'·n^c` para algún `a' > 0`
(`n` grande; `a'` depende de `a`, `ε` y `c`, y viceversa).
*Prueba.* (⇒) Por (N), `H[U]` es regular, y su complemento también. (⇐) Se aplica la cota a `H`: hay `U` regular con
`|U| ≥ a'(c₀n)^c`; sus grados son congruentes mod todo `q` y `s(H[U]) = 0 < q`. ∎

El paso de congruencia es entonces una reescritura de «regular», y el de casi regularidad sólo cambia constantes.

## 4. ¿Se salva controlando el spread de `H[U]`?

- **Borrar pocos vértices (PROBADO, y no alcanza).** Al borrar `t` vértices, cada grado baja entre 0 y `t`, así que
  `s(H[U]) ≤ s(H) + t`. Si los grados de `H[U]` son congruentes mod `q > s(H) + t`, `H[U]` es regular. Como
  regularizador de un host dado falla en `G(m,½)`: `F(G(m,½)) ≤ 2m^{2/3}` a.a.s. (Krivelevich–Sudakov–Wormald,
  Teor. 1.1, según `10_antecedentes.md`, que lo leyó), así que hay que borrar `t = (1−o(1))m` vértices y `q > t` ya es casi el orden del host.
- **Criterio terminal (PROBADO).** Si `|U| ≤ q`, los grados están en `[0, q−1]` y congruentes es iguales. No usa la
  casi regularidad. Pedir un `U` congruente con `n^c ≤ |U| ≤ q` vuelve a ser `F(G) ≥ n^c`.
- **Pasar a un subconjunto de `U`** no sirve: la congruencia no se hereda, porque los grados cambian.

## 5. Entierros y antecedentes en el repo

- `documentos/escalera_modular_2026-08-22.md`, bloque final «REFUTADA EL MISMO DÍA»: la hipótesis
  `M_{2q} ≥ M_q/C` con `C < 2` contradice `f = O(√n)`. La ventana `[√2, 2)` es vacía.
- `documentos/escalera_modular_LITERATURA_2026-08-22.md`, §1 y §3: `M_q = Ω(n)` para `q ≥ 3` fijo figura como abierto
  (Caro–Krasikov–Roditty), y las particiones en `c(q)` clases cuestan `c(q) ≥ q` por `K_n`.
- `documentos/idea_crossover_modular.md`, §2: el criterio terminal y `F ≥ M_{q*}`, con `q* = min{q : M_q ≤ q}`.
- Ni `MAPA.md` ni `historia/PARA_EL_QUE_SIGA_archivo_2026-10-08.md` dieron, por búsqueda de texto («congruen»,
  «módulo», «Krivelevich», «AKS»), un entierro de esta combinación. No se leyeron enteros.

⚠ **Hueco en `idea_crossover_modular.md` §4.** Dice que si `M_q ≥ q` hasta `q = ω(log n)`, entonces `F ≥ ω(log n)`. No se
sigue como está escrito: eso da `q*` grande, pero `F ≥ M_{q*}` y nada ahí impide que `M_{q*}` sea mucho menor que `q*`.
Hace falta controlar también la caída en el último paso, como en §6.

## 6. La forma más débil que encontré y todavía da `n^c`

**(E_C)** Existe una constante absoluta `C` tal que `M_{2q}(G) ≥ M_q(G)/C` para todo `G` y toda potencia de dos `q ≥ 2`.

**Proposición 3 (PROBADO, dado `M_2 ≥ n/2` de Gallai).** (E_C) con `C` **cualquiera** implica
`F(n) ≥ c(C)·n^{1/(1+log₂C)}`.
*Prueba.* Sea `q*` la menor potencia de dos con `M_{q*} ≤ q*`; existe porque `M_q ≤ n`. Por el criterio terminal,
`F ≥ M_{q*}`. Si `q* = 2`, `n ≤ 4` y es trivial. Si no, `M_{q*/2} > q*/2` y por (E_C) `M_{q*} > q*/(2C)`. Además, iterando,
`q* ≥ M_{q*} ≥ (n/2)·C^{−log₂(q*/2)} = (Cn/2)·(q*)^{−log₂C}`, así que `q* ≥ (Cn/2)^{1/(1+log₂C)}`. ∎

El umbral útil no es `C < 2`, que es falso: es `C` finita. (E_C) queda **ABIERTO** para `C ≥ 2`; contiene
`M_4 ≥ n/(2C)`, del género abierto de §5. **No usa la casi regularidad**, así que no rescata esta ruta: es la escalera.
No es la forma mínima en sentido absoluto; sólo la más débil que hallé que no es una reescritura de `F ≥ n^c`.

Ataques a (E_C), ninguno con éxito:
- **Sustituciones** `H₀[K̄_t]` y `H₀[K_t]` con `q | t` (`q` potencia de dos): Gallai sobre `H₀`, tomando bloques
  enteros, da grados congruentes mod `2q`. Razón `≤ 2`. **PROBADO.** Para `Q_t[G]` general no hay cuenta.
- **Paley y circulantes** enteros: son regulares, `M_q = n` para todo `q`, razón 1. **PROBADO.**
- **`G ⊔ Ḡ`:** `M_q(G ⊔ Ḡ) ≤ 2M_q(G)` y `M_{2q}(G ⊔ Ḡ) ≥ M_{2q}(G)`; la razón a lo sumo duplica la de `G`, así que
  esta operación sola no crea un contraejemplo. **PROBADO.**
- **Control exacto** (todos los subconjuntos, `n ≤ 16`; script en el anexo): Paley y circulantes de orden 13 y 17 menos
  un vértice, y cuatro `G(16,½)`. La mayor `M_2/M_4` fue 1,71 y la mayor `M_4/M_8`, 1,12. No dice nada asintótico.
- **Sin atacar:** «código-ventana» y grafos de incidencia. La supervivencia de (E_C) es **PARCIAL**.

## 7. Resumen

- **Qué queda probado:** (N); el Lema 1; el contraejemplo a (R); que «orden lineal» exige densidad o complemento; la circularidad de (R′) (con AKS 1.2); la Prop. 3.
- **Qué no:** nada sobre el valor de verdad de `F(n) ≥ n^c`, ni sobre (E_C) con `C ≥ 2`.
- **Primer paso que falla:** pasar de `s(H) < q` a `s(H[U]) < q`.
- **Siguiente paso concreto:** no gastar más en la combinación. Si se sigue la vía modular, atacar (E_C) en `q = 2`:
  buscar grafos de grados pares con `M_4 = o(n)`.
- **Leído en la fuente:** AKS, enunciados 1.1 a 1.5 (no sus pruebas), y los documentos del repo citados.
  **Dado por bueno:** Gallai y KSW Teor. 1.1.
- **Desvío:** en una sesión anterior dejé un script en `/tmp`, fuera de la carpeta; ya está borrado. Su control (borrado
  codicioso en `G(n,½)`) no informaba nada, porque todos los `U` tenían `|U| ≤ q`, y no se usa.

## Anexo: scripts

Lema 1 y contraejemplo a (R): 300 grafos al azar de orden `≤ 14` y `q < 40`, 0 fallas.

```python
import random
bad=0
for _ in range(300):
    m=random.randint(1,14);A=[[0]*m for _ in range(m)]
    for i in range(m):
        for j in range(i): A[i][j]=A[j][i]=random.randint(0,1)
    H=[[0]*(2*m) for _ in range(2*m)]
    for i in range(m):
        for j in range(m):
            H[i][j]=H[m+i][m+j]=A[i][j]
            if i!=j and not A[i][j]: H[i][m+j]=H[m+j][i]=1
    bad+=any(sum(r)!=m-1 for r in H)
for q in range(1,40):
    d=[q+1]+[1]*(q+1); bad+=len({x%q for x in d})!=1 or len(set(d))==1
print("fallas",bad)
```

`M_q` exacto (menos de un segundo):

```python
# M_q exacto por enumeracion (n<=17..19): circulantes primos/Paley y al azar. Razon M_2/M_4, M_4/M_8.
import random,itertools
def M(n,adj,qs):
    best={q:1 for q in qs}; F=1
    for S in range(1,1<<n):
        k=S.bit_count()
        if k<=min(min(best.values()),F): continue
        T=S; ds=set()
        while T:
            b=T&-T; ds.add((adj[b.bit_length()-1]&S).bit_count()); T^=b
        if len(ds)==1: F=max(F,k)
        for q in qs:
            if k>best[q] and len({d%q for d in ds})==1: best[q]=k
    return best,F
def circ(p,C): return [sum(1<<((i+c)%p) for c in C) for i in range(p)]
def rep(name,n,adj):
    b,F=M(n,adj,(2,4,8)); print(name,n,b,'F',F,'M2/M4 %.2f M4/M8 %.2f'%(b[2]/b[4],b[4]/b[8]),flush=True)
random.seed(1)
for p in (13,17):
    rep('Paley-v',p-1,[a&((1<<(p-1))-1) for a in circ(p,{x*x%p for x in range(1,p)})[:p-1]])
for _ in range(3):
    n=17; h=random.sample(range(1,9),4); a=circ(17,{x for c in h for x in(c,17-c)})
    rep('circ-v %s'%sorted(h),16,[x&0xffff for x in a[:16]])
for _ in range(4):
    n=16;a=[0]*n
    for i in range(n):
        for j in range(i):
            if random.random()<.5:a[i]|=1<<j;a[j]|=1<<i
    rep('gnp',n,a)
```

ESTADO: REFUTADO — el lema terminal es trivialmente cierto, pero la combinación no da un regular: el spread de `H` no pasa a `H[U]`, y exigirlo equivale a `F(n) ≥ n^c`.
