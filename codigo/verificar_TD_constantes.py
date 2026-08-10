"""
Verificacion de las dos identidades combinatorias de la pasada de constantes de (TD)
(documentos/molienda_TD_constantes_2026-08-09.md).

(1) Doble conteo de la estratificacion (termino (c)):
        Sum_{|J0|=w} #{F en el estrato j : F superset J0}  =  #F_j * C(y-3, w)
    EXACTO para todo estrato j (los factores combinatorios del estrato se cancelan
    identicamente entre numerador y denominador).

(2) Lema En-K' (version anclada de En-K, molienda_RAM §1) — necesaria porque TD-X
    produce caracteres con un ancla fija R = {c} u tau, no la familia completa de
    orden w:
        Sum_{|J0|=w, J0 subset V\\R} S_{J0 u R}^2
          =  Sum_{v,v'} chi_R(v) chi_R(v') K_w( D_{V\\R}(v,v') )
    con K_w el Krawtchouk sobre |V\\R|.  El termino diagonal es m*C(|V\\R|,w) (mismo
    piso que En-K), y el fuera-de-diagonal se acota en modulo por el mismo perfil de
    orden 2 => el bound de C1_energia §2 vale verbatim con mu_w -> E|beta|^w.

(3) rho_w = max/avg de N_w(J0) sobre el estrato (el unico residuo del termino (c)):
    forma cerrada (orden dominante)  rho_w ~ [max(kappa,1)/(x*kappa + 1-x)]^w,
    kappa = ((j-1)/(y-2-j)) * ((1-x)/x).   O(1) en la banda central, exponencial en
    el z-score del estrato.  OJO: la forma cerrada NO es cota superior en el estrato
    central (ahi da 1 y el exacto es 1 + O(w/k)); es el orden dominante en el
    desbalance.  La cota que usa el documento es el maximo exacto, que este script
    tabula.

Ejecutar:  python3.13 verificar_TD_constantes.py
"""
import itertools
import random
from math import comb


def test_doble_conteo(trials=200, seed=7):
    """(1) Identidad de estratificacion, exacta por estrato."""
    rng = random.Random(seed)
    fails, casos = 0, 0
    for _ in range(trials):
        m = rng.randint(8, 12)
        k = rng.randint(2, 4)                 # |F| = y-3
        D = rng.randint(1, m - k - 1)         # |D'|
        Dp = set(range(D))
        V = list(range(m))
        j1 = rng.randint(0, min(k, D))        # |F cap D'| = j-1
        cores = [F for F in itertools.combinations(V, k) if len(set(F) & Dp) == j1]
        if not cores:
            continue
        for w in range(0, k + 1):
            tot = 0
            for J0 in itertools.combinations(V, w):
                s = set(J0)
                tot += sum(1 for F in cores if s <= set(F))
            casos += 1
            if tot != len(cores) * comb(k, w):
                fails += 1
    return fails, casos


def test_enk_anclada(trials=60, seed=11):
    """(2) Lema En-K' con ancla R arbitraria."""
    rng = random.Random(seed)
    fails, casos, peor = 0, 0, 0
    for _ in range(trials):
        m = rng.randint(6, 10)
        A = [[rng.randint(0, 1) for _ in range(m)] for _ in range(m)]
        R = tuple(rng.sample(range(m), rng.randint(0, 2)))
        W = [u for u in range(m) if u not in R]
        M = len(W)

        def chiR(v):
            return (-1) ** (sum(A[v][u] for u in R) % 2)

        def dW(v, vp):
            return sum(1 for u in W if A[v][u] != A[vp][u])

        for w in range(0, min(4, M) + 1):
            lhs = 0
            for J0 in itertools.combinations(W, w):
                Jt = set(J0) | set(R)
                S = sum((-1) ** (sum(A[v][u] for u in Jt) % 2) for v in range(m))
                lhs += S * S

            def Kw(d):
                return sum((-1) ** i * comb(d, i) * comb(M - d, w - i)
                           for i in range(0, w + 1))

            rhs = sum(chiR(v) * chiR(vp) * Kw(dW(v, vp))
                      for v in range(m) for vp in range(m))
            casos += 1
            if lhs != rhs:
                fails += 1
                peor = max(peor, abs(lhs - rhs))
    return fails, casos, peor


def rho_w_exacto(m, D, k, j1, w):
    """(3) max/avg de N_w(J0) sobre J0 de tamano w, dentro del estrato."""
    best, tot, cnt = 0.0, 0.0, 0
    for win in range(0, w + 1):
        wout = w - win
        if win > D or wout > m - D or j1 - win < 0 or k - j1 - wout < 0:
            continue
        N = comb(D - win, j1 - win) * comb(m - D - wout, k - j1 - wout)
        mult = comb(D, win) * comb(m - D, wout)
        best = max(best, N)
        tot += N * mult
        cnt += mult
    return best / (tot / cnt) if cnt and tot else float("nan")


def rho_w_formula(x, k, j1, w):
    if j1 in (0, k) or x in (0, 1):
        return float("nan")
    kappa = (j1 / (k - j1)) * ((1 - x) / x)
    return (max(kappa, 1.0) / (x * kappa + 1 - x)) ** w


if __name__ == "__main__":
    f, n = test_doble_conteo()
    print(f"(1) doble conteo (estratificacion): fallas = {f} / {n} casos")

    f, n, peor = test_enk_anclada()
    print(f"(2) Lema En-K' (anclada):           fallas = {f} / {n} casos, peor dif = {peor}")

    print("\n(3) rho_w exacto vs forma cerrada de orden dominante (m = 4096, k = 10)")
    m, k = 4096, 10
    for x in (0.1, 0.3, 0.5):
        D = int(x * m)
        for off in (0, 1, 2):
            j1 = min(k - 1, max(1, round(x * k) + off))
            ex = [round(rho_w_exacto(m, D, k, j1, w), 3) for w in (1, 2, 3, 5)]
            fo = [round(rho_w_formula(x, k, j1, w), 3) for w in (1, 2, 3, 5)]
            print(f"  x={x} j1={j1} (offset {off}): exacto {ex}   dominante {fo}")
