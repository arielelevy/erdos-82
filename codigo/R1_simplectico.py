"""
EL TEST DECISIVO de la rama B: el grafo SIMPLECTICO tiene rango F2 minimo. Esta en clase?

POR QUE DECIDE
--------------
(RANK-R) pregunta si la hipotesis C-Ramsey fuerza rank_F2(A) - log2(m) -> infinito.
Si NO lo fuerza -- o sea si el minimo twin-free log2(m) + O(1) es alcanzable en clase --
entonces el conteo de (LOW-W) a nivel j es C(m,j)/2^{log2 m} = Theta(m^{j-1}), que a j=3 es
Theta(m^2) y REFUTA (LOW-W) ya en j=3, tirando el marco entero.

El teorema de arXiv:2206.11625 dice que a m = 2^n con n PAR el rango F2 minimo de un grafo
twin-free es exactamente n, y su construccion canonica es la forma SIMPLECTICA:

    vertices = F2^n,   u ~ v  <=>  B(u,v) = 1,   B(u,v) = sum_i (u_{2i-1} v_{2i} + u_{2i} v_{2i-1})

B es alternante (B(v,v) = 2 u1 u2 = 0 sobre F2) => diagonal nula, grafo simple. Y v -> B(.,v)
es lineal e inyectiva (B no degenerada) => rank_F2(A) = n EXACTO, el minimo posible.

Asi que el objeto es explicito y clasico, y la unica pregunta es su hom.

CRITERIOS, FIJADOS ANTES DE CORRER
  (S-1) rank_F2(A) tiene que dar EXACTAMENTE n. Si no, la construccion esta mal.
  (S-2) twin-free: #filas distintas = m. (v -> B(.,v) inyectiva.)
  (S-3) el conteo a j=3 tiene que dar C(m,3)/2^n. Es el control de la ley.
  (S-4) hom = max(omega, alpha) contra el cap 2,5 log2(m). ⚠⚠ Y el veredicto NO es puntual:
        alpha(simplectico) = 2^{n/2} = sqrt(m) EXACTO (el subespacio totalmente isotropico
        maximo), o sea POLINOMIAL contra un cap LOGARITMICO. Asi que "en clase a este m" no
        se extiende, y hay que reportar DONDE cruza:
        - hom <= cap a este m, pero sqrt(m) > 2,5 log2 m desde n = 10  ==>  la familia esta
          en clase SOLO para m <= 256, y NO refuta (LOW-W) asintoticamente. Lo que muestra
          es que por debajo del cruce rango-minimo y C-Ramsey son COMPATIBLES.
        - hom > cap  ==>  el extremal de rango minimo no sirve, y (RANK-R) queda abierta con
          evidencia a favor de que la clase SI obstruye.
        (La primera version de este script daba el veredicto puntual y por lo tanto MAL:
         era la trampa del m chico, la mas repetida del repo.)
  ⚠ omega/alpha por CP-SAT. Un timeout da COTA INFERIOR, que es la direccion que REFUTA
    "hom <= cap" -- asi que un piso por arriba del cap ya decide (regla del repo).

USO
    python R1_simplectico.py            # n = 6, 8, 10  (m = 64, 256, 1024)
    python R1_simplectico.py --ns 8
"""

import argparse
import math

import numpy as np


def simplectico(n):
    """A_{uv} = B(u,v) sobre F2^n, B la forma simplectica estandar. n tiene que ser par."""
    assert n % 2 == 0, "la forma simplectica pide n par"
    m = 1 << n
    idx = np.arange(m, dtype=np.uint32)
    # bits: bit 2i y bit 2i+1 son un par hiperbolico
    bits = ((idx[:, None] >> np.arange(n)[None, :]) & 1).astype(np.uint8)  # m x n
    A = np.zeros((m, m), dtype=np.uint8)
    for i in range(0, n, 2):
        # u_{i} v_{i+1} + u_{i+1} v_{i}
        A ^= (np.outer(bits[:, i], bits[:, i + 1]) ^ np.outer(bits[:, i + 1], bits[:, i]))
    np.fill_diagonal(A, 0)
    return A


def rank_f2(M):
    M = M.copy().astype(np.uint8)
    m, n = M.shape
    r = 0
    for c in range(n):
        piv = None
        for i in range(r, m):
            if M[i, c]:
                piv = i
                break
        if piv is None:
            continue
        M[[r, piv]] = M[[piv, r]]
        rows = np.nonzero(M[r + 1:, c])[0] + r + 1
        if rows.size:
            M[rows] ^= M[r]
        r += 1
        if r == m:
            break
    return r


def conteo_j3_cero(A):
    m = A.shape[0]
    X = np.where(A == 1, -1.0, 1.0).astype(np.float32)
    np.fill_diagonal(X, 1.0)
    c = 0
    for i in range(m - 2):
        B = (X[i + 1:] * X[i]) @ X[i + 1:].T
        iu = np.triu_indices(B.shape[0], k=1)
        if iu[0].size:
            c += int(np.count_nonzero(B[iu] >= m - 1e-3))
    return c


