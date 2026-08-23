"""★ LA IDENTIDAD DE LOS TRES KRAWTCHOUKS -- verificacion exacta.

c_i = q - a_i - b_i con a_i,b_i in {0,1}  ⟹  c_i in {q-2,q-1,q}: SOLO 3 CLASES.
Sea M_j = #vertices de clase j, m_j = |J0 ∩ clase j|, y n_j = |S ∩ clase j|. Entonces
N(c+1_S) depende de S SOLO por (n_0,n_1,n_2), y

  sum_S (-1)^{|J0∩S|} N_S = sum_{n_0+n_1+n_2=s} N(n) * prod_j K_{n_j}^{(M_j)}(m_j)
  sum_S N_S               = sum_{n_0+n_1+n_2=s} N(n) * prod_j C(M_j, n_j)

Criterio (T3-1): la identidad debe valer EXACTO (error 0 en aritmetica entera).
Criterio (T3-2): y la cota  ratio <= max_n prod_j |K_{n_j}(m_j)|/C(M_j,n_j)  debe DOMINAR.
"""
import itertools
from collections import defaultdict
from math import comb
from fractions import Fraction

def kraw(M, n, m):
    return sum((-1)**j * comb(m, j) * comb(M-m, n-j) for j in range(n+1))

def tabla_N(k):
    pares = list(itertools.combinations(range(k), 2)); T = defaultdict(int)
    for E in range(1 << len(pares)):
        deg = [0]*k
        for b,(i,j) in enumerate(pares):
            if E>>b & 1: deg[i]+=1; deg[j]+=1
        T[tuple(deg)] += 1
    return T

print(f"{'k':>3} {'clases (M_j)':>14} {'w':>3} {'(m_j)':>10} {'s':>3} "
      f"{'directo':>12} {'3-Krawtchouk':>14} {'igual?':>7} {'ratio':>9} {'cota':>9} {'dom?':>5}")
ok_id = True; ok_dom = True
for k in (6, 7):
    T = tabla_N(k)
    for clases in ([2,2,2],[3,2,2],[1,3,3],[2,3,2]):
        if sum(clases) != k: continue
        for q in (3, 4):
            c = []
            for j,M in enumerate(clases): c += [q - j]*M      # clase j -> valor q-j
            if min(c) < 0: continue
            for w in (2, 3):
                if w >= k: continue
                J0 = list(range(w))
                m = [sum(1 for i in J0 if c[i] == q-j) for j in range(3)]
                M = clases
                for s in (2, 3):
                    # directo
                    num = 0; den = 0
                    for S in itertools.combinations(range(k), s):
                        d = tuple(c[i] + (1 if i in S else 0) for i in range(k))
                        N = T.get(d, 0)
                        if N == 0: continue
                        num += ((-1)**len([i for i in S if i < w])) * N
                        den += N
                    if den == 0: continue
                    # 3-Krawtchouk: N(n) leido de un representante de cada (n_j)
                    num2 = 0; den2 = 0; peor = Fraction(0)
                    for n0 in range(min(s,M[0])+1):
                        for n1 in range(min(s-n0,M[1])+1):
                            n2 = s-n0-n1
                            if n2 < 0 or n2 > M[2]: continue
                            S = (tuple(range(n0)) + tuple(range(M[0], M[0]+n1))
                                 + tuple(range(M[0]+M[1], M[0]+M[1]+n2)))
                            d = tuple(c[i] + (1 if i in S else 0) for i in range(k))
                            N = T.get(d, 0)
                            if N == 0: continue
                            P = 1; Q = 1
                            for j,(Mj,nj,mj) in enumerate(zip(M,[n0,n1,n2],m)):
                                P *= kraw(Mj, nj, mj); Q *= comb(Mj, nj)
                            num2 += N*P; den2 += N*Q
                            if Q: peor = max(peor, abs(Fraction(P, Q)))
                    igual = (num == num2 and den == den2)
                    ok_id &= igual
                    r = abs(Fraction(num, den)); dom = (r <= peor)
                    ok_dom &= dom
                    print(f"{k:>3} {str(M):>14} {w:>3} {str(m):>10} {s:>3} "
                          f"{num:>6}/{den:<5} {num2:>6}/{den2:<6} {'SI' if igual else 'NO':>7} "
                          f"{float(r):>9.5f} {float(peor):>9.5f} {'si' if dom else 'NO':>5}")
print()
print("(T3-1) la identidad de los tres Krawtchouks vale EXACTO en todas:", ok_id)
print("(T3-2) la cota por el maximo del producto DOMINA en todas:", ok_dom)
