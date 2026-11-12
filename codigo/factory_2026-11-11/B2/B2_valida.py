# Control cruzado: lee la salida de B2_valida.jl y recomputa rho*, chi con HiGHS (enumeracion de soportes).
import sys, numpy as np
import B2_core as C
mx = 0.0; n = 0
for line in open(sys.argv[1]):
    p = line.strip().split(";")
    if len(p) != 6: continue
    K = int(p[0]); w = np.array([float(t) for t in p[1].split(",")]); Q = np.array([float(t) for t in p[2].split(",")]).reshape(K, K)
    r, c1, c2 = float(p[3]), float(p[4]), float(p[5])
    e = max(abs(r - C.rho_enum(w, Q)), abs(c1 - C.chi_enum(w, Q, 0.45)), abs(c2 - C.chi_enum(w, Q, 0.30)))
    mx = max(mx, e); n += 1
    if e > 1e-7: print("DIFERENCIA", K, e, line[:200])
print(f"instancias={n}  max|julia - highs|={mx:.2e}")
