"""targeted_attempt.py — ¿el SA DIRIGIDO (rompe el testigo) alcanza f(n) verdadero?"""
import sys
from funsearch import anneal_targeted

targets = {16: 5, 17: 6, 20: None, 22: None, 24: None}
ns = [int(x) for x in sys.argv[1:]] or [16]
for n in ns:
    tgt = targets.get(n)
    print(f"\n##### targeted n={n} (verdadero f({n})={tgt}) #####", flush=True)
    best = None
    for r in range(6):
        res = anneal_targeted(n, steps=250, ilp_time_per_d=4.0 if n <= 18 else 6.0,
                              seed=r, extra_flips=1, T0=2.0, out_json=None, verbose=False)
        f = res["best_F"]
        print(f"  targeted n={n} restart {r}: F={f}", flush=True)
        if best is None or f < best:
            best = f
    print(f"==> targeted n={n}: mejor F = {best}", flush=True)
    if tgt is not None:
        v = "ALCANZA optimo" if best == tgt else (f"se queda {best-tgt} arriba" if best > tgt else "SUPERA(?)")
        print(f"    vs f({n})={tgt}: {v}", flush=True)
