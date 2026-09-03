"""Gate G1 del Lema Agregado (H-inf) — documentos/lema_agregado_Hinf_2026-09-03.md, §2 y §3 Pasos 1-2.

CRITERIOS, FIJADOS ANTES DE MEDIR
 (A1) identidad exacta N_S(pi) = Nbar_S(pi)(1 + D_S(pi)) con D_S = sum_{J ⊆ S, |J|>=2} c_J(pi) bias~_J: max |N - Nbar(1+D)| <= 1e-10
      sobre TODOS los patrones pi de S, |S| = s = k+1, k = 5,6; hosts gnp m = 24..40 y perfil (densidades desiguales).
 (A2) ortonormalidad: max |sum_pi mu(pi) c_J(pi) c_J'(pi) - delta_JJ'| <= 1e-10 sobre TODOS los pares (J, J') ⊆ S.
 (A3) Parseval: |E_mu[D^2] - sum_{|J|>=2} bias~_J^2| <= 1e-10.
 (A4) |c_J(pi)| <= gamma^|J| para todo J, pi; |D_S(pi)| <= (1+gamma)^s max_J |bias~_J|.
 (B1) sub-host U = N(w) Δ N(w'): bias~^U_J (x~ centrado en V, promedio sobre U) = combinacion de <= 4 sesgos sobre V con
      J' ⊆ J ∪ {w,w'}, exacta a 1e-12, tambien con w ∈ J (reduccion x~^2 = 1 + ((1-2p)/sqrt(pq)) x~).
 (B2) recentrado: bias~^{U,U}_J (x~^U centrado SOBRE U, con p^U) = sum_{J' ⊆ J} prod a^{-1} prod(-b/a) bias~^U_{J'} exacta
      a 1e-12; se mide el residuo bias~^{U,U}_J - bias~^U_J y se compara con |J| max|b_i| max|bias~^U|.
 (B3) Parseval de §2 en el sub-host con SUS densidades: exacta a 1e-10. Y el error de la formula de §2 en U con las
      densidades de V SIN los terminos |J| = 1 (lo que el texto del Paso 1 sugiere): se reporta.
 (C1) D = N(i) ∩ Omega con i ∈ J0 (caso (L-marg), Corolario 1): numero de movimientos Phi (patron exacto sobre S_x ∋ i)
      entre A_{t+1} y A_t. Prediccion del gate: 0 en todos los t (A_yi = A_xi pero x ∈ N(i), y ∉ N(i)).
 (C2) D = (N(w) Δ N(w')) ∩ Omega, w,w' ∈ Omega: (CD) exacta (izq = der) para todo t, y "Pi_S depende solo de S": para
      todo T que aparece y todo z ∉ T ∪ {a,b}: compat(T ∪ z) <=> patron(z) ∈ Pi_S(T). 0 fallas.
 (C3) cociente exacto |A_{t+1}|/|A_t| vs rho_hyp(t) vs prediccion del conteo DIRECTO del modelo producto (por T), y el
      "termino principal" de (CD) izquierda/derecha (identicos por construccion: cociente 1).
Uso: python gate_lema_agregado_g1.py
"""
import itertools
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from colae_a3 import gnp, perfil, enumerar  # noqa: E402

TOL = 1e-10


# ----------------------------------------------------------------------------- §2: base centrada por columna sobre V


def centrar(A, U=None):
    """x~_ui = (A_ui - p_i)/sqrt(p_i q_i) con p_i = media de la columna i sobre U (U = V si None). Devuelve X (|U| x m), p."""
    m = len(A)
    rows = np.arange(m) if U is None else np.asarray(sorted(U))
    p = A[rows].mean(0)
    q = 1 - p
    X = (A[rows] - p[None, :]) / np.sqrt(p * q)[None, :]
    return X, p


def sesgo(X, J):
    return np.prod(X[:, list(J)], axis=1).mean() if len(J) else 1.0


def patrones(A, S, rows=None):
    """N_S(pi) para todos los pi ∈ {0,1}^S (indice binario, bit j = coordenada S[j]); rows = subconjunto de vertices."""
    S = list(S)
    sub = A[:, S] if rows is None else A[np.asarray(sorted(rows))][:, S]
    code = sub @ (1 << np.arange(len(S)))
    return np.bincount(code, minlength=1 << len(S)).astype(float)


def matriz_c(p, S):
    """C[pi, J] = c_J(pi), mu[pi] = prod p_i^{(pi_i)}. J indexado por mascara sobre S."""
    S = list(S); s = len(S)
    P = np.array([[(1 << j) & pi != 0 for j in range(s)] for pi in range(1 << s)], dtype=bool)  # 2^s x s
    ps = p[S]; qs = 1 - ps
    mu = np.prod(np.where(P, ps, qs), axis=1)
    # factor por coordenada: pi_i = 1 -> sqrt(q/p); pi_i = 0 -> -sqrt(p/q)
    fac = np.where(P, np.sqrt(qs / ps), -np.sqrt(ps / qs))                                     # 2^s x s
    C = np.ones((1 << s, 1 << s))
    for J in range(1 << s):
        for j in range(s):
            if (J >> j) & 1:
                C[:, J] *= fac[:, j]
    return C, mu, P


