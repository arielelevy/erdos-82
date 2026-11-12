# Resume los logs del adversario de kappa*: mejor punto de cada log.
import sys, json, glob, os
d = os.path.join(os.path.dirname(os.path.abspath(__file__)), "logs")
for f in sorted(glob.glob(os.path.join(d, (sys.argv[1] if len(sys.argv) > 1 else "kap*") + ".log"))):
    b = None; fin = None
    for l in open(f):
        try: r = json.loads(l)
        except Exception: continue
        if "FINAL" in r: fin = r
        elif "Q" in r and "kappa" in r: b = r
    if b is None: print(f"{os.path.basename(f):30s} (sin datos)"); continue
    print(f"{os.path.basename(f):30s} K={b['K']} mu0={b['mu0']:.2f} kappa*={b['kappa']:.4f} rho*={b['rho']:.4f} wmax={max(b['w']):.3f} "
          f"nev={fin['nev'] if fin else '...'} runs={fin['runs'] if fin else '...'}")
