# 127 · Gate parcial del censo de B: circulantes de orden primo

Gate de un agente (Opus 5.6), 24/12/2026, objetivo `17442acd`. Instrumento propio en Python puro, escrito sin abrir
`codigo/objetivo_2026-11-13/`. **No es ciego:** antes de correrlo vi las afirmaciones de `B/INFORME.md` sobre
circulantes, mínimos de p = 23, 29 y 31 incluidos. La tabla de `B/TABLAS.md` la leí junto con la primera salida.

Notación: `p` primo, `S = −S` contenido en `Z/p` sin el 0, `R = Cay(Z/p, S)`, `h = (p−1)/2`,
`q(p) = min_S F(R − v)`. `F(R − v)` no depende de `v`, porque las traslaciones son automorfismos; se borra el 0.

## Qué queda probado

Todo es cómputo exacto y finito. No dice nada asintótico.

| Punto | Resultado |
|---|---|
| Para todo primo `p ≤ 17` y todo `S`, `F(R − v) ≥ (p−1)/2` | **pasa**, PROBADO por cómputo exhaustivo |
| Para `p = 19` y `S = ±{2,4,5}`, `F(R − v) = 8 < 9` | **pasa**, PROBADO por cómputo exhaustivo |
| Luego el primer `p` con `F(R − v) < (p−1)/2` es 19 | **pasa** |
| Clases, `q` y número de minimizadores de `B/TABLAS.md`, `p ≤ 23` | **pasa**, coinciden todas las filas |
| Lo mismo para `p = 29` y `p = 31` | **pasa**: `q(29) = 11` con 5 minimizadores y `q(31) = 12` con 18 |

| p | clases | q | (p−1)/2 | clases con F < (p−1)/2 | minimizadores |
|---:|---:|---:|---:|---:|---:|
| 2 | 2 | 1 | 1/2 | 0 | 2 |
| 3 | 2 | 2 | 1 | 0 | 2 |
| 5 | 3 | 2 | 2 | 0 | 1 |
| 7 | 4 | 4 | 3 | 0 | 2 |
| 11 | 8 | 6 | 5 | 0 | 2 |
| 13 | 14 | 6 | 6 | 0 | 3 |
| 17 | 36 | 8 | 8 | 0 | 5 |
| 19 | 60 | 8 | 9 | 6 | 6 |
| 23 | 188 | 10 | 11 | 12 | 12 |
| 29 | 1182 | 11 | 14 | ≥ 5, sin contar | 5 |
| 31 | 2192 | 12 | 15 | ≥ 18, sin contar | 18 |

La fila `p = 2` es inmediata: `R − v` tiene un vértice. En `p = 19` el conjunto `{2,4,5}` es equivalente por multiplicador
a `{1,2,7}`: por 9 da `{18,36,45}`, que módulo 19 y signo es `{1,2,7}`. Un testigo de orden 8 para `{1,2,7}` es
`{1,2,4,6,8,9,11,13}`. También verifiqué, contando vecinos con un cálculo aparte, el testigo del autor para `±{2,4,5}`, `{1,3,5,6,8,9,11,13}`: es 3-regular.

**Matiz sobre «con un circulante».** En `p = 19` no es el único: hay seis clases con `F(R − v) = 8`, tres pares de
complementarios. Las seis clases ya figuran en `B/INFORME.md`.

## Por qué el cálculo es exhaustivo

- **Clases.** Se recorren los `2^h` conjuntos `S` y se agrupan por multiplicadores `S ↦ aS`. Multiplicar por `a` fija
  el 0 y es un isomorfismo, así que `F(R − 0)` es constante en cada órbita. Con eso alcanza para el mínimo y para la
  comparación con `(p−1)/2`. Que esas órbitas sean *todas* las clases de isomorfismo (lo que da sentido a «número de
  clases») es el argumento de Sylow de `B/INFORME.md`; lo leí, me cierra y no lo usa el resultado principal.
