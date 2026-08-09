# Molienda de (RAM) 2026-08-09: dos verificaciones exactas.
# 1) Identidad de energia (item 2 de teorema_RAM secc. 3):
#    sum_{|J|=w} S_J^2 = sum_{v,v'} K_w(D(v,v')),  S_J = sum_v (-1)^{sum_{u in J} A_vu},
#    K_w = Krawtchouk sobre el conjunto de indices permitidos. EXACTA: 0 tolerancia.
# 2) lambda_max(C_hat) vs lambda_max(C_tilde) (item 6): C_hat = B^T B (B = A - p 1^T),
#    C_tilde = A^2 - d d^T / m. Reporte de ratio + norma del residuo rango-3.
import itertools, math, random
import numpy as np

rng = random.Random(9)
m = 18
A = np.zeros((m, m), dtype=np.int64)
for u, v in itertools.combinations(range(m), 2):
    if rng.random() < 0.5:
        A[u, v] = A[v, u] = 1

# --- 1) identidad de energia ---
W = list(range(m))          # indices permitidos para J
fallas = 0
for w in (1, 2, 3):
    lhs = 0
    for J in itertools.combinations(W, w):
        S = sum((-1) ** (int(A[v, list(J)].sum()) % 2) for v in range(m))
        lhs += S * S
    rhs = 0
    for v in range(m):
        for vp in range(m):
            d = int((A[v] ^ A[vp]).sum())          # distancia sobre W = todo V
            K = sum((-1) ** i * math.comb(d, i) * math.comb(m - d, w - i)
                    for i in range(0, min(w, d) + 1))
            rhs += K
    ok = (lhs == rhs)
    print(f"w={w}: LHS={lhs}  RHS={rhs}  {'OK' if ok else 'FALLA'}")
    fallas += not ok
print("Identidad de energia:", "EXACTA (0 fallas)" if not fallas else f"{fallas} FALLAS")

# --- 2) lambda_max(C_hat) vs lambda_max(C_tilde) en hosts reales ---
import json
def rebuild(mm, cod):
    M = np.zeros((mm, mm), dtype=float)
    k = 0
    for i in range(mm):
        for j in range(i + 1, mm):
            if (cod >> k) & 1:
                M[i, j] = M[j, i] = 1.0
            k += 1
    return M

hosts = []
res = json.load(open('resultados_funsearch/transicion_heterogeneidad.json', encoding='utf-8'))
vistos = set()
for r in res:
    if r.get('certificado') and r['m'] >= 36 and (r['m'], r['h']) not in vistos:
        vistos.add((r['m'], r['h']))
        hosts.append((f"min m={r['m']} h={r['h']}", rebuild(r['m'], int(r['grafo_hex'], 16))))
    if len(hosts) == 3:
        break
G = np.zeros((40, 40))
rng2 = random.Random(7)
for u, v in itertools.combinations(range(40), 2):
    if rng2.random() < 0.5:
        G[u, v] = G[v, u] = 1.0
hosts.append(('G(40,1/2)', G))

for nombre, M in hosts:
    mm = M.shape[0]
    p = M.sum(1) / mm
    B = M - p[:, None]
    Chat = B.T @ B
    d = M.sum(1)
    Ctil = M @ M - np.outer(d, d) / mm
    l1 = np.linalg.eigvalsh(Chat).max()
    l2 = np.linalg.eigvalsh(Ctil).max()
    R = Chat - Ctil
    print(f"{nombre:18s} lam(Chat)/m={l1/mm:.3f}  lam(Ctil)/m={l2/mm:.3f}  "
          f"ratio={l1/l2:.3f}  ||R||/m={np.linalg.norm(R,2)/mm:.4f}  rank(R)~{np.linalg.matrix_rank(R, tol=1e-8)}")
