"""
multi_restart.py — Parte C: ¿puede la búsqueda alcanzar el F(n) verdadero?

La validación histórica usó un ground truth incorrecto. Dyson-McKay dan f(16)=4 y f(17)=5;
los valores hallados por este buscador deben leerse como F(G) de candidatos concretos.

Ground truth actualizado: f(5)=3, f(7)=4, f(16)=4, f(17)=5.
"""
import sys
from funsearch import anneal_graph

def multi(n, restarts=6, steps=200, ilp_t=4.0, max_flips=3, T0=2.5):
    best = None
    best_res = None
    for r in range(restarts):
        res = anneal_graph(n, steps=steps, ilp_time_per_d=ilp_t, seed=r,
                           max_flips=max_flips, T0=T0, T_end=0.03,
                           out_json=None, verbose=False)
        f = res["best_F"]
        print(f"  n={n} restart {r} (seed={r}): F={f}", flush=True)
        if best is None or f < best:
            best = f
            best_res = res
    print(f"==> n={n}: mejor F sobre {restarts} reinicios = {best}", flush=True)
    return best, best_res

if __name__ == "__main__":
    targets = {16: 5, 17: 6}
    ns = [int(x) for x in sys.argv[1:]] or [16, 17]
    for n in ns:
        print(f"\n##### n={n} (verdadero f({n})={targets.get(n,'?')}) #####", flush=True)
        best, res = multi(n, restarts=6, steps=200,
                          ilp_t=4.0 if n <= 18 else 6.0, max_flips=3, T0=2.5)
        tgt = targets.get(n)
        if tgt is not None:
            verdict = "ALCANZA el optimo" if best == tgt else (
                      "SUPERA(?)" if best < tgt else f"se queda {best-tgt} arriba")
            print(f"    vs f({n})={tgt}: {verdict}", flush=True)
