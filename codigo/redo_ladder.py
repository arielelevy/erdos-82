"""
redo_ladder.py — REHACER toda la escalera modular con el solver VERIFICADO.

Se rehace la escalera con el solver VERIFICADO y con HiGHS en vez de CBC. Dos razones:
(1) sin verificar, un timeout hace que PuLP entregue la relajación LP (k_v fraccionario) y se
reportaría M_q = n, basura; (2) CBC subestima -- medido en bench_solvers.py, HiGHS halla
conjuntos estrictamente mas grandes con el mismo presupuesto. Como de esta escalera sale el
factor de perdida C que alimenta el diccionario del exponente, la subestimacion importa.

IMPORTANTE: los valores verificados son COTAS INFERIORES válidas de M_q (pueden ser
subóptimos si el ILP no cerró, nunca sobreestimaciones).
"""
import json, io
import numpy as np
from modular_ladder import compute_Mq, is_q_modular

FILES = [
    ("resultados_funsearch/polished_n16.json", 16),
    ("resultados_funsearch/frontier_n18.json", 18),
    ("resultados_funsearch/frontier_n19.json", 19),
    ("resultados_funsearch/frontier_n20.json", 20),
    ("resultados_funsearch/frontier_n22.json", 22),
    ("resultados_funsearch/frontier_n24.json", 24),
    ("resultados_funsearch/frontier_n26_pipeline.json", 26),
]
T = 120.0   # HiGHS aprovecha mas tiempo que CBC; vale darselo

def load(p):
    d = json.load(io.open(p, encoding="utf-8"))
    up = np.array(d["best_graph_upper"], dtype=int)
    return up + up.T, d.get("best_F", d.get("best_F_upper"))

rows = []
print(f"{'n':>3} | {'M2':>3} {'M4':>3} {'M8':>3} {'M16':>3} | {'F':>3} | mono | 2->4  4->8 | M2/M8")
print("-" * 74)
for path, n in FILES:
    try:
        G, F = load(path)
    except Exception as e:
        print(f"{n:>3} | (falta: {path})")
        continue
    M = {q: compute_Mq(G, q, time_limit=T) for q in [2, 4, 8, 16]}
    mono = M[2] >= M[4] >= M[8] >= M[16]
    r24 = M[2] / max(M[4], 1)
    r48 = M[4] / max(M[8], 1)
    acc = M[2] / max(M[8], 1)
    print(f"{n:>3} | {M[2]:>3} {M[4]:>3} {M[8]:>3} {M[16]:>3} | {F:>3} | {str(mono):5s} | "
          f"{r24:.2f}  {r48:.2f} | {acc:.2f}", flush=True)
    rows.append({"n": n, "M2": M[2], "M4": M[4], "M8": M[8], "M16": M[16], "F": F,
                 "monotone": bool(mono), "loss_2_4": r24, "loss_4_8": r48, "loss_2_8": acc})
    json.dump(rows, open("resultados_funsearch/ladder_verified.json", "w"), indent=2)

print()
if rows:
    import statistics as st
    print(f"promedio 2->4: {st.mean(r['loss_2_4'] for r in rows):.2f}   "
          f"4->8: {st.mean(r['loss_4_8'] for r in rows):.2f}   "
          f"acumulado 2->8: {st.mean(r['loss_2_8'] for r in rows):.2f}")
    print("M2/n por n: " + ", ".join("{}:{:.2f}".format(r["n"], r["M2"] / r["n"]) for r in rows))
print("\nTodos los valores VERIFICADOS q-modulares (cotas inferiores válidas de M_q).")
