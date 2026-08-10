# -*- coding: utf-8 -*-
"""
BLOQUE 6 de la integracion de constantes: la dependencia en la DENSIDAD q.

Pregunta (surgida al integrar, nadie la habia chequeado punta a punta):
la cadena de conteo ((TD), C1-E, En-K, perfil C_cake) esta escrita con caracteres
NO centrados (chi_J(v) = (-1)^{deg(v,J)}, beta2 = 1 - 2D(v,v')/m).  El host
post-AKS es casi-REGULAR, no de densidad 1/2; y RES entrega explicitamente un
sub-host con una "traslacion de densidad".  Que le pasa a las constantes?

CRITERIOS PREFIJADOS (antes de correr):
 Q1  mu2(G(m,q)) ~ (1-2q)^4 + O(1/m)  -> constante en m para q != 1/2   [PREDICHO]
 Q2  el presupuesto de (TD) (mu2 = o(y^-4)) se viola para todo q fijo != 1/2 [PREDICHO]
 Q3  B_half := ||A - J/2||^2/m  y  B_p := ||A - p 1^T||^2/m  diferen por
     Theta(m (1-2q)^2)  -> NO son el mismo parametro salvo q = 1/2       [PREDICHO]
 Q4  C1-E (mu2 <= 4 B/m) vale con B_half y FALLA con B_p para q != 1/2   [PREDICHO]
 Q5  centrando (beta_cent = beta2 - (1-2q)^2) el problema desaparece     [PREDICHO]
Si Q1-Q4 se cumplen, la unificacion "un solo B_spec" de molienda_RAM 2 es
valida solo a densidad 1/2, y el hueco es real.
"""
import numpy as np, json, os, math

rng = np.random.default_rng(82)

def host(m, q):
    U = (rng.random((m, m)) < q).astype(np.int8)
    A = np.triu(U, 1)
    A = A + A.T
    return A

def medir(m, q):
    A = host(m, q).astype(float)
    d = A.sum(1)
    # distancias de Hamming entre filas (con diagonal propia incluida como en el proyecto)
    # D(v,v') = # coords donde difieren
    Dm = (d[:, None] + d[None, :] - 2.0 * (A @ A))
    beta = 1.0 - 2.0 * Dm / m
    off = ~np.eye(m, dtype=bool)
    b = beta[off]
    mu2 = float((b ** 2).mean())
    mu2_pred = (1 - 2 * q) ** 4
    # version centrada
    bc = b - b.mean()
    mu2_cent = float((bc ** 2).mean())
    # los dos B_spec
    J = np.ones((m, m))
    B_half = float(np.linalg.norm(A - 0.5 * J, 2) ** 2 / m)
    p = d / m
    B_p = float(np.linalg.norm(A - np.outer(p, np.ones(m)), 2) ** 2 / m)
    return dict(m=m, q=q, mu2=mu2, mu2_pred=mu2_pred, mu2_cent=mu2_cent,
                B_half=B_half, B_p=B_p,
                C1E_half_ok=bool(mu2 <= 4 * B_half / m),
                C1E_p_ok=bool(mu2 <= 4 * B_p / m),
                C1E_p_cent_ok=bool(mu2_cent <= 4 * B_p / m))

print("=" * 100)
print("BLOQUE 6 -- q-dependencia de la cadena de conteo")
print("=" * 100)
print("  m     q     mu2      (1-2q)^4  mu2_cent   B_half    B_p     C1E(half) C1E(p)  C1E(p,cent)")
filas = []
for m in (200, 400):
    for q in (0.20, 0.30, 0.40, 0.50):
        r = medir(m, q)
        filas.append(r)
        print("  %4d %.2f  %.5f   %.5f   %.5f   %8.2f %6.2f   %5s    %5s     %5s"
              % (m, q, r["mu2"], r["mu2_pred"], r["mu2_cent"], r["B_half"], r["B_p"],
                 "OK" if r["C1E_half_ok"] else "FALLA",
                 "OK" if r["C1E_p_ok"] else "FALLA",
                 "OK" if r["C1E_p_cent_ok"] else "FALLA"))

print()
print("  Presupuesto de (TD):  eps_1 ~ mu2^{1/4} ,  y*eps = o(1)  =>  mu2 = o(y^-4)")
print("  q      mu2(asint)   y^-4 a m=2^100  y^-4 a m=2^1000   veredicto")
for q in (0.20, 0.30, 0.40, 0.45, 0.49, 0.50):
    mu = (1 - 2 * q) ** 4
    for L in (100, 1000):
        pass
    y100 = 0.525 * 100
    y1000 = 0.525 * 1000
    v = "VIOLA (TD)" if mu > y1000 ** -4 else "ok"
    print("  %.2f   %.3e    %.3e       %.3e      %s"
          % (q, mu, y100 ** -4.0, y1000 ** -4.0, v))

print()
print("  Q3: cociente B_half / B_p (deberia crecer como Theta(m(1-2q)^2)):")
for r in filas:
    if r["q"] != 0.5:
        print("    m=%d q=%.2f  ->  B_half/B_p = %8.1f   (m(1-2q)^2/4 = %6.1f)"
              % (r["m"], r["q"], r["B_half"] / r["B_p"], r["m"] * (1 - 2 * r["q"]) ** 2 / 4))

out = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                   "resultados_funsearch", "q_dependencia.json")
with open(out, "w", encoding="utf-8") as f:
    json.dump(filas, f, indent=1)
print("\n  -> " + out)