def gate_A(A, k, nS, rng, nombre):
    m = len(A); s = k + 1
    X, p = centrar(A)
    gamma = np.sqrt(np.max(np.maximum(p / (1 - p), (1 - p) / p)))
    worst = dict(A1=0.0, A2=0.0, A3=0.0, A4c=0.0, A4D=0.0, bias1=0.0, maxbias=0.0)
    for _ in range(nS):
        S = sorted(rng.choice(m, s, replace=False))
        C, mu, P = matriz_c(p, S)
        N = patrones(A, S)
        Nbar = m * mu
        bias = np.array([sesgo(X, [S[j] for j in range(s) if (J >> j) & 1]) for J in range(1 << s)])
        popc = np.array([bin(J).count("1") for J in range(1 << s)])
        worst["bias1"] = max(worst["bias1"], np.max(np.abs(bias[popc == 1])))
        worst["maxbias"] = max(worst["maxbias"], np.max(np.abs(bias[popc >= 2])))
        D = C[:, popc >= 2] @ bias[popc >= 2]
        worst["A1"] = max(worst["A1"], np.max(np.abs(N - Nbar * (1 + D))))
        G = C.T @ (mu[:, None] * C)
        worst["A2"] = max(worst["A2"], np.max(np.abs(G - np.eye(1 << s))))
        worst["A3"] = max(worst["A3"], abs(np.sum(mu * D ** 2) - np.sum(bias[popc >= 2] ** 2)))
        worst["A4c"] = max(worst["A4c"], np.max(np.abs(C) / gamma ** popc[None, :]))
        worst["A4D"] = max(worst["A4D"], np.max(np.abs(D)) / ((1 + gamma) ** s * np.max(np.abs(bias[popc >= 2]))))
    ok = worst["A1"] <= TOL and worst["A2"] <= TOL and worst["A3"] <= TOL and worst["A4c"] <= 1 + 1e-12 and worst["A4D"] <= 1 + 1e-12
    print(f"  {nombre:14s} m={m:2d} k={k} s={s}  p∈[{p.min():.3f},{p.max():.3f}] gamma={gamma:.3f} | "
          f"A1 {worst['A1']:.1e}  A2 {worst['A2']:.1e}  A3 {worst['A3']:.1e}  A4 |c|/g^|J| max {worst['A4c']:.4f}  "
          f"|D|/cota max {worst['A4D']:.3f} | bias orden1 max {worst['bias1']:.1e}  max|bias~| {worst['maxbias']:.3f} "
          f"(x sqrt(m) = {worst['maxbias']*np.sqrt(m):.2f})  {'OK' if ok else 'FALLA'}")
    return ok


# ----------------------------------------------------------------------------- Paso 1: sub-hosts


def mono_avg(X, p, idx, rows):
    """Promedio sobre rows de prod x~_ui sobre un MULTIconjunto idx (con repeticion), reduciendo x~^2 = 1 + ((1-2p)/sqrt(pq)) x~."""
    from collections import Counter
    cnt = Counter(idx)
    # expandir: cada i con multiplicidad 2 -> (1 + c_i x~_i); multiplicidad 1 -> x~_i. (no aparecen multiplicidades > 2)
    terms = [([], 1.0)]
    for i, r in cnt.items():
        if r == 1:
            terms = [(t + [i], c) for t, c in terms]
        elif r == 2:
            ci = (1 - 2 * p[i]) / np.sqrt(p[i] * (1 - p[i]))
            terms = [(t, c) for t, c in terms] + [(t + [i], c * ci) for t, c in terms]
        else:
            raise ValueError
    tot = 0.0
    for t, c in terms:
        tot += c * (np.prod(X[np.ix_(rows, t)], axis=1).mean() if t else 1.0)
    return tot


