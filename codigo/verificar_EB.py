"""verificar_EB.py -- (EB-Psi): la forma L2 (energia) del Teorema Psi.

CRITERIOS PREFIJADOS (fijados ANTES de correr; escala justificada abajo).

Objeto medido. Core F, |F|=l. Para cada patron pi en {0,1}^l:
    N_pi = #{u fuera de F : traza(u,F) = pi},  M = m-l,
    mu_pi = prod_v q_v^{pi_v}(1-q_v)^{1-pi_v},  q_v = deg(v)/m   (base CENTRADA),
    e(pi) = N_pi/(M mu_pi) - 1,
    eps2(F) = E_mu[e^2] = sum_pi mu_pi e(pi)^2 = sum_{c != 0} beta_c^2  (Parseval).

ESCALA (el piso, calculado antes de medir -- no es una barra ad hoc).
Si las trazas fueran independientes, N_pi ~ Bin(M, mu_pi) y
    E[eps2] = sum_pi M mu_pi(1-mu_pi)/(M^2 mu_pi) = (2^l - 1)/M ,
independiente de q. Ese es el PISO de fluctuacion. Se reporta siempre
    R := eps2 * M / (2^l - 1)     (R ~ 1 = host en el piso).

(E1) HOSTS SANOS EN EL PISO.  G(m,1/2) y G(m,0.52), m=512, l=8, 40 cores:
     criterio  R en [0.5, 2.0].
(E2) UNION-DE-CLIQUES SEPARA.  omega cliques de m/omega:
     criterio  R >= 5 x el de G(m,1/2)   (el contraejemplo de molienda §4
     debe romper la condicion L2, que es donde entra el perfil).
(E3) IDENTIDAD DE PARSEVAL / NIVELES (exacta, 0 tolerancia):
     eps2 == sum_{w>=1} sum_{|c|=w} beta_c^2  con error relativo < 1e-10.
     Es la identidad que licencia la reduccion de (EB-Psi) a la energia
     de Krawtchouk (molienda_RAM §1).
(E4) DESCRIPTIVO, con piso reportado.  P(Phi <= Ky), K=1.5, m=512,
     y = 6,8,10,12, 200k muestras (piso MC = 5e-6), contra la prediccion
     gaussiana P(chi^2_{y-1} <= Ky/sigma^2), sigma^2=(y-1)q(1-q)(m-y)/(m-2).
     criterio  sano: razon en [0.3, 3.0].  Para union-de-cliques NO se fija
     criterio de separacion: a y simulable el margen Ky es tan holgado que
     ambos hosts saturan; se reporta el numero tal cual.
"""
import math, sys
import numpy as np

rng = np.random.default_rng(20260810)


def host_gnp(m, p):
    A = (rng.random((m, m)) < p).astype(np.int8)
    A = np.triu(A, 1)
    return A + A.T


def host_cliques(m, omega):
    k = m // omega
    lab = np.repeat(np.arange(omega), k)
    A = (lab[:, None] == lab[None, :]).astype(np.int8)
    np.fill_diagonal(A, 0)
    return A


def energia(A, l, ncores):
    m = A.shape[0]
    q = A.sum(1) / m
    pats = ((np.arange(1 << l)[:, None] >> np.arange(l)) & 1).astype(np.int8)
    out = []
    for _ in range(ncores):
        F = rng.choice(m, size=l, replace=False)
        rest = np.setdiff1d(np.arange(m), F)
        M = len(rest)
        tr = A[np.ix_(rest, F)]                      # M x l
        idx = tr.dot(1 << np.arange(l))
        N = np.bincount(idx, minlength=1 << l).astype(float)
        qF = q[F]
        mu = np.prod(np.where(pats == 1, qF, 1 - qF), axis=1)
        e = N / (M * mu) - 1.0
        eps2 = float((mu * e * e).sum())
        # base ortonormal sesgada: z_v(pi_v) = (pi_v - q_v)/sqrt(q_v(1-q_v))
        Z = (pats - qF) / np.sqrt(qF * (1 - qF))
        chi = np.ones((1 << l, 1 << l))
        for v in range(l):
            sel = ((np.arange(1 << l) >> v) & 1) == 1
            chi[:, sel] *= Z[:, v][:, None]
        beta = (mu * e) @ chi                        # beta_c
        w = np.array([bin(c).count("1") for c in range(1 << l)])
        eps2_lv = float((beta[w >= 1] ** 2).sum())
        out.append((eps2, eps2_lv, M))
    return out, (1 << l)


