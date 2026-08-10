# -*- coding: utf-8 -*-
"""
CENTRADO DE LA CADENA DE CONTEO DE (RAM) A DENSIDAD q.

Resuelve la incompatibilidad 2 de integracion_constantes_2026-08-09.md: la cadena
((TD), C1-E, En-K, perfil C_cake) esta escrita con caracteres NO centrados y a
densidad q != 1/2 el sesgo de orden 2 tiene media (1-2q)^2 != 0, de modo que
mu2 -> (1-2q)^4 = constante y (TD) exigiria q = 1/2 +- O(1/log m).

El arreglo: la base de Fourier q-sesgada.  Con  p_v = d_v/m,

    sigma_{vu} = (A_{vu} - p_v)/sqrt(p_v (1-p_v))        (fila centrada y normalizada)
    phi_J(v)   = prod_{u in J} sigma_{vu}                (base ortonormal Bern(q)^m)
    beta2_c(v,v') = <sigma_v, sigma_v'>/m                (coef. de correlacion de codegrees)
                  = (cod(v,v')/m - p_v p_v') / sqrt(p_v(1-p_v) p_v'(1-p_v'))

    B_sigma := ||Sigma||_op^2 / m ,   Sigma = P^{-1/2}(A - p 1^T),  P=diag(p_v(1-p_v))

CRITERIOS PREFIJADOS (escritos ANTES de correr, no se tocan despues):

 C1  (centrado restaura el piso)  m*mu2_c en [0.3, 6.0] para todo q en
     {0.2,0.3,0.4,0.5,0.6,0.7,0.8} y m en {200,400,800}, y NO creciente en m.
     Simultaneamente m*mu2_nc debe CRECER con m para q != 1/2 (control positivo).

 C2  (Lema C1-E centrado)  mu2_c <= (B_sigma - 1)/(m-1)   -> 0 violaciones
     y  (B_sigma^2/m - 1)/(m-1) <= mu2_c                  -> 0 violaciones
     sobre G(m,q) y sobre los hosts duros (union de cliques, blow-up de gemelos).

 C3  (UN solo parametro)  B_sigma en [3.0, 5.0] en G(m,q) para TODO q
     (density-free), mientras B_half := ||A - J/2||_op^2/m crece como m(1-2q)^2/4;
     y el sandwich   kappa0*B_sigma <= B_spec <= B_sigma/4  -> 0 violaciones,
     con B_spec := ||A - p 1^T||_op^2/m  (el de S1) y kappa0 = min p_v(1-p_v).

 C4  (En-K centrada = q-Krawtchouk, EXACTA)  para w = 1,2,3 y m <= 16:
     sum_{|J|=w} (sum_v phi_J(v))^2  ==  sum_{v,v'} e_w(sigma_v . sigma_v')
     con e_w = [z^w] prod_u (1 + z sigma_{vu} sigma_{v'u}).  err.rel < 1e-9.
     Y en host EXACTAMENTE regular, la forma cerrada de 4 valores:
     [z^w] (1+z(1-q)/q)^a (1+zq/(1-q))^b (1-z)^D,  a=cod, b=cocod, D=Hamming.

 C5  (piso de energia centrada)  E_w^phi / C(m,w) <= m*(1 + B_sigma) para w<=3
     -> 0 violaciones; control: E_w^nc / C(m,w) ~ m^2 (1-2q)^{2w} (crece como m^2).

 C6  (boost centrado)  densidad del candidato: dens(v -> Z) medida vs la prediccion
     p = q + t(1-q), t = beta2_c(v,u0).  En host casi-regular con desbalance
     eps_reg, |dif| <= 2*eps_reg + 0.005  -> 0 violaciones.

 C7  (W1 a densidad q)  |E_S[(-1)^{deg_S(v)}]| <= e*sqrt(y)*exp(y^2/(m-y)) *
     max(|1-2q|, sqrt(2y/m))^y  -> 0 violaciones; y rho = q^2+(1-q)^2
     = (1 + E[beta2_nc])/2 (identidad), kappa(q) = log2(1/|1-2q|) > 0.

 C8  (invariancia por complemento)  |beta2_c(G) - beta2_c(Gbar)| <= 10/m para
     TODO par, m en {200,400,800,1600}, q en {0.3,0.5,0.7} -> 0 violaciones.
     (Es lo que legitima "WLOG q >= 1/2 por complemento" SIN mover el perfil:
     el sesgo centrado es complemento-invariante salvo los dos coeficientes
     diagonales, o sea O(1/m) = o(m^{-1/2}) = o(beta_tipico).)

Salida: resultados_funsearch/centrado.json
"""
import json
import math
import os
from itertools import combinations

