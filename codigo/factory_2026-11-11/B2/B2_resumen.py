# Resume los logs del adversario: ultima linea con Q de cada log (mejor punto) y la linea FINAL.
import sys, json, glob, os
for f in sorted(glob.glob(os.path.join(os.path.dirname(os.path.abspath(__file__)), "logs", (sys.argv[1] if len(sys.argv) > 1 else "*") + ".log"))):
    best = None; fin = None
    for l in open(f):
        if not l.startswith("{"): continue
        try: r = json.loads(l)
        except Exception: continue
        if "FINAL" in r: fin = r
        elif "Q" in r: best = r
    if best is None: print(f"{os.path.basename(f):28s} (sin datos)"); continue
    print(f"{os.path.basename(f):28s} K={best['K']} mu={0.5-best['eta']:.2f} c={best['c']:.3f} rho*={best['rho']:.6f} chi={best['chi']:.4f} "
          f"wmax={max(best['w']):.3f} nev={fin['nev'] if fin else '...'} runs={fin['runs'] if fin else '...'}")
