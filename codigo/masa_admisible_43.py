"""Chequeos exactos para el lema de masa admisible de la rama (RAM).

La cuenta separa dos objetos. Para n = |T| y una rama fija del predicado
de compatibilidad, cada vertice de T queda en uno de tres estados segun

    base_u = q-1, q, q+1.

Si n0 es el numero de estados centrales, la conservacion fuerza que el
patron de completacion elija n0/2 + O(1) unos entre ellos. Al sumar sobre
las asignaciones de estados, el denominador es un coeficiente de
(x^-1 + 1 + x)^n y el numerador ponderado es un coeficiente de

    prod_i (p_i x^-1 + q_i x + q_i z^-1 + p_i z).

Este script hace dos controles independientes:

1. DP exacta de ambos coeficientes para densidad constante. Verifica la
   tasa (4 sqrt(pq)/3)^n, que en p=1/2 es (2/3)^n.
2. Fuerza bruta sobre las ramas reales de ``compat_slice``. Verifica las
   identidades de conservacion y que cada rama contiene exactamente
   C(n0, n0/2+O(1)) patrones.

No prueba la transferencia host -> ensemble. Ese es un lema distinto.
"""

from __future__ import annotations

import itertools
import math
from collections import defaultdict

import numpy as np

from gate_lema_agregado_g2 import Pi_de_T, gnp


def coef_trinomial(n: int, delta: int) -> int:
    """[x^delta] (x^-1 + 1 + x)^n, por DP entera."""
    dp = {0: 1}
    for _ in range(n):
        nxt: dict[int, int] = defaultdict(int)
        for a, value in dp.items():
            for da in (-1, 0, 1):
                nxt[a + da] += value
        dp = nxt
    return dp.get(delta, 0)


def coef_cuatro_pasos(n: int, delta: int, dz: int, p: float) -> float:
    """Coeficiente [x^delta z^dz] del producto de cuatro pasos."""
    q = 1.0 - p
    pasos = ((-1, 0, p), (1, 0, q), (0, -1, q), (0, 1, p))
    dp = {(0, 0): 1.0}
    for _ in range(n):
        nxt: dict[tuple[int, int], float] = defaultdict(float)
        for (a, b), value in dp.items():
            for da, db, weight in pasos:
                nxt[a + da, b + db] += value * weight
        dp = nxt
    return dp.get((delta, dz), 0.0)


def control_coeficientes() -> None:
    print("=== coeficientes centrales: masa media (modelo producto) ===")
    for p in (0.5, 0.544, 0.65):
        theta = 4.0 * math.sqrt(p * (1.0 - p)) / 3.0
        kappa = -math.log2(theta)
        print(f"p={p:.3f}: theta={theta:.9f}, kappa={kappa:.9f}")
        for n in (20, 40, 80, 160):
            den = coef_trinomial(n, 0)
            num = coef_cuatro_pasos(n, 0, 0, p)
            ratio = num / den
            kappa_n = -math.log2(ratio) / n
            # El cociente local-CLT difiere de theta^n solo por un factor
            # polinomial. Se imprime la correccion para ver esa ley.
            poly = ratio / (theta**n)
            print(
                f"  n={n:3d} ratio={ratio:.6e}  -log2(ratio)/n={kappa_n:.6f}"
                f"  ratio/theta^n={poly:.4f}"
            )


def patrones(k: int) -> np.ndarray:
    s = k + 1
    return np.array(
        [[(idx >> t) & 1 for t in range(s)] for idx in range(1 << s)],
        dtype=int,
    )


def control_ramas(seed: int = 20260903) -> None:
    """Cruza el algebra de la rama con ``Pi_de_T`` sin aproximaciones."""
    m, k = 24, 6
    rng = np.random.default_rng(seed)
    A = gnp(m, seed)
    adj = [int(sum(int(A[u, v]) << v for v in range(m))) for u in range(m)]
    pat = patrones(k)
    fallas = 0
    ramas = 0
    patrones_vistos = 0

    for _ in range(250):
        a, b = (int(x) for x in rng.choice(m, 2, replace=False))
        resto = [v for v in range(m) if v not in (a, b)]
        T = [int(x) for x in rng.choice(resto, k - 1, replace=False)]
        adm, base, _ = Pi_de_T(adj, a, b, T, pat)
        grupos: dict[tuple[int, int, int, int, int, int], list[int]] = defaultdict(list)
        for idx, (q, pa, pb) in adm:
            pi = pat[idx]
            pia, pib = int(pi[k - 1]), int(pi[k])
            dx = int(pi[: k - 1].sum()) + pia + pib
            e = dx - q
            grupos[q, pa, pb, pia, pib, e].append(idx)

        for (q, pa, pb, pia, pib, e), indices in grupos.items():
            ramas += 1
            patrones_vistos += len(indices)
            nm = sum(value == q - 1 for value in base)
            n0 = sum(value == q for value in base)
            np_ = sum(value == q + 1 for value in base)
            delta_pred = (k - 1) - 2 * q - 2 * e + pia + pib + pa + pb
            j2 = n0 + pa + pb - pia - pib
            if j2 % 2:
                fallas += 1
                continue
            j = j2 // 2
            esperado = math.comb(n0, j) if 0 <= j <= n0 else 0
            suma_base = sum(base)
            condiciones = (
                np_ - nm == delta_pred,
                all(int(pat[idx, : k - 1][np.array(base) == q].sum()) == j for idx in indices),
                len(indices) == esperado,
                suma_base == (k - 1) * q + np_ - nm,
            )
            if not all(condiciones):
                fallas += 1

    print("\n=== ramas reales de compat_slice ===")
    print(
        f"ramas={ramas}, patrones={patrones_vistos}, fallas={fallas} "
        "(conservacion, j central, multiplicidad binomial, suma de grados)"
    )
    if fallas:
        raise AssertionError(f"fallaron {fallas} ramas")


if __name__ == "__main__":
    control_coeficientes()
    control_ramas()
