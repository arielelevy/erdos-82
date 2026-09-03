"""(COLA-e) A1: SEGUNDO MOMENTO de la energia e(S) = sum_{J subset S, |J|>=2} bias_J^2 sobre k-conjuntos S uniformes.

Teoria (documentos/COLAe_A1_segundo_momento_2026-09-02.md):
  bias_J = (1/m) sum_u prod_{i in J} X_ui ;  A_j = avg_{|J|=j} bias^2 ; Q_j = avg bias^4 ; V_j = Q_j - A_j^2.
  (T1)  Var_S e = sum_{J,J'} d_J d_J' P(J u J' subset S),  d_J = bias_J^2 - A_|J|          (exacta)
  (T2)  sqrt(Var e) <= sum_j C(k,j) sqrt(V_j)                                                (CS, exacta)
  (T3)  para X = sigma = +-1:  V_j = 2A_j^2 + D_j - 3 O_j^2 - 2/m^3 - 8 O_j/m^2,  O_j = A_j - 1/m,
        D_j = m^-4 sum_{u,v,w,z DISTINTOS} e_j(s_u*s_v*s_w*s_z)/C(m,j)   (identidad de 4 filas)
        =>  sqrt(Var e) <= sqrt2 * E[e] + sum_j C(k,j) sqrt(D_j^+ + 6/m^3)
  (T4)  L-inf: Var e <= 2^k * M_inf * E[e],  M_inf = max_J bias_J^2.

CRITERIOS, FIJADOS ANTES DE MEDIR
 (A1-0) identidades: (T1) exacta contra la varianza sobre TODOS los S (m=12,k=4; 1e-12); la identidad de 4 filas (T3)
        contra la suma directa sobre 4-tuplas distintas (m=20, sigma; 1e-9); sum_J bias^2 enumerado == Gram (1e-9).
 (A1-1) cotas (T2) y (T3) >= Var/E^2 medido en TODAS las celdas (son teoremas: fallar = bug o V_j MC subestimado).
 (A1-2) holgura: en gnp Var/E^2 medido dentro de un factor 2 de 2^{1-k} (la prediccion "diagonal": Var ~ sum_j C(k,j) V_j
        con V_j ~ 2/m^2), y la cota (T3) ~ 2 => holgura ~ 2^k.
 (A1-3) host codigo-ventana (W = m/2, filas fuera de W = codigo lineal aleatorio, g=4 filas por palabra):
        prediccion Var/E^2 ~ 2^{1-k} + g*m*(3/8)^k/16 ; criterio: medido dentro de un factor 3 de la prediccion y
        >= 3x gnp a m >= 512 (k=6), CRECIENTE en m.
 (A1-4) el host codigo-ventana esta en la clase: B_spec(codigo) <= 1,5*B_spec(gnp) mismo m; max_{u!=v} beta <= 0,91
        (H1 con eps0 = 0,044); A_j(codigo)/A_j(gnp) <= 3 para j=2..k ((RB) igual de bien).
Uso: python colae_a1.py [--n 2000] [--rapido]
"""
import argparse
import itertools
import math
import random
import sys
import time

import numpy as np

# ----------------------------------------------------------------------------- hosts (copiados de k3_cola_energia.py)


def gnp(m, seed, p=0.5):
    rng = np.random.default_rng(seed)
    A = (rng.random((m, m)) < p).astype(int)
    A = np.triu(A, 1); return A + A.T


def perfil(m, seed, eta):
    rng = np.random.default_rng(seed)
    f = 0.5 + eta * (2 * np.arange(m) / (m - 1) - 1); fb = f.mean()
    P = np.clip(np.outer(f, f) / fb, 0, 1)
    A = (rng.random((m, m)) < P).astype(int)
    A = np.triu(A, 1); return A + A.T


