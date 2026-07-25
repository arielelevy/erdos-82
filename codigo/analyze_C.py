"""
analyze_C.py — Analisis del factor C con propagacion de monotonia.

Inferencia valida y gratuita: todo conjunto 2q-modular es q-modular (grados ≡ c mod 2q
implica ≡ c mod q), luego  M_q >= M_{2q}.  Como los valores del ILP son cotas inferiores
(posiblemente subestimadas), propagar de arriba hacia abajo MEJORA las cotas sin recomputar
y evita falsos negativos de MD cuando un M_q quedo bajo.
"""
import json, io, math, sys

path = sys.argv[1] if len(sys.argv) > 1 else "resultados_funsearch/big_run_C.json"
rows = [r for r in json.load(io.open(path, encoding="utf-8")) if "M8" in r]

print("Factor C con propagacion de monotonia (M_q >= M_{2q})")
print()
print(f"{'n':>4} | {'crudo':>12} | {'propagado':>12} | {'C':>6} | {'exponente':>10} | MD ok?")
print("-" * 70)
for r in rows:
    n = r["n"]; M = {2: r["M2"], 4: r["M4"], 8: r["M8"]}
    raw = f"{M[2]:>3} {M[4]:>3} {M[8]:>3}"
    M[4] = max(M[4], M[8]); M[2] = max(M[2], M[4])          # propagacion
    C = (M[2] / max(M[8], 1)) ** 0.5
    e = 1 / (1 + math.log2(C)) if C > 1 else float("inf")
    md = all(M[q] >= n / q for q in (2, 4, 8))
    print(f"{n:>4} | {raw:>12} | {M[2]:>3} {M[4]:>3} {M[8]:>3}  | {C:>6.3f} | "
          f"n^{e:>8.3f} | {md}")
print()
print("MD se cumple en todos los puntos:",
      all(all(max(r['M4'], r['M8']) >= r['n'] / q if q == 4 else
              (max(r['M2'], r['M4'], r['M8']) if q == 2 else r['M8']) >= r['n'] / q
              for q in (2, 4, 8)) for r in rows))
