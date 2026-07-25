"""
averaging_proof.py — Estrategia de prueba de JW'' por PROMEDIADO.

En K = complemento(H): escape = vecinos comunes de un triangulo.
Identidad exacta:  sum_{triangulos xyz} |N(x) cap N(y) cap N(z)| = 4 * K4(K)
   (cada K4 aporta 4 pares (triangulo, cuarto vertice)).
Luego:   promedio de vecinos comunes sobre triangulos = 4*K4(K)/T3(K).
Como T3 <= d^3/6 trivialmente, si K4 = Omega(d^4) el promedio es Omega(d)
=> ALGUN triangulo tiene >= Omega(d) vecinos comunes => JW'' vale.
Para K4 = Omega(d^4) la herramienta es Ramsey-Turan (alpha chico + densidad fuerzan K4).

Este script computa 4*K4/T3 y lo compara con el escape maximo observado.
"""
import numpy as np
from itertools import combinations
from erdos82_core import paley_graph, random_graph
from joint_dichotomy import max_escape, comp


def count_T3_K4(K):
    d = K.shape[0]
    T3 = 0; K4 = 0
    for a, b, c in combinations(range(d), 3):
        if K[a, b] and K[a, c] and K[b, c]:
            T3 += 1
            for e in range(d):
                if e in (a, b, c): continue
                if K[e, a] and K[e, b] and K[e, c]: K4 += 1
    K4 //= 4          # cada K4 contado 4 veces (una por cada triangulo suyo)
    return T3, K4


if __name__ == "__main__":
    print("Promediado:  4*K4/T3 = promedio de vecinos comunes sobre triangulos de K")
    print("Si es Omega(d) => algun triangulo lo alcanza => JW'' vale")
    print()
    print(f"{'H':14s} {'d':>4} | {'T3(K)':>8} {'K4(K)':>8} | {'4K4/T3':>8} {'/d':>7} | {'escape max/d':>13}")
    print("-" * 74)
    rng = np.random.default_rng(0)
    cases = [("Paley(13)", paley_graph(13)), ("Paley(17)", paley_graph(17)),
             ("Paley(29)", paley_graph(29)), ("Paley(37)", paley_graph(37)),
             ("G(20,1/2)", random_graph(20, 0.5, seed=3)),
             ("G(30,1/2)", random_graph(30, 0.5, seed=5))]
    for name, H in cases:
        d = H.shape[0]; K = comp(H)
        T3, K4 = count_T3_K4(K)
        avg = 4 * K4 / T3 if T3 else 0.0
        esc = max_escape(H, cap=200000)
        print(f"{name:14s} {d:>4} | {T3:>8} {K4:>8} | {avg:>8.2f} {avg/d:>7.3f} | {esc:>13.3f}", flush=True)
    print()
    print("El promedio 4K4/T3 es una COTA INFERIOR garantizada del escape maximo:")
    print("si el promedio es c*d, existe un triangulo con >= c*d vecinos comunes.")
    print("=> JW'' se reduce a probar K4(K) = Omega(d^4) para K Ramsey, via Ramsey-Turan.")