def gate_B(A, k, npares, rng, nombre):
    m = len(A)
    X, p = centrar(A)
    alpha = 1 - 2 * p; beta = -2 * np.sqrt(p * (1 - p))
    worst = dict(B1=0.0, B2=0.0, coef=0.0)
    resid = []
    for _ in range(npares):
        w, w2 = rng.choice(m, 2, replace=False)
        U = np.where(A[:, w] != A[:, w2])[0]
        Uc = np.where(A[:, w] == A[:, w2])[0]
        XU, pU = centrar(A, U)
        b = (pU - p) / np.sqrt(p * (1 - p))                    # b_i = (p^U_i - p_i)/sqrt(p_i q_i) = bias~^U_{i} (V-centrado)
        a = np.sqrt(pU * (1 - pU) / (p * (1 - p)))
        for j in (2, 3, 4):
            for conw in (False, True):
                otros = [v for v in range(m) if v not in (w, w2)]
                J = sorted(rng.choice(otros, j - 1 if conw else j, replace=False).tolist() + ([w] if conw else []))
                # (B1) combinacion de <= 4 monomios
                bU = np.prod(X[np.ix_(U, J)], axis=1).mean()
                comb = (m / (2 * len(U))) * ((1 - alpha[w] * alpha[w2]) * mono_avg(X, p, J, np.arange(m))
                                            - alpha[w] * beta[w2] * mono_avg(X, p, J + [w2], np.arange(m))
                                            - beta[w] * alpha[w2] * mono_avg(X, p, J + [w], np.arange(m))
                                            - beta[w] * beta[w2] * mono_avg(X, p, J + [w, w2], np.arange(m)))
                worst["B1"] = max(worst["B1"], abs(bU - comb))
                worst["coef"] = max(worst["coef"], (m / (2 * len(U))) * (abs(1 - alpha[w] * alpha[w2]) + abs(alpha[w] * beta[w2])
                                                                          + abs(beta[w] * alpha[w2]) + abs(beta[w] * beta[w2])))
                # (B2) recentrado: bias~^{U,U}_J vs expansion en sesgos V-centrados restringidos a U
                bUU = np.prod(XU[:, J], axis=1).mean()
                expan = 0.0
                for r in range(len(J) + 1):
                    for Jp in itertools.combinations(J, r):
                        rest = [i for i in J if i not in Jp]
                        coef = np.prod([1 / a[i] for i in Jp]) * np.prod([-b[i] / a[i] for i in rest])
                        expan += coef * (np.prod(X[np.ix_(U, list(Jp))], axis=1).mean() if Jp else 1.0)
                worst["B2"] = max(worst["B2"], abs(bUU - expan))
                # residuo y su escala: |J| * max|b| * max_{J' ⊂ J, |J'| = |J|-1} |bias~^U_{J'}| (+ |prod a^-1 - 1| |bias~^U_J|)
                sub1 = max(abs(np.prod(X[np.ix_(U, list(Jp))], axis=1).mean()) for Jp in itertools.combinations(J, len(J) - 1))
                escala = len(J) * np.max(np.abs(b[J])) * max(sub1, 1e-300) + abs(np.prod(1 / a[J]) - 1) * abs(bU)
                resid.append((j, conw, abs(bUU - bU), escala, abs(bU), abs(bUU), np.max(np.abs(b[J])), len(U) / m))
    resid = np.array(resid, dtype=float)
    print(f"  {nombre:14s} m={m}  |U|/m∈[{resid[:,7].min():.2f},{resid[:,7].max():.2f}]  B1 exacta {worst['B1']:.1e}  B2 exacta {worst['B2']:.1e}  "
          f"suma|coef|*(m/|U|) max {worst['coef']:.2f}  {'OK' if worst['B1'] <= 1e-12 and worst['B2'] <= 1e-12 else 'FALLA'}")
    for j in (2, 3, 4):
        for conw in (0, 1):
            r = resid[(resid[:, 0] == j) & (resid[:, 1] == conw)]
            print(f"     |J|={j} {'w∈J ' if conw else 'w∉J '}: |bias~^UU - bias~^U| med {np.median(r[:,2]):.4f} max {r[:,2].max():.4f} | "
                  f"escala |J|max|b|max|bias^U_{{J-i}}| med {np.median(r[:,3]):.4f} | cociente residuo/escala med {np.median(r[:,2]/np.maximum(r[:,3],1e-300)):.2f} "
                  f"max {np.max(r[:,2]/np.maximum(r[:,3],1e-300)):.2f} | |bias~^U| med {np.median(r[:,4]):.4f}  max|b_i| med {np.median(r[:,6]):.3f}  1/sqrt(m)={1/np.sqrt(m):.3f}")
    # (B3) Parseval en el sub-host con SUS densidades, y error de la formula con densidades de V sin orden 1
    s = k + 1
    w, w2 = rng.choice(m, 2, replace=False)
    U = np.where(A[:, w] != A[:, w2])[0]
    XU, pU = centrar(A, U)
    worstB3 = 0.0; errV = []; errV1 = []
    for _ in range(10):
        S = sorted(rng.choice([v for v in range(m) if v not in (w, w2)], s, replace=False))
        C, mu, P = matriz_c(pU, S)
        N = patrones(A, S, U)
        popc = np.array([bin(J).count("1") for J in range(1 << s)])
        bias = np.array([sesgo(XU, [S[j] for j in range(s) if (J >> j) & 1]) for J in range(1 << s)])
        D = C[:, popc >= 2] @ bias[popc >= 2]
        worstB3 = max(worstB3, np.max(np.abs(N - len(U) * mu * (1 + D))), abs(np.sum(mu * D ** 2) - np.sum(bias[popc >= 2] ** 2)))
        # con densidades de V y x~ de V restringido a U
        CV, muV, _ = matriz_c(p, S)
        biasV = np.array([np.prod(X[np.ix_(U, [S[j] for j in range(s) if (J >> j) & 1])], axis=1).mean() if J else 1.0 for J in range(1 << s)])
        D2 = CV[:, popc >= 2] @ biasV[popc >= 2]
        D1 = CV[:, popc >= 1] @ biasV[popc >= 1]
        errV.append(np.max(np.abs(N - len(U) * muV * (1 + D2))))
        errV1.append(np.max(np.abs(N - len(U) * muV * (1 + D1))))
    print(f"     B3 Parseval/identidad en U con p^U y x~^U: max err {worstB3:.1e} {'OK' if worstB3 <= TOL else 'FALLA'} | "
          f"formula con p de V y x~ de V: SIN orden 1 max err {np.max(errV):.3f} vertices (de |U|={len(U)}); CON orden 1 {np.max(errV1):.1e}")
    return worst["B1"] <= 1e-12 and worst["B2"] <= 1e-12 and worstB3 <= TOL


