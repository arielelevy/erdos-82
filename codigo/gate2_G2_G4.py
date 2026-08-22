"""Los dos graves del gate 2 que piden computo: [G-2] el hom MEDIDO y [G-4] la columna de
dos terminos.

[G-2]  rem:certC certifica pertenencia a un cap que resulta ser ~2x el hom VERDADERO del
       host, asi que las filas NO dicen nada sobre la ubicacion de C_0. La causa es que la
       inversion de primer momento 2 log2 m / log2(1/h) ignora el termino de segundo orden
       -2 log_b log_b m, que a h ~ 0,737 (b = 1,356) es enorme.
       ⟹ hay que agregar a la tabla la columna del hom MEDIDO, exacto por CP-SAT.

[G-4]  el parrafo de mediciones compara Sum f_W^3/m^2 contra binom(m,4) eps^12 / m^2, o sea
       SOLO el termino lider -- tirando el 3 eps^4 (1-eps^8)/m que el propio teorema deriva.
       Con el termino completo el acuerdo pasa de «factor 2 de error» a pocos por ciento.
       ⟹ recalcular la columna predicha con los dos terminos.

USO
    python gate2_G2_G4.py
"""

import math

import numpy as np

RNG = np.random.default_rng(82)


def rincon(m, C):
    h = 2.0 ** (-2.0 / C)
    P = np.full((m, m), 1.0 - h)
    mit = m // 2
    P[:mit, mit:] = h
    P[mit:, :mit] = h
    U = RNG.random((m, m))
    A = (U < P).astype(np.int8)
    A = np.triu(A, 1)
    return A + A.T


def maximo(A, clique, limite_s=300.0):
    from ortools.sat.python import cp_model
    m = A.shape[0]
    mod = cp_model.CpModel()
    x = [mod.NewBoolVar(f"x{i}") for i in range(m)]
    for i in range(m):
        for j in range(i + 1, m):
            if bool(A[i, j]) != clique:
                mod.Add(x[i] + x[j] <= 1)
    mod.Maximize(sum(x))
    s = cp_model.CpSolver()
    s.parameters.max_time_in_seconds = limite_s
    s.parameters.num_search_workers = 8
    est = s.Solve(mod)
    S = [i for i in range(m) if s.Value(x[i])]
    for a in range(len(S)):
        for b in range(a + 1, len(S)):
            assert bool(A[S[a], S[b]]) == clique, "conjunto INVALIDO"
    return len(S), ("OPTIMO" if est == cp_model.OPTIMAL else "PISO")


print("[G-2] el hom MEDIDO del rincon, contra el cap que rem:certC usa")
print("=" * 92)
print(f"{'C':>7} {'m':>6} {'cap':>7} {'omega':>12} {'alpha':>12} {'hom':>5} "
      f"{'hom/log2 m':>11} {'holgura':>8}")
for C in (4.546, 6.0, 8.0):
    for m in (128, 256):
        A = rincon(m, C)
        cap = C * math.log2(m)
        w, ew = maximo(A, True)
        al, ea = maximo(A, False)
        h = max(w, al)
        print(f"{C:>7.3f} {m:>6} {cap:>7.2f} {str(w)+' '+ew:>12} {str(al)+' '+ea:>12} "
              f"{h:>5} {h/math.log2(m):>11.2f} {cap/h:>7.2f}x", flush=True)
print("      => si hom/log2 m queda MUY por debajo de C, la fila certifica pertenencia con")
print("         holgura y no ubica C_0. Es un artefacto de tamano finito (el log log).")

print()
print("[G-4] la columna PREDICHA con los dos terminos")
print("=" * 92)
print(f"{'C':>5} {'m':>6} {'eps_0':>7} {'lider':>10} {'dos terminos':>14} "
      f"{'medido':>9} {'error lider':>12} {'error 2 term':>13}")
medido = {(6.0, 256): 8.8, (6.0, 512): 26.3, (6.0, 1024): 89.41,
          (8.0, 256): 35.6, (8.0, 512): 124.4, (8.0, 1024): 463.56}
for C in (6.0, 8.0):
    for m in (256, 512, 1024):
        h = 2.0 ** (-2.0 / C)
        e0 = 2 * h - 1
        lider = math.comb(m, 4) * e0 ** 12 / m ** 2
        dos = math.comb(m, 4) * (e0 ** 12 + 3 * e0 ** 4 * (1 - e0 ** 8) / m) / m ** 2
        med = medido[(C, m)]
        print(f"{C:>5.0f} {m:>6} {e0:>7.4f} {lider:>10.1f} {dos:>14.1f} {med:>9.1f} "
              f"{100*(lider-med)/med:>11.0f}% {100*(dos-med)/med:>12.0f}%")
print("      => el termino 3 eps^4 (1-eps^8)/m domina hasta m ~ eps_0^{-8}, que a")
print(f"         C=6 es {(2*2.0**(-2/6)-1)**-8:.0f} y a C=8 es {(2*2.0**(-2/8)-1)**-8:.0f}.")