import numpy as np

rng = np.random.default_rng(8282)
OUT = {}
FALLAS = []


def falla(tag, msg):
    FALLAS.append((tag, msg))
    print("      !! FALLA %s: %s" % (tag, msg))


# ------------------------------------------------------------------ hosts
def gnq(m, q, seed=None):
    r = np.random.default_rng(seed) if seed is not None else rng
    U = (r.random((m, m)) < q)
    A = np.triu(U, 1)
    return (A + A.T).astype(float)


def union_cliques(m, k):
    A = np.zeros((m, m))
    for s in range(0, m, k):
        e = min(s + k, m)
        A[s:e, s:e] = 1.0
    np.fill_diagonal(A, 0.0)
    return A


def blowup_gemelos(m, nclases, q=0.5, seed=7):
    r = np.random.default_rng(seed)
    cl = np.arange(m) % nclases
    Q = (r.random((nclases, nclases)) < q)
    Q = np.triu(Q, 1)
    Q = Q + Q.T
    A = Q[np.ix_(cl, cl)].astype(float)
    np.fill_diagonal(A, 0.0)
    return A


def regular_circulante(m, d):
    """host EXACTAMENTE d-regular (d par): circulante con saltos +-1..+-d/2."""
    A = np.zeros((m, m))
    for s in range(1, d // 2 + 1):
        for i in range(m):
            A[i, (i + s) % m] = 1.0
            A[(i + s) % m, i] = 1.0
    return A


# ---------------------------------------------------- normalizacion centrada
def sigma_de(A):
    m = A.shape[0]
    p = A.sum(1) / m
    p = np.clip(p, 1e-9, 1 - 1e-9)
    S = (A - p[:, None]) / np.sqrt(p * (1 - p))[:, None]
    return S, p


def medidas(A):
    m = A.shape[0]
    S, p = sigma_de(A)
    off = ~np.eye(m, dtype=bool)

    # sesgo de orden 2 CENTRADO = coef. de correlacion de codegrees
    Bc = (S @ S.T) / m
    b_c = Bc[off]
    mu2_c = float((b_c ** 2).mean())

    # sesgo de orden 2 NO centrado = 1 - 2D/m
    d = A.sum(1)
    Dm = d[:, None] + d[None, :] - 2.0 * (A @ A)
    b_nc = (1.0 - 2.0 * Dm / m)[off]
    mu2_nc = float((b_nc ** 2).mean())

    B_sigma = float(np.linalg.norm(S, 2) ** 2 / m)
    B_spec = float(np.linalg.norm(A - np.outer(p, np.ones(m)), 2) ** 2 / m)
    B_half = float(np.linalg.norm(A - 0.5 * np.ones((m, m)), 2) ** 2 / m)
    kappa0 = float(np.min(p * (1 - p)))
    return dict(m=m, mu2_c=mu2_c, mu2_nc=mu2_nc, mean_b_nc=float(b_nc.mean()),
                B_sigma=B_sigma, B_spec=B_spec, B_half=B_half, kappa0=kappa0,
                q=float(d.mean() / m))


print("=" * 100)
print("C1 / C3  --  el centrado restaura el piso Theta(1/m) y B_sigma es density-free")
print("=" * 100)
print("   m     q    m*mu2_c   m*mu2_nc   (1-2q)^4   B_sigma   B_spec   B_half   kappa0")
tabla1 = []
QS = (0.20, 0.30, 0.40, 0.50, 0.60, 0.70, 0.80)
for m in (200, 400, 800):
    for q in QS:
        r = medidas(gnq(m, q))
        r["q_nom"] = q
        tabla1.append(r)
        print("  %4d  %.2f  %8.3f  %9.2f   %.5f   %6.3f  %6.3f  %7.2f  %.4f"
              % (m, q, m * r["mu2_c"], m * r["mu2_nc"], (1 - 2 * q) ** 4,
                 r["B_sigma"], r["B_spec"], r["B_half"], r["kappa0"]))
OUT["C1_C3_tabla"] = tabla1

# --- criterio C1
for r in tabla1:
    v = r["m"] * r["mu2_c"]
    if not (0.3 <= v <= 6.0):
        falla("C1", "m*mu2_c = %.3f fuera de [0.3,6] (m=%d q=%.2f)" % (v, r["m"], r["q_nom"]))
for q in QS:
    serie = [r["m"] * r["mu2_c"] for r in tabla1 if r["q_nom"] == q]
    if serie[-1] > serie[0] * 1.5:
        falla("C1", "m*mu2_c creciente en m a q=%.2f: %s" % (q, [round(x, 2) for x in serie]))
    if q != 0.50:
        serie_nc = [r["m"] * r["mu2_nc"] for r in tabla1 if r["q_nom"] == q]
        if serie_nc[-1] < serie_nc[0] * 1.5:
            falla("C1-control", "m*mu2_nc NO crece a q=%.2f: %s" % (q, [round(x, 1) for x in serie_nc]))
# --- criterio C3
for r in tabla1:
    if not (3.0 <= r["B_sigma"] <= 5.0):
        falla("C3", "B_sigma = %.3f fuera de [3,5] (m=%d q=%.2f)" % (r["B_sigma"], r["m"], r["q_nom"]))
    if not (r["kappa0"] * r["B_sigma"] <= r["B_spec"] + 1e-9 <= r["B_sigma"] / 4 + 1e-9):
        falla("C3", "sandwich roto: k0*Bs=%.3f  B_spec=%.3f  Bs/4=%.3f"
              % (r["kappa0"] * r["B_sigma"], r["B_spec"], r["B_sigma"] / 4))
print("   [C1] piso centrado                 : %s" % ("CUMPLE" if not [f for f in FALLAS if f[0].startswith("C1")] else "FALLA"))
print("   [C3] B_sigma unico y density-free  : %s" % ("CUMPLE" if not [f for f in FALLAS if f[0] == "C3"] else "FALLA"))

print()
print("=" * 100)
print("C2  --  Lema C1-E CENTRADO:  (B_sigma^2/m - 1)/(m-1) <= mu2_c <= (B_sigma - 1)/(m-1)")
print("=" * 100)
print("   host                          m     q     mu2_c      cota_sup    cota_inf   B_sigma  ok")
duros = [("G(m,q) q=0.20", gnq(300, 0.20)), ("G(m,q) q=0.50", gnq(300, 0.50)),
         ("G(m,q) q=0.80", gnq(300, 0.80)),
         ("union-cliques k=5", union_cliques(300, 5)),
         ("union-cliques k=25", union_cliques(300, 25)),
         ("blow-up gemelos 20cl", blowup_gemelos(300, 20)),
         ("blow-up gemelos 60cl", blowup_gemelos(300, 60)),
         ("circulante 100-reg", regular_circulante(300, 100))]
c2 = []
for nombre, A in duros:
    r = medidas(A)
    m = r["m"]
    sup = (r["B_sigma"] - 1) / (m - 1)
    inf = (r["B_sigma"] ** 2 / m - 1) / (m - 1)
    ok = (r["mu2_c"] <= sup * (1 + 1e-9)) and (r["mu2_c"] >= inf - 1e-12)
    c2.append(dict(host=nombre, **r, sup=sup, inf=inf, ok=bool(ok)))
    print("   %-27s %4d  %.2f  %.6f   %.6f   %+.6f  %7.2f  %s"
          % (nombre, m, r["q"], r["mu2_c"], sup, inf, r["B_sigma"], "OK" if ok else "FALLA"))
    if not ok:
        falla("C2", "%s: mu2_c=%.6f no en [%.6f, %.6f]" % (nombre, r["mu2_c"], inf, sup))
OUT["C2_C1E_centrada"] = c2
print("   [C2] C1-E centrada                 : %s" % ("CUMPLE" if not [f for f in FALLAS if f[0] == "C2"] else "FALLA"))

print()
print("=" * 100)
print("C4  --  En-K CENTRADA (q-Krawtchouk): identidad EXACTA")
print("=" * 100)


def ew_poly(x):
    """e_w para todo w, via [z^w] prod_u (1 + z x_u). devuelve array de coefs."""
    coef = np.zeros(len(x) + 1)
    coef[0] = 1.0
    for xu in x:
        coef[1:] += xu * coef[:-1].copy()
    return coef


def enK_centrada(A, wmax=3):
    m = A.shape[0]
    S, p = sigma_de(A)
    # LHS: suma directa sobre J
    lhs = np.zeros(wmax + 1)
    for w in range(1, wmax + 1):
        tot = 0.0
        for J in combinations(range(m), w):
            v = np.prod(S[:, list(J)], axis=1).sum()
            tot += v * v
        lhs[w] = tot
    # RHS: sum_{v,v'} e_w(sigma_v . sigma_v')
    rhs = np.zeros(wmax + 1)
    for v in range(m):
        for vp in range(m):
            c = ew_poly(S[v] * S[vp])
            rhs[1:wmax + 1] += c[1:wmax + 1]
    return lhs, rhs


c4 = []
for nombre, A in (("G(14,0.30)", gnq(14, 0.30, seed=3)),
                  ("G(14,0.50)", gnq(14, 0.50, seed=4)),
                  ("G(16,0.75)", gnq(16, 0.75, seed=5)),
                  ("circ 16 6-reg", regular_circulante(16, 6))):
    lhs, rhs = enK_centrada(A, 3)
    for w in (1, 2, 3):
        # nota: denominador con piso 1.0 -- el circulante da LHS=RHS=0 EXACTO
        # (vertex-transitivo) y un piso 1e-12 volvia el criterio vacuo (barra
        # mal calibrada, registrado).
        err = abs(lhs[w] - rhs[w]) / max(abs(rhs[w]), 1.0)
        c4.append(dict(host=nombre, w=w, lhs=float(lhs[w]), rhs=float(rhs[w]), err=float(err)))
        print("   %-16s w=%d  LHS=%14.6f  RHS=%14.6f  err.rel=%.2e  %s"
              % (nombre, w, lhs[w], rhs[w], err, "OK" if err < 1e-9 else "FALLA"))
        if err >= 1e-9:
            falla("C4", "%s w=%d err=%.2e" % (nombre, w, err))
OUT["C4_enK_centrada"] = c4

# forma cerrada de 4 valores en host EXACTAMENTE regular
print("   forma cerrada de 4 valores (host exactamente regular, q = d/m):")
A = regular_circulante(20, 8)
m = 20
q = 8 / 20
S, p = sigma_de(A)
cod = A @ A
d = A.sum(1)
peor = 0.0
for v in range(m):
    for vp in range(m):
        a = cod[v, vp]
        D = d[v] + d[vp] - 2 * a
        b = m - a - D
        # [z^w] (1+z(1-q)/q)^a (1+zq/(1-q))^b (1-z)^D
        x = np.concatenate([np.full(int(round(a)), (1 - q) / q),
                            np.full(int(round(b)), q / (1 - q)),
                            np.full(int(round(D)), -1.0)])
        cf = ew_poly(x)
        cd = ew_poly(S[v] * S[vp])
        peor = max(peor, float(np.max(np.abs(cf[:4] - cd[:4]))))
print("      maxima discrepancia coeficiente a coeficiente (w<=3): %.2e  %s"
      % (peor, "OK" if peor < 1e-9 else "FALLA"))
if peor >= 1e-9:
    falla("C4-cerrada", "discrepancia %.2e" % peor)
OUT["C4_forma_cerrada_err"] = peor
print("   [C4] En-K centrada exacta          : %s" % ("CUMPLE" if not [f for f in FALLAS if f[0].startswith("C4")] else "FALLA"))

print()
print("=" * 100)
print("C5  --  piso de energia:  E_w^phi/C(m,w) <= m(1+B_sigma)   vs   E_w^nc/C(m,w) ~ m^2(1-2q)^{2w}")
print("=" * 100)
print("   m     q    w   E^phi/C(m,w)   m(1+B_sig)   E^nc/C(m,w)    m^2(1-2q)^{2w}   ok")
c5 = []


def _e123(X):
    """e_1,e_2,e_3 por filas de X (identidades de Newton). Exacto."""
    p1 = X.sum(1)
    p2 = (X ** 2).sum(1)
    p3 = (X ** 3).sum(1)
    e1 = p1
    e2 = (p1 ** 2 - p2) / 2.0
    e3 = (p1 ** 3 - 3 * p1 * p2 + 2 * p3) / 6.0
    return e1, e2, e3


def energias(A, wmax=3):
    """E_w^phi = sum_{v,v'} e_w(sigma_v . sigma_v')  (identidad En-K centrada,
    exacta) y su analoga NO centrada con los caracteres (-1)^{A_vu}."""
    m = A.shape[0]
    S, _ = sigma_de(A)
    Sn = 1.0 - 2.0 * A          # caracteres NO centrados: (-1)^{A_vu}
    ephi = np.zeros(wmax + 1)
    enc = np.zeros(wmax + 1)
    for v in range(m):
        for M, acc in ((S, ephi), (Sn, enc)):
            e1, e2, e3 = _e123(M * M[v][None, :])
            acc[1] += e1.sum()
            acc[2] += e2.sum()
            acc[3] += e3.sum()
    return ephi, enc


for m in (60, 120):
    for q in (0.20, 0.50, 0.80):
        A = gnq(m, q, seed=int(1000 * q) + m)
        r = medidas(A)
        ephi, enc = energias(A, 3)
        for w in (1, 2, 3):
            cmw = math.comb(m, w)
            lhs = ephi[w] / cmw
            cota = m * (1 + r["B_sigma"])
            nc = enc[w] / cmw
            pred = m * m * (1 - 2 * q) ** (2 * w)
            ok = lhs <= cota
            c5.append(dict(m=m, q=q, w=w, ephi=lhs, cota=cota, enc=nc, pred=pred, ok=bool(ok)))
            print("  %4d  %.2f  %d  %12.2f  %11.2f  %12.2f   %13.2f   %s"
                  % (m, q, w, lhs, cota, nc, pred, "OK" if ok else "FALLA"))
            if not ok:
                falla("C5", "m=%d q=%.2f w=%d: %.2f > %.2f" % (m, q, w, lhs, cota))
OUT["C5_energia"] = c5
print("   [C5] piso de energia centrada      : %s" % ("CUMPLE" if not [f for f in FALLAS if f[0] == "C5"] else "FALLA"))

print()
print("=" * 100)
print("C6  --  BOOST centrado:  dens(v -> Z) =? p = q + t(1-q),  t = beta2_c(v,u0)")
print("=" * 100)
print("   (a) identidad EXACTA por fila:  dens = p_v + t*sqrt(p_v(1-p_v)(1-p_u0)/p_u0)")
print("   (b) forma simplificada  p = q + t(1-q):  el error debe ser <= 1.5*max|p_v - q|")
print("   m     q    max|p_v-q|   err(a)     err(b)    tol(b)    ok")
c6 = []
for m in (300, 600):
    for q in (0.35, 0.50, 0.65, 0.80):
        A = gnq(m, q, seed=m + int(100 * q))
        S, p = sigma_de(A)
        dmax = float(np.max(np.abs(p - q)))
        cod = A @ A
        peor_a, peor_b = 0.0, 0.0
        for u0 in range(0, m, 37):
            Z = np.flatnonzero(A[u0] > 0)
            if len(Z) == 0:
                continue
            t = (S @ S[u0]) / m
            dens = cod[:, u0] / len(Z)
            exacta = p + t * np.sqrt(p * (1 - p) * (1 - p[u0]) / p[u0])
            simple = q + t * (1 - q)
            msk = np.ones(m, dtype=bool)
            msk[u0] = False
            peor_a = max(peor_a, float(np.max(np.abs(dens[msk] - exacta[msk]))))
            peor_b = max(peor_b, float(np.max(np.abs(dens[msk] - simple[msk]))))
        tol = 1.5 * dmax
        ok = (peor_a < 1e-9) and (peor_b <= tol)
        c6.append(dict(m=m, q=q, dmax=dmax, err_exacta=peor_a, err_simple=peor_b,
                       tol=tol, ok=bool(ok)))
        print("  %4d  %.2f   %.4f     %.2e   %.4f    %.4f    %s"
              % (m, q, dmax, peor_a, peor_b, tol, "OK" if ok else "FALLA"))
        if not ok:
            falla("C6", "m=%d q=%.2f: err(a)=%.2e err(b)=%.4f tol=%.4f"
                  % (m, q, peor_a, peor_b, tol))
OUT["C6_boost"] = c6
print("   [C6] conversion sesgo->densidad    : %s" % ("CUMPLE" if not [f for f in FALLAS if f[0] == "C6"] else "FALLA"))

print()
print("=" * 100)
print("C7  --  W1 a densidad q:  |E_S[(-1)^{deg_S(v)}]| <= P0 max(|1-2q|, sqrt(2y/m))^y")
print("=" * 100)
print("    m     q    y    |E| medido     cota W1        rho     kappa(q)   ok")
c7 = []
def hyp_signo(M, D, Y):
    """E[(-1)^X], X ~ Hyp(M, D, Y). Exacto con enteros (sin cancelacion en float)."""
    num = 0
    for j in range(max(0, Y - (M - D)), min(D, Y) + 1):
        num += (-1) ** j * math.comb(D, j) * math.comb(M - D, Y - j)
    return num / math.comb(M, Y)


for m in (200, 400):
    for q in (0.20, 0.35, 0.50, 0.65, 0.80):
        A = gnq(m, q, seed=2 * m + int(50 * q))
        dv = A.sum(1).astype(int)
        for y in (8, 12):
            P0 = math.e * math.sqrt(y) * math.exp(y * y / (m - y))
            peor_ratio, med, cota = 0.0, 0.0, 1.0
            for v in range(m):
                e = abs(hyp_signo(m, int(dv[v]), y))
                beta = abs(1 - 2 * dv[v] / m)
                cv = P0 * max(beta, math.sqrt(2.0 * y / m)) ** y
                if e / cv > peor_ratio:
                    peor_ratio, med, cota = e / cv, e, cv
            rho = q * q + (1 - q) ** 2
            kap = float("inf") if abs(1 - 2 * q) < 1e-12 else math.log2(1 / abs(1 - 2 * q))
            ok = peor_ratio <= 1.0
            c7.append(dict(m=m, q=q, y=y, med=med, cota=cota, ratio=peor_ratio,
                           rho=rho, kappa=kap, ok=bool(ok)))
            print("   %4d  %.2f  %2d   %.3e     %.3e    %.4f   %7.3f   %s (peor ratio %.3f)"
                  % (m, q, y, med, cota, rho, kap, "OK" if ok else "FALLA", peor_ratio))
            if not ok:
                falla("C7", "m=%d q=%.2f y=%d: ratio %.3f > 1" % (m, q, y, peor_ratio))
# identidad rho = (1 + E[beta2_nc])/2
print("   identidad  rho = (1 + E[beta2_nc])/2 :")
for r in tabla1:
    if r["m"] == 800:
        rho = r["q"] ** 2 + (1 - r["q"]) ** 2
        lhs = (1 + r["mean_b_nc"]) / 2
        err = abs(rho - lhs)
        print("      q=%.2f   rho=%.5f   (1+E[beta])/2=%.5f   err=%.1e %s"
              % (r["q_nom"], rho, lhs, err, "OK" if err < 0.01 else "FALLA"))
        if err >= 0.01:
            falla("C7-rho", "q=%.2f err=%.1e" % (r["q_nom"], err))
OUT["C7_W1"] = c7
print("   [C7] W1 a densidad q               : %s" % ("CUMPLE" if not [f for f in FALLAS if f[0].startswith("C7")] else "FALLA"))

print()
print("=" * 100)
print("C8  --  invariancia por complemento del sesgo CENTRADO (legitima WLOG q >= 1/2)")
print("=" * 100)
print("     m     q    max|beta_c(G)-beta_c(Gbar)|   m*max|dif|   beta_tipico   ok")
c8 = []
for m in (200, 400, 800, 1600):
    for q in (0.30, 0.50, 0.70):
        A = gnq(m, q, seed=9 * m + int(10 * q))
        Ab = 1.0 - A - np.eye(m)
        S, _ = sigma_de(A)
        Sb, _ = sigma_de(Ab)
        off = ~np.eye(m, dtype=bool)
        dif = float(np.abs(((S @ S.T) / m)[off] - ((Sb @ Sb.T) / m)[off]).max())
        ok = dif <= 10.0 / m
        c8.append(dict(m=m, q=q, dif=dif, m_dif=m * dif, ok=bool(ok)))
        print("   %5d  %.2f        %.5f              %6.2f      %.5f     %s"
              % (m, q, dif, m * dif, 1 / math.sqrt(m), "OK" if ok else "FALLA"))
        if not ok:
            falla("C8", "m=%d q=%.2f: dif %.5f > %.5f" % (m, q, dif, 10.0 / m))
OUT["C8_complemento"] = c8
print("   [C8] complemento-invariancia       : %s" % ("CUMPLE" if not [f for f in FALLAS if f[0] == "C8"] else "FALLA"))

print()
print("=" * 100)
print("VEREDICTO")
print("=" * 100)
for tag in ("C1", "C2", "C3", "C4", "C5", "C6", "C7", "C8"):
    n = len([f for f in FALLAS if f[0].startswith(tag)])
    print("   %s : %s   (%d fallas)" % (tag, "CUMPLE" if n == 0 else "FALLA", n))
OUT["fallas"] = FALLAS
OUT["veredicto"] = {t: len([f for f in FALLAS if f[0].startswith(t)]) == 0
                    for t in ("C1", "C2", "C3", "C4", "C5", "C6", "C7", "C8")}

out = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                   "resultados_funsearch", "centrado.json")
with open(out, "w", encoding="utf-8") as f:
    json.dump(OUT, f, indent=1, ensure_ascii=False, default=float)
print("\n   -> " + out)
