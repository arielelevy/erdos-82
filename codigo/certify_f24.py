"""
certify_f24.py — Buscar un testigo de la cota f(24) <= 6.

Dyson-McKay ya implican 5 <= f(24) <= 6. Un grafo con F(G)=6 reproduce la cota superior,
pero no decide si el valor exacto es 5 o 6.

Presupuesto AMPLIO (sin apuro): 14 trials, mas pasos de recocido y de pulido que en n=23,
porque el espacio crece y el testigo se vuelve mas raro a medida que n se acerca al salto 6->7.
Guardado incremental por trial: si se corta, el mejor grafo hallado queda en disco.
"""
import json
import numpy as np
from gap_closer import anneal as gap_anneal
from polish import polish
from solver_ilp import f_ilp_exact

OUT = "resultados_funsearch/certify_n24.json"
N = 24
TARGET = 6
TRIALS = 14


def verify_F(G):
    return f_ilp_exact(G)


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
    print("==> n=%d: mejor F hallado=%s | F(G) exacto=%d" % (N, best, Fv), flush=True)
    if Fv == TARGET:
        print("    testigo de f(24) <= 6; junto con Dyson-McKay: 5 <= f(24) <= 6", flush=True)
    else:
        print("    no se hallo un testigo con F(G)=6; esto no mejora la cota conocida", flush=True)
        print("    (es un limite de la busqueda, no una cota inferior)",
              flush=True)