# ----------------------------------------------------------------------------- Paso 2: (CD), Pi_S y el cociente


def familia_celda(A, a, b, k, J0):
    F, Q, PA, PB, Dg = enumerar(A, a, b, k)
    keep = np.all([np.any(F == i, axis=1) for i in J0], axis=0)
    F = F[keep]; Q = Q[keep]; PA = PA[keep]; PB = PB[keep]; Dg = Dg[keep]
    return F, Q, PA, PB, Dg


def gate_C(A, k, a, b, J0, D, rng, nombre, Fset_all, F):
    """F: cores de la celda (N x k). D: conjunto (set) ⊆ Omega. Devuelve dict con conteos por t."""
    m = len(A); w = len(J0)
    Om = [v for v in range(m) if v not in (a, b) and v not in J0]
    Dc = set(Om) - set(D)
    D = set(D)
    N = len(F)
    Rs = [tuple(sorted(set(F[n]) - set(J0))) for n in range(N)]
    At = {}
    for R in Rs:
        At.setdefault(len(set(R) & D), []).append(R)
    ts = sorted(At)
    out = {}
    fallas_Pi = 0; nT = 0
    for t in ts:
        if t + 1 not in At:
            continue
        # izquierda: R ∈ A_{t+1}, x ∈ R∩D, y ∈ D^c \ R con A_y|Sx = A_x|Sx
        izq = 0; der = 0
        Tinfo = {}
        for R in At[t + 1]:
            Fv = set(R) | set(J0)
            for x in set(R) & D:
                Sx = sorted((Fv - {x}) | {a, b})
                pat = A[x, Sx]
                cand = [y for y in Dc if y not in R and np.array_equal(A[y, Sx], pat)]
                izq += len(cand)
                T = tuple(sorted(Fv - {x}))
                Tinfo.setdefault(T, set()).add(tuple(pat))
        for R in At[t]:
            Fv = set(R) | set(J0)
            for y in set(R) - D:
                Sy = sorted((Fv - {y}) | {a, b})
                pat = A[y, Sy]
                cand = [x for x in D if x not in R and np.array_equal(A[x, Sy], pat)]
                der += len(cand)
                T = tuple(sorted(Fv - {y}))
                Tinfo.setdefault(T, set()).add(tuple(pat))
        # Pi_S depende solo de S: para todo T y todo z ∉ T∪{a,b}: compat(T∪z) <=> patron(z) ∈ Pi_S(T) (Pi_S(T) := patrones de
        # los z que SI completan; se chequea que ningun z con patron en Pi_S(T) falle y ningun z fuera de Pi_S(T) complete)
        pred_prod = dict(num=0.0, den=0.0)
        for T in Tinfo:
            S = sorted(set(T) | {a, b})
            zs = [z for z in range(m) if z not in T and z not in (a, b)]
            comp = np.array([tuple(sorted(set(T) | {z})) in Fset_all for z in zs])
            pats = [tuple(A[z, S]) for z in zs]
            Pi = {pats[i] for i in range(len(zs)) if comp[i]}
            for i in range(len(zs)):
                if (pats[i] in Pi) != comp[i]:
                    fallas_Pi += 1
            nT += 1
            # prediccion del conteo directo del modelo producto (sub-hosts D\T y D^c\T con SUS densidades)
            DT = sorted(D - set(T)); DcT = sorted(Dc - set(T))
            pD = A[DT].mean(0); pDc = A[DcT].mean(0)
            Sidx = S
            muD = sum(np.prod([pD[i] if pi else 1 - pD[i] for i, pi in zip(Sidx, pat)]) for pat in Pi)
            muDc = sum(np.prod([pDc[i] if pi else 1 - pDc[i] for i, pi in zip(Sidx, pat)]) for pat in Pi)
            pred_prod["num"] += len(DT) * muD / (t + 1)
            pred_prod["den"] += len(DcT) * muDc / (k - w - t)
        exact = len(At[t + 1]) / len(At[t])
        rho_hyp = (k - w - t) * (len(D) - t) / ((t + 1) * (len(Dc) - (k - 1 - t)))
        pred = pred_prod["num"] / pred_prod["den"] if pred_prod["den"] > 0 else np.nan
        out[t] = dict(izq=izq, der=der, A_t1=len(At[t + 1]), A_t=len(At[t]), exact=exact, rho_hyp=rho_hyp, pred_prod=pred)
    return out, fallas_Pi, nT, {t: len(v) for t, v in At.items()}


