"""
isotropic.py — Ataque a Gallai mod 4 via subespacios isotropicos.

Derivacion (verificada en gallai_mechanism.py):
  Gallai mod 2 funciona porque para M simetrica sobre F2 con delta=diag(M):
      z^T M z = z^T delta   (mod 2)      [los cruzados 2*sum_{i<j} mueren]
  luego Mz=0 => z^T delta = 0 => delta perp ker(M) => delta in Im(M) => Mx=delta soluble.

  Sobre Z/4 la identidad adquiere el acarreo:
      z^T M z = z^T delta + 2 Q(z)  (mod 4),   Q(z)=sum_{i<j} M_ij z_i z_j (mod 2)
  Asi que la obstruccion es exactamente el funcional cuadratico  z -> Q(z) mod 2  sobre ker(M).

IDEA: toda forma cuadratica sobre F2 en dimension k se anula en un subespacio ISOTROPICO de
dimension >= ~k/2. Si Q se anula en un subespacio grande de ker(M), la obstruccion desaparece
ahi y deberian aparecer soluciones.

Este script mide: (a) dim ker, (b) si Q es identicamente 0 en ker (=> obstruccion vacia),
(c) el mayor subespacio de ker donde Q se anula, (d) si eso predice solubilidad mod 4.
"""
import numpy as np
from erdos82_core import random_graph


def f2_kernel_basis(M):
    M = (M % 2).astype(int).copy()
    n = M.shape[1]
    red = M.copy(); piv_of_col = {}; piv = []; r = 0
    for c in range(n):
        p = None
        for i in range(r, red.shape[0]):
            if red[i, c]: p = i; break
        if p is None: continue
        red[[r, p]] = red[[p, r]]
        for i in range(red.shape[0]):
            if i != r and red[i, c]: red[i] = (red[i] + red[r]) % 2
        piv_of_col[c] = r; piv.append(c); r += 1
    free = [c for c in range(n) if c not in piv]
    basis = []
    for fcol in free:
        x = np.zeros(n, dtype=int); x[fcol] = 1
        for c in piv: x[c] = red[piv_of_col[c], fcol] % 2
        basis.append(x % 2)
    return basis


def Qform(M4, z):
    n = len(z); s = 0
    for i in range(n):
        if z[i]:
            for j in range(i + 1, n):
                if z[j]: s += M4[i, j]
    return s % 2


def solvable_mod4(M4, delta4):
    """¿Existe x en {0,1}^n con M4 x = delta4 (mod 4)?  (fuerza bruta, n chico)"""
    n = M4.shape[0]
    for mask in range(1 << n):
        x = np.array([(mask >> i) & 1 for i in range(n)])
        if np.all((M4 @ x - delta4) % 4 == 0): return True
    return False


if __name__ == "__main__":
    rng = np.random.default_rng(0)
    print("Obstruccion a Gallai mod 4:  el funcional Q(z) mod 2 sobre ker(M)")
    print()
    print(f"{'n':>3} {'dim ker':>8} {'Q==0 en ker?':>13} {'max dim isotrop':>16} | {'soluble mod4':>12}")
    print("-" * 62)
    stats = {"Qzero_and_solv": 0, "Qzero_not_solv": 0, "Qnz_and_solv": 0, "Qnz_not_solv": 0}
    for t in range(40):
        n = int(rng.integers(6, 11))
        G = random_graph(n, 0.5, seed=int(rng.integers(10**6)))
        d = G.sum(1)
        M2 = (G + np.diag(d % 2)) % 2
        M4 = (G + np.diag(d)) % 4
        delta4 = np.diag(M4).copy()
        basis = f2_kernel_basis(M2)
        k = len(basis)
        # Q identicamente 0 en ker?
        allz = []
        for mask in range(1 << k):
            z = np.zeros(n, dtype=int)
            for b in range(k):
                if (mask >> b) & 1: z = (z + basis[b]) % 2
            allz.append(z)
        qvals = [Qform(M4, z) for z in allz]
        qzero = all(v == 0 for v in qvals)
        # mayor subespacio isotropico (busqueda simple sobre subconjuntos de la base)
        best_iso = 0
        for mask in range(1 << k):
            sel = [basis[b] for b in range(k) if (mask >> b) & 1]
            if not sel: continue
            span = []
            for m2 in range(1, 1 << len(sel)):
                z = np.zeros(n, dtype=int)
                for b in range(len(sel)):
                    if (m2 >> b) & 1: z = (z + sel[b]) % 2
                span.append(z)
            if all(Qform(M4, z) == 0 for z in span): best_iso = max(best_iso, len(sel))
        solv = solvable_mod4(M4, delta4)
        key = ("Qzero" if qzero else "Qnz") + ("_and_solv" if solv else "_not_solv")
        stats[key] += 1
        if t < 12:
            print(f"{n:>3} {k:>8} {str(qzero):>13} {best_iso:>16} | {str(solv):>12}")
    print()
    print("correlacion obstruccion <-> solubilidad:")
    for k_, v in stats.items(): print(f"   {k_:>18}: {v}")
