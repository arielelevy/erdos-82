# G2_lp.py -- frente G2, blanco 2(c): juego  t(delta,s) = max_mu min_C sum_a mu_a g_C(a)/|C|  en RACIONALES,
# sobre las filas de G2_filas.jl (fuerza bruta).  Codigo propio; del autor solo se LEEN datos para comparar:
# su archivo de filas dualS_<delta>_<s>.txt y su log E2_exacto_D9.log (valor declarado).
#   1. LP en flotante (scipy/HiGHS) para proponer soportes.
#   2. Sistemas lineales exactos (Fraction) sobre los soportes -> mu y nu racionales.
#   3. Verificacion exacta e independiente de cada lado:
#        t_inf = min_C sum_a mu_a g_C(a)/|C|   (mu >= 0, suma 1)  : cota inferior valida por si sola
#        t_sup = max_a sum_C nu_C g_C(a)/|C|   (nu >= 0, suma 1)  : cota superior valida por si sola
# uso: python G2_lp.py delta s filas.txt [autor_filas.txt] [autor_log]
import sys, re
from fractions import Fraction as Fr
import numpy as np
from scipy.optimize import linprog


def gauss(eqs, nvar, guess):
    """eqs: lista de (coefs[nvar], rhs) en Fraction.  Devuelve una solucion exacta (libres := guess) o None."""
    M = [list(c) + [r] for (c, r) in eqs]
    piv = []
    row = 0
    for col in range(nvar):
        pr = next((i for i in range(row, len(M)) if M[i][col] != 0), None)
        if pr is None:
            continue
        M[row], M[pr] = M[pr], M[row]
        pv = M[row][col]
        M[row] = [x / pv for x in M[row]]
        for i in range(len(M)):
            if i != row and M[i][col] != 0:
                f = M[i][col]
                M[i] = [x - f * y for x, y in zip(M[i], M[row])]
        piv.append(col)
        row += 1
        if row == len(M):
            break
    for i in range(row, len(M)):
        if M[i][nvar] != 0:
            return None  # inconsistente
    sol = [None] * nvar
    libres = [c for c in range(nvar) if c not in piv]
    for c in libres:
        sol[c] = Fr(guess[c]).limit_denominator(10 ** 6)
    for i, c in enumerate(piv):
        sol[c] = M[i][nvar] - sum(M[i][l] * sol[l] for l in libres)
    return sol