def correr_C(m, k, seed):
    A = gnp(m, seed)
    rng = np.random.default_rng(seed + 1)
    a, b = 0, 1
    F_all, Q, PA, PB, Dg = enumerar(A, a, b, k)
    Fset_all = {tuple(sorted(F_all[n])) for n in range(len(F_all))}
    print(f"\n  gnp m={m} k={k} seed={seed}: cores compatibles de (a,b)=({a},{b}): {len(F_all)}")
    # celdas w=1: los i mas frecuentes
    cnt = np.bincount(F_all.ravel(), minlength=m)
    anclas = [int(i) for i in np.argsort(-cnt)[:3] if i not in (a, b)]
    for i in anclas:
        J0 = [i]
        F = F_all[np.any(F_all == i, axis=1)]
        Om = [v for v in range(m) if v not in (a, b, i)]
        # (C1) D = N(i) ∩ Omega
        D = [v for v in Om if A[i, v]]
        out, fPi, nT, sizes = gate_C(A, k, a, b, J0, D, rng, "N(i)", Fset_all, F)
        movs = sum(o["izq"] + o["der"] for o in out.values())
        print(f"   (C1) celda J0={{{i}}} (#F={len(F)}), D=N(i)∩Ω |D|={len(D)}: |A_t|={sizes}  movimientos Phi izq+der = {movs}  "
              f"{'(vacuo, como predice el gate)' if movs == 0 else 'HAY MOVIMIENTOS'}")
        for t, o in out.items():
            # cociente exacto vs dos puntos libre rho_i (j = t): (d_i - j)(r - j)/((j+1)(M - d_i - r + j + 1)), r = k - w, M = |Ω|
            r = k - 1; M = len(Om); d = len(D)
            rho_i = (d - t) * (r - t) / ((t + 1) * (M - d - r + t + 1))
            print(f"        t={t}: |A_{t+1}|/|A_t| = {o['exact']:.3f}   rho_i libre = {rho_i:.3f}   conteo directo producto (coord i degenerada) = {o['pred_prod']:.3f}")
        # (C2)/(C3) D = N(w) Δ N(w') ∩ Omega, w, w' ∈ Omega
        for _ in range(2):
            w, w2 = rng.choice(Om, 2, replace=False)
            D = [v for v in Om if A[w, v] != A[w2, v]]
            out, fPi, nT, sizes = gate_C(A, k, a, b, J0, D, rng, "sym", Fset_all, F)
            cd_ok = all(o["izq"] == o["der"] for o in out.values())
            print(f"   (C2) J0={{{i}}} D=N({w})ΔN({w2})∩Ω |D|={len(D)}: (CD) {'EXACTA' if cd_ok else 'FALLA'} "
                  f"{[(t, o['izq'], o['der']) for t, o in out.items()]} | Pi_S solo de S: {fPi} fallas en {nT} T  |A_t|={sizes}")
            for t, o in out.items():
                print(f"        t={t}: exacto {o['exact']:.3f}  rho_hyp {o['rho_hyp']:.3f}  conteo directo producto {o['pred_prod']:.3f}  "
                      f"(termino principal (CD) izq/der = 1 por construccion)")


if __name__ == "__main__" and "--D" not in sys.argv:
    rng = np.random.default_rng(7)
    print("=== (A) §2: identidad, ortonormalidad, Parseval, cotas — todos los patrones de S ===")
    okA = True
    for m in (24, 32, 40):
        for k in (5, 6):
            okA &= gate_A(gnp(m, 100 + m), k, 25, rng, "gnp")
            okA &= gate_A(perfil(m, 200 + m, 0.15), k, 25, rng, "perfil eta=.15")
    print(f"  (A) {'OK' if okA else 'FALLA'}")
    print("\n=== (B) Paso 1: sub-host U = N(w)ΔN(w'), m = 48 ===")
    okB = gate_B(gnp(48, 11), 5, 40, rng, "gnp")
    okB &= gate_B(perfil(48, 12, 0.15), 5, 40, rng, "perfil eta=.15")
    print(f"  (B) identidades {'OK' if okB else 'FALLA'}")
    print("\n=== (C) Paso 2: movimientos Phi, (CD), Pi_S, cociente ===")
    correr_C(40, 5, 3)
    correr_C(48, 5, 5)


