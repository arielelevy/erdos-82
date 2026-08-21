"""AUDIT 3 — la banda honesta: piso hom vs techo (Fourier 1,3sqrt(m)) vs techo primer momento."""
import math
from AUDIT_techo_perfiles import y_star

perfiles = [("plano/gnp", 0.0), ("0,4..0,6", 0.10), ("AKS 1/4..3/4", 0.25),
            ("0,05..0,95", 0.45)]

print(f"{'m':>7} {'2log2m':>7} {'2,5log2m':>9} {'1,3sqrt(m)':>11} "
      + " ".join(f"{n:>13}" for n, _ in perfiles) + f" {'MIN perfiles':>13}")
for m in (28, 80, 256, 512, 1024, 4096):
    ys = [y_star(m, s) for _, s in perfiles]
    print(f"{m:>7} {2*math.log2(m):>7.1f} {2.5*math.log2(m):>9.1f} "
          f"{1.3*math.sqrt(m):>11.1f} " + " ".join(f"{v:>13}" for v in ys)
          + f" {min(ys):>13}")

print("\nrazon (MIN perfiles)/(1,3 sqrt m)  y  (MIN perfiles)/sqrt(m):")
for m in (28, 80, 256, 512, 1024, 4096):
    ys = [y_star(m, s) for _, s in perfiles]
    mn = min(ys)
    print(f"  m={m:>5}  min/1,3sqrt = {mn/(1.3*math.sqrt(m)):.2f}   "
          f"min/sqrt(m) = {mn/math.sqrt(m):.2f}")
