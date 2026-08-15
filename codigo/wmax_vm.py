# WM1-VM / WM2 / WM3: la refutacion de "|w_bar| <= 1-2e0" a escala, en clase, y su
# efecto real sobre E_L[Q]. 2026-08-15. Documento: L22_ventana_2026-08-15.md.
#
# CRITERIOS PREFIJADOS (fijados ANTES de correr, en el doc y aca):
#  WM1-VM (estabilidad en escala): para toda celda, w_medido <= W_formula + 0.02;
#          y para e0 por DEBAJO del umbral de la ventana, w_medido > 1 - 2*e0
#          (la refutacion no es artefacto de m chico).  => 0 fallas exigidas.
#  WM2 (el adversario esta EN la clase?): B_spec := lambda_max^2/m del host
#          adversarial <= 10. Si PASA, el adversario es admisible y la refutacion es
#          PLENA. Si FALLA (B_spec explota), el adversario esta fuera de clase como el
#          de DRC y la refutacion se ablanda => habria que refinar el enunciado.
#  WM3 (la derivacion corregida es ajustada?): con gemelos plantados a e0 en {0.05,0.09}
#          (arriba del umbral), la constante C3 := E_L[Q]*m/(1+W)^ell debe quedar
#          acotada (<= 3) y NO crecer con ell  => el apreton corregido es la cota buena.
#          Control negativo: con (1-2e0)^ell (el enunciado VIEJO) la constante DEBE
#          explotar en las celdas donde W > 1-2e0.
import numpy as np, math, json, sys, time

OUT = "wmax_vm_resultados.json"

def W_formula(qm, qp, e0):
    r1, r0 = (1 - qm) / qm, qp / (1 - qp)
    tot = 1 - 2 * e0
    if r0 >= r1:
        A00 = min(1 - qm, tot); A11 = tot - A00
    else:
        A11 = min(qp, tot); A00 = tot - A11
    return A11 * r1 + A00 * r0 - 2 * e0

