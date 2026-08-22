"""La identidad palindromica del perfil, verificada exhaustivamente.

AFIRMACION: U induce un d-regular de tamano k en G  <=>  U induce un (k-1-d)-regular en el
COMPLEMENTO. Luego  N_{k,d}(G) = N_{k,k-1-d}(complemento G)  EXACTO, no asintotico.
Y como hom(G) = hom(Gbar) y F(G) = F(Gbar), TODO el problema es complemento-simetrico.

Se testea por conteo exhaustivo sobre todos los k-subconjuntos, en grafos aleatorios chicos.
"""
import itertools, numpy as np
rng = np.random.default_rng(82)
print(f"{'n':>3} {'k':>3} {'d':>3} {'N_{k,d}(G)':>11} {'N_{k,k-1-d}(Gbar)':>18} {'ok':>4}")
todo = True
for n in (7, 8, 9):
    A = (rng.random((n, n)) < 0.5).astype(int); A = np.triu(A, 1); A = A + A.T
    B = 1 - A - np.eye(n, dtype=int)
    for k in range(2, n + 1):
        for d in range(0, k):
            def cuenta(M, dd):
                c = 0
                for U in itertools.combinations(range(n), k):
                    if all(sum(M[v][u] for u in U if u != v) == dd for v in U):
                        c += 1
                return c
            a, b = cuenta(A, d), cuenta(B, k - 1 - d)
            if a or b:
                ok = (a == b); todo &= ok
                if not ok or (n == 8 and k == 4):
                    print(f"{n:>3} {k:>3} {d:>3} {a:>11} {b:>18} {str(ok):>4}")
print("\nIDENTIDAD VERIFICADA en todos los (n,k,d) con conteo no nulo:", todo)
