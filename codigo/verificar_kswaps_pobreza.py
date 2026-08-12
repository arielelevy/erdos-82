# -*- coding: utf-8 -*-
"""Bloque 1b: pobreza => gemelos, por conteo. Q(T) = (1/m) sum_w C(k,j_w)/2^k.

CRITERIO FIJADO ANTES DE MEDIR (2026-08-11):
  E1  Q(T) en G(m,1/2) concentra en p_k = C(2k,k)/4^k, dentro de +-10%. Es la cuenta de
      §1; si falla, la identidad E[d_k] = 1-Q esta mal escrita.
  E2  Q(T) en el control de gemelos debe ser MUCHO menor (T dentro de una clase => todo w
      es todo-o-nada => Q = 2^{-k}, el minimo). Barra: Q_twin/Q_gnp <= 0.6.
  E3  ★ k=2: NINGUN T muestreado debe ser pobre, o sea min_T Q(T) > 2^{-2/c*_2} = 0.2113,
      en los dos hosts. 0 excepciones. Es la prediccion s >= 1.156 > 1 (imposible).
  E4  k=3: los T pobres (Q <= 0.1583) deben tener s = f_0+f_3 >= 0.869. 0 excepciones.
"""
import random
from math import comb
import verificar_CVc as V

def Q_y_s(A, m, T, k):
    Tm = 0
    for u in T: Tm |= 1 << u
    js = [bin(A[w] & Tm).count("1") for w in range(m) if w not in T]
    n = len(js)
    Q = sum(comb(k, j) for j in js) / (n * 2 ** k)
    s = sum(1 for j in js if j in (0, k)) / n
    return Q, s

M, NT = 96, 500
CST = {2: 0.891, 3: 1.128, 4: 1.348}
print("Bloque 1b: pobreza => gemelos.  E1-E4 prefijados\n")
res = {}
for tipo in ("gnp", "twin"):
    A = V.host(M, tipo, seed=77, ncl=4)
    for k in (2, 3, 4):
        rng = random.Random(5 * k + (0 if tipo == "gnp" else 1))
        d = [Q_y_s(A, M, rng.sample(range(M), k), k) for _ in range(NT)]
        Qs = [q for q, _ in d]
        pk = comb(2 * k, k) / 4 ** k
        umbral = 2 ** (-k / CST[k])
        pobres = [(q, s) for q, s in d if q <= umbral]
        res[(tipo, k)] = (sum(Qs) / NT, min(Qs), pk, umbral, pobres, d)
        print(f"  {tipo:5s} k={k} | Q_med={sum(Qs)/NT:.4f} Q_min={min(Qs):.4f} | "
              f"p_k={pk:.4f} (ratio {sum(Qs)/NT/pk:.3f}) | umbral pobreza={umbral:.4f} | "
              f"pobres={len(pobres)}/{NT}")
print("\nRESUMEN")
for k in (2, 3, 4):
    r = res[("gnp", k)][0] / res[("gnp", k)][2]
    print(f"  E1 k={k}: Q_med/p_k (gnp) = {r:.3f} {'OK' if 0.9 <= r <= 1.1 else 'FALLA'}")
for k in (2, 3, 4):
    rz = res[("twin", k)][0] / res[("gnp", k)][0]
    print(f"  E2 k={k}: Q_twin/Q_gnp = {rz:.3f} {'OK' if rz <= 0.6 else 'FALLA'}")
ex2 = sum(len(res[(t, 2)][4]) for t in ("gnp", "twin"))
print(f"  E3 k=2 (pobreza imposible): {ex2} pobres de {2*NT} "
      f"{'OK' if ex2 == 0 else 'FALLA'}")
mal = [(q, s) for t in ("gnp", "twin") for q, s in res[(t, 3)][4] if s < 0.869]
print(f"  E4 k=3 (pobre => s>=0.869): {len(mal)} excepciones de "
      f"{sum(len(res[(t,3)][4]) for t in ('gnp','twin'))} pobres "
      f"{'OK' if not mal else 'FALLA'}")