- **Subconjuntos, `p ≤ 23`.** Sin poda: cada subconjunto de los `p−1` vértices es un bit de un entero de `2^(p−1)` bits.
  Los grados se suman por planos de bits, y un subconjunto es regular si y sólo si ningún plano toma los dos
  valores entre sus vértices. El tamaño máximo se lee de los planos del cardinal.
- **Controles.** Cada testigo se vuelve a verificar contando vecinos. Para cada clase, `F` coincide con la de su
  complemento, que se calcula aparte. Para `3 ≤ p ≤ 13` coincide con una búsqueda ingenua por combinaciones, de mayor a menor.
  Corrida completa: 4,6 s con cuatro procesos.

- **`p = 29` y `p = 31`** (`grande.py`). Para cada clase, o se exhibe un conjunto regular de orden al menos `q + 1`,
  verificado aparte, o se recorren los `2^(p−1)` subconjuntos, en bloques de `2^20`, y se obtiene el máximo exacto.
  El valor `q` del autor sólo fija el umbral de corte: si fuera falso, el conteo o el máximo saldrían distintos.
  En `p = 29`, 1177 clases tienen testigo de orden ≥ 12 y las 5 restantes dan 11. En `p = 31`, 2174 tienen testigo de
  orden ≥ 13 y las 18 restantes dan 12. El conjunto de minimizadores es cerrado por complemento en los dos casos.
  Con `p = 23` y umbral 11, este script repite las 12 clases con `F = 10` del primero.


## Qué no

- El resto del censo de B (los regulares de orden ≤ 14, `q(13) = q(14) = 5`) **no se tocó**: sigue sin gate.
- No se revisaron el código del autor, sus trazas ni las decisiones `INFEASIBLE` de CP-SAT, sólo sus resultados.
- Es un gate de un agente, y no es ciego.
- En `p = 29` y `p = 31` no se calculó `F` exacto de las clases no minimizadoras, sólo que supera a `q`.

## Primer paso que falla o falta

Ninguno falla, ni en lo pedido (`p ≤ 23`) ni en la extensión opcional a 29 y 31.

## Siguiente paso concreto

Gate del censo de regulares de orden ≤ 14 con otro generador, empezando por `n = 13`, `d = 6` (367.860 grafos), que
es donde sale `q(13) = 5`.

## Script, `p ≤ 23`

