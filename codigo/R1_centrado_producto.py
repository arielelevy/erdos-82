"""EL EMPALME: (RAM) centra por un modelo PRODUCTO, el doble centrado es ADITIVO.

DE DONDE VIENE. R1_lema_casigemelos §5 dejo pendiente "empalmar tr(X^4) <= lambda^2 m^2 con la
convencion de re-centrado de (F-recentrado) F.4". Leidos los dos:
  RAM (Lema B.1, estado_2026-08-09):  sum_{u!=v} <x_u,x_v>^2 = tr(X^4) - m^3 <= lambda^2 m^2,
      y F_recentrado dice que B.1/B.2 van "sobre el residuo Abar' = Abar - M", con M el
      PRODUCTO modulado q_{uv}  ⟹  centrado MULTIPLICATIVO.
  mi cadena (R1_casigem_doble):  PAP = A - (deg_u + deg_v - dbar)/m  ⟹  ADITIVO.
Coinciden a primer orden alrededor de 1/2 (con p_u = 1/2 + eps_u la diferencia es 2*eps_u*eps_v)
pero NO en segundo orden.

⚠ Y aks NO revela el hueco porque su modelo es ADITIVO por construccion ((p_i+p_j)/2), que es
justo lo que el doble centrado quita exacto. El test decisivo es un host MULTIPLICATIVO.

PREDICCION, DECLARADA ANTES DE MEDIR. Con q_{uv} = p_u p_v / pbar y p = 1/2 + eps:
    q = 1/2 + (eps_u + eps_v) - epsbar + 2 eps_u eps_v + O(eps^3)
el termino 2 eps_u eps_v es de RANGO 1 y de norma ~ 2 m var(eps) ⟹ el doble centrado (que solo
quita rango 2 aditivo) deja lambda^2 = Theta(m^2) y FALLA; el centrado por el producto lo quita
y da lambda^2 = O(m).
⟹ si sale asi, el empalme NO es directo: (P-3) cuantitativo necesita el centrado de (RAM), no
   el doble centrado, y hay que reescribir la identidad de rho~ en esa convencion.
⟹ si el doble centrado aguanta igual, el empalme es directo y (P-3) queda cerrado.

─────────────────────────────────────────────────────────────────────────────────
CRITERIOS, FIJADOS ANTES DE CORRER
 (C-1) CONTROL DE VERDAD: gnp da lambda^2/m ~ 4 con los tres centrados.
 (C-2) CONTROL DE ADITIVIDAD: aks (aditivo por construccion) tiene que dar lambda^2/m PLANO con
       el doble centrado — es lo ya medido (3,90). Si no lo reproduce, el codigo esta mal.
 (C-3) VEREDICTO: para el host MULTIPLICATIVO, lambda^2/m con doble centrado. Si crece como m
       (o sea lambda^2/m^2 -> constante), el doble centrado FALLA y el empalme no es directo.
 (C-4) EL ARREGLO: el mismo host con centrado por PRODUCTO (q_{uv} = deg_u deg_v/(2|E|)) tiene
       que dar lambda^2/m plano. Si tampoco, el problema no es la convencion.
 (C-5) ESCALADO sobre cuatro tamanos: se reporta el exponente delta de lambda^2/m ~ m^delta.
─────────────────────────────────────────────────────────────────────────────────
"""
import json
import math
import sys

import numpy as np


def perfil(nb, m):
    if nb == "gnp":
        return np.full(m, 0.5)
    if nb == "aks":
        return 0.25 + np.arange(m) / (2.0 * m)
    if nb == "mult":
        return 0.25 + np.arange(m) / (2.0 * m)          # ⚠ CLIPEA: q llega a 1,125
    if nb == "mult2":
        return 0.35 + 0.30 * np.arange(m) / m           # q en [0,245 , 0,845]: SIN clipeo
    raise ValueError(nb)


def construir(nb, m, seed):
    r = np.random.default_rng(seed)
    p = perfil(nb, m)
    if nb.startswith("mult"):
        P = p[:, None] * p[None, :] / p.mean()          # producto normalizado
    else:
        P = (p[:, None] + p[None, :]) / 2.0             # aditivo
    P = np.clip(P, 0.0, 1.0)
    A = r.random((m, m)) < P
    A = np.triu(A, 1)
    return (A | A.T)


def smax(mv, m, it=400):
    mejor = 0.0
    for sem in (1, 2):
        rg = np.random.default_rng(sem)
        v = rg.standard_normal(m)
        v /= np.linalg.norm(v)
        lam = 0.0
        for _ in range(it):
            w = mv(mv(v))
            n = np.linalg.norm(w)
            if n == 0:
                break
            v = w / n
            lam = math.sqrt(n)
        mejor = max(mejor, lam)
    return mejor


def analizar(A, m):
    M = (1.0 - 2.0 * A).astype(np.float32)
    one = np.ones(m, dtype=np.float32)
    c = M.mean(axis=1)
    g = M.mean()
    deg = A.astype(np.float32) @ one.astype(np.float32)
    dosE = deg.sum()

    def crudo(v):
        return M @ v

    def doble(v):                     # ADITIVO: M - c1' - 1c' + g11'
        s = v.sum()
        return M @ v - c * s - one * (c @ v) + g * one * s

    Mp = M - (1.0 - 2.0 * np.outer(deg, deg) / dosE)      # PRODUCTO (config. model) en +-1

    def prod(v):
        return Mp @ v

    return {"crudo": smax(crudo, m) ** 2 / m,
            "doble": smax(doble, m) ** 2 / m,
            "producto": smax(prod, m) ** 2 / m,
            "doble_m2": smax(doble, m) ** 2 / m ** 2}


def main():
    salida = sys.argv[1] if len(sys.argv) > 1 else "centrado_producto.json"
    tam = [1024, 2048, 4096, 8192]
    res = []
    print("CLIPEO por host:"); print(f"{'host':>7} {'m':>6} {'crudo/m':>10} {'doble/m':>10} {'producto/m':>11} "
          f"{'doble/m^2':>10}")
    for nb in ("mult2",):
        for m in tam:
            A = construir(nb, m, 82 + m)
            r = analizar(A, m)
            r.update(host=nb, m=m)
            res.append(r)
            print(f"{nb:>7} {m:>6} {r['crudo']:>10.3f} {r['doble']:>10.3f} "
                  f"{r['producto']:>11.3f} {r['doble_m2']:>10.6f}")
            with open(salida, "w") as f:
                json.dump(res, f, indent=1)
            sys.stdout.flush()
    print("\n(C-5) exponente delta de lambda^2/m ~ m^delta (plano <=> delta ~ 0):")
    for nb in ("mult2",):
        for col in ("doble", "producto"):
            pts = [(r["m"], r[col]) for r in res if r["host"] == nb and r[col] > 0]
            xs = [math.log(a) for a, _ in pts]
            ys = [math.log(b) for _, b in pts]
            n = len(xs)
            mx, my = sum(xs) / n, sum(ys) / n
            d = (sum((x - mx) * (y - my) for x, y in zip(xs, ys))
                 / sum((x - mx) ** 2 for x in xs))
            print(f"    {nb:>7} {col:>9}: delta = {d:+.4f}")


if __name__ == "__main__":
    main()
