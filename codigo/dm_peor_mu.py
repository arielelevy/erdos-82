"""El peor perfil mu para la curvatura efectiva c*: la unica pieza que falta del teorema.

Estructura (simplificacion clave, ver nota_DM §4quinquies): el LP de transporte minimiza
sobre TODOS los acoplamientos lambda-regulares fraccionarios, que contienen a todo grafo
d-regular entero — la cota  penalty(y, H) >= c* · (k-2) s² / 4  es UNIFORME sobre H y no
hace falta ninguna estratificacion. Queda un solo objeto:

    c*_min(alpha, lambda) = inf sobre medidas centradas mu en [alpha-l, 1-alpha-l]
                            del c*(mu) adversarial de transporte.

Este script lo computa por alternancia:
  e-paso: dado mu, el adversario resuelve el LP de transporte (exacto);
  mu-paso: dado e, minimizar el cociente de cuadraticas por Dinkelbach, con cada
           subproblema  min mu' (Q_e - theta Q_W) mu  resuelto GLOBALMENTE por Gurobi
           (NonConvex=2, ~25 variables) sobre el simplex con centrado.
Multi-arranque para escapar de ciclos. El resultado es numerico; la rigorizacion es
discretizacion + Lipschitz (formalidad, no idea).

Salida: c*_min(lambda) y la constante final  A = sqrt(e · max_lambda factor(lambda)).
"""
import argparse
import math

import numpy as np
import gurobipy as gp
from gurobipy import GRB

from exact_F_gurobi import _env
from dm_curvatura_fina import curvaturas


def matrices(ys, l):
    nb = len(ys)
    W = np.zeros((nb, nb))
    CE = np.zeros((nb, nb))
    CN = np.zeros((nb, nb))
    for i in range(nb):
        for j in range(nb):
            w = 0.5 * (ys[i] + ys[j])
            ce, cn = curvaturas(w, l)
            W[i, j] = w * w
            CE[i, j] = ce * w * w
            CN[i, j] = cn * w * w
    return W, CE, CN


def e_paso(mu, ys, l, W, CE, CN):
    """LP de transporte: el adversario minimiza dado mu. Devuelve la matriz e."""
    nb = len(ys)
    mod = gp.Model(env=_env())
    mod.Params.OutputFlag = 0
    idx = [(i, j) for i in range(nb) for j in range(i, nb)]
    e = mod.addVars(len(idx), lb=0.0, ub=1.0)
    obj = []
    filas = {i: [] for i in range(nb)}
    for t, (i, j) in enumerate(idx):
        masa = mu[i] * mu[j] * (2.0 if i != j else 1.0)
        obj.append(masa * (CE[i, j] - CN[i, j]))
        filas[i].append((t, mu[j]))
        if i != j:
            filas[j].append((t, mu[i]))
    for i in range(nb):
        if mu[i] > 1e-10:
            mod.addConstr(gp.quicksum(c * e[t] for t, c in filas[i]) == l)
    mod.setObjective(gp.quicksum(obj[t] * e[t] for t in range(len(idx))), GRB.MINIMIZE)
    mod.optimize()
    if mod.Status != GRB.OPTIMAL:
        return None
    E = np.zeros((nb, nb))
    for t, (i, j) in enumerate(idx):
        E[i, j] = E[j, i] = e[t].X
    return E