```python
"""Gate 127. F(R-0) exacto para circulantes de orden primo; sin poda: recorre los 2^(p-1) subconjuntos
en paralelo de bits (bit s de cada entero = subconjunto s)."""
import sys, time
from multiprocessing import Pool
from itertools import combinations
def clases(p):                      # S = -S codificado por mitades 1..h; órbitas por multiplicador
    h=(p-1)//2; vistos=set(); out=[]
    for m in range(1<<h):
        T=frozenset(i+1 for i in range(h) if m>>i&1)
        if T in vistos: continue
        orb={frozenset(min(a*t%p,p-a*t%p) for t in T) for a in range(1,h+1)}
        vistos|=orb; out.append(tuple(sorted(min(orb,key=sorted))))
    return out
def tablas(n):
    N=1<<n; full=(1<<N)-1; X=[]
    for i in range(n):              # patrón: bit s encendido sii i pertenece a s
        b=1<<i; w=((1<<b)-1)<<b; L=2*b
        while L<N: w|=w<<L; L*=2
        X.append(w)
    return full,X
def suma(vs):                       # contador vertical
    c=[]
    for x in vs:
        for j in range(len(c)):
            c[j],x=c[j]^x,c[j]&x
            if not x: break
        else:
            if x: c.append(x)
    return c
def ini(p):
    global P,FULL,X,TAM
    P=p; FULL,X=tablas(p-1); TAM=suma(X)
def F0(T):
    p=P; n=p-1; con={t for t in T}|{p-t for t in T}
    reg=FULL; uno=[0]*6; cero=[0]*6   # uno[j]: algún elegido con bit j del grado en 1; cero[j]: en 0
    for v in range(1,p):
        g=suma([X[u-1] for u in range(1,p) if (u-v)%p in con]); x=X[v-1]
        for j in range(6):
            b=g[j] if j<len(g) else 0
            uno[j]|=x&b; cero[j]|=x&~b
    for j in range(6): reg&=~(uno[j]&cero[j])
    k=0; M=reg
    for j in reversed(range(len(TAM))):
        if M&TAM[j]: M&=TAM[j]; k|=1<<j
        # si no, todos los de M tienen ese bit en 0
    s=(M&-M).bit_length()-1; W=[i+1 for i in range(n) if s>>i&1]
    return T,k,W
def verifica(p,T,W):
    con={t for t in T}|{p-t for t in T}
    return len({sum((u-v)%p in con for u in W) for v in W})==1
def ingenuo(p,T):                   # control: combinaciones, de mayor a menor
    for k in range(p-1,0,-1):
        for W in combinations(range(1,p),k):
            if verifica(p,T,W): return k
if __name__=="__main__":
    for p in map(int,sys.argv[1:]):
        t=time.time(); C=clases(p); h=(p-1)//2
        with Pool(4,ini,(p,)) as po: R=po.map(F0,C,chunksize=1)
        assert all(len(W)==k and verifica(p,T,W) for T,k,W in R)
        D={T:k for T,k,W in R}; todos=set(range(1,h+1))
        def canon(T): return tuple(sorted(min(({min(a*t%p,p-a*t%p) for t in T} for a in range(1,h+1)),key=sorted)))
        assert all(D[canon(todos-set(T))]==k for T,k in D.items())   # simetría por complemento
        ctl=""
        if p<=13: assert all(ingenuo(p,T)==k for T,k in D.items()); ctl=" ingenuo=OK"
        q=min(D.values()); hist={k:list(D.values()).count(k) for k in sorted(set(D.values()))}
        print(f"p={p} clases={len(C)} q={q} (p-1)/2={h} bajo={sum(k<h for k in D.values())} hist={hist}{ctl} {time.time()-t:.1f}s")
        for T,k,W in R:
            if k==q and p>=13: print("   min",T,"testigo",W)
        if p==19: print("   canon(2,4,5)=",canon((2,4,5)),"F=",D[canon((2,4,5))])
        sys.stdout.flush()
```

Salida (`python3 censo.py 3 5 7 11 13 17 19 23`), sin los listados de minimizadores:

```
p=3 clases=2 q=2 (p-1)/2=1 bajo=0 hist={2: 2} ingenuo=OK
p=5 clases=3 q=2 (p-1)/2=2 bajo=0 hist={2: 1, 4: 2} ingenuo=OK
p=7 clases=4 q=4 (p-1)/2=3 bajo=0 hist={4: 2, 6: 2} ingenuo=OK
p=11 clases=8 q=6 (p-1)/2=5 bajo=0 hist={6: 2, 7: 2, 8: 2, 10: 2} ingenuo=OK
p=13 clases=14 q=6 (p-1)/2=6 bajo=0 hist={6: 3, 8: 5, 9: 2, 10: 2, 12: 2} ingenuo=OK
p=17 clases=36 q=8 (p-1)/2=8 bajo=0 hist={8: 5, 9: 2, 10: 10, 11: 4, 12: 8, 13: 3, 14: 2, 16: 2}
p=19 clases=60 q=8 (p-1)/2=9 bajo=6 hist={8: 6, 9: 2, 10: 14, 11: 2, 12: 24, 14: 6, 15: 2, 16: 2, 18: 2}
   canon(2,4,5)= (1, 2, 7) F= 8
p=23 clases=188 q=10 (p-1)/2=11 bajo=12 hist={10: 12, 11: 18, 12: 52, 13: 14, 14: 44, 15: 14, 16: 14, 17: 6, 18: 6, 19: 4, 20: 2, 22: 2}
```

## Script, `p = 29` y `p = 31`

