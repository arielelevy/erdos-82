"""(CASI-GEMELOS) reformulado: es un SEGUNDO MOMENTO, y eso lo pone al alcance del espectro.

LA IDENTIDAD (ya verificada en el repo a 1e-12, R1_teorema_estabilidad §3). Con
Z(S) = sum_u (-1)^{|N(u) cap S|}  (o sea m*g~(S)):

    sum_{u,u'} Khat_t(d(u,u'))  =  E_{|S|=t}[ Z(S)^2 ]

⟹ (CASI-GEMELOS)  <=>  E_S[Z(S)^2] = O(m polylog).  Valor generico: m.

★ POR QUE IMPORTA: es el UNICO blanco del proyecto cuya precision pedida es polylog y no
superpolinomialmente chica. Todo lo demas (los cuatro caminos de (P-2)) peleaba contra
y^{-y/2}. Un segundo momento contra su valor generico es otra categoria de problema.

LA REDUCCION AL ESPECTRO. Con rho(u,u') = 1 - 2 d(u,u')/m y G = M M^T / m la Gram de las
filas +-1 (G_uu = 1, G_uu' = rho):

    #{pares con |rho| >= theta}  <=  (sum_{u!=u'} rho^{2k}) / theta^{2k}   para todo k

y para k = 1 la suma es FROBENIUS = tr(G^2) - m, que es ESPECTRAL:
    tr(G^2) = sum_i lambda_i(G)^2 <= lambda_max(G) * tr(G) = lambda_max(G) * m
⟹ si lambda_max(G) = O(polylog) entonces #{casi-gemelos} = O(m polylog) y (CASI-GEMELOS)
   SALE por Frobenius, en dos lineas.

LA PREGUNTA QUE ESTE SCRIPT DECIDE: lambda_max(G) = sigma_max(M)^2/m, y M = J - 2A tiene una
parte de rango 1 que domina si la densidad no es 1/2. O sea que la ruta cierra para hosts
CENTRADOS y hay que re-centrar para los demas — que es exactamente para lo que esta hecha
la maquinaria (F-recentrado) de (RAM).

─────────────────────────────────────────────────────────────────────────────────
CRITERIOS, FIJADOS ANTES DE CORRER
 (R-1) VERDAD: en gnp, tr(G^2)/m debe ser O(1) (lambda_max(G) ~ 4) y el conteo de casi-gemelos 0.
 (R-2) DIENTES: en aks (perfil heterogeneo, densidad variable) tr(G^2) debe ser Theta(m^2) —
       o sea que la cota de Frobenius se vuelve VACIA sin re-centrar. Si aks NO lo muestra,
       la advertencia sobre el re-centrado esta mal.
 (R-3) VEREDICTO: si la desigualdad #{|rho|>=theta} <= (tr(G^2)-m)/theta^2 se cumple SIEMPRE
       (es una desigualdad, tiene que) y para los hosts centrados da O(m), la reduccion sirve.
─────────────────────────────────────────────────────────────────────────────────
"""
import math
import random
import sys


def gnp(m, rng):
    a = [0] * m
    for i in range(m):
        for j in range(i + 1, m):
            if rng.random() < 0.5:
                a[i] |= 1 << j
                a[j] |= 1 << i
    return a


def host(nb, m, rng):
    if nb == "gnp":
        return gnp(m, rng)
    if nb == "aks":
        a = [0] * m
        p = [0.25 + i / (2 * m) for i in range(m)]
        for i in range(m):
            for j in range(i + 1, m):
                if rng.random() < (p[i] + p[j]) / 2:
                    a[i] |= 1 << j
                    a[j] |= 1 << i
        return a
    if nb == "umbral":
        a = [0] * m
        for i in range(m):
            for j in range(i + 1, m):
                if i + j > m:
                    a[i] |= 1 << j
                    a[j] |= 1 << i
        return a
    if nb == "explotado":
        h = m // 2
        b = gnp(h, rng)
        a = [0] * m
        for i in range(h):
            for j in range(h):
                if (b[i] >> j) & 1:
                    for x in (2 * i, 2 * i + 1):
                        for y in (2 * j, 2 * j + 1):
                            a[x] |= 1 << y
        return a
    if nb == "densa":                     # densidad 3/4: centrado ROTO a proposito
        a = [0] * m
        for i in range(m):
            for j in range(i + 1, m):
                if rng.random() < 0.75:
                    a[i] |= 1 << j
                    a[j] |= 1 << i
        return a
    raise ValueError(nb)


def leer(path):
    ls = [l.strip() for l in open(path) if l.strip()]
    m = int(ls[0])
    a = [0] * m
    for i in range(m):
        for j in range(m):
            if ls[1 + i][j] == "1":
                a[i] |= 1 << j
    return a, m


def medir(a, m, etq):
    y = round(2.125 * math.log2(m))
    t = y - 1
    theta = 1 - 2.0 / math.log2(m)          # |rho| >= theta  <=>  d <= m/log2 m
    s2 = 0.0
    cerca = 0
    for u in range(m):
        au = a[u]
        for v in range(u + 1, m):
            d = bin(au ^ a[v]).count("1")
            r = 1 - 2.0 * d / m
            s2 += r * r
            if abs(r) >= theta:
                cerca += 1
    offdiag = 2 * s2                        # sum_{u != u'}
    trG2 = offdiag + m
    cota = offdiag / theta ** 2
    print(f"{etq:>16} {m:>5} {trG2:>12.4g} {trG2/m:>10.2f} {trG2/m**2:>9.4f} "
          f"{2*cerca:>9} {cota:>12.4g}  {'OK' if 2*cerca <= cota + 1e-9 else 'VIOLA'}")


def main():
    m = int(sys.argv[1]) if len(sys.argv) > 1 else 256
    print(f"(CASI-GEMELOS) espectral   m={m}  theta = 1 - 2/log2(m)")
    print(f"{'host':>16} {'m':>5} {'tr(G^2)':>12} {'/m':>10} {'/m^2':>9} "
          f"{'#casigem':>9} {'cota Frob':>12}")
    for nb in ("gnp", "aks", "densa", "umbral", "explotado"):
        a = host(nb, m, random.Random(hash((nb, m)) % 10 ** 6))
        medir(a, m, nb)
    for f in sys.argv[2:]:
        a, mm = leer(f)
        medir(a, mm, f.split("/")[-1][:16])
    print("\n(R-1) gnp: tr(G^2)/m = O(1) y 0 casi-gemelos")
    print("(R-2) aks/densa: tr(G^2) ~ m^2 ⟹ la cota de Frobenius se VACIA sin re-centrar")
    print("(R-3) la desigualdad #casigem <= (tr(G^2)-m)/theta^2 tiene que dar OK siempre")


if __name__ == "__main__":
    main()
