"""
validate_solver.py — Parte A de la validación: el ILP debe ser EXACTAMENTE correcto.

Todo el experimento descansa sobre f_ilp. Lo contrastamos contra f_exact (fuerza bruta
exhaustiva sobre todos los subconjuntos), que es incuestionablemente correcta pero sólo
factible para n chico. Si coinciden en cientos de casos, confiamos en f_ilp para n mayor.
"""
import time
import numpy as np
from erdos82_core import f_exact, random_graph, paley_graph, turan_graph
from solver_ilp import f_ilp

def run():
    print("=== Parte A: f_ilp vs f_exact (fuerza bruta) ===\n")
    mismatches = 0
    total = 0
    t0 = time.time()
    for n in [8, 10, 12, 14, 16]:
        for seed in range(8):
            for p in (0.3, 0.5, 0.7):
                G = random_graph(n, p, seed=seed * 100 + int(p * 10))
                fe = f_exact(G)
                fi = f_ilp(G, time_limit_per_d=10)
                total += 1
                if fe != fi:
                    mismatches += 1
                    print(f"  MISMATCH n={n} p={p} seed={seed}: exacto={fe} ILP={fi}")
        print(f"  n={n}: OK hasta acá ({total} casos, {mismatches} mismatches, {time.time()-t0:.0f}s)", flush=True)

    # Grafos estructurados con F conocido
    print("\n  Grafos estructurados:")
    checks = [
        ("Paley(13)", paley_graph(13), 13),
        ("Paley(17)", paley_graph(17), 17),
        ("Turan(12,3)", turan_graph(12, 3), 12),
        ("Turan(15,3)", turan_graph(15, 3), 15),
    ]
    for name, G, expected in checks:
        fi = f_ilp(G, time_limit_per_d=10)
        ok = "OK" if fi == expected else f"*** esperado {expected}"
        print(f"    {name}: ILP={fi}  {ok}")
        total += 1
        if fi != expected:
            mismatches += 1

    print(f"\n=== RESULTADO: {total-mismatches}/{total} correctos, {mismatches} mismatches ===")
    print("f_ilp es exactamente correcto." if mismatches == 0 else "*** HAY ERRORES EN f_ilp ***")

if __name__ == "__main__":
    run()