# ============================================================================= (D) §3bis: ANCLAS con flip compensado
# CRITERIOS, FIJADOS ANTES DE MEDIR
#  (D1) sanidad del movimiento (R,x,u)->y (x in R∩N(i), u in R\x bajo, x≁u, y ∉ F∪{a,b} con patron pi_x⊕e_i⊕e_u): 100 % de las
#       imagenes son compatibles, MISMA rebanada (q,pa,pb), h_i flipeado 1->0, h_{i2} intacto para i2 in J0\i.
#  (D2) biyeccion: el conjunto de cuadruplas (R,x,u,y) forward == el conjunto de (R2-y+x, x, u, y) backward (como sets),
#       y (CD)-anclas izq == der en enteros. Multiplicidad: cada cuadrupla aparece UNA vez por lado.
#  (D3) borde: cuantos y in J0∪{a,b} (que el texto "sobre TODO V\R" incluiria) matchean el patron. Se reporta.
#  (D4) (DIR)-anclas: d1*|A1(sl)| == sum_T sum_{pi in Pi1_S(T,sl)} N^{V\S}(pi) y (r-d0)*|A0(sl)| == sum_T sum_{Pi0} N(pi), exactas
#       en enteros, con d1 = |R∩N(i)| CONSTANTE en (sl, h_i=1) y d0 en (sl, h_i=0) (se verifica).
#  (D5) termino principal: |A1|/|A0| exacto vs ((r-d0)/d1) * sum_T mu(Pi1(T)) / sum_T mu(Pi0(T)) con mubar de las densidades del
#       host (T recorre TODOS los (k-1)-conjuntos ⊇ J0 de V\{a,b}). Se reporta |exacto/principal - 1| y la dispersion entre hosts.
#  (D6) ley conjunta (w=2): fraccion de T con la segunda ancla LIBRE (base_{i2}(T) = q, o sea h_{i2} = pi_{i2}) y el cociente
#       mu(Pi1 ∩ {h_{i2} = 1})/mu(Pi1): si es ≈ 1/2, condicionar a h_{i2} cuesta un factor 2 de masa admisible por ancla libre.


def compat_patrones(A, T, a, b, k):
    """Para S = T∪{a,b} (T ordenado, |T| = k-1) y TODOS los pi in {0,1}^S (bit j = coordenada S[j]): (ok, q, pa, pb, D, P)
    con la semantica LITERAL de colae_a3.celda (primer candidato aceptado). D: (2^s x k) grados D_u de u in T∪{x}."""
    S = list(T) + [a, b]; s = len(S)
    P = ((np.arange(1 << s)[:, None] >> np.arange(s)) & 1).astype(int)          # 2^s x s
    piT = P[:, :len(T)]; pia = P[:, len(T)]; pib = P[:, len(T) + 1]
    Tl = list(T)
    alpha = A[a, Tl].sum() + pia; beta = A[b, Tl].sum() + pib; delta = alpha - beta
    baseT = A[np.ix_(Tl, Tl)].sum(1) + A[a, Tl] + A[b, Tl]                        # base_u(T), u in T
    DT = baseT[None, :] + piT                                                      # 2^s x (k-1)
    Dx = piT.sum(1) + pia + pib
    D = np.concatenate([DT, Dx[:, None]], 1)                                       # 2^s x k
    ok = np.zeros(1 << s, bool); Q = np.zeros(1 << s, int); PA = np.zeros(1 << s, int); PB = np.zeros(1 << s, int)
    for pa, pb, sel in ((0, 1, delta == 1), (1, 0, delta == -1), (0, 0, delta == 0), (1, 1, delta == 0)):
        cand = sel & ~ok
        if not cand.any():
            continue
        q = alpha + pa
        Tm = q[:, None] + 1 - D
        good = cand & ((Tm == 0) | (Tm == 1)).all(1) & (Tm.sum(1) + pa + pb == q + 1)
        ok |= good; Q[good] = q[good]; PA[good] = pa; PB[good] = pb
    return ok, Q, PA, PB, D, P


