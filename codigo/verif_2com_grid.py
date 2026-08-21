"""El grid de dos bloques de R1_deloc §4, extendido a los C donde el contraejemplo 2com existe.

Reproduce la tabla de la nota (C = 2,0 / 2,5 / 3,0) como control, y evalua C = 4,4 y 4,8.
"""
import numpy as np


def grid_dos_bloques(cap_lo, cap_hi, npts=41):
    best = (0.0, None)
    betas = np.linspace(0.05, 0.5, 10)
    ps = np.linspace(cap_lo, cap_hi, npts)
    for beta in betas:
        for p1 in ps:
            for p2 in ps:
                for pc in ps:
                    d1 = beta * p1 + (1 - beta) * pc
                    d2 = beta * pc + (1 - beta) * p2
                    S = beta * d1 + (1 - beta) * d2
                    b11 = p1 - d1 * d1 / S
                    b12 = pc - d1 * d2 / S
                    b22 = p2 - d2 * d2 / S
                    Q = np.array([[beta * b11, np.sqrt(beta * (1 - beta)) * b12],
                                  [np.sqrt(beta * (1 - beta)) * b12, (1 - beta) * b22]])
                    k = float(np.abs(np.linalg.eigvalsh(Q)).max())
                    if k > best[0]:
                        best = (k, (round(beta, 3), round(p1, 3), round(p2, 3),
                                    round(pc, 3)))
    return best


print(f"{'C':>5} {'ventana':>20} {'kappa_max':>10} {'vs 0,237':>10}  argmax (beta,p1,p2,pc)")
for C in (2.0, 2.5, 3.0, 3.5, 4.0, 4.4, 4.8, 5.0):
    hi = 2.0 ** (-2.0 / C)
    lo = 1.0 - hi
    k, arg = grid_dos_bloques(lo, hi)
    rel = k / 0.237
    est = "ESCAPA" if k >= 0.237 else f"margen {0.237/k:.2f}x" if k > 0 else "margen inf"
    print(f"{C:5.2f} [{lo:.4f}, {hi:.4f}] {k:10.4f} {rel:9.3f}x  {arg}   {est}")
