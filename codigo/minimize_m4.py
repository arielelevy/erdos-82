"""
minimize_m4.py — Ataque worst-case mod-4: buscar un grafo que MINIMICE M_4(G).

Si ni la búsqueda adversarial logra bajar M_4(G)/n de una constante, es evidencia fuerte
de que M_4(G)=Ω(n) para todo grafo (extensión mod-4 de Ferber-Krivelevich) → el peldaño
mod-4 del método del cruce es seguro. Si lo derrumba a o(n), el colapso empieza en q=4.

Energía = M_4(G) (exacto por ILP, minimizar). SA con flips de aristas.
"""
import sys, json
import numpy as np
from modular_ladder import compute_Mq
from erdos82_core import random_graph
from construcciones_extremales import bollobas_aks_graph


def anneal_min_m4(n, steps, ilp_t, seed):
    rng = np.random.default_rng(seed)
    # semillas variadas
    seeds = [random_graph(n, p=float(rng.uniform(0.3, 0.7)), seed=int(rng.integers(0, 1e9)))
             for _ in range(5)]
    seeds.append(bollobas_aks_graph(n, seed=int(rng.integers(0, 1e9))))
    def E(G): return compute_Mq(G, 4, time_limit=ilp_t)
    cur = min(seeds, key=E); cE = E(cur)
    best, bE = cur.copy(), cE
    T0, Tend = max(2.0, n*0.15), 0.5
    ratio = (Tend/T0)**(1/max(1,steps)); T=T0
    print(f"  n={n} arranque M4={cE} (M4/n={cE/n:.2f})", flush=True)
    for s in range(steps):
        H = cur.copy()
        for _ in range(1 + int(rng.random()<0.5)):
            i,j = rng.integers(0,n,size=2)
            if i!=j: H[i,j]^=1; H[j,i]=H[i,j]
        hE = E(H)
        if hE <= cE or rng.random() < np.exp(-(hE-cE)/max(T,1e-9)):
            cur, cE = H, hE
            if cE < bE:
                bE, best = cE, cur.copy()
                print(f"    step {s}: nuevo min M4={bE} (M4/n={bE/n:.2f})", flush=True)
        T*=ratio
    return best, bE


if __name__ == "__main__":
    n = int(sys.argv[1]) if len(sys.argv)>1 else 16
    steps = int(sys.argv[2]) if len(sys.argv)>2 else 50
    ilp_t = float(sys.argv[3]) if len(sys.argv)>3 else 3.0
    print(f"=== minimizar M_4 en n={n} ({steps} pasos) ===", flush=True)
    g, m4 = anneal_min_m4(n, steps, ilp_t, seed=0)
    print(f"\n==> n={n}: MENOR M_4 hallado = {m4}  (M4/n = {m4/n:.3f})", flush=True)
    print(f"    (si M4/n se mantiene lejos de 0 => M4=Omega(n) worst-case, peldaño seguro)", flush=True)
    json.dump({"n":n,"min_M4":int(m4),"ratio":m4/n,
               "graph_upper":np.triu(g,1).astype(int).tolist()},
              open(f"resultados_funsearch/min_m4_n{n}.json","w"), indent=2)
