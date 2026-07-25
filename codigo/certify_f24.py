"""
certify_f24.py — Certificar f(24) = 6 buscando un testigo con F=6.

Por monotonia (f no decreciente) y f(23)=6 ya certificado: f(n) >= 6 para todo n >= 23.
Luego un grafo de 24 vertices con F=6 VERIFICADO certifica f(24)=6.

Presupuesto AMPLIO (sin apuro): 14 trials, mas pasos de recocido y de pulido que en n=23,
porque el espacio crece y el testigo se vuelve mas raro a medida que n se acerca al salto 6->7.
Guardado incremental por trial: si se corta, el mejor grafo hallado queda en disco.
"""
import json
import numpy as np
from gap_closer import anneal as gap_anneal
from polish import polish
from solver_ilp import f_ilp_for_degree_witness

OUT = "resultados_funsearch/certify_n24.json"
N = 24
TARGET = 6
TRIALS = 14


def verify_F(G, tlim=120.0):
    md = int(G.sum(1).max())
    best = 1
    for d in range(md + 1):
        sz, _ = f_ilp_for_degree_witness(G, d, time_limit=tlim, lower_bound=0)
        best = max(best, sz)
    return best


def save(G, bestF, verified=None, trial=None):
    up = np.triu(G).astype(int).tolist()
    json.dump({"n": N, "best_F": int(bestF), "best_graph_upper": up,
               "verified_F": (int(verified) if verified is not None else None),
               "trials_done": trial}, open(OUT, "w"))


if __name__ == "__main__":
    from joblock import single_instance
    single_instance(__file__)
    print("n=%d: buscando testigo F=%d (presupuesto amplio, %d trials)" % (N, TARGET, TRIALS),
          flush=True)
    best = None
    gbest = None
    for trial in range(TRIALS):
        g, f1 = gap_anneal(N, 260, 8.0, seed=trial, target=TARGET, verbose=False, cap=900)
        g2, f2 = polish(g, 700, 8.0, seed=500 + trial, target=TARGET, cap=900)
        print("  trial %2d: gap=%s -> polish=%s   (mejor hasta ahora: %s)" %
              (trial, f1, f2, best), flush=True)
        if best is None or f2 < best:
            best, gbest = f2, g2
            save(gbest, best, trial=trial)
        if best is not None and best <= TARGET:
            print("  alcanzado F=%d en el trial %d, cortando la busqueda" % (TARGET, trial),
                  flush=True)
            break
    Fv = verify_F(gbest)
    save(gbest, best, verified=Fv, trial=trial)
    print(flush=True)
    print("==> n=%d: mejor F hallado=%s | VERIFICADO por ILP: F=%d" % (N, best, Fv), flush=True)
    if Fv == TARGET:
        print("    *** f(24) = 6 CERTIFICADO ***", flush=True)
        print("    (>= 6 por monotonia desde f(23)=6 ; <= 6 por este testigo)", flush=True)
    else:
        print("    no se hallo testigo con F=6: f(24) queda acotado en [6, %d]" % Fv, flush=True)
        print("    (esto NO decide el salto: es un limite de la busqueda, no una cota inferior)",
              flush=True)
