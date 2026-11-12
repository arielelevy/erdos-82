"""F3 — grafos criticamente primos (todo vertice critico): exhaustivo n = 4..7 (clases de isomorfismo,
alpha, omega, F exacto por subconjuntos) y test de las dos familias de semigrafos a n = 8, 10, 12. SIN GATE.
Schmerl–Trotter 1993: ninguno de orden impar, uno de orden 4, dos por cada orden par >= 6 (abstract leido).
"""
import sys, os, itertools, json
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from F3_primos import es_primo, criticos, OUT

def F_bruto(A):
    n = A.shape[0]; best = 1
    for r in range(2, n + 1):
        for U in itertools.combinations(range(n), r):
            sub = A[np.ix_(U, U)]
            if (sub.sum(axis=1) == sub.sum(axis=1)[0]).all(): best = r
    return best

def hom(A):
    n = A.shape[0]; a = w = 1
    for r in range(2, n + 1):
        for U in itertools.combinations(range(n), r):
            sub = A[np.ix_(U, U)]; s = sub.sum()
            if s == 0: a = r
            if s == r * (r - 1): w = r
    return a, w

def canon(A):
    n = A.shape[0]; best = None
    for p in itertools.permutations(range(n)):
        B = A[np.ix_(p, p)]
        key = B[np.triu_indices(n, 1)].tobytes()
        if best is None or key < best: best = key
    return best

def es_critico(A):
    return es_primo(A) and len(criticos(A)) == A.shape[0]

def semigrafo(m, variante):
    """vertices a_0..a_{m-1}, b_0..b_{m-1}; a_i ~ b_j sii i <= j; variante 0: a,b independientes
    (bipartito); variante 1: a's clique, b's independientes."""
    n = 2 * m; A = np.zeros((n, n), dtype=np.int8)
    for i in range(m):
        for j in range(m):
            if i <= j: A[i, m + j] = A[m + j, i] = 1
    if variante == 1:
        for i in range(m):
            for i2 in range(i + 1, m): A[i, i2] = A[i2, i] = 1
    return A

def main():
    res = []
    for n in range(4, 7):
        pares = [(i, j) for i in range(n) for j in range(i + 1, n)]
        clases = {}
        for mask in range(1 << len(pares)):
            A = np.zeros((n, n), dtype=np.int8)
            for b, (i, j) in enumerate(pares):
                if (mask >> b) & 1: A[i, j] = A[j, i] = 1
            if A.sum() > n * (n - 1) / 2: continue  # el complemento tambien se recorre; basta la mitad
            if es_critico(A):
                c = canon(A)
                if c not in clases:
                    a, w = hom(A); clases[c] = dict(n=n, alpha=a, omega=w, F=F_bruto(A), aristas=int(A.sum() // 2))
        for v in clases.values(): res.append(v); print(json.dumps(v), flush=True)
        print(f"n={n}: {len(clases)} grafos criticos (hasta iso, con e <= C(n,2)/2; el complemento tambien es critico)", flush=True)
    for m in (4, 5, 6):
        for var in (0, 1):
            A = semigrafo(m, var)
            d = dict(n=2 * m, familia=("bipartito" if var == 0 else "a_clique"), primo=bool(es_primo(A)),
                     critico=bool(es_critico(A)), F_bruto=F_bruto(A) if m <= 5 else None, hom=hom(A) if m <= 5 else None)
            res.append(d); print(json.dumps(d), flush=True)
    with open(os.path.join(OUT, "criticos.jsonl"), "w") as f:
        for v in res: f.write(json.dumps(v) + "\n")

if __name__ == "__main__":
    main()
