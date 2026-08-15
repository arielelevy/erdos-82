# CC1-CC5: la REPARACION de L2.2 — el piso diagonal es DETERMINISTA (lo entrega el
# stack) y Markov se aplica solo a la fluctuacion off-diagonal, donde el apreton SI vale.
# 2026-08-15. Documento: L22_ventana_2026-08-15.md §2 (Lema L2.2').
#
# LA DESCOMPOSICION (exacta, de la identidad L2.1):
#   n^2 (Q+1) = sum_tau N_tau^2/p_tau = D + P
#   D := sum_tau N_tau/p_tau          (DIAGONAL: u = u')
#   P := sum_tau N_tau(N_tau-1)/p_tau (OFF-DIAGONAL: pares u != u' co-celda)
#   => Q = D/n^2 + (P - n^2)/n^2 =: D/n^2 + R,   con D ~ n*2^l  y  R la fluctuacion.
# La expansion z_v^2 = 1 + zeta_v (con sum_u zeta_v(u) = 0 EXACTO) da
#   D = n*2^l + n*sum_{T noVacio} 2^{l-|T|} beta_T   =>   |D/(n 2^l) - 1| <= (1+sqrt(b2)/2)^l - 1
#   = O(l*sqrt(beta2)) = O(log m * m^{-1/4})  -- el stack lo paga, SIN Markov.
#
# CRITERIOS PREFIJADOS (fijados ANTES de correr):
#  CC1 (identidad): |Q - (D/n^2 + R)| <= 1e-10 en TODA celda.  [control del medidor]
#  CC2 (piso determinista): dev_D := |D/(n*2^l) - 1| debe (a) ser <= 0.05 en hosts en
#      clase, y (b) DECAER con m a l fijo (la ley O(l*sqrt(beta2)) ~ m^{-1/4}):
#      exigimos dev_D(m=16384) < dev_D(m=2048) en cada l.
#  CC3 (el apreton vale para R): C_R := E_L[|R|]*m/(2(1-e0))^l debe quedar ACOTADO
#      (<= 5) y NO crecer con l  -- exactamente lo que Q NO cumplia (crecia como
#      (1/(1-e0))^l). Es la reparacion: el apreton gobierna R, no Q.
#  CC4 (Markov sobre R da el cuantificador): frac_L[|R| > m^0.05 * E|R|] <= m^{-0.05}.
#  CC5 (control): en host TWIN (fuera de clase) CC2 o CC3 debe ROMPERSE (si no se rompe,
#      el criterio no discrimina y hay que rehacerlo).
import numpy as np, math, json, time, os
from multiprocessing import Pool

OUT = "l22_reparacion_resultados.json"
NPROC = int(os.environ.get("NPROC", "16"))

