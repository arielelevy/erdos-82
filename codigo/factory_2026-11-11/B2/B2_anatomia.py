# Anatomia de un testigo del adversario: grados, valor LP por soporte, ventana minima por soporte.
# Uso: python B2_anatomia.py archivo.log [indice de linea, por defecto la ultima con Q]
import sys, json, itertools, numpy as np
import B2_core as C
np.set_printoptions(precision=5, suppress=True, linewidth=160)
L = [json.loads(l) for l in open(sys.argv[1]) if l.startswith("{") and '"Q"' in l]
r = L[int(sys.argv[2]) if len(sys.argv) > 2 else -1]
w = np.array(r["w"]); Q = np.array(r["Q"]); K = len(w); s = C.spread(w, Q)
print("w =", w); print("Q =\n", Q); print("d =", Q @ w, " s =", s)
print("rho_enum =", C.rho_enum(w, Q), " rho_milp =", C.rho_milp(w, Q))
for mu in (0.5, 0.49, 0.45, 0.40, 0.30):
    ch, x = C.chi_enum(w, Q, mu, ret_x=True); print(f"chi_{mu} = {ch:.6f}  x/w = {x / w}")
print("soporte : masa : LP_U(s/2) : ventana minima rel. a masa >= 0.45")
for m in range(1, 1 << K):
    U = [i for i in range(K) if (m >> i) & 1]
    v, x = C._lp_rho_U(w, Q, U, s / 2)
    g = Q[np.ix_(U, U)] @ w[U]
    print(U, f"{w[U].sum():.4f}  {v:.6f}  spr(U)/s={(g.max() - g.min()) / s:.4f}", "" if x is None else np.round(x / w[U], 4))