def bloques(m, seed):
    rng = np.random.default_rng(seed)
    p = np.where(np.arange(m) < m // 2, 0.50, 0.544)
    P = (p[:, None] + p[None, :]) / 2
    A = (rng.random((m, m)) < P).astype(int)
    A = np.triu(A, 1); return A + A.T


def codigo_ventana(m, seed, g=4):
    """W = primeros m/2 vertices. Las filas u fuera de W, restringidas a W, son eps_u * (-1)^{c_u + v0} con c_u una palabra
    de un codigo lineal aleatorio C subset F_2^W de dimension log2(s/g) (COSET v0 + C: todas las palabras usadas tienen peso
    ~ s/2, sin el coset la palabra 0 daba g filas de grado extremo); cada palabra la usan g filas. W x W y (V\\W)^2: gnp(1/2).
    Para J in C^perp de peso par: prod_{w in J} sigma_uw = (-1)^{<v0,J>} para todo u fuera de W  =>  |bias_J| ~ 1/2."""
    rng = np.random.default_rng(seed)
    s = m // 2
    kappa = int(round(math.log2(s // g)))
    assert 2 ** kappa * g == s, "s/g debe ser potencia de 2"
    G = rng.integers(0, 2, (kappa, s))
    A = np.zeros((m, m), int)
    R = (rng.random((s, s)) < 0.5).astype(int); R = np.triu(R, 1); A[:s, :s] = R + R.T
    R = (rng.random((s, s)) < 0.5).astype(int); R = np.triu(R, 1); A[s:, s:] = R + R.T
    palabras = np.array([np.array(list(np.binary_repr(a, kappa)), int) @ G % 2 for a in range(2 ** kappa)])
    v0 = rng.integers(0, 2, s)                          # COSET c + v0: todas las palabras usadas tienen peso ~ s/2 (casi-regular);
    asign = np.repeat(np.arange(2 ** kappa), g); rng.shuffle(asign)   # el sesgo de J in C^perp pasa a ser (-1)^{<v0,J>}, constante
    eps = rng.integers(0, 2, s)
    C = (palabras[asign] + v0[None, :] + eps[:, None]) % 2   # (s x s): fila u fuera de W, columna w in W ; A = 1 <=> sigma = -1
    A[s:, :s] = C; A[:s, s:] = C.T
    return A


def centrada_pares(A):
    """x~_uv = (A_uv - q^_uv)/sqrt(q^(1-q^)), q^_uv = f_u f_v / fbar (estimador de HG12). Como en k3_cola_energia.py."""
    m = len(A)
    f = A.sum(1) / m; fb = f.mean()
    Q = np.clip(np.outer(f, f) / fb, 1e-6, 1 - 1e-6)
    X = (A - Q) / np.sqrt(Q * (1 - Q))
    np.fill_diagonal(X, 0.0)
    return X


def signos(A):
    S = (1 - 2 * A).astype(float)
    return S


# ----------------------------------------------------------------------------- estadisticas de sesgos


def energia(X, S):
    sub = X[:, S]; k = len(S); tot = 0.0
    for j in range(2, k + 1):
        for J in itertools.combinations(range(k), j):
            tot += np.prod(sub[:, list(J)], axis=1).mean() ** 2
    return tot


def e_j_vectores(P, jmax):
    """P: (n, m) filas; devuelve E (jmax+1, n) con E[l, r] = e_l(P[r, :]) (polinomios simetricos elementales)."""
    n, m = P.shape
    E = np.zeros((jmax + 1, n)); E[0] = 1.0
    for i in range(m):
        col = P[:, i]
        for l in range(min(i + 1, jmax), 0, -1):
            E[l] += E[l - 1] * col
    return E


def A_exacto_gram(X, jmax):
    """sum_{|J|=j} bias_J^2 = m^-2 sum_{u,v} e_j(x_u * x_v). Devuelve (A_j, diag_j, off_j) para j=0..jmax, todo /C(m,j)."""
    m = len(X)
    tot = np.zeros(jmax + 1); diag = np.zeros(jmax + 1)
    for u in range(m):
        E = e_j_vectores(X[u][None, :] * X, jmax)          # (jmax+1, m) sobre v
        tot += E.sum(1); diag += E[:, u]
    C = np.array([math.comb(m, j) for j in range(jmax + 1)], float)
    return tot / m ** 2 / C, diag / m ** 2 / C, (tot - diag) / m ** 2 / C


def biases_orden(X, j, rng, exact_max=1.5e7, n_mc=200_000):
    """Devuelve (valores de bias_J, exacto:bool) para |J|=j: enumeracion si C(m,j) <= exact_max, si no MC de n_mc J."""
    m = len(X)
    if math.comb(m, j) <= exact_max:
        if j == 2:
            M = X.T @ X / m
            iu = np.triu_indices(m, 1)
            return M[iu], True
        vals = []
        for pref in itertools.combinations(range(m), j - 2):
            p = np.prod(X[:, list(pref)], axis=1) if pref else np.ones(m)
            M = (p[:, None] * X).T @ X / m
            lo = (pref[-1] + 1) if pref else 0
            sub = M[lo:, lo:]
            iu = np.triu_indices(m - lo, 1)
            vals.append(sub[iu])
        return np.concatenate(vals), True
    out = []
    chunk = 20_000
    for _ in range(n_mc // chunk):
        idx = np.array([rng.sample(range(m), j) for _ in range(chunk)])
        P = np.ones((m, chunk))
        for t in range(j):
            P *= X[:, idx[:, t]]
        out.append(P.mean(0))
    return np.concatenate(out), False


def decomposicion_4filas(A_j, m):
    """Terminos de coincidencia de Q_j para sigma = +-1: Q_coinc = (3m^2-2m)/m^4 + (6m-8) O_j/m^2, O_j = A_j - 1/m."""
    O = A_j - 1.0 / m
    return (3 * m ** 2 - 2 * m) / m ** 4 + (6 * m - 8) * O / m ** 2, O


# ----------------------------------------------------------------------------- (A1-0) identidades


def check_identidades():
    print("== (A1-0) identidades")
    # (T1) contra la varianza exacta sobre todos los S
    m, k = 12, 4
    A = gnp(m, 5); X = signos(A)
    bias = {}
    for j in range(2, k + 1):
        for J in itertools.combinations(range(m), j):
            bias[J] = np.prod(X[:, list(J)], axis=1).mean() ** 2
    Aj = {j: np.mean([bias[J] for J in bias if len(J) == j]) for j in range(2, k + 1)}
    d = {J: bias[J] - Aj[len(J)] for J in bias}
    es = np.array([sum(bias[J] for j in range(2, k + 1) for J in itertools.combinations(S, j))
                   for S in itertools.combinations(range(m), k)])
    var_directa = es.var()
    Js = list(d.keys())
    p = {l: math.comb(k, l) / math.comb(m, l) for l in range(0, 2 * k + 1)}
    var_T1 = 0.0
    for J in Js:
        for J2 in Js:
            var_T1 += d[J] * d[J2] * p[len(set(J) | set(J2))]
    # y la forma cruda con la parte disjunta separada
    var_cruda_dis = sum(bias[J] * bias[J2] * (p[len(J) + len(J2)] - p[len(J)] * p[len(J2)])
                        for J in Js for J2 in Js if not set(J) & set(J2))
    var_cruda_int = sum(bias[J] * bias[J2] * (p[len(set(J) | set(J2))] - p[len(J)] * p[len(J2)])
                        for J in Js for J2 in Js if set(J) & set(J2))
    print(f"   (T1) m={m} k={k}: Var directa {var_directa:.10e}  formula {var_T1:.10e}  |dif| {abs(var_directa-var_T1):.1e}"
          f"  {'OK' if abs(var_directa-var_T1) < 1e-12 else 'FALLA'}")
    print(f"        forma cruda: parte disjunta {var_cruda_dis:+.4e} (<=0 ? {'OK' if var_cruda_dis <= 1e-15 else 'FALLA'}) "
          f"+ parte intersectante {var_cruda_int:+.4e} = {var_cruda_dis+var_cruda_int:.10e}")
    # (T3) identidad de 4 filas contra la suma directa sobre tuplas distintas (sigma)
    m = 20
    A = gnp(m, 6); X = signos(A)
    jmax = 6
    Aj, _, _ = A_exacto_gram(X, jmax)
    Q = np.zeros(jmax + 1)
    for j in range(2, jmax + 1):
        b, ex = biases_orden(X, j, random.Random(0))
        assert ex
        Q[j] = (b ** 4).mean()
    D_dir = np.zeros(jmax + 1)
    for u in range(m):
        for v in range(m):
            if v == u:
                continue
            base = X[u] * X[v]
            for w in range(m):
                if w in (u, v):
                    continue
                P = (base * X[w])[None, :] * X          # (m, m) sobre z
                mask = np.ones(m, bool); mask[[u, v, w]] = False
                E = e_j_vectores(P[mask], jmax)
                D_dir += E.sum(1)
    C = np.array([math.comb(m, j) for j in range(jmax + 1)], float)
    D_dir = D_dir / m ** 4 / C
    maxdif = 0.0
    for j in range(2, jmax + 1):
        Qc, O = decomposicion_4filas(Aj[j], m)
        D_id = Q[j] - Qc
        maxdif = max(maxdif, abs(D_id - D_dir[j]))
        print(f"   (T3) m={m} j={j}: D_j identidad {D_id:+.6e}  directo {D_dir[j]:+.6e}  |dif| {abs(D_id-D_dir[j]):.1e}"
              f"   [A_j={Aj[j]:.4e} 1/m={1/m:.4e} Q_j={Q[j]:.3e} 3A^2={3*Aj[j]**2:.3e}]")
    print(f"   (T3) max|dif| = {maxdif:.1e}  {'OK' if maxdif < 1e-9 else 'FALLA'}")


# ----------------------------------------------------------------------------- celda


def celda(nombre, A, k, n, seed, etiqueta_X, X, exacto_A=True, jmax_mc=None):
    m = len(A)
    t0 = time.time()
    rngS = random.Random(seed); rngJ = random.Random(seed + 1)
    es = np.array([energia(X, rngS.sample(range(m), k)) for _ in range(n)])
    E_med, V_med = es.mean(), es.var()
    ratio_med = V_med / E_med ** 2
    B = np.linalg.norm(X, 2) ** 2 / m
    beta = (X @ X.T) / m; np.fill_diagonal(beta, 0); beta_max = np.abs(beta).max()
    # estadisticas por orden
    Aj = np.zeros(k + 1); Vj = np.zeros(k + 1); Qj = np.zeros(k + 1); Mj = np.zeros(k + 1); exac = [False] * (k + 1)
    if exacto_A:
        Aj_g, _, _ = A_exacto_gram(X, k)
    for j in range(2, k + 1):
        b, ex = biases_orden(X, j, rngJ)
        exac[j] = ex
        b2 = b ** 2
        Aj[j] = b2.mean() if not exacto_A else Aj_g[j]
        if exacto_A and ex and abs(b2.mean() - Aj_g[j]) > 1e-9 * max(1, Aj_g[j]):
            print(f"   !! sum bias^2 enumerado {b2.mean():.6e} != Gram {Aj_g[j]:.6e} (j={j})")
        Qj[j] = (b2 ** 2).mean(); Vj[j] = Qj[j] - Aj[j] ** 2; Mj[j] = b2.max()
    E_ex = sum(math.comb(k, j) * Aj[j] for j in range(2, k + 1))
    # cotas
    cs = sum(math.comb(k, j) * math.sqrt(max(Vj[j], 0)) for j in range(2, k + 1))
    cota_T2 = cs ** 2 / E_ex ** 2
    Minf = Mj[2:].max()
    cota_T4 = 2 ** k * Minf / E_ex
    Dj = np.full(k + 1, np.nan); cota_T3 = float('nan')
    if etiqueta_X == "sigma":
        for j in range(2, k + 1):
            Qc, _ = decomposicion_4filas(Aj[j], m)
            Dj[j] = Qj[j] - Qc
        t3 = math.sqrt(2) * E_ex + sum(math.comb(k, j) * math.sqrt(max(Dj[j], 0) + 6 / m ** 3) for j in range(2, k + 1))
        cota_T3 = t3 ** 2 / E_ex ** 2
    ex_str = "".join("e" if exac[j] else "m" for j in range(2, k + 1))
    ok2 = cota_T2 >= ratio_med; ok3 = (etiqueta_X != "sigma") or cota_T3 >= ratio_med; ok4 = cota_T4 >= ratio_med
    print(f"{nombre:>14} m={m:>4} k={k} {etiqueta_X:>5} | B={B:5.2f} bmax={beta_max:.3f} | E[e] med {E_med:.4f} ex {E_ex:.4f}"
          f" cv={math.sqrt(V_med)/E_med:.3f} Var/E^2={ratio_med:.4f} (2^(1-k)={2**(1-k):.4f})"
          f" | cotas: T2(CS)={cota_T2:8.3f} T3(4filas)={cota_T3:8.3f} T4(Linf)={cota_T4:8.3f} [{ex_str}]"
          f" | {'OK' if ok2 else 'X'}{'OK' if ok3 else 'X'}{'OK' if ok4 else 'X'}  ({time.time()-t0:.0f}s)")
    print("                 j:   " + "  ".join(f"{j:>10d}" for j in range(2, k + 1)))
    print("                 A_j*m: " + "  ".join(f"{Aj[j]*m:10.4f}" for j in range(2, k + 1)))
    print("                 V_j*m^2:" + "  ".join(f"{Vj[j]*m*m:10.4f}" for j in range(2, k + 1)) + "   (gauss: 2)")
    if etiqueta_X == "sigma":
        print("                 D_j*m^2:" + "  ".join(f"{Dj[j]*m*m:+10.4f}" for j in range(2, k + 1)))
    print("                 M_j*m:  " + "  ".join(f"{Mj[j]*m:10.3f}" for j in range(2, k + 1)))
    return dict(nombre=nombre, m=m, k=k, X=etiqueta_X, B=B, bmax=beta_max, E=E_med, ratio=ratio_med, T2=cota_T2, T3=cota_T3,
                T4=cota_T4, Aj=Aj, Vj=Vj, Dj=Dj, Mj=Mj, exac=exac)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--n", type=int, default=2000)
    ap.add_argument("--rapido", action="store_true")
    a = ap.parse_args()
    check_identidades()
    res = []
    print("\n== (3) celdas de la consigna: gnp / perfil eta=0,15 / bloques; k=6 (m<=96), k=8 (m=256)")
    celdas = [(48, 6), (96, 6), (256, 8)] if not a.rapido else [(48, 6)]
    for m, k in celdas:
        for nombre, A in (("gnp", gnp(m, 1)), ("perfil0.15", perfil(m, 2, 0.15)), ("bloques", bloques(m, 3))):
            for et, X in (("sigma", signos(A)), ("xtilde", centrada_pares(A))):
                res.append(celda(nombre, A, k, a.n, 11, et, X))
    print("\n== (A1-3/4) serie codigo-ventana (g=4, W=m/2) vs gnp, k=6")
    serie = [256, 512, 1024, 2048] if not a.rapido else [256]
    for m in serie:
        for nombre, A, g in (("gnp", gnp(m, 21), 0), ("codigo_g2", codigo_ventana(m, 22, 2), 2), ("codigo_g4", codigo_ventana(m, 22, 4), 4)):
            for et, X in (("sigma", signos(A)), ("xtilde", centrada_pares(A))):
                r = celda(nombre, A, 6, a.n, 31, et, X, exacto_A=(m <= 256))
                r["pred"] = 2 ** (1 - 6) + g * m * (3 / 8) ** 6 / 16
                res.append(r)
                print(f"                 prediccion (A1-3): {r['pred']:.4f}   medido/pred = {r['ratio']/r['pred']:.2f}")
    # resumen
    print("\n== RESUMEN (A1-1): cota >= medido en todas las celdas?")
    fallas = [(r['nombre'], r['m'], r['X']) for r in res if r['T2'] < r['ratio'] or (r['X'] == 'sigma' and r['T3'] < r['ratio'])]
    print(f"   T2/T3 fallas: {fallas if fallas else 'ninguna'}")
    print("   holgura T2/medido: " + ", ".join(f"{r['nombre']}@{r['m']}/{r['X']}={r['T2']/r['ratio']:.0f}" for r in res))


if __name__ == "__main__":
    main()
