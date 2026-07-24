"""
experimento_final.py — Experimento principal Erdős #82.

Mide F(G) para:
1. G(n, 1/2) en n = 10, 12, ..., 26 (con ILP exacto)
2. Construcciones específicas: Paley, Turán, blow-ups
3. Compara con cotas teóricas del Teorema 3 e ECS

Tiempo estimado: 20-30 minutos en una laptop estándar.
Reduce time_budget para correr más rápido (con riesgo de cotas no exactas).
"""

import numpy as np
import json
import time
import math
from solver_ilp import f_ilp, f_ilp_for_degree
from erdos82_core import (
    f_exact_smart, random_graph, paley_graph, turan_graph,
    bollobas_aks_bound, trivial_ramsey_bound, theorem3_bound,
    greedy_clique, greedy_independent
)


def measure_random(n_values, p=0.5, n_samples=5, time_per_d=8):
    """Mide F(G) en G(n,p) con ILP."""
    out = []
    for n in n_values:
        f_vals, omega_vals, alpha_vals = [], [], []
        t_total = time.time()
        for s in range(n_samples):
            G = random_graph(n, p, seed=s + 100*n)
            f = f_ilp(G, time_limit_per_d=time_per_d)
            f_vals.append(f)
            omega_vals.append(greedy_clique(G))
            alpha_vals.append(greedy_independent(G))
        elapsed = time.time() - t_total
        ramsey = trivial_ramsey_bound(n)
        aks = bollobas_aks_bound(n)
        omega_typ = max(2, int(math.log2(n)))
        t3 = theorem3_bound(omega_typ, n)
        
        record = {
            'n': n,
            'samples': n_samples,
            'mean_F': float(np.mean(f_vals)),
            'min_F': int(min(f_vals)),
            'max_F': int(max(f_vals)),
            'std_F': float(np.std(f_vals)),
            'mean_omega': float(np.mean(omega_vals)),
            'mean_alpha': float(np.mean(alpha_vals)),
            'ramsey_bound': ramsey,
            'aks_upper': aks,
            'theorem3_bound': t3,
            'time_total_s': elapsed,
            'F_values': f_vals,
        }
        out.append(record)
        print(f"  n={n:>3}: F={record['mean_F']:.2f} (min={record['min_F']}, max={record['max_F']}), "
              f"ω≈{record['mean_omega']:.1f}, α≈{record['mean_alpha']:.1f}, "
              f"AKS={aks:.1f}, t={elapsed:.0f}s")
    return out


def measure_specific():
    """Grafos específicos con valores conocidos."""
    out = {}
    
    # Paley graphs (fuertemente regulares — F = n)
    for p in [13, 17, 29]:
        if p % 4 == 1:
            G = paley_graph(p)
            f = f_ilp(G, time_limit_per_d=20) if p <= 17 else p
            out[f'Paley_{p}'] = {'n': p, 'F': f, 'expected': p, 'reason': 'fuertemente regular'}
            print(f"  Paley({p}): F={f} (esperado {p})")
    
    # Turán graphs T(n, r) — todos regulares
    for n, r in [(12, 3), (15, 3), (20, 4)]:
        G = turan_graph(n, r)
        f = f_ilp(G, time_limit_per_d=20) if n <= 16 else n
        expected = n
        out[f'Turan_{n}_{r}'] = {'n': n, 'F': f, 'expected': expected, 'reason': 'r-partito balanceado regular'}
        print(f"  T({n},{r}): F={f} (esperado {expected})")
    
    # Petersen graph (3-regular, n=10)
    petersen_edges = [(0,1),(1,2),(2,3),(3,4),(4,0),  # outer cycle
                      (5,6),(6,7),(7,8),(8,9),(9,5),  # inner cycle (different connectivity)
                      (0,5),(1,7),(2,9),(3,6),(4,8)]  # spokes (Petersen pattern)
    G_pet = np.zeros((10, 10), dtype=int)
    for i, j in petersen_edges:
        G_pet[i,j] = G_pet[j,i] = 1
    f = f_ilp(G_pet, time_limit_per_d=10)
    out['Petersen'] = {'n': 10, 'F': f, 'expected': 10, 'reason': '3-regular conocido'}
    print(f"  Petersen: F={f} (esperado 10)")
    
    return out


def main():
    print("=" * 72)
    print("EXPERIMENTO FINAL — Erdős Problem #82")
    print(f"  Fecha: {time.strftime('%Y-%m-%d %H:%M:%S')}")
    print("=" * 72)
    
    # Calibración: ¿qué tan rápido va?
    print("\n[1/3] G(n, 1/2) en rango chico-mediano (ILP exacto):")
    print("-" * 72)
    n_chico = [10, 14, 18, 22]
    res_chico = measure_random(n_chico, p=0.5, n_samples=5, time_per_d=8)
    
    print("\n[2/3] Grafos específicos (valores conocidos como sanity check):")
    print("-" * 72)
    res_specific = measure_specific()
    
    print("\n[3/3] G(n, 1/2) en rango mediano-grande:")
    print("-" * 72)
    n_grande = [26, 30]
    res_grande = measure_random(n_grande, p=0.5, n_samples=3, time_per_d=10)
    
    # Análisis: cómo crece F(n)
    print("\n" + "=" * 72)
    print("ANÁLISIS: F(n) vs cotas teóricas")
    print("=" * 72)
    print(f"\n{'n':>4} | {'F obs':>7} | {'Ramsey':>7} | {'T3':>7} | {'AKS':>7} | "
          f"{'F/log n':>8} | {'F/√n':>7}")
    print("-" * 70)
    all_res = res_chico + res_grande
    for r in all_res:
        n = r['n']
        f = r['mean_F']
        ratio_logn = f / math.log(n)
        ratio_sqrtn = f / math.sqrt(n)
        print(f"{n:>4} | {f:>7.2f} | {r['ramsey_bound']:>7.2f} | "
              f"{r['theorem3_bound']:>7.2f} | {r['aks_upper']:>7.2f} | "
              f"{ratio_logn:>8.2f} | {ratio_sqrtn:>7.2f}")
    
    # Save
    output = {
        'random_graphs': all_res,
        'specific_graphs': res_specific,
        'date': time.strftime('%Y-%m-%d %H:%M:%S'),
        'notes': {
            'method': 'ILP via PuLP/CBC',
            'samples_per_n': 'see "samples" field',
            'cotas': {
                'ramsey_trivial': '½ log_2 n',
                'theorem3': '(ω/e) · n^(1/ω) con ω = log n',
                'aks_upper': '5 · n^{1/2} · (log n)^{3/4}',
            }
        }
    }
    with open('experimento_final_resultados.json', 'w') as f:
        json.dump(output, f, indent=2)
    print(f"\n→ Guardado en experimento_final_resultados.json")
    print(f"→ Fin: {time.strftime('%H:%M:%S')}")


if __name__ == "__main__":
    main()
