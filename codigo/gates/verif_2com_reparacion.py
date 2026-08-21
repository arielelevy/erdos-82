"""Se puede rescatar B9 con un host DENTRO de la ventana C=2,5?

El grid de R1_deloc §4 dice kappa_max = 0,0743 en (beta=0,5, p_in=0,426, p_cr=0,574).
Si eso es Theta(m), B_spec GLOBAL sigue siendo falsa a C=2,5 y el par B9+B10 cierra a un
solo C — con otro host, no con 2com.

Se mide: lambda_top(modularidad)/m, y hom por busqueda fuerte (clique e independiente)
con testigo VERIFICADO.
"""
import math
import numpy as np
from verif_2com_clase import (clique_greedy_grado, plateau_search, verificar_clique,
                             hom_greedy_repo)


def dos_bloques(m, p_in, p_cr, seed=2):
    r = np.random.default_rng(seed)
    h = m // 2
    P = np.full((m, m), p_cr)
    P[:h, :h] = p_in
    P[h:, h:] = p_in
    U = (r.random((m, m)) < P).astype(np.int8)
    A = np.triu(U, 1)
    return (A + A.T)


def lam_modularidad(A):
    d = A.sum(1).astype(np.float64)
    S = d.sum()
    B = A.astype(np.float64) - np.outer(d, d) / S
    lam = np.linalg.eigvalsh(B)
    return float(np.abs(lam).max())


def hom_fuerte(A, seed=1):
    """cota inferior de hom con testigo verificado: clique en A e independiente en A."""
    S1 = plateau_search(A, clique_greedy_grado(A, reps=15, seed=seed), iters=2500,
                        seed=seed + 1)
    okc = verificar_clique(A, S1)
    Ac = 1 - A
    np.fill_diagonal(Ac, 0)
    S2 = plateau_search(Ac, clique_greedy_grado(Ac, reps=15, seed=seed + 2), iters=2500,
                        seed=seed + 3)
    oki = verificar_clique(Ac, S2)
    assert okc and oki
    return len(S1), len(S2)


print("host 'anticom_win': beta=1/2, p_in = 0,426, p_cruce = 0,574  (esquina del grid a C=2,5)")
print(f"{'m':>6} {'lam/m':>8} {'lam/sqrt(m)':>12} {'omega':>6} {'alpha':>6} "
      f"{'hom_greedy':>11} {'2,5log2m':>9} {'veredicto':>12}")
for m in (512, 1024, 2048, 4096):
    A = dos_bloques(m, 0.426, 0.574)
    lam = lam_modularidad(A)
    w, a = hom_fuerte(A)
    hg = hom_greedy_repo(A, reps=40, seed=0)
    cap = 2.5 * math.log2(m)
    ver = "EN clase" if max(w, a) <= cap else "FUERA"
    print(f"{m:6d} {lam/m:8.4f} {lam/math.sqrt(m):12.2f} {w:6d} {a:6d} {hg:11d} "
          f"{cap:9.1f} {ver:>12}")
