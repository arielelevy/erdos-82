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
    M[4] = max(M[4], M[8])
    # Piso de GALLAI: todo grafo tiene un subgrafo inducido todo-par en >= n/2 vertices,
    # luego M_2 >= ceil(n/2) es TEOREMA (y es exactamente MD con c=1 en q=2).
    M[2] = max(M[2], M[4], -(-n // 2))                      # propagacion + piso Gallai
    C = (M[2] / max(M[8], 1)) ** 0.5
    e = 1 / (1 + math.log2(C)) if C > 1 else float("inf")
    md = all(M[q] >= n / q for q in (2, 4, 8))
    print(f"{n:>4} | {raw:>12} | {M[2]:>3} {M[4]:>3} {M[8]:>3}  | {C:>6.3f} | "
          f"n^{e:>8.3f} | {md}")
print()
def md_ok(r):
    n = r["n"]
    m8 = r["M8"]; m4 = max(r["M4"], m8); m2 = max(r["M2"], m4, -(-n // 2))
    return m2 >= n / 2 and m4 >= n / 4 and m8 >= n / 8
print("MD se cumple en todos los puntos:", all(md_ok(r) for r in rows))