def main():
    delta, s = int(sys.argv[1]), int(sys.argv[2])
    D = s // 2
    lo = min(delta - D, 0)
    hi = delta + s
    ncol = hi - lo + 1
    todas = []
    for l in open(sys.argv[3]):
        f = l.split(" | ")[0].split()
        assert len(f) == 1 + ncol
        todas.append(tuple(int(x) for x in f))
    filas11 = sorted(set(todas))                       # clave del autor: (n, g(lo..hi))
    # para el LP: solo a = 0..hi
    off = -lo
    filas = sorted(set((r[0],) + r[1 + off:] for r in filas11))
    A = list(range(0, hi + 1))
    na = len(A)
    print(f"par (delta,s)=({delta},{s}) D={D}: grafos={len(todas)} filas_distintas(clave a={lo}..{hi})={len(filas11)} "
          f"filas_distintas(a=0..{hi})={len(filas)} orden_max={max(r[0] for r in filas)}")
    # chequeos de cordura de las filas
    for r in filas11:
        n = r[0]
        g = r[1:]
        assert all(0 <= x <= n for x in g)
        # ventanas a<0 dominadas por a=0
        for j in range(off):
            assert g[j] <= g[off]
    # --- LP flotante ---
    R = np.array([[r[1 + j] / r[0] for j in range(na)] for r in filas])
    c = np.zeros(na + 1)
    c[-1] = -1
    Aub = np.hstack([-R, np.ones((len(filas), 1))])
    res = linprog(c, A_ub=Aub, b_ub=np.zeros(len(filas)), A_eq=[[1] * na + [0]], b_eq=[1],
                  bounds=[(0, None)] * na + [(None, None)], method="highs")
    assert res.status == 0
    mu_f = res.x[:na]
    t_f = res.x[-1]
    nu_f = -res.ineqlin.marginals
    nu_f = nu_f / nu_f.sum()
    print(f"   LP flotante: t={t_f:.9f}")
    Rex = [[Fr(r[1 + j], r[0]) for j in range(na)] for r in filas]
    best = None
    for tol in (1e-9, 1e-7, 1e-6, 1e-5):
        SA = [j for j in range(na) if mu_f[j] > tol]
        SR = [i for i in range(len(filas)) if nu_f[i] > tol]
        # primal: incognitas mu_SA, t ; ecuaciones: filas SR ajustadas, suma 1
        eqs = [([Rex[i][j] for j in SA] + [Fr(-1)], Fr(0)) for i in SR] + [([Fr(1)] * len(SA) + [Fr(0)], Fr(1))]
        sp = gauss(eqs, len(SA) + 1, [mu_f[j] for j in SA] + [t_f])
        # dual: incognitas nu_SR, t ; ecuaciones: columnas SA ajustadas, suma 1
        eqs = [([Rex[i][j] for i in SR] + [Fr(-1)], Fr(0)) for j in SA] + [([Fr(1)] * len(SR) + [Fr(0)], Fr(1))]
        sd = gauss(eqs, len(SR) + 1, [nu_f[i] for i in SR] + [t_f])
        if sp is None or sd is None:
            continue
        mu = [Fr(0)] * na
        for k, j in enumerate(SA):
            mu[j] = sp[k]
        nu = {i: sd[k] for k, i in enumerate(SR)}
        if min(mu) < 0 or min(nu.values()) < 0 or sum(mu) != 1 or sum(nu.values()) != 1:
            continue
        t_inf = min(sum(mu[j] * Rex[i][j] for j in range(na)) for i in range(len(filas)))
        t_sup = max(sum(nu[i] * Rex[i][j] for i in nu) for j in range(na))
        best = (t_inf, t_sup, mu, nu, SA, SR)
        if t_inf == t_sup:
            break
    if best is None:
        print("   SIN CERTIFICADO EXACTO")
        return
    t_inf, t_sup, mu, nu, SA, SR = best
    print(f"   t_inf={t_inf} ({float(t_inf):.9f})  t_sup={t_sup} ({float(t_sup):.9f})  "
          f"{'EXACTO' if t_inf == t_sup else 'BRECHA'}")
    print("   mu: " + ", ".join(f"a={A[j]}:{mu[j]}" for j in range(na) if mu[j] != 0))
    # mezcla entera
    from math import lcm
    w = {i: nu[i] / filas[i][0] for i in nu if nu[i] != 0}
    den = 1
    for v in w.values():
        den = lcm(den, v.denominator)
    mult = {i: int(v * den) for i, v in w.items()}
    orden = sum(mult[i] * filas[i][0] for i in mult)
    tot = [sum(mult[i] * filas[i][1 + j] for i in mult) for j in range(na)]
    print(f"   mezcla: orden={orden} tipos={len(mult)} totales por ventana a=0..{hi}: {tot} max={max(tot)} "
          f"max/orden={Fr(max(tot), orden)}")
    for i in mult:
        print(f"      {mult[i]} x fila (n={filas[i][0]}; g={filas[i][1:]})")
    # --- comparacion con datos del autor ---
    if len(sys.argv) > 4:
        aut = set()
        for l in open(sys.argv[4]):
            f = l.split(" | ")[0].split()
            aut.add(tuple(int(x) for x in f))
        mias = set(filas11)
        print(f"   AUTOR: filas={len(aut)}  mias={len(mias)}  iguales_como_conjunto={aut == mias}  "
              f"solo_autor={len(aut - mias)} solo_mias={len(mias - aut)}")
        for r in sorted(aut - mias)[:5]:
            print("      solo autor:", r)
        for r in sorted(mias - aut)[:5]:
            print("      solo mia:", r)
    if len(sys.argv) > 5:
        pat = re.compile(rf"δ={delta} s={s} D=(\d+) filas=(\d+) .*t_inf=(\d+)/(\d+)")
        for l in open(sys.argv[5], encoding="utf-8"):
            m = pat.search(l)
            if m:
                ta = Fr(int(m.group(3)), int(m.group(4)))
                print(f"   AUTOR log: filas={m.group(2)} t={ta}  coincide_valor={ta == t_inf == t_sup} "
                      f"coincide_filas={int(m.group(2)) == len(filas11)}")
    print("RESUMEN", delta, s, len(todas), len(filas11), t_inf, t_sup, "EXACTO" if t_inf == t_sup else "BRECHA")


main()
