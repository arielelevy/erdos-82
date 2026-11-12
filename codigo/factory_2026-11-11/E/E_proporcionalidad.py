# Frente E. Control del Corolario de PROPORCIONALIDAD DEL SPREAD en H_r(G)=P4[rG,K_r[G],K_r[G],rG]:
#   si H resiste a nivel eps, todo Y grande cumple spr(H[Y])/|Y| >~ (1-eps'') spr(H)/|H|.
# Familia de Y: j_i copias ENTERAS de G en cada una de las 4 partes (todas las (j1..j4) en [0..r]^4), exacto.
# Se reporta min Psi(Y)/Psi(V), Psi=spr/|.|, sobre |Y| >= frac*|H|, contra la predicción (1 - O(1/r)).
import itertools, sys, random
def run(r, n, aG, bG, frac):
    # G de orden n con grado min aG y max bG (sólo importan aG,bG para copias enteras)
    N = r*n; m = 4*N
    s = (3*N - n + bG) - (N + aG)
    best = (9, None)
    for j in itertools.product(range(r+1), repeat=4):
        j1, j2, j3, j4 = j
        k = n*sum(j)
        if k < frac*m: continue
        lo = 10**9; hi = -1
        # grados dentro de Y: punta1: d_G + n*j2 ; centro2: d_G + (j2-1)n + n*j1 + n*j3 ; centro3: d_G+(j3-1)n+n*j2+n*j4 ; punta4: d_G + n*j3
        parts = []
        if j1: parts.append(n*j2)
        if j2: parts.append((j2-1)*n + n*j1 + n*j3)
        if j3: parts.append((j3-1)*n + n*j2 + n*j4)
        if j4: parts.append(n*j3)
        spr = max(parts) + bG - (min(parts) + aG)
        psi = spr / k
        if psi < best[0]: best = (psi, j, spr, k)
    psiV = s / m
    print(f"r={r:3d} n={n:3d} (aG,bG)=({aG},{bG}) |Y|>={frac:.2f}m: min Psi(Y)/Psi(V)={best[0]/psiV:.4f} en j={best[1]} spr={best[2]} |Y|={best[3]}   [1-2/r={1-2/r:.4f}, 1/(1+2/r)={1/(1+2/r):.4f}]")
    sys.stdout.flush()
for r in (4, 8, 16, 32, 64):
    for frac in (0.55, 0.75, 0.9):
        run(r, 10, 3, 6, frac)