def build(m, qA, qB, e0, seed, npairs=1):
    """Host de dos bloques (deg/m = f) + npairs pares casi-gemelos adversariales."""
    rng = np.random.default_rng(seed)
    f = np.where(np.arange(m) < m // 2, qA, qB).astype(float)
    P = np.clip(np.outer(f, f) / f.mean(), 0.0, 1.0)
    A = (rng.random((m, m)) < P).astype(np.int8)
    A = np.triu(A, 1); A = A + A.T
    row = np.zeros(m, dtype=np.int8); row[: m // 2] = 1
    pares = []
    for i in range(npairs):
        u, v = 2 * i, 2 * i + 1
        A[u, :] = row; A[:, u] = row
        r2 = row.copy()
        fl = rng.choice(m, size=int(round(2 * e0 * m)), replace=False)
        r2[fl] = 1 - r2[fl]
        A[v, :] = r2; A[:, v] = r2
        A[u, u] = 0; A[v, v] = 0; A[u, v] = row[v]; A[v, u] = A[u, v]
        pares.append((u, v))
    return A, pares

def zmat(A, m):
    deg = A.sum(axis=0).astype(float)
    q = np.clip(deg / m, 1e-6, 1 - 1e-6)
    return (A.astype(float) - q[None, :]) / np.sqrt(q * (1 - q))[None, :], q

def wbar(Z, u, v, m):
    keep = np.ones(m, dtype=bool); keep[[u, v]] = False
    return float(np.dot(Z[u][keep], Z[v][keep]) / keep.sum())

def bspec(A):
    X = 2 * A.astype(np.float64) - 1
    np.fill_diagonal(X, 1.0)
    lam = np.abs(np.linalg.eigvalsh(X)).max()
    return lam ** 2 / A.shape[0]

def EQ(A, m, ell, nL, rng):
    """E_L[Q] con Q = (1/n^2) sum_tau N_tau^2/p_tau - 1 (identidad L2.1)."""
    deg = A.sum(axis=0).astype(float); q = np.clip(deg / m, 1e-6, 1 - 1e-6)
    tot = 0.0
    for _ in range(nL):
        L = rng.choice(m, size=ell, replace=False)
        mask = np.ones(m, dtype=bool); mask[L] = False
        sub = A[np.ix_(mask, L)]
        n = sub.shape[0]
        code = sub.dot(1 << np.arange(ell))
        N = np.bincount(code, minlength=1 << ell).astype(float)
        qL = q[L]
        bits = ((np.arange(1 << ell)[:, None] >> np.arange(ell)) & 1).astype(float)
        p = np.prod(bits * qL + (1 - bits) * (1 - qL), axis=1)
        ok = p > 0
        tot += float(np.sum(N[ok] ** 2 / p[ok]) / n ** 2 - 1)
    return tot / nL

def main():
    res = {"WM1": [], "WM2": [], "WM3": []}
    t0 = time.time()
    print("== WM1-VM: estabilidad en escala ==", flush=True)
    fallas1 = 0
    for m in [2048, 4096, 8192]:
        for (qA, qB) in [(0.46, 0.54), (0.50, 0.544)]:
            for e0 in [0.02, 0.03, 0.045, 0.06, 0.09]:
                for seed in [11, 23]:
                    A, pares = build(m, qA, qB, e0, seed)
                    Z, _ = zmat(A, m)
                    u, v = pares[0]
                    w = wbar(Z, u, v, m)
                    Wf = W_formula(qA, qB, e0)
                    acota = w <= Wf + 0.02
                    viola = w > (1 - 2 * e0) + 1e-3
                    bajo_umbral = Wf > 1
                    if not acota or (bajo_umbral and not viola):
                        fallas1 += 1
                    res["WM1"].append(dict(m=m, q=[qA, qB], e0=e0, seed=seed,
                                           w=w, W=Wf, acota=bool(acota), viola=bool(viola)))
                    print(f"  m={m} [{qA},{qB}] e0={e0} s={seed}: w={w:+.4f} W={Wf:.4f}"
                          f" 1-2e0={1-2*e0:.4f} {'VIOLA' if viola else 'ok'}"
                          f" {'' if acota else 'NO-ACOTA'}", flush=True)
    print(f"  WM1-VM fallas: {fallas1}  =>", "OK" if fallas1 == 0 else "FALLA", flush=True)

    print("== WM2: el adversario esta EN la clase espectral? ==", flush=True)
    for m in [2048, 4096]:
        for (qA, qB) in [(0.46, 0.54), (0.50, 0.544)]:
            A, _ = build(m, qA, qB, 0.02, 11)
            A0, _ = build(m, 0.5, 0.5, 0.5, 11)   # control gnp sin gemelos
            b1, b0 = bspec(A), bspec(A0)
            res["WM2"].append(dict(m=m, q=[qA, qB], B_adv=b1, B_gnp=b0))
            print(f"  m={m} [{qA},{qB}]: B_spec adv = {b1:.2f}   gnp = {b0:.2f}"
                  f"   {'EN CLASE (refutacion PLENA)' if b1 <= 10 else 'FUERA (se ablanda)'}",
                  flush=True)

    print("== WM3: la derivacion corregida es ajustada? ==", flush=True)
    rng = np.random.default_rng(5)
    for m in [2048, 4096]:
        for e0 in [0.05, 0.09]:
            qA, qB = 0.50, 0.544
            npairs = max(1, m // 64)
            A, _ = build(m, qA, qB, e0, 31, npairs=npairs)
            Wf = W_formula(qA, qB, e0)
            for ell in [6, 8, 10]:
                Q = EQ(A, m, ell, 40, rng)
                c_new = Q * m / (1 + Wf) ** ell
                c_old = Q * m / (2 * (1 - e0)) ** ell
                res["WM3"].append(dict(m=m, e0=e0, ell=ell, Q=Q, W=Wf,
                                       c_corregida=c_new, c_vieja=c_old))
                print(f"  m={m} e0={e0} ell={ell}: Q={Q:.3e}  C(corregida)={c_new:.3f}"
                      f"  C(vieja 2(1-e0))={c_old:.3f}", flush=True)
    res["segundos"] = time.time() - t0
    with open(OUT, "w") as fh:
        json.dump(res, fh, indent=1)
    print("LISTO ->", OUT, flush=True)

if __name__ == "__main__":
    main()
