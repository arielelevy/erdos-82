"""Lema Beta-TILTEADO (candidato): para |delta_j| <= c/k y w en la franja media,

  | [z^s] prod_j (1-w_j z)^{m_j} (1+w_j z)^{M_j-m_j} |  <=  C(c) * (2^k/pi) * B((w+1)/2,(k-w+1)/2)

con w_j = 1+delta_j y C(c) INDEPENDIENTE de k. (El tilt comun cancela en el ratio de la
vara, asi que wlog los w_j estan a distancia c/k de 1.)

Prueba (esquema, contorno |z|=1 + 3 regiones): |1-w_j e^{it}| <= 2|sin t/2| + delta,
|1+w_j e^{it}| <= 2|cos t/2| + delta; en la region central (sin, cos >= sigma = Theta(1))
el cociente contra el integrando Beta es e^{delta k / sigma} = e^{O(c)}; en los dos bordes
el integrando tilteado se acota directo por (2 sigma)^w 2^{k-w} e^{O(c)}, que contra el pico
(2s*)^w (2c*)^{k-w} pierde 2^{-Theta(k)} en la franja media. QED-esquema.

CRITERIO (B-1), FIJADO ANTES: max sobre una grilla de tilts aleatorios (c in {0.5, 1, 2},
20 sorteos) del cociente |coef tilteado| / [(2^k/pi) B(...)] debe estar ACOTADO y NO crecer
con k (k = 8..24, w = k/2, s = k/2). Si crece con k, el lema es falso como esta enunciado.
"""

import math
import random
import numpy as np

random.seed(82)


def coef_tilteado(M, m, ws, s):
    p = np.array([1.0])
    for Mj, mj, wj in zip(M, m, ws):
        f1 = np.array([1.0, -wj])
        f2 = np.array([1.0, wj])
        for _ in range(mj):
            p = np.convolve(p, f1)
        for _ in range(Mj - mj):
            p = np.convolve(p, f2)
    return p[s] if s < len(p) else 0.0


def beta_bound(k, w):
    return (2.0 ** k / math.pi) * math.exp(
        math.lgamma((w + 1) / 2) + math.lgamma((k - w + 1) / 2) - math.lgamma((k + 2) / 2))


def main():
    print("(B-1) cociente |coef tilteado| / cota Beta, grilla de tilts (max de 20 sorteos)\n")
    print(f"{'k':>4} {'c=0.5':>9} {'c=1':>9} {'c=2':>9}")
    peor_por_c = {0.5: [], 1.0: [], 2.0: []}
    for k in (8, 12, 16, 20, 24):
        w = s = k // 2
        t = k // 3
        M = [t, t, k - 2 * t]
        m = [max(0, round(w * Mj / k)) for Mj in M]
        m[-1] += w - sum(m)
        fila = []
        for c in (0.5, 1.0, 2.0):
            mx = 0.0
            for _ in range(20):
                ws = [1.0 + random.uniform(-c, c) / k for _ in range(3)]
                v = abs(coef_tilteado(M, m, ws, s))
                mx = max(mx, v / beta_bound(k, w))
            fila.append(mx)
            peor_por_c[c].append(mx)
        print(f"{k:>4} {fila[0]:>9.4f} {fila[1]:>9.4f} {fila[2]:>9.4f}")
    print()
    for c, vals in peor_por_c.items():
        crece = all(vals[i + 1] > vals[i] * 1.15 for i in range(len(vals) - 1))
        print(f"c={c}: max sobre k = {max(vals):.4f}; crece sostenido con k: {crece}"
              + ("  !! LEMA EN DUDA" if crece else "  -> acotado, consistente con C(c)"))


if __name__ == "__main__":
    main()
