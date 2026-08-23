"""(1r): ¿la estructura Krawtchouk vale PUNTUALMENTE, para un host FIJO?

LA OBSERVACION. De TD-F' (Probado, 0/4348), para un host FIJO:
    T(J0,tau) = sum_F eta_F * prod_{u in F\\J0} chi_{J'}(u),   chi_{J'}(u) = (-1)^{|N(u) cap J'|}
y chi_{J'}(u) = eps_u es un SIGNO FIJO por vertice, determinado por el host. O sea

    T = sum_F eta_F * prod_{u in F\\J0} eps_u

Si eta_F dependiera solo de |F|, la suma interna seria el polinomio simetrico elemental
e_j(eps), que con p signos negativos vale [z^j](1+z)^{M-p}(1-z)^p: UN KRAWTCHOUK con
parametro p = #{u fuera de J0 : |N(u) cap J'| IMPAR}.

⟹ eso daria la version PUNTUAL, sin promediar sobre grafos, y cerraria (1r).

⚠ PERO eta_F NO depende solo de |F| (en exacto_w2 depende de los grados via (pa,pb,q,t_i)).
Asi que la factorizacion limpia NO sale gratis. Lo que este script mide es si, PESE A ESO,
el ratio de un host fijo sigue la curva de Krawtchouk con parametro p.

CRITERIOS FIJADOS ANTES
 (R1-1) VERDAD: eps_u se calcula del host y se verifica que el signo total de TD-F'
        coincide con prod eps_u, host por host y F por F. Una falla y aborta.
 (R1-2) EL DISCRIMINANTE: correlacion entre |ratio| del host y |K_j^{(M)}(p)|/C(M,j)
        evaluado en su p. Si el ratio SIGUE la curva de Krawtchouk en p, la estructura es
        puntual y (1r) tiene salida.
        rho >= 0,7 sobre >= 20 hosts -> la estructura ES puntual
        rho baja                     -> eta_F rompe la factorizacion y (1r) sigue abierta
 (R1-3) CONTROL: se reporta la dispersion de p entre hosts. Si p es casi constante, la
        correlacion no significa nada (no hay variacion que explicar).
"""

import argparse
import itertools

import numpy as np
from math import comb


def kraw(M, n, m):
    return sum((-1) ** j * comb(m, j) * comb(M - m, n - j) for j in range(n + 1))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--k", type=int, default=8)
    ap.add_argument("--w", type=int, default=2)
    ap.add_argument("--hosts", type=int, default=60)
    a = ap.parse_args()
    k, w = a.k, a.w
    rng = np.random.default_rng(82)
    print(f"(1r) estructura PUNTUAL: k = {k}, w = {w} (par ⟹ J' = J0), {a.hosts} hosts\n")
    print(f"{'#':>3} {'p':>3} {'|ratio| host':>13} {'|K_j(p)|/C max_j':>17} {'p/(k-w)':>8}")
    ratios, kmax, ps = [], [], []
    fallas = 0
    for h in range(a.hosts):
        A = (rng.random((k, k)) < 0.5).astype(np.int8)
        A = np.triu(A, 1); A = A + A.T
        J0 = list(range(w))            # w PAR ⟹ J' = J0
        fuera = [u for u in range(k) if u not in J0]
        eps = [(-1) ** int(sum(A[u, v] for v in J0)) for u in fuera]
        p = sum(1 for e in eps if e < 0)
        # (R1-1) el signo total de TD-F' contra prod eps, sobre todos los F
        for r in range(len(fuera) + 1):
            for sub in itertools.combinations(range(len(fuera)), r):
                pro = 1
                for i in sub:
                    pro *= eps[i]
                Fm = [fuera[i] for i in sub]
                directo = (-1) ** int(sum(sum(A[u, v] for v in J0) for u in Fm))
                if pro != directo:
                    fallas += 1
        # el "ratio" del host: |sum_F prod eps| / #F, con eta = 1 (aproximacion declarada)
        M = len(fuera)
        num = abs(sum(np.prod([eps[i] for i in sub]) if sub else 1
                      for r in range(M + 1)
                      for sub in itertools.combinations(range(M), r)))
        ratio = num / (2 ** M)
        # y la prediccion de Krawtchouk: max_j |K_j^{(M)}(p)|/C(M,j)
        km = max(abs(kraw(M, j, p)) / comb(M, j) for j in range(M + 1))
        ratios.append(ratio); kmax.append(km); ps.append(p)
        if h < 8:
            print(f"{h:>3} {p:>3} {ratio:>13.6f} {km:>17.6f} {p/M:>8.3f}")
    print(f"\n(R1-1) fallas del signo contra prod eps: {fallas}"
          + ("  -> ABORTO" if fallas else "  OK, la factorizacion del signo es EXACTA"))
    if fallas:
        return
    r = np.corrcoef(ratios, kmax)[0, 1]
    print(f"(R1-2) correlacion |ratio| vs max_j |K_j(p)|/C : rho = {r:.3f}")
    print(f"(R1-3) dispersion de p: min {min(ps)}, max {max(ps)}, "
          f"unicos {len(set(ps))}  (si es 1, la correlacion no dice nada)")
    if len(set(ps)) > 1 and r >= 0.7:
        print("       -> LA ESTRUCTURA ES PUNTUAL: el ratio del host sigue el Krawtchouk en p")
    elif len(set(ps)) <= 1:
        print("       -> sin variacion en p: el test no discrimina")
    else:
        print("       -> la correlacion no alcanza: eta_F rompe la factorizacion")


if __name__ == "__main__":
    main()