def gate_D(A, k, a, b, J0, F_all, Q_all, PA_all, PB_all, D_all, nombre, verbose=True):
    m = len(A); w = len(J0); i = J0[0]; r = k - w
    Fset = {tuple(sorted(F_all[n])): n for n in range(len(F_all))}
    keep = np.all([np.any(F_all == j, axis=1) for j in J0], axis=0)
    idx = np.where(keep)[0]
    excl = set(J0) | {a, b}

    def hvec(n):
        Fv = list(F_all[n]); return tuple(1 if D_all[n][Fv.index(j)] == Q_all[n] + 1 else 0 for j in J0)
    grupos = {}
    for n in idx:
        sl = (int(Q_all[n]), int(PA_all[n]), int(PB_all[n])); h = hvec(n)
        grupos.setdefault(sl, {}).setdefault(h[0], []).append(n)
    res = {}
    tot = dict(mov=0, sane=0, borde=0, d1_var=0, dir_fail=0)
    for sl in sorted(grupos):
        q, pa, pb = sl
        A1 = grupos[sl].get(1, []); A0 = grupos[sl].get(0, [])
        if not A1 or not A0:
            continue
        d1s = {int(sum(A[i, v] for v in F_all[n] if v not in J0)) for n in A1}
        d0s = {int(sum(A[i, v] for v in F_all[n] if v not in J0)) for n in A0}
        if len(d1s) != 1 or len(d0s) != 1:
            tot["d1_var"] += 1
        d1 = min(d1s); d0 = max(d0s)
        fwd = set(); izq = 0; borde = 0; sane = 0; mov = 0
        for n in A1:
            Fv = list(F_all[n]); pos = {v: j for j, v in enumerate(Fv)}; Fs = set(Fv)
            R = [v for v in Fv if v not in J0]
            for x in R:
                if not A[i, x]:
                    continue
                Sx = [v for v in Fv if v != x] + [a, b]
                for u in R:
                    if u == x or D_all[n][pos[u]] != q or A[x, u]:
                        continue
                    pat = A[x, Sx].copy(); pat[Sx.index(i)] = 0; pat[Sx.index(u)] = 1
                    cand = np.where((A[:, Sx] == pat).all(1))[0]
                    borde += sum(1 for y in cand if y in excl)
                    for y in cand:
                        if y in Fs or y in excl:
                            continue
                        mov += 1; izq += 1
                        fwd.add((tuple(sorted(Fs - {x})), x, u, int(y)))
                        Fp = tuple(sorted((Fs - {x}) | {int(y)})); n2 = Fset.get(Fp)
                        if n2 is not None and (int(Q_all[n2]), int(PA_all[n2]), int(PB_all[n2])) == sl:
                            h2 = hvec(n2); h1 = hvec(n)
                            if h2[0] == 0 and h2[1:] == h1[1:]:
                                sane += 1
        bwd = set(); der = 0
        for n in A0:
            Fv = list(F_all[n]); pos = {v: j for j, v in enumerate(Fv)}; Fs = set(Fv)
            R = [v for v in Fv if v not in J0]
            for y in R:
                if A[i, y]:
                    continue
                Sy = [v for v in Fv if v != y] + [a, b]
                for u in R:
                    if u == y or D_all[n][pos[u]] != q + 1 or not A[y, u]:
                        continue
                    pat = A[y, Sy].copy(); pat[Sy.index(i)] = 1; pat[Sy.index(u)] = 0
                    cand = np.where((A[:, Sy] == pat).all(1))[0]
                    for x in cand:
                        if x in Fs or x in excl:
                            continue
                        der += 1
                        bwd.add((tuple(sorted(Fs - {y})), int(x), u, y))
        tot["mov"] += mov; tot["sane"] += sane; tot["borde"] += borde
        # (D4)+(D5)+(D6): recorrer TODOS los T ⊇ J0, |T| = k-1, T ⊆ V\{a,b}
        libres = [v for v in range(m) if v not in excl]
        p = A.mean(0)
        S_dir1 = 0; S_dir0 = 0; mu1 = 0.0; mu0 = 0.0; mu1h = 0.0; mu0h = 0.0; nT = 0; nT_free2 = 0; nT_used = 0
        mu1_half = 0.0; mu0_half = 0.0
        for Tc in itertools.combinations(libres, k - 1 - w):
            T = sorted(list(J0) + list(Tc)); S = T + [a, b]
            ok, Qp, PAp, PBp, Dp, P = compat_patrones(A, T, a, b, k)
            insl = ok & (Qp == q) & (PAp == pa) & (PBp == pb)
            if not insl.any():
                continue
            nT += 1
            ii = T.index(i)
            hi = (Dp[:, ii] == q + 1)
            pi1 = insl & (P[:, ii] == 1) & hi          # x in N(i), h_i = 1
            pi0 = insl & (P[:, ii] == 0) & ~hi         # y ∉ N(i), h_i = 0
            if not (pi1.any() or pi0.any()):
                continue
            nT_used += 1
            zs = [z for z in range(m) if z not in S]
            code = A[np.ix_(zs, S)] @ (1 << np.arange(len(S)))
            N = np.bincount(code, minlength=1 << len(S))
            S_dir1 += int(N[pi1].sum()); S_dir0 += int(N[pi0].sum())
            mub = np.prod(np.where(P == 1, p[S][None, :], 1 - p[S][None, :]), axis=1)
            mu1 += mub[pi1].sum(); mu0 += mub[pi0].sum()
            mu1_half += pi1.sum() / 2 ** len(S); mu0_half += pi0.sum() / 2 ** len(S)
            if w >= 2:
                i2 = T.index(J0[1]); base2 = Dp[0, i2]   # base_{i2}(T): fila pi = 0
                if base2 == q:
                    nT_free2 += 1
                h2 = (Dp[:, i2] == q + 1)
                mu1h += mub[pi1 & h2].sum(); mu0h += mub[pi0 & h2].sum()
        exact = len(A1) / len(A0)
        dir_ok = (S_dir1 == d1 * len(A1)) and (S_dir0 == (r - d0) * len(A0))
        if not dir_ok:
            tot["dir_fail"] += 1
        principal = ((r - d0) / d1) * mu1 / mu0 if mu0 > 0 else np.nan
        principal_half = ((r - d0) / d1) * mu1_half / mu0_half if mu0_half > 0 else np.nan
        res[sl] = dict(A1=len(A1), A0=len(A0), exact=exact, principal=principal, principal_half=principal_half, izq=izq, der=der,
                       biy=(fwd == bwd), mov=mov, sane=sane, borde=borde, d1=d1, d0=d0, dir_ok=dir_ok, nT=nT, nT_used=nT_used,
                       free2=nT_free2 / max(nT_used, 1), cond1=(mu1h / mu1 if mu1 > 0 else np.nan), cond0=(mu0h / mu0 if mu0 > 0 else np.nan))
        if verbose:
            linea = (f"   {nombre} J0={J0} sl=(q={q},pa={pa},pb={pb}) |A1|={len(A1)} |A0|={len(A0)} d1={d1} d0={d0} r={r} | "
                     f"(D1) mov={mov} sanos={sane} | (D2) izq={izq} der={der} biyeccion={'SI' if fwd == bwd else 'NO'} | (D3) y en J0∪{{a,b}} matchean={borde} | "
                     f"(D4) DIR {'OK' if dir_ok else 'FALLA'} ({S_dir1} vs {d1*len(A1)}; {S_dir0} vs {(r-d0)*len(A0)}) | "
                     f"(D5) exacto={exact:.3f} principal(p host)={principal:.3f} principal(p=1/2)={principal_half:.3f} | T usados {nT_used}")
            if w >= 2:
                linea += (f" | (D6) T con ancla2 libre {nT_free2/max(nT_used,1):.2f}  mu(Pi1∩h2=1)/mu(Pi1)={res[sl]['cond1']:.3f}  "
                          f"mu(Pi0∩h2=1)/mu(Pi0)={res[sl]['cond0']:.3f}")
            print(linea)
    return res, tot


