# Frente B2. Control EXACTO (Fraction) del teorema de extension por anclas: rho*(Ext_a(C)) = 1/2.
# Construye T^(j) = Ext_{a_j}(...Ext_{a_1}(C0)) con C0 = dos mitades, Qt = diag(-1, 1), y calcula rho* y chi_mu exactos.
# Uso: python B2_exacto_anclas.py a1 a2 ...   (racionales p/q)
import sys
from fractions import Fraction as F
from B2_exacto import rho_exacto, chi_exacto, grados
def ext(w, Q, tipo, a):
    K = len(w); phi = (1 + 2 * a) / (1 - 2 * a)
    w2 = [v * (1 - 2 * a) for v in w] + [a, a]; t2 = tipo + [-1, 1]
    Q2 = [[phi * Q[i][j] for j in range(K)] + [F(0) if tipo[i] == -1 else F(-1), F(1) if tipo[i] == -1 else F(0)] for i in range(K)]
    Q2.append([Q2[i][K] for i in range(K)] + [F(-1), F(0)]); Q2.append([Q2[i][K + 1] for i in range(K)] + [F(0), F(1)])
    return w2, Q2, t2
w = [F(1, 2), F(1, 2)]; Q = [[F(-1), F(0)], [F(0), F(1)]]; tipo = [-1, 1]
for a in sys.argv[1:]:
    w, Q, tipo = ext(w, Q, tipo, F(a))
print("anclas", sys.argv[1:], "K =", len(w), "w =", [str(v) for v in w]); print("grados =", [str(v) for v in grados(w, Q)])
print("max|Qt| =", max(abs(v) for r in Q for v in r))
r, s, _ = rho_exacto(w, Q); print("s =", s, " rho* =", r, flush=True)
for mu in (F(1, 2), F(9, 20), F(2, 5), F(7, 20), F(3, 10)):
    c, arg = chi_exacto(w, Q, mu); print(f"chi_{mu} = {c} = {float(c):.6f}  soporte {arg[0]} x = {[str(t) for t in arg[1]]}", flush=True)