def host(m, kind, seed, e0=0.05):
    rng = np.random.default_rng(seed)
    if kind == "gnp":
        A = (rng.random((m, m)) < 0.5).astype(np.int8)
    elif kind == "perfil":            # banda estrecha eta = 0.022 (en clase)
        f = 0.5 + 0.022 * (2 * (np.arange(m) / (m - 1)) - 1)
        A = (rng.random((m, m)) < np.clip(np.outer(f, f) / f.mean(), 0, 1)).astype(np.int8)
    elif kind == "gemelos":           # gnp + matching de pares casi-gemelos (en clase)
        A = (rng.random((m, m)) < 0.5).astype(np.int8)
        A = np.triu(A, 1); A = A + A.T
        for i in range(m // 64):
            u, v = 2 * i, 2 * i + 1
            r2 = A[u].copy()
            fl = rng.choice(m, size=int(round(2 * e0 * m)), replace=False)
            r2[fl] = 1 - r2[fl]
            A[v, :] = r2; A[:, v] = r2; A[v, v] = 0; A[v, u] = A[u, v]
        return A
    elif kind == "twin":              # bloques de gemelos t=4 (FUERA de clase: control)
        base = (rng.random((m // 4, m)) < 0.5).astype(np.int8)
        A = np.repeat(base, 4, axis=0)[:m]
        A = np.triu(A, 1); A = A + A.T
        return A
    A = np.triu(A, 1); A = A + A.T
    np.fill_diagonal(A, 0)
    return A

def celda(args):
    m, kind, seed, ell, nL, e0 = args
    A = host(m, kind, seed, e0)
    deg = A.sum(axis=0).astype(float)
    q = np.clip(deg / m, 1e-9, 1 - 1e-9)
    rng = np.random.default_rng(1000 + ell + seed)
    pot = (1 << np.arange(ell))
    bits = ((np.arange(1 << ell)[:, None] >> np.arange(ell)) & 1).astype(float)
    Qs, Ds, Rs, ids = [], [], [], []
    for _ in range(nL):
        L = rng.choice(m, size=ell, replace=False)
        mask = np.ones(m, bool); mask[L] = False
        n = int(mask.sum())
        code = A[np.ix_(mask, L)].dot(pot)
        N = np.bincount(code, minlength=1 << ell).astype(float)
        qL = q[L]
        p = np.prod(bits * qL + (1 - bits) * (1 - qL), axis=1)
        ok = p > 0
        Nk, pk = N[ok], p[ok]
        S2 = float(np.sum(Nk ** 2 / pk))
        D = float(np.sum(Nk / pk))
        P = float(np.sum(Nk * (Nk - 1) / pk))
        Q = S2 / n ** 2 - 1
        R = (P - n ** 2) / n ** 2
        Qs.append(Q); Ds.append(D / (n * 2.0 ** ell)); Rs.append(R)
        ids.append(abs(Q - (D / n ** 2 + R)))
    Qs, Ds, Rs = map(np.array, (Qs, Ds, Rs))
    EabsR = float(np.mean(np.abs(Rs)))
    thr = m ** 0.05 * max(EabsR, 1e-300)
    return dict(m=m, kind=kind, ell=ell, seed=seed, nL=nL,
                Q=float(np.mean(Qs)), piso=2.0 ** ell / (m - ell),
                dev_D=float(np.mean(np.abs(Ds - 1))),
                E_absR=EabsR,
                C_R=EabsR * m / (2 * (1 - e0)) ** ell,
                C_Q=float(np.mean(Qs)) * m / (2 * (1 - e0)) ** ell,
                cola=float(np.mean(np.abs(Rs) > thr)), vara_cola=m ** -0.05,
                max_ident=float(np.max(ids)))

def main():
    t0 = time.time()
    jobs = []
    for m in [2048, 4096, 8192, 16384]:
        for kind in ["gnp", "perfil", "gemelos"]:
            for ell in [2, 4, 6, 8, 10, 12]:
                nL = 4000 if m <= 4096 else (2000 if m == 8192 else 800)
                jobs.append((m, kind, 17, ell, nL, 0.05))
    for m in [2048, 4096]:                      # CC5 control fuera de clase
        for ell in [4, 6, 8, 10]:
            jobs.append((m, "twin", 17, ell, 2000, 0.05))
    print(f"celdas: {len(jobs)}  procesos: {NPROC}", flush=True)
    with Pool(NPROC) as pool:
        res = pool.map(celda, jobs)
    for r in res:
        print(f" m={r['m']:5d} {r['kind']:8s} l={r['ell']:2d}  Q={r['Q']:.4e}"
              f" piso={r['piso']:.4e}  dev_D={r['dev_D']:.5f}"
              f"  C_R={r['C_R']:8.3f}  C_Q={r['C_Q']:8.3f}"
              f"  cola={r['cola']:.4f}/{r['vara_cola']:.4f}"
              f"  id={r['max_ident']:.1e}", flush=True)
    ok1 = all(r["max_ident"] < 1e-10 for r in res)
    enclase = [r for r in res if r["kind"] != "twin"]
    ok2a = all(r["dev_D"] <= 0.05 for r in enclase)
    ok2b = all(
        next(x["dev_D"] for x in enclase if x["m"] == 16384 and x["kind"] == k and x["ell"] == l)
        < next(x["dev_D"] for x in enclase if x["m"] == 2048 and x["kind"] == k and x["ell"] == l)
        for k in ["gnp", "perfil", "gemelos"] for l in [2, 4, 6, 8, 10, 12])
    ok3 = all(r["C_R"] <= 5 for r in enclase)
    ok4 = all(r["cola"] <= r["vara_cola"] for r in enclase)
    tw = [r for r in res if r["kind"] == "twin"]
    ok5 = any(r["dev_D"] > 0.05 or r["C_R"] > 5 for r in tw)
    print("\n=== VEREDICTO (criterios prefijados) ===", flush=True)
    print(f" CC1 identidad Q = D/n^2 + R      : {'OK' if ok1 else 'FALLA'}", flush=True)
    print(f" CC2a piso det. dev_D <= 0.05     : {'OK' if ok2a else 'FALLA'}", flush=True)
    print(f" CC2b dev_D decae con m           : {'OK' if ok2b else 'FALLA'}", flush=True)
    print(f" CC3 apreton gobierna R (C_R<=5)  : {'OK' if ok3 else 'FALLA'}", flush=True)
    print(f" CC4 Markov sobre R da la cola    : {'OK' if ok4 else 'FALLA'}", flush=True)
    print(f" CC5 twin (fuera de clase) rompe  : {'OK' if ok5 else 'FALLA (no discrimina)'}",
          flush=True)
    json.dump(dict(res=res, ok=dict(CC1=ok1, CC2a=ok2a, CC2b=ok2b, CC3=ok3, CC4=ok4, CC5=ok5),
                   segundos=time.time() - t0), open(OUT, "w"), indent=1)
    print("LISTO ->", OUT, f"({time.time()-t0:.0f}s)", flush=True)

if __name__ == "__main__":
    main()
