"""LA PREGUNTA DECISIVA, con los datos que YA estan: en los w MEDIOS, rho_eff crece con k?

Perfiles Lambda_w medidos (sigma_celda, modo vm), k = 3..7, gnp y spread.
rho_eff(w,k) = Lambda_w^{1/(2(k-w))}.

En w=1 la DFT mostro rho_eff creciendo 0,862 -> 0,945 (k=24..80) => tiende a 1.
Aca miro si en los w medios pasa lo mismo en el rango que hay.
"""
GNP = {3: [0.26, 0.03, 0.57, 1.0],
       4: [0.25, 0.05, 0.22, 0.65, 1.0],
       5: [0.26, 0.02, 0.01, 0.12, 0.64, 1.0],
       6: [0.26, 0.02, 0.02, 0.05, 0.23, 0.66, 1.0],
       7: [0.26, 0.01, 0.005, 0.005, 0.02, 0.21, 0.67, 1.0]}   # 0.0 -> 0.005 (tope de display)
SPR = {3: [0.27, 0.03, 0.64, 1.0],
       4: [0.26, 0.06, 0.25, 0.71, 1.0],
       5: [0.27, 0.02, 0.01, 0.17, 0.68, 1.0],
       6: [0.26, 0.02, 0.02, 0.06, 0.28, 0.72, 1.0],
       7: [0.27, 0.01, 0.005, 0.005, 0.04, 0.28, 0.66, 1.0]}
EPS = 2 ** (1 - 0.0356 / 0.5356) - 1


def rho(lam, w, k):
    j = k - w
    return None if j == 0 else lam ** (1 / (2 * j))


for nombre, D in (("gnp", GNP), ("spread", SPR)):
    print(f"rho_eff(w,k) = Lambda_w^(1/(2(k-w)))   —   {nombre}")
    print("=" * 78)
    print(f"{'k':>3} | " + " ".join(f"w={w}".rjust(7) for w in range(8)))
    for k in sorted(D):
        fila = []
        for w in range(8):
            if w < len(D[k]):
                r = rho(D[k][w], w, k)
                fila.append("  forz." if r is None else f"{r:7.4f}")
            else:
                fila.append("       ")
        print(f"{k:>3} | " + " ".join(fila))
    print()
    # la tendencia en el w medio (redondeando k/2)
    print("  tendencia en el w MEDIO (w = round(k/2)) y en el vecino:")
    for off, etiq in ((0, "w = k/2"), (1, "w = k/2 + 1")):
        pts = []
        for k in sorted(D):
            w = round(k / 2) + off
            if w < k and w < len(D[k]):
                pts.append((k, rho(D[k][w], w, k)))
        txt = "  ".join(f"k={k}:{r:.3f}" for k, r in pts)
        if len(pts) >= 3:
            n = len(pts); mx = sum(p[0] for p in pts)/n; my = sum(p[1] for p in pts)/n
            pend = sum((a-mx)*(b-my) for a, b in pts) / sum((a-mx)**2 for a, _ in pts)
            print(f"    {etiq:>12}: {txt}   pendiente {pend:+.4f}")
        else:
            print(f"    {etiq:>12}: {txt}")
    print()

print("CONTRASTE CON w = 1")
print("=" * 78)
print("  w=1 por DFT (k=24..80): 0,862 0,877 0,889 0,907 0,919 0,932 0,945  pend +0,0011/k")
print("  w=1 aca  (k=3..7):", end=" ")
for nombre, D in (("gnp", GNP),):
    print("  ".join(f"k={k}:{rho(D[k][1],1,k):.3f}" for k in sorted(D)))
print()
print(f"  la vara (T1) es eps = {EPS:.5f}")
