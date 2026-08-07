"""La cuenta fina de DM: curvatura efectiva adversarial c*(lambda) por transporte, y la
constante A resultante.

Cadena (nota_DM_constante_lema22): la base por k es  eC * sqrt(2 / ((1-2a)^2 c* l(1-l)))
con c* = curvatura media ponderada por w^2 bajo el PEOR grafo regular fraccionario y el
PEOR perfil de desviaciones y. Curvaturas por par (w = (y_i+y_j)/2, abar = l):

    arista:    c_e(w) = 1 / (2 max(abar, abar+w)^2)
    no-arista: c_n(w) = 1 / (2 max(1-abar, 1-abar-w)^2)

Ambas >= c2 = 1/(2(1-a)^2) de DM (xi esta siempre en [a, 1-a]): el resultado NUNCA es peor
que 4.257. El adversario elige la funcion de aristas e(y,y') en [0,1] con marginal l
(regularidad fraccionaria) minimizando sum e*c_e*w^2 + (1-e)*c_n*w^2: LP de transporte.
El perfil y recorre una familia de medidas centradas soportadas en [a-l, 1-a-l]; se toma el
minimo (conservador).

Salida: c*(l) por perfil, la base optimizada y A_nueva = sqrt(1/C_max), barriendo alpha.
"""
import math

import numpy as np
import gurobipy as gp
from gurobipy import GRB

from exact_F_gurobi import _env


def curvaturas(w, abar):
    ce = 1.0 / (2.0 * max(abar, abar + w) ** 2)
    cn = 1.0 / (2.0 * max(1.0 - abar, 1.0 - abar - w) ** 2)
    return ce, cn


def c_star(l, alpha, ys, mu):
    """Curvatura efectiva adversarial para perfil (ys, mu) y densidad l (abar = l)."""
    nb = len(ys)
    idx = [(i, j) for i in range(nb) for j in range(i, nb)]
    mod = gp.Model(env=_env())
    mod.Params.OutputFlag = 0
    e = mod.addVars(len(idx), lb=0.0, ub=1.0)
    # pesos: masa del par * w^2 * (c_e - c_n); constante: masa * w^2 * c_n
    obj_lin, const, wtot = [], 0.0, 0.0
    fila = {i: [] for i in range(nb)}
    for t, (i, j) in enumerate(idx):
        masa = mu[i] * mu[j] * (2.0 if i != j else 1.0)
        w = 0.5 * (ys[i] + ys[j])
        ce, cn = curvaturas(w, l)
        obj_lin.append(masa * w * w * (ce - cn))
        const += masa * w * w * cn
        wtot += masa * w * w
        fila[i].append((t, mu[j] * (2.0 if i != j else 1.0) / 2.0))
        if i != j:
            fila[j].append((t, mu[i]))
    # regularidad fraccionaria: para cada bin i, la masa de aristas hacia afuera = l
    for i in range(nb):
        if mu[i] < 1e-12:
            continue
        mod.addConstr(gp.quicksum(c * e[t] for t, c in fila[i]) == l)
    mod.setObjective(gp.quicksum(obj_lin[t] * e[t] for t in range(len(idx))), GRB.MINIMIZE)
    mod.optimize()
    if mod.Status != GRB.OPTIMAL:
        return None
    pen = mod.ObjVal + const
    return pen / wtot if wtot > 1e-14 else None


def perfiles(alpha, l, nb=21):
    """Medidas centradas soportadas en [alpha-l, 1-alpha-l]."""
    lo, hi = alpha - l, 1.0 - alpha - l
    outs = []
    # uniforme discretizada re-centrada
    ys = np.linspace(lo, hi, nb)
    mu = np.ones(nb) / nb
    ys = ys - (ys * mu).sum()
    ys = np.clip(ys, lo, hi)
    outs.append(("uniforme", ys, mu))
    # dos puntos en los extremos, masas para centrar
    if hi > 1e-9 and lo < -1e-9:
        p = -lo / (hi - lo)          # masa en hi
        outs.append(("dos_puntos", np.array([lo, hi]), np.array([1 - p, p])))
    # concentrada cerca de cero con colas
    ys3 = np.array([lo, 0.0, hi])
    if hi > 1e-9 and lo < -1e-9:
        q = 0.2
        p_hi = q * (-lo) / (hi - lo)
        p_lo = q - p_hi
        outs.append(("colas_20", ys3, np.array([p_lo, 1 - q, p_hi])))
    return outs


def main():
    print(f"{'alpha':>6} {'lambda':>7} {'perfil':>10} {'c*':>8} {'c2_DM':>8} {'base_k':>8}")
    mejores = {}
    for alpha in (0.10, 0.15, 0.191, 0.25, 0.30):
        c2 = 1.0 / (2.0 * (1.0 - alpha) ** 2)
        peor_por_lambda = {}
        for l in np.linspace(alpha, 1.0 - alpha, 9):
            l = float(l)
            cs = []
            for nombre, ys, mu in perfiles(alpha, l):
                c = c_star(l, alpha, list(ys), list(mu))
                if c is not None:
                    cs.append((c, nombre))
            if not cs:
                continue
            cmin, nom = min(cs)
            # base por unidad de k (sin el factor eC): sqrt(2/((1-2a)^2 c* l(1-l)))
            fac = math.sqrt(2.0 / ((1.0 - 2 * alpha) ** 2 * cmin * l * (1.0 - l)))
            peor_por_lambda[l] = (cmin, nom, fac)
            print(f"{alpha:6.3f} {l:7.3f} {nom:>10} {cmin:8.3f} {c2:8.3f} {fac:8.3f}")
        if not peor_por_lambda:
            continue
        fac_max = max(v[2] for v in peor_por_lambda.values())
        C_max = 1.0 / (math.e * fac_max)
        A = math.sqrt(1.0 / C_max)
        mejores[alpha] = (C_max, A)
        print(f"  alpha={alpha:.3f}:  factor binding={fac_max:.3f}  C_max={C_max:.5f}  "
              f"A = {A:.3f}  (DM: 4.257)")
    if mejores:
        a_opt = min(mejores, key=lambda a: mejores[a][1])
        print(f"\nOPTIMO en la grilla: alpha={a_opt}  A = {mejores[a_opt][1]:.3f}  "
              f"(techo ideal 2.332, DM 4.257)")


if __name__ == "__main__":
    main()