def phi(A, S):
    d = A[np.ix_(S, S)].sum(1)
    r = int(round(d.mean()))
    return min(((d - rr) ** 2).sum() for rr in (r - 1, r, r + 1))


def chi2_cdf(k, x):
    a, s, t, n = k / 2.0, 0.0, 1.0 / (k / 2.0), 0
    while n < 2000 and abs(t) > 1e-16 * (abs(s) + 1e-300):
        s += t
        n += 1
        t *= (x / 2.0) / (a + n)
    return s * math.exp(-x / 2 + a * math.log(x / 2) - math.lgamma(a))


def p_blanda(A, y, K, nsamp):
    m = A.shape[0]
    ok = 0
    for _ in range(nsamp):
        S = rng.choice(m, size=y, replace=False)
        if phi(A, S) <= K * y:
            ok += 1
    return ok / nsamp


def main():
    m, l, nc = 512, 8, 40
    hosts = [("G(512,1/2)", host_gnp(m, 0.5)),
             ("G(512,0.52)", host_gnp(m, 0.52)),
             ("cliques w=8", host_cliques(m, 8)),
             ("cliques w=32", host_cliques(m, 32))]
    print("== E1/E2/E3: energia eps2 contra el piso (2^l-1)/M,  l=%d, %d cores ==" % (l, nc))
    R = {}
    maxrel = 0.0
    for nm, A in hosts:
        res, P = energia(A, l, nc)
        rs = [e * Mm / (P - 1) for (e, _, Mm) in res]
        for (e, elv, _) in res:
            maxrel = max(maxrel, abs(e - elv) / max(e, 1e-300))
        R[nm] = float(np.mean(rs))
        print("  %-14s  eps2=%.3e   R = eps2*M/(2^l-1) = %6.2f  [min %.2f max %.2f]"
              % (nm, np.mean([e for e, _, _ in res]), R[nm], min(rs), max(rs)))
    print("  piso teorico R = 1.00 ; (2^l-1)/M = %.4f" % ((P - 1) / (m - l)))
    e1 = all(0.5 <= R[n] <= 2.0 for n in ("G(512,1/2)", "G(512,0.52)"))
    e2 = min(R["cliques w=8"], R["cliques w=32"]) >= 5 * R["G(512,1/2)"]
    e3 = maxrel < 1e-10
    print("  (E1) sanos en [0.5,2.0] : %s" % ("CUMPLE" if e1 else "FALLA"))
    print("  (E2) cliques >= 5x      : %s  (razon %.1fx / %.1fx)"
          % ("CUMPLE" if e2 else "FALLA",
             R["cliques w=8"] / R["G(512,1/2)"], R["cliques w=32"] / R["G(512,1/2)"]))
    print("  (E3) Parseval por niveles exacta : %s  (max err rel %.2e)"
          % ("CUMPLE" if e3 else "FALLA", maxrel))

    print("\n== E4 (descriptivo): P(Phi<=Ky), K=1.5, piso MC = 5.0e-06 ==")
    K, ns = 1.5, 200000
    for nm, A in hosts:
        q = A.sum() / (m * (m - 1.0))
        for y in (6, 8, 10, 12):
            s2 = (y - 1) * q * (1 - q) * (m - y) / (m - 2.0)
            pred = chi2_cdf(y - 1, K * y / s2)
            pm = p_blanda(A, y, K, ns)
            print("  %-14s y=%2d  medido %.4f   pred %.4f   razon %.2f"
                  % (nm, y, pm, pred, pm / max(pred, 1e-12)))


main()