def hom_cpsat(A, limite_s):
    """omega y alpha por CP-SAT, con verificacion a mano del conjunto (como certificar_hom)."""
    from ortools.sat.python import cp_model
    m = A.shape[0]
    out = {}
    for clique in (True, False):
        mod = cp_model.CpModel()
        x = [mod.NewBoolVar(f"x{i}") for i in range(m)]
        for i in range(m):
            for j in range(i + 1, m):
                if bool(A[i, j]) != clique:
                    mod.Add(x[i] + x[j] <= 1)
        mod.Maximize(sum(x))
        sol = cp_model.CpSolver()
        sol.parameters.max_time_in_seconds = limite_s
        sol.parameters.num_search_workers = 8
        est = sol.Solve(mod)
        S = [i for i in range(m) if sol.Value(x[i])] if est in (
            cp_model.OPTIMAL, cp_model.FEASIBLE) else []
        for a in range(len(S)):
            for b in range(a + 1, len(S)):
                assert bool(A[S[a], S[b]]) == clique, "el solver devolvio conjunto INVALIDO"
        out['omega' if clique else 'alpha'] = (
            len(S), "OPTIMO" if est == cp_model.OPTIMAL else "PISO(timeout)")
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--ns", type=int, nargs="+", default=[6, 8])
    ap.add_argument("--limite", type=float, default=120.0)
    a = ap.parse_args()

    print("EL GRAFO SIMPLECTICO: rango F2 minimo. Esta en clase?")
    print("=" * 92)
    for n in a.ns:
        m = 1 << n
        A = simplectico(n)
        r = rank_f2(A)
        D = len(set(map(bytes, A)))
        cap = 2.5 * n
        print(f"\n--- n = {n},  m = 2^{n} = {m},  cap C-Ramsey = 2,5 log2 m = {cap:.1f} ---")
        print(f"[S-1] rank_F2(A) = {r}   (esperado {n}) -> "
              f"{'OK: es el MINIMO twin-free' if r == n else 'FALLA: construccion mal'}")
        print(f"[S-2] filas distintas = {D} / {m} -> {'twin-free OK' if D == m else 'HAY GEMELOS'}")
        if m <= 256:
            c3 = conteo_j3_cero(A)
            pred = math.comb(m, 3) / 2 ** r
            print(f"[S-3] conteo j=3 (peso 0) = {c3}   ley C(m,3)/2^r = {pred:.0f}   "
                  f"razon {c3/pred if pred else float('nan'):.3f}")
            print(f"      = {c3/m:.1f} m = {c3/m**2:.4f} m^2")
        h = hom_cpsat(A, a.limite)
        w, ew = h['omega']
        al, ea = h['alpha']
        hom = max(w, al)
        print(f"[S-4] omega = {w} ({ew})   alpha = {al} ({ea})   hom = {hom}  vs cap {cap:.1f}")
        # ⚠⚠ EL VEREDICTO PUNTUAL NO ALCANZA, y la primera version de este script lo
        #    daba mal. alpha(simplectico) = 2^{n/2} = sqrt(m) EXACTO (subespacio totalmente
        #    isotropico maximo), o sea POLINOMIAL, contra un cap LOGARITMICO 2,5n.
        #    sqrt(m) <= 2,5 log2 m solo hasta n = 8; en n = 10 ya cruza (32 > 25).
        #    ==> "en clase a m = 256" NO se extiende, y leerlo como refutacion de (LOW-W)
        #        seria la trampa del m chico, la mas repetida del repo.
        al_teo = 2 ** (n // 2)
        n_cruce = next(k for k in range(2, 64, 2) if 2 ** (k // 2) > 2.5 * k)
        print(f"      alpha teorico = 2^(n/2) = sqrt(m) = {al_teo}  (medido {al})")
        if hom <= cap:
            print(f"      ==> en clase A ESTE m. ⚠ pero alpha = sqrt(m) crece POLINOMIAL y el")
            print(f"          cap crece LOG: la familia SALE de la clase en n = {n_cruce} "
                  f"(m = {1 << n_cruce}).")
            print("          ==> NO refuta (LOW-W) asintoticamente. Lo que SI muestra es que")
            print("              por debajo del cruce rango-minimo y C-Ramsey son compatibles,")
            print("              o sea que TODOS los datos de j=3 del repo (m <= 256) viven en")
            print("              el regimen que no puede distinguir los dos modelos.")
        else:
            print("      ==> FUERA de clase. El extremal de rango minimo no sirve;")
            print("          evidencia A FAVOR de que la clase SI obstruye el rango minimo.")


if __name__ == "__main__":
    main()
