# E2_certifica_mezcla.py — certificado INDEPENDIENTE (sin DP, sin E2_lib.jl) de una unión disjunta
#   H = ⊔ q_i × C_i   (argumentos: "q*cotree" ...)
# Para cada componente C_i (orden ≤ ~18): construye la adyacencia, verifica P4-libre, y por fuerza
# bruta sobre los 2^n subconjuntos calcula g_i(a) = max{|S| : grados de C_i[S] en [a, a+D]} para
# todo a.  Como los grados en una unión disjunta son internos a cada componente,
#   h_D(H) = max_a Σ_i q_i g_i(a)      (S vacío en una componente está permitido: g_i(a) ≥ 0).
# Imprime m, δ, Δ, s, D = ⌊s/2⌋, h, h/m en fracción exacta, y lo compara con ⌈3m/5⌉.
import sys, itertools, math
from fractions import Fraction
import numpy as np
from E2_certifica import parse, build, has_p4

def gtable(A, D):
    n = len(A); A = np.array(A, dtype=np.int16)
    N = 1 << n
    idx = np.arange(N, dtype=np.int64)
    bits = ((idx[:, None] >> np.arange(n)) & 1).astype(np.int16)
    size = bits.sum(1)
    deg = bits @ A
    dmax = np.where(bits == 1, deg, -10**4).max(1)
    dmin = np.where(bits == 1, deg, 10**4).min(1)
    g = {}
    for a in range(0, n):
        ok = (dmin >= a) & (dmax <= a + D)
        ok[0] = False
        g[a] = int(size[ok].max()) if ok.any() else 0
    return g

comps = []
for arg in sys.argv[1:]:
    q, t = arg.split("*"); comps.append((int(q), t))
info = []
dmin = 10**9; dmax = -1; m = 0
for q, t in comps:
    A = build(parse(t)); n = len(A)
    degs = [sum(r) for r in A]
    assert not has_p4(A), "P4 inducido"
    dmin = min(dmin, min(degs)); dmax = max(dmax, max(degs)); m += q * n
    info.append((q, t, A, n, sorted(set(degs))))
s = dmax - dmin; D = s // 2
tot = {}
for q, t, A, n, ds in info:
    g = gtable(A, D)
    print(f"  {q} × {t}  n={n} grados={ds}  g(a), a=0..: {[g[a] for a in range(0, dmax + 1) if a in g]}")
    for a in range(0, dmax + 1):
        tot[a] = tot.get(a, 0) + q * g.get(a, 0)
h = max(tot.values())
print(f"m={m} δ={dmin} Δ={dmax} s={s} D={D}  totales por a: {tot}")
print(f"h={h}  h/m={Fraction(h, m)} = {h/m:.6f}  techo(3m/5)={math.ceil(3*m/5)}  {'VIOLA E3f' if s >= 2 and h < math.ceil(3*m/5) else 'no viola'}")
