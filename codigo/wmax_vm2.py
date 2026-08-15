# WM4/WM3': el enunciado de L2.2 SOBRE HOSTS EN CLASE (densidad uniforme = post
# re-centrado). 2026-08-15. Documento: L22_ventana_2026-08-15.md.
#
# POR QUE: WM2 mostro que el adversario de dos bloques tiene B_spec = Theta(m) (13.7 ->
# 32.4 al doblar m) => esta FUERA de la clase espectral, igual que el spike difuso del
# ramaD_gate. La cadena real corre POST (F-recentrado), donde la densidad esta re-centrada
# a una banda eta = o(1). Hay que medir ahi.
#
# CRITERIOS PREFIJADOS (antes de correr):
#  WM4 (el enunciado se RECUPERA en clase?): host gnp(m,1/2) + pares casi-gemelos
#      plantados. Exigimos |w_bar| <= (1-2e0) + 3/sqrt(m) en TODAS las celdas.
#      PASA => el enunciado "|w|<=1-2e0" vale post-recentrado y el hallazgo es una
#      DEPENDENCIA DE ORDEN (re-centrado primero), no un agujero.
#      FALLA => el problema es mas profundo que la ventana.
#  WM4b (la ley de la banda): con densidad uniforme forzada a banda eta (host gnp con
#      grados re-escalados a [1/2-eta, 1/2+eta]), w_bar debe seguir la ley
#      W(eta) = (1-2e0)*(1+c*eta) + O(eta) => se verifica que el exceso es O(eta),
#      o sea que el enunciado vale con eta = o(1) y falla con eta constante.
#  WM3' (la constante de L2.2 en clase): C := E_L[Q]*m/(2(1-e0))^ell debe quedar
#      acotada (<= 3) y NO crecer con ell, replicando PL3 (que dio 0.81-0.95 en hosts
#      sanos). Control: los MISMOS hosts deben dar B_spec = O(1).
import numpy as np, math, json, time

OUT = "wmax_vm2_resultados.json"

def gnp_con_gemelos(m, e0, npairs, seed, eta=0.0):
    """gnp(m,1/2) (eta=0) o con perfil de densidad de ancho eta, + pares casi-gemelos."""
    rng = np.random.default_rng(seed)
    if eta == 0.0:
        P = np.full((m, m), 0.5)
    else:
        f = 0.5 + eta * (2 * (np.arange(m) / max(m - 1, 1)) - 1)   # banda [1/2-eta,1/2+eta]
        P = np.clip(np.outer(f, f) / f.mean(), 0.0, 1.0)
    A = (rng.random((m, m)) < P).astype(np.int8)
    A = np.triu(A, 1); A = A + A.T
    pares = []
    for i in range(npairs):
        u, v = 2 * i, 2 * i + 1
        r2 = A[u].copy()
        fl = rng.choice(m, size=int(round(2 * e0 * m)), replace=False)
        r2[fl] = 1 - r2[fl]
        A[v, :] = r2; A[:, v] = r2
        A[u, u] = 0; A[v, v] = 0; A[v, u] = A[u, v]
        pares.append((u, v))
    return A, pares

def wbar_pairs(A, m, pares):
    deg = A.sum(axis=0).astype(float)
    q = np.clip(deg / m, 1e-6, 1 - 1e-6)
    s = np.sqrt(q * (1 - q))
    out = []
    for (u, v) in pares:
        zu = (A[u].astype(float) - q) / s
        zv = (A[v].astype(float) - q) / s
        keep = np.ones(m, dtype=bool); keep[[u, v]] = False
        out.append(float(np.dot(zu[keep], zv[keep]) / keep.sum()))
    return out

def bspec(A):
    X = 2 * A.astype(np.float64) - 1
    np.fill_diagonal(X, 1.0)
    return float(np.abs(np.linalg.eigvalsh(X)).max() ** 2 / A.shape[0])

def EQ(A, m, ell, nL, rng):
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
    res = {"WM4": [], "WM4b": [], "WM3p": []}
    t0 = time.time()
    print("== WM4: el enunciado |w|<=1-2e0 sobre hosts EN CLASE (densidad uniforme) ==",
          flush=True)
    f4 = 0
    for m in [2048, 4096, 8192]:
        for e0 in [0.02, 0.03, 0.045, 0.06, 0.09]:
            for seed in [11, 23]:
                A, pares = gnp_con_gemelos(m, e0, 8, seed)
                ws = wbar_pairs(A, m, pares)
                wmx = max(abs(w) for w in ws)
                vara = (1 - 2 * e0) + 3 / math.sqrt(m)
                ok = wmx <= vara
                if not ok: f4 += 1
                res["WM4"].append(dict(m=m, e0=e0, seed=seed, wmax=wmx, vara=vara, ok=bool(ok)))
                if seed == 11:
                    print(f"  m={m} e0={e0}: max|w|={wmx:.4f}  vara(1-2e0+3/sqrt m)={vara:.4f}"
                          f"  {'OK' if ok else 'FALLA'}", flush=True)
    print(f"  WM4 fallas: {f4}/30 =>", "OK: el enunciado se RECUPERA en clase" if f4 == 0
          else "FALLA: el problema NO es solo la ventana", flush=True)

    print("== WM4b: la ley del exceso en el ancho de banda eta ==", flush=True)
    m = 4096
    for eta in [0.0, 0.011, 0.022, 0.044, 0.10]:
        A, pares = gnp_con_gemelos(m, 0.045, 8, 31, eta=eta)
        ws = wbar_pairs(A, m, pares)
        wmx = max(abs(w) for w in ws)
        b = bspec(A)
        exceso = wmx - (1 - 2 * 0.045)
        res["WM4b"].append(dict(eta=eta, wmax=wmx, exceso=exceso, B_spec=b))
        print(f"  eta={eta:.3f}: max|w|={wmx:.4f}  exceso sobre 1-2e0 = {exceso:+.4f}"
              f"   B_spec={b:.1f}", flush=True)

    print("== WM3': la constante de L2.2 sobre hosts EN CLASE (replica de PL3) ==",
          flush=True)
    rng = np.random.default_rng(5)
    for m in [2048, 4096]:
        for e0 in [0.045, 0.09]:
            A, _ = gnp_con_gemelos(m, e0, max(1, m // 64), 31)
            b = bspec(A)
            for ell in [6, 8, 10]:
                Q = EQ(A, m, ell, 40, rng)
                C = Q * m / (2 * (1 - e0)) ** ell
                Cpl3 = Q * m / 2 ** ell
                res["WM3p"].append(dict(m=m, e0=e0, ell=ell, Q=Q, C=C, C_PL3=Cpl3, B=b))
                print(f"  m={m} e0={e0} ell={ell}: Q={Q:.3e}  C=Q*m/(2(1-e0))^l={C:.3f}"
                      f"  [PL3: Q*m/2^l={Cpl3:.3f}]  B_spec={b:.1f}", flush=True)
    res["segundos"] = time.time() - t0
    with open(OUT, "w") as fh:
        json.dump(res, fh, indent=1)
    print("LISTO ->", OUT, flush=True)

if __name__ == "__main__":
    main()
