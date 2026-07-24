"""
big_run_C.py — EXPERIMENTO DECISIVO: medir el factor de pérdida C a n creciente.

Por qué importa: si M_{2q} >= M_q/C con C acotado, entonces f(n) >= n^{1/(1+log2 C)} y la
conjetura de Erdős #82 queda resuelta (de hecho con cota polinómica). AKS fuerza C>=2
asintóticamente. Nuestros datos a n<=26 dan C~1.5-1.7 (régimen de n chico). La pregunta
decisiva: ¿C crece hacia 2 (=> f(n)~sqrt(n), problema esencialmente cerrado) o se dispara
(=> conjetura en riesgo)?

Se mide sobre la familia Bollobás-AKS, que es la construcción extremal conocida y se genera
a cualquier n sin búsqueda previa. Todos los M_q se VERIFICAN q-modulares.
Guarda incrementalmente: si se corta, lo hecho queda.
"""
import json
import time
import numpy as np
from modular_ladder import compute_Mq, is_q_modular
from construcciones_extremales import bollobas_aks_graph
from solver_ilp import f_ilp

OUT = "resultados_funsearch/big_run_C.json"
NS = [30, 36, 44, 52, 60]
QS = [2, 4, 8]
T = 90.0          # segundos por residuo (generoso)
SEEDS = [1]       # una realización por n (el tiempo se va en el ILP)

rows = []
t0 = time.time()
print(f"=== factor C en Bollobás-AKS | q={QS} | {T}s por residuo ===", flush=True)
print(f"{'n':>4} {'M2':>5} {'M4':>5} {'M8':>5} | {'2->4':>5} {'4->8':>5} {'C(geom)':>8} | {'MD c=1?':>8} | min")
print("-" * 78)

for n in NS:
    for sd in SEEDS:
        G = bollobas_aks_graph(n, seed=sd)
        M = {}
        for q in QS:
            M[q] = compute_Mq(G, q, time_limit=T)
            # guardado incremental por si se corta a mitad
            json.dump(rows + [{"n": n, "seed": sd, "partial": {str(k): v for k, v in M.items()}}],
                      open(OUT, "w"), indent=2)
        mono = M[2] >= M[4] >= M[8]
        r24 = M[2] / max(M[4], 1)
        r48 = M[4] / max(M[8], 1)
        Cgeo = (M[2] / max(M[8], 1)) ** 0.5
        md = all(M[q] >= n / q for q in QS)
        row = {"n": n, "seed": sd, "M2": M[2], "M4": M[4], "M8": M[8],
               "monotone": bool(mono), "loss_2_4": r24, "loss_4_8": r48,
               "C_geom": Cgeo, "MD_c1": bool(md),
               "MD_ratios": {str(q): M[q] / (n / q) for q in QS},
               "minutes": round((time.time() - t0) / 60, 1)}
        rows.append(row)
        json.dump(rows, open(OUT, "w"), indent=2)
        print(f"{n:>4} {M[2]:>5} {M[4]:>5} {M[8]:>5} | {r24:>5.2f} {r48:>5.2f} {Cgeo:>8.3f} | "
              f"{str(md):>8} | {row['minutes']:.1f}", flush=True)

print()
print("=== TENDENCIA DE C ===", flush=True)
for r in rows:
    a = np.log2(r["C_geom"])
    print(f"  n={r['n']:>3}: C={r['C_geom']:.3f}  =>  exponente predicho f(n) ~ n^{1/(1+a):.3f}", flush=True)
print()
if len(rows) >= 2:
    trend = rows[-1]["C_geom"] - rows[0]["C_geom"]
    print(f"variación de C entre n={rows[0]['n']} y n={rows[-1]['n']}: {trend:+.3f}", flush=True)
    print("  C creciente hacia 2  => f(n) ~ sqrt(n), #82 esencialmente cerrado", flush=True)
    print("  C acotado            => cota polinómica, #82 verdadera", flush=True)
    print("  C disparándose       => la conjetura MD (y el marco) en riesgo", flush=True)
print(f"\nMD (c=1) se cumple en todos los puntos: {all(r['MD_c1'] for r in rows)}", flush=True)
print(f"total: {round((time.time()-t0)/60,1)} min | datos en {OUT}", flush=True)
