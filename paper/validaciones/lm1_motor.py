# EL MOTOR de LM1 bajo centrado por pares — el test limpio.
# 2026-08-16. Corrige el test anterior (lm1_centrados.py), que comparaba un lado izquierdo
# por-pares contra un lado derecho por-columna: comparacion mal planteada, no refutacion.
#
# EL MOTOR de la identidad es la anulacion:
#     si u, u' difieren en la coordenada v  =>  1 + z_v(u)*z_v(u') = 0   EXACTO
# Con centrado por columna z_v(u) = (A[u,v]-q_v)/sqrt(q_v(1-q_v)), los dos valores son
# a = (1-q_v)/sqrt(...) y b = -q_v/sqrt(...), y 1 + a*b = 1 - q(1-q)/(q(1-q)) = 0. EXACTO.
# Con centrado por PARES z_v(u) = (A[u,v]-q_uv)/sqrt(q_uv(1-q_uv)), los dos valores usan
# q DISTINTAS => no hay razon para que cancele.
#
# CRITERIO PREFIJADO:
#  (a) por COLUMNA: max |1 + z_v(u) z_v(u')| sobre pares discordantes <= 1e-12  (motor OK)
#  (b) por PARES:   si ese maximo es >> 1e-12, el motor NO funciona y la identidad no puede
#      valer, INDEPENDIENTEMENTE de como se defina el lado derecho.
#  (c) ademas: medir el residuo TIPICO, no solo el maximo (para saber si es un efecto
#      grande o una perturbacion).
import numpy as np

def host(m, seed, eta):
    rng = np.random.default_rng(seed)
    f = 0.5 + eta*(2*np.arange(m)/(m-1) - 1)
    P = np.clip(np.outer(f, f)/f.mean(), 0.02, 0.98)
    A = (rng.random((m, m)) < P).astype(float)
    A = np.triu(A, 1); A = A + A.T
    return A, P

def motor(A, Q, v, npares=4000, seed=0):
    """max y mediana de |1 + z_v(u) z_v(u')| sobre pares u,u' DISCORDANTES en v."""
    m = A.shape[0]
    rng = np.random.default_rng(seed)
    q = np.clip(Q[:, v], 1e-6, 1-1e-6)
    z = (A[:, v] - q)/np.sqrt(q*(1-q))
    ad = np.where(A[:, v] > 0.5)[0]
    no = np.where(A[:, v] <= 0.5)[0]
    if len(ad) == 0 or len(no) == 0: return np.nan, np.nan
    us = rng.choice(ad, size=min(npares, len(ad)*4), replace=True)
    vs = rng.choice(no, size=len(us), replace=True)
    r = np.abs(1.0 + z[us]*z[vs])
    return r.max(), np.median(r)

print("EL MOTOR de LM1: |1 + z_v(u) z_v(u')| sobre pares discordantes\n")
print("   m    eta    COLUMNA (max/mediana)      PARES (max/mediana)")
for m in [256, 512, 1024]:
    for eta in [0.05, 0.15]:
        A, P = host(m, 7, eta)
        Qcol = np.tile(A.mean(axis=0), (m, 1))
        mx_c, md_c = motor(A, Qcol, 3)
        mx_p, md_p = motor(A, P, 3)
        print(f"  {m:4d}  {eta:.2f}    {mx_c:.2e} / {md_c:.2e}     {mx_p:.2e} / {md_p:.2e}")
print()
print("  COLUMNA: si es ~1e-16, el motor es EXACTO y la identidad vale.")
print("  PARES:   si es O(1), el motor NO cancela y ninguna version del lado derecho")
print("           puede salvar la identidad.")