def correr_D(m, k, seed, ws=(1, 2), ncel=2, verbose=True):
    A = gnp(m, seed); a, b = 0, 1
    F_all, Q, PA, PB, Dg = enumerar(A, a, b, k)
    cnt = np.bincount(F_all.ravel(), minlength=m)
    orden = [int(v) for v in np.argsort(-cnt) if v not in (a, b)]
    print(f"\n  gnp m={m} k={k} seed={seed}: cores compatibles {len(F_all)}")
    salida = []
    for w in ws:
        celdas = [[orden[0]], [orden[1]]] if w == 1 else [[orden[0], orden[1]], [orden[0], orden[2]]]
        for J0 in celdas[:ncel]:
            res, tot = gate_D(A, k, a, b, J0, F_all, Q, PA, PB, Dg, f"m={m}", verbose)
            print(f"   -> J0={J0}: movimientos {tot['mov']} sanos {tot['sane']} ({'100 %' if tot['mov']==tot['sane'] else 'FALLA'}) | "
                  f"borde y en J0∪{{a,b}} {tot['borde']} | rebanadas con d1/d0 NO constante: {tot['d1_var']} | DIR fallas: {tot['dir_fail']} | "
                  f"biyeccion en todas: {all(r['biy'] for r in res.values())}")
            salida.append((m, seed, tuple(J0), res))
    return salida


if __name__ == "__main__" and "--D" in sys.argv:
    print("\n=== (D) §3bis: anclas con flip compensado ===")
    todo = []
    for (m, k, seed) in ((40, 5, 3), (48, 5, 5), (48, 5, 6), (48, 5, 7)):
        todo += correr_D(m, k, seed, ws=(1, 2), ncel=2, verbose=True)
    print("\n  (D5) resumen w=1, m=48: por rebanada sl -> exacto por (host, celda) vs principal(p host)")
    porsl = {}
    for m, seed, J0, res in todo:
        if m != 48 or len(J0) != 1:
            continue
        for sl, r in res.items():
            if r["A1"] >= 30 and r["A0"] >= 30:
                porsl.setdefault(sl, []).append((seed, J0, r["exact"], r["principal"], r["principal_half"]))
    for sl in sorted(porsl):
        L = porsl[sl]
        ex = np.array([x[2] for x in L]); pr = np.array([x[3] for x in L]); ph = np.array([x[4] for x in L])
        print(f"     sl={sl}: n={len(L)} exacto med {np.median(ex):.3f} [min {ex.min():.3f} max {ex.max():.3f}] | principal med {np.median(pr):.3f} "
              f"[min {pr.min():.3f} max {pr.max():.3f}] | |exacto/principal-1| med {np.median(np.abs(ex/pr-1)):.3f} max {np.max(np.abs(ex/pr-1)):.3f} | "
              f"|exacto/principal(1/2)-1| med {np.median(np.abs(ex/ph-1)):.3f}")
