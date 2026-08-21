"""Los dos mecanismos de seleccion cuadratica del paso (rho,theta) — las tablas de
documentos/seleccion_cuadratica_2026-08-20.md.

  BANDA (perfiles suaves): S = banda central por rango de grado, retencion beta
      ⟹ theta ~ beta^2 (pendiente 2). Control: seleccion aleatoria ⟹ theta ~ rho.
  BORRADO DIRIGIDO (atomicos, 2com): borrar x = m/4 de adentro del bloque denso
      ⟹ gap de medias 128 -> 64 (exacto); la fluctuacion queda para discrepancia.
"""
import json

import numpy as np


def gnp(m, seed):
    r = np.random.default_rng(seed)
    A = np.triu(r.random((m, m)) < 0.5, 1)
    return (A | A.T).astype(np.float64)


def aks(m, seed):
    r = np.random.default_rng(seed)
    p = 0.25 + np.arange(m) / (2.0 * m)
    A = np.triu(r.random((m, m)) < (p[:, None] + p[None, :]) / 2.0, 1)
    return (A | A.T).astype(np.float64)


def dm_escalera(m, seed, ntipos=12):
    r = np.random.default_rng(seed)
    t = np.repeat(np.linspace(0.15, 0.85, ntipos), m // ntipos)
    t = np.concatenate([t, np.full(m - len(t), 0.85)])
    P = (t[:, None] + t[None, :]) / 2
    A = np.triu(r.random((m, m)) < P, 1)
    return (A | A.T).astype(np.float64)


def dos_com(m, seed):
    r = np.random.default_rng(seed)
    h = m // 2
    P = np.full((m, m), 0.5)
    P[:h, :h] = 0.75
    A = np.triu(r.random((m, m)) < P, 1)
    return (A | A.T).astype(np.float64)


def spread_inducido(A, S):
    d = A[np.ix_(S, S)].sum(1)
    return d.max() - d.min()


def main():
    m, beta = 1024, 0.71
    salida = {"m": m, "beta": beta, "banda": [], "borrado": {}}
    rng = np.random.default_rng(4)
    print("── mecanismo BANDA (suaves) ──")
    print(f"{'host':>8} {'s':>5} {'theta banda':>12} {'theta aleatorio':>16}   beta^2 = {beta**2:.3f}")
    for nb, A in [("aks", aks(m, 82)), ("dm12", dm_escalera(m, 82)), ("gnp", gnp(m, 82)),
                  ("2com", dos_com(m, 82))]:
        deg = A.sum(1)
        s = deg.max() - deg.min()
        k = int(beta * m)
        orden = np.argsort(deg)
        S = orden[(m - k) // 2:(m - k) // 2 + k]
        R = rng.choice(m, k, replace=False)
        tb, ta = spread_inducido(A, S)/s, spread_inducido(A, R)/s
        print(f"{nb:>8} {s:5.0f} {tb:12.3f} {ta:16.3f}")
        etiq = {"aks": "AKS kernel", "dm12": "12-type ladder",
                "gnp": "G(m,1/2)", "2com": "two communities"}[nb]
        if nb in ("aks", "dm12"):
            salida["banda"].append({"host": nb, "etiqueta": etiq, "s": float(s),
                                    "theta_banda": float(tb), "theta_azar": float(ta)})

    print("\n── mecanismo BORRADO DIRIGIDO (atomico: 2com) ──")
    A = dos_com(m, 82)
    deg = A.sum(1)
    s = deg.max() - deg.min()
    h = m // 2
    gap0 = deg[:h].mean() - deg[h:].mean()
    R = rng.choice(h, m // 4, replace=False)
    S = np.array([v for v in range(m) if v not in set(R.tolist())])
    dS = A[np.ix_(S, S)].sum(1)
    enb1 = np.array([v < h for v in S])
    gap1 = dS[enb1].mean() - dS[~enb1].mean()
    print(f"retencion = {len(S)/m:.2f}   gap de medias: {gap0:.0f} -> {gap1:.0f} "
          f"(prediccion exacta: gap/2)   spread total: theta = {(dS.max()-dS.min())/s:.3f} "
          f"(la fluctuacion queda para Banaszczyk)")
    salida["borrado"] = {"retencion": len(S)/m, "gap0": float(gap0), "gap1": float(gap1),
                         "theta_total": float((dS.max()-dS.min())/s)}
    with open("resultados_funsearch/seleccion_cuadratica_m1024.json", "w") as fh:
        json.dump(salida, fh, indent=1)
    print("-> resultados_funsearch/seleccion_cuadratica_m1024.json")


if __name__ == "__main__":
    main()