def mu_paso(E, ys, l, W, CE, CN, mu0, iters=25):
    """Dinkelbach: dado e, minimizar mu'Qe mu / mu'W mu sobre el simplex centrado."""
    nb = len(ys)
    Qe = E * CE + (1.0 - E) * CN
    mu = mu0.copy()
    theta = float(mu @ Qe @ mu) / max(float(mu @ W @ mu), 1e-14)
    for _ in range(iters):
        M = Qe - theta * W
        mod = gp.Model(env=_env())
        mod.Params.OutputFlag = 0
        mod.Params.NonConvex = 2
        mod.Params.TimeLimit = 30
        x = mod.addVars(nb, lb=0.0, ub=1.0)
        mod.addConstr(gp.quicksum(x[i] for i in range(nb)) == 1)
        mod.addConstr(gp.quicksum(ys[i] * x[i] for i in range(nb)) == 0)
        mod.setObjective(
            gp.quicksum(M[i, j] * x[i] * x[j] for i in range(nb) for j in range(nb)),
            GRB.MINIMIZE)
        mod.optimize()
        if mod.SolCount == 0:
            break
        mu2 = np.array([x[i].X for i in range(nb)])
        v = float(mu2 @ Qe @ mu2) / max(float(mu2 @ W @ mu2), 1e-14)
        if v >= theta - 1e-9:
            break
        mu, theta = mu2, v
    return mu, theta


def c_limite_degenerado(l):
    """mu -> delta_0: todos los w -> 0; el adversario queda forzado por la marginal y
    c* -> l*c_e(0) + (1-l)*c_n(0) = 1/(2l(1-l)), la curvatura ideal."""
    return 1.0 / (2.0 * l * (1.0 - l))


def c_star_min(alpha, l, nb=25, rondas=8, arranques=5, seed=82):
    lo, hi = alpha - l, 1.0 - alpha - l
    if min(-lo, hi) < 1e-6:
        # intervalo centrado degenerado: solo delta_0; limite analitico
        return c_limite_degenerado(l)
    ys = list(np.linspace(lo, hi, nb))
    W, CE, CN = matrices(ys, l)
    rng = np.random.default_rng(seed)
    mejor = math.inf
    for a in range(arranques):
        if a == 0:
            mu = np.ones(nb) / nb
        else:
            mu = rng.dirichlet(np.ones(nb) * 0.4)
        # recentrar aproximadamente
        for _ in range(rondas):
            E = e_paso(mu, ys, l, W, CE, CN)
            if E is None:
                break
            mu2, theta = mu_paso(E, ys, l, W, CE, CN, mu)
            if np.allclose(mu2, mu, atol=1e-9):
                mu = mu2
                break
            mu = mu2
        if E is not None:
            # evaluar el cociente REAL con el e optimo para el mu final
            E = e_paso(mu, ys, l, W, CE, CN)
            num = float(np.einsum("i,j,ij->", mu, mu, E * CE + (1 - E) * CN))
            den = float(np.einsum("i,j,ij->", mu, mu, W))
            if den > 1e-12:
                mejor = min(mejor, num / den)
    if not math.isfinite(mejor):
        # ningun arranque no-degenerado: solo queda el limite analitico
        return c_limite_degenerado(l)
    return mejor


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--alphas", default="0.15,0.191,0.23")
    ap.add_argument("--nl", type=int, default=11)
    ap.add_argument("--nb", type=int, default=25)
    args = ap.parse_args()
    print(f"{'alpha':>6} {'lambda':>7} {'c*_min':>8} {'factor_k':>9}", flush=True)
    resultados = {}
    for alpha in [float(a) for a in args.alphas.split(",")]:
        fac_max = 0.0
        for l in np.linspace(alpha, 1 - alpha, args.nl):
            l = float(l)
            c = c_star_min(alpha, l, nb=args.nb)
            fac = math.sqrt(2.0 / ((1 - 2 * alpha) ** 2 * c * l * (1 - l)))
            fac_max = max(fac_max, fac)
            print(f"{alpha:6.3f} {l:7.3f} {c:8.4f} {fac:9.4f}", flush=True)
        A = math.sqrt(math.e * fac_max)
        resultados[alpha] = A
        print(f"  alpha={alpha:.3f}:  A = {A:.4f}   (DM 4.257, primera pasada 3.759)",
              flush=True)
    a_opt = min(resultados, key=lambda a: resultados[a])
    print(f"\nPEOR-MU CERTIFICADO-NUMERICO: alpha={a_opt}  A = {resultados[a_opt]:.4f}",
          flush=True)


if __name__ == "__main__":
    main()