`python3 grande.py 29 12` (13 s) y `python3 grande.py 31 13` (145 s), con cuatro procesos; importa `censo.py`, el de arriba.

```python
"""Gate 127, p grande. Para cada clase: o un conjunto regular de orden >= K, verificado, o el máximo exacto
sobre los 2^(p-1) subconjuntos, recorridos en 2^(p-21) bloques de 2^20. Uso: grande.py p K"""
import sys, time
from multiprocessing import Pool
from censo import clases, tablas, suma, verifica
B=20
def ini(p,K):
    global P,KK,FULL,X,SZ,ALTOS
    P,KK=p,K; FULL,X=tablas(B); e=p-1-B
    SZ=[suma(X+[FULL]*c) for c in range(e+1)]      # planos del cardinal, según cuántos altos hay
    ALTOS=sorted(range(1<<e),key=lambda a:(abs(2*a.bit_count()-e),a))
def bloque(con,a):
    p=P; Y=X+[FULL if a>>i&1 else 0 for i in range(p-1-B)]
    uno=[0]*6; cero=[0]*6
    for v in range(1,p):
        x=Y[v-1]
        if not x: continue
        g=suma([Y[u-1] for u in range(1,p) if (u-v)%p in con and Y[u-1]])
        for j in range(6):
            b=g[j] if j<len(g) else 0
            uno[j]|=x&b; cero[j]|=x&~b
    M=FULL
    for j in range(6): M&=~(uno[j]&cero[j])
    if not M: return 0,[]
    T=SZ[a.bit_count()]; k=0
    for j in reversed(range(len(T))):
        if M&T[j]: M&=T[j]; k|=1<<j
    s=((M&-M).bit_length()-1)|a<<B
    return k,[i+1 for i in range(p-1) if s>>i&1]
def F(T):
    con=set(T)|{P-t for t in T}; k,W,n=0,[],0
    for a in ALTOS:
        n+=1; r=bloque(con,a)
        if r[0]>k: k,W=r
        if k>=KK: break
    return T,k,W,n
if __name__=="__main__":
    p,K=int(sys.argv[1]),int(sys.argv[2]); t=time.time(); h=(p-1)//2; C=clases(p); D={}; mal=[]
    with Pool(4,ini,(p,K)) as po:
        for T,k,W,n in po.imap_unordered(F,C,chunksize=1):
            assert len(W)==k and verifica(p,T,W)
            D[T]=k
            if k<K:
                assert n==1<<(p-1-B); mal.append((T,k,W)); print("  sin regular >=",K,": F =",k,T,W,flush=True)
    assert len(D)==len(C)
    def canon(T): return tuple(sorted(min(({min(a*t%p,p-a*t%p) for t in T} for a in range(1,h+1)),key=sorted)))
    M={T for T,_,_ in mal}; todos=set(range(1,h+1))
    assert {canon(todos-set(T)) for T in M}==M     # cerrado por complemento
    print(f"p={p} clases={len(C)} con testigo >={K}: {len(C)-len(M)}; exhaustivas: {len(M)}, F={sorted({k for _,k,_ in mal})} {time.time()-t:.0f}s")
```

Salida completa; cada línea trae `F`, los saltos positivos de `S` y un testigo de orden `F`:

