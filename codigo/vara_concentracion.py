"""ATACAR LA CONCENTRACION: ¿E_p[kappa] ~ |1-2s/k|^w ?

Dos afirmaciones a testear por separado, para no confundirlas:
 (A) la asintotica de Krawtchouk:  K_n^{(M)}(m)/C(M,n)  ~  (1-2n/M)^m
 (B) la concentracion:  p(n) concentra cerca del reparto proporcional n_j/M_j ~ s/k
 (C) y el producto:  |E_p[kappa]|  <=  |1-2s/k|^w  (aprox), que es lo que cierra la vara

CRITERIOS PREFIJADOS
 (A) error relativo max sobre M <= 40, n y m en rango amplio.  <= 25 % -> vale como forma
 (B) se mide la desviacion  max_j |n_j/M_j - s/k|  bajo p, ponderada.  <= 0,15 -> concentra
 (C) se compara |E_p[kappa]| exacto contra |1-2s/k|^w.  La cota tiene que DOMINAR (o quedar
     dentro de un factor chico); si |E_p[kappa]| la SUPERA, la prediccion es falsa.
"""
import itertools
from collections import defaultdict
from math import comb

def kraw(M, n, m):
    return sum((-1)**j * comb(m, j) * comb(M-m, n-j) for j in range(n+1))

print("(A) asintotica de Krawtchouk normalizado contra (1-2n/M)^m")
print(f"{'M':>4} {'n':>4} {'m':>3} {'K/C exacto':>12} {'(1-2n/M)^m':>12} {'err rel':>9}")
peorA = 0.0
for M in (12, 20, 32, 40):
    for frac in (0.25, 0.4, 0.5):
        n = int(round(frac*M))
        for m in (2, 4, 6):
            if m > M: continue
            ex = kraw(M, n, m)/comb(M, n)
            ap = (1 - 2*n/M)**m
            err = abs(ex-ap)/max(abs(ap), 1e-12) if ap != 0 else abs(ex)
            peorA = max(peorA, min(err, 9.99))
            if M in (20, 40) and frac in (0.25, 0.5):
                print(f"{M:>4} {n:>4} {m:>3} {ex:>12.6f} {ap:>12.6f} {err*100:>8.1f}%")
print(f"  peor error relativo (A): {peorA*100:.1f}%   -> "
      f"{'VALE como forma' if peorA <= 0.25 else 'NO vale'}\n")

def tabla_N(k):
    pares = list(itertools.combinations(range(k), 2)); T = defaultdict(int)
    for E in range(1 << len(pares)):
        deg = [0]*k
        for b,(i,j) in enumerate(pares):
            if E>>b & 1: deg[i]+=1; deg[j]+=1
        T[tuple(deg)] += 1
    return T

print("(B)+(C) la concentracion y la prediccion, sobre el ensemble exacto")
print(f"{'k':>3} {'M_j':>10} {'m_j':>9} {'s':>3} {'w':>3} {'|E_p[k]|':>10} "
      f"{'|1-2s/k|^w':>11} {'domina?':>8} {'desv max':>9}")
ok_dom = True; peorB = 0.0
for k in (7,):
    T = tabla_N(k)
    for M in ([3,2,2],[2,3,3],[3,3,2]):
        if sum(M) != k: continue
        for q in (3, 4):
            c = []
            for j,Mj in enumerate(M): c += [q-j]*Mj
            if min(c) < 0: continue
            for w in (2, 3, 4):
                if w >= k: continue
                m = [sum(1 for i in range(w) if c[i] == q-j) for j in range(3)]
                for s in (2, 3, 4):
                    num = 0.0; den = 0.0; desv = 0.0
                    for n0 in range(min(s,M[0])+1):
                        for n1 in range(min(s-n0,M[1])+1):
                            n2 = s-n0-n1
                            if n2 < 0 or n2 > M[2]: continue
                            S = (tuple(range(n0)) + tuple(range(M[0],M[0]+n1))
                                 + tuple(range(M[0]+M[1],M[0]+M[1]+n2)))
                            d = tuple(c[i]+(1 if i in S else 0) for i in range(k))
                            N = T.get(d,0)
                            if N == 0: continue
                            P = 1; Q = 1
                            for Mj,nj,mj in zip(M,[n0,n1,n2],m):
                                P *= kraw(Mj,nj,mj); Q *= comb(Mj,nj)
                            num += N*P; den += N*Q
                            peso = N*Q
                            desv = max(desv, peso and max(abs(nj/Mj - s/k)
                                                          for Mj,nj in zip(M,[n0,n1,n2])))
                    if den == 0: continue
                    E = abs(num/den); pred = abs(1-2*s/k)**w
                    dom = E <= pred*1.5 + 1e-9
                    ok_dom &= dom; peorB = max(peorB, desv)
                    if w == 2 and s in (3,4):
                        print(f"{k:>3} {str(M):>10} {str(m):>9} {s:>3} {w:>3} {E:>10.6f} "
                              f"{pred:>11.6f} {'si' if dom else 'NO':>8} {desv:>9.3f}")
print()
print(f"(B) desviacion maxima del reparto proporcional: {peorB:.3f}")
print(f"(C) la prediccion |1-2s/k|^w domina (x1,5) en todas: {ok_dom}")
