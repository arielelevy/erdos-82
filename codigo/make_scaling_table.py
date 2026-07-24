"""make_scaling_table.py — arma la tabla de escala F_SA(n) vs log n desde los JSON."""
import json
import glob
import math
import os

rows = []
for path in sorted(glob.glob("resultados_funsearch/best_n*_sa.json")):
    with open(path) as f:
        d = json.load(f)
    n = d["n"]
    F = d["best_F"]
    rows.append((n, F))

rows.sort()
print(f"{'n':>4} | {'F_SA':>5} | {'log2 n':>7} | {'F/log2 n':>8} | {'F/n^(2/3)':>9} | {'F/sqrt(n)':>9}")
print("-" * 60)
for n, F in rows:
    l2 = math.log2(n)
    print(f"{n:>4} | {F:>5} | {l2:>7.2f} | {F/l2:>8.2f} | {F/n**(2/3):>9.2f} | {F/math.sqrt(n):>9.2f}")

# guardar CSV
with open("resultados_funsearch/scaling_table.csv", "w") as f:
    f.write("n,F_SA,log2n,F_over_log2n,F_over_n23,F_over_sqrtn\n")
    for n, F in rows:
        l2 = math.log2(n)
        f.write(f"{n},{F},{l2:.4f},{F/l2:.4f},{F/n**(2/3):.4f},{F/math.sqrt(n):.4f}\n")
print("\nGuardado resultados_funsearch/scaling_table.csv")