```
  sin regular >= 12 : F = 11 (1, 2, 4, 5, 12) [1, 5, 7, 9, 13, 18, 19, 21, 22, 24, 25]
  sin regular >= 12 : F = 11 (1, 2, 3, 4, 7, 9, 10) [1, 4, 7, 9, 10, 13, 18, 21, 22, 24, 27]
  sin regular >= 12 : F = 11 (1, 2, 3, 8, 10, 11, 14) [3, 5, 6, 7, 13, 14, 15, 21, 22, 23, 25]
  sin regular >= 12 : F = 11 (1, 2, 3, 4, 7, 11, 12) [4, 6, 7, 8, 9, 11, 20, 21, 22, 23, 24]
  sin regular >= 12 : F = 11 (1, 2, 3, 4, 5, 6, 10, 12, 14) [1, 2, 3, 5, 9, 13, 17, 21, 23, 24, 25]
p=29 clases=1182 con testigo >=12: 1177; exhaustivas: 5, F=[11] 13s
  sin regular >= 13 : F = 12 (1, 2, 6, 7, 8, 10) [4, 5, 6, 8, 9, 10, 19, 21, 22, 23, 24, 26]
  sin regular >= 13 : F = 12 (1, 2, 3, 6, 7, 9, 10) [1, 2, 5, 6, 7, 11, 13, 21, 22, 23, 27, 28]
  sin regular >= 13 : F = 12 (1, 2, 6, 8, 10, 13) [2, 3, 9, 11, 12, 14, 15, 21, 22, 24, 25, 27]
  sin regular >= 13 : F = 12 (1, 2, 3, 4, 5, 10, 12, 15) [2, 7, 12, 14, 16, 17, 19, 21, 23, 24, 26, 28]
  sin regular >= 13 : F = 12 (1, 2, 3, 4, 9, 10, 12, 13) [13, 14, 15, 16, 17, 18, 20, 21, 22, 23, 24, 25]
  sin regular >= 13 : F = 12 (1, 2, 3, 5, 6, 8, 9, 11, 15) [2, 4, 5, 7, 10, 15, 20, 21, 22, 23, 24, 25]
  sin regular >= 13 : F = 12 (1, 2, 3, 4, 6, 7, 13) [1, 2, 4, 8, 14, 15, 17, 22, 23, 24, 25, 27]
  sin regular >= 13 : F = 12 (1, 2, 3, 4, 7, 9, 13, 15) [4, 6, 7, 9, 16, 17, 18, 21, 23, 26, 27, 28]
  sin regular >= 13 : F = 12 (1, 2, 3, 4, 6, 7, 10, 12) [2, 3, 6, 9, 13, 14, 16, 21, 22, 24, 25, 26]
  sin regular >= 13 : F = 12 (1, 2, 3, 5, 7, 15) [1, 2, 3, 5, 6, 10, 17, 21, 22, 24, 25, 26]
  sin regular >= 13 : F = 12 (1, 2, 4, 5, 9, 10, 14) [3, 4, 6, 10, 12, 13, 20, 21, 23, 24, 26, 27]
  sin regular >= 13 : F = 12 (1, 2, 3, 6, 8, 13, 15) [3, 6, 11, 12, 14, 17, 18, 21, 22, 23, 25, 26]
  sin regular >= 13 : F = 12 (1, 2, 4, 5, 9, 10, 12) [2, 6, 7, 8, 9, 10, 14, 21, 22, 23, 26, 27]
  sin regular >= 13 : F = 12 (1, 2, 3, 6, 7, 11, 13) [3, 4, 6, 7, 15, 17, 18, 21, 23, 25, 26, 27]
  sin regular >= 13 : F = 12 (1, 2, 3, 4, 7, 8, 9, 10, 12) [2, 7, 8, 9, 10, 15, 16, 21, 22, 23, 24, 29]
  sin regular >= 13 : F = 12 (1, 2, 3, 4, 5, 9, 11, 12) [5, 6, 7, 8, 9, 11, 19, 21, 22, 23, 24, 25]
  sin regular >= 13 : F = 12 (1, 2, 3, 4, 8, 9, 10, 14) [5, 7, 9, 11, 13, 16, 19, 21, 24, 25, 26, 27]
  sin regular >= 13 : F = 12 (1, 2, 3, 4, 5, 9, 10, 12, 15) [1, 2, 3, 4, 5, 6, 20, 21, 22, 23, 24, 25]
p=31 clases=2192 con testigo >=13: 2174; exhaustivas: 18, F=[12] 145s
```

ESTADO: PROBADO, por cómputo exhaustivo para todo primo p ≤ 31: el primer caso con F(R − v) < (p−1)/2 es p = 19, con ±{2,4,5} y 8 < 9.
