# Frente B2. Verificacion EXACTA (aritmetica racional, simplex de Bland con Fraction) de testigos escalonados.
#   rho*(w,Q)  = max_U max{ sum x : 0<=x<=w_U, (Qx)_i-(Qx)_j <= s/2 (i,j en U) }
#   chi_mu     = min_U min{ ventana_U(Qx) : sum x >= mu } / s      (x = w_U - y, origen factible)
# Testigo T4 (orden L1, L2, H1, H2):  w = (2/5, 1/10, 2/5, 1/10),  Q = 1/2 + Qt/3,
#   Qt = [[-3/2, 0, 0, 1], [0, -1, -1, 0], [0, -1, 3/2, 0], [1, 0, 0, 1]].
from fractions import Fraction as F
import itertools, sys

def simplex(A, b, c):
    """max c.x, A x <= b, x >= 0, b >= 0. Exacto, regla de Bland. Devuelve (valor, x)."""
    m, n = len(A), len(c)
    T = [list(A[i]) + [F(int(i == j)) for j in range(m)] + [b[i]] for i in range(m)]
    z = [-ci for ci in c] + [F(0)] * (m + 1)
    B = [n + i for i in range(m)]
    while True:
        j = next((q for q in range(n + m) if z[q] < 0), None)
        if j is None: break
        r = None; br = None
        for i in range(m):
            if T[i][j] > 0:
                ratio = T[i][-1] / T[i][j]
                if br is None or ratio < br or (ratio == br and B[i] < B[r]): br = ratio; r = i
        if r is None: raise RuntimeError("no acotado")
        p = T[r][j]; T[r] = [v / p for v in T[r]]
        for i in range(m):
            if i != r and T[i][j] != 0:
                f = T[i][j]; T[i] = [a - f * bb for a, bb in zip(T[i], T[r])]
        f = z[j]; z = [a - f * bb for a, bb in zip(z, T[r])]
        B[r] = j
    x = [F(0)] * n
    for i in range(m):
        if B[i] < n: x[B[i]] = T[i][-1]
    return z[-1], x

def grados(w, Q): return [sum(Q[i][j] * w[j] for j in range(len(w))) for i in range(len(w))]

def rho_exacto(w, Q, verbose=False):
    K = len(w); d = grados(w, Q); s = max(d) - min(d); best = F(0); tabla = []
    for mask in range(1, 1 << K):
        U = [i for i in range(K) if (mask >> i) & 1]; k = len(U)
        A = [[F(int(a == c)) for c in range(k)] for a in range(k)]; b = [w[i] for i in U]
        for a, bb in itertools.permutations(range(k), 2):
            A.append([Q[U[a]][U[c]] - Q[U[bb]][U[c]] for c in range(k)]); b.append(s / 2)
        v, x = simplex(A, b, [F(1)] * k)
        tabla.append((U, sum(w[i] for i in U), v, x)); best = max(best, v)
    return best, s, tabla

def chi_exacto(w, Q, mu):
    K = len(w); d = grados(w, Q); s = max(d) - min(d); best = None; arg = None
    for mask in range(1, 1 << K):
        U = [i for i in range(K) if (mask >> i) & 1]; k = len(U); wU = sum(w[i] for i in U)
        if wU < mu: continue
        g = [sum(Q[U[a]][U[c]] * w[U[c]] for c in range(k)) for a in range(k)]; om0 = max(g) - min(g)
        if om0 == 0: v = F(0); y = [F(0)] * k
        else:
            A = [[F(int(a == c)) for c in range(k)] + [F(0)] for a in range(k)]; b = [w[i] for i in U]
            A.append([F(1)] * k + [F(0)]); b.append(wU - mu)
            for a, bb in itertools.permutations(range(k), 2):
                A.append([-Q[U[a]][U[c]] + Q[U[bb]][U[c]] for c in range(k)] + [F(1)]); b.append(om0 - (g[a] - g[bb]))
            val, sol = simplex(A, b, [F(0)] * k + [F(1)]); v = om0 - val; y = sol[:k]
        if best is None or v < best: best = v; arg = (U, [w[U[a]] - y[a] for a in range(k)])
    return best / s, arg

def T4():
    Qt = [[F(-3, 2), 0, 0, 1], [0, -1, -1, 0], [0, -1, F(3, 2), 0], [1, 0, 0, 1]]
    Q = [[F(1, 2) + F(v) / 3 for v in row] for row in Qt]
    return [F(2, 5), F(1, 10), F(2, 5), F(1, 10)], Q

if __name__ == "__main__":
    w, Q = T4()
    print("w =", [str(v) for v in w]); print("Q =", [[str(v) for v in row] for row in Q])
    d = grados(w, Q); print("grados =", [str(v) for v in d])
    r, s, tabla = rho_exacto(w, Q)
    print("s =", s, "  rho* =", r)
    for U, m, v, x in tabla: print("  soporte", U, "masa", m, "LP_U(s/2) =", v, " x =", [str(t) for t in x])
    for mu in (F(1, 2), F(49, 100), F(9, 20), F(41, 100), F(2, 5)):
        c, arg = chi_exacto(w, Q, mu); print(f"chi_{mu} = {c} = {float(c):.6f}   soporte {arg[0]}  x = {[str(t) for t in arg[1]]}")
