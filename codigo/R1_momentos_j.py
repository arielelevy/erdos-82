"""ESTABILIDAD por NIVEL j = 1, 2, 3 — y el momento que hace falta en cada uno.

LA IDENTIDAD (R1_familia_unica, ya en el repo). Con r_i la fila i de A sobre F2:
    f_W  :=  (1/m) sum_v (-1)^{XOR_{i in W} A_iv}  =  1 - 2*wt(XOR_{i in W} r_i)/m
y el enunciado de nivel j que la cadena necesita es un CONTEO:
    #{ W : |W| = j,  |f_W| >= theta }  =  O(m polylog)      con theta = 1 - 2/log2 m

★ LA DERIVACION NUEVA: QUE MOMENTO HACE FALTA. Genericamente f_W ~ N(0, 1/m) (suma de m
signos casi independientes sobre m), asi que el momento 2k vale ~ (2k-1)!!/m^k y Markov da
    #{|f_W| >= theta}  <=  C(m,j) * M_2k / theta^{2k}   ~   m^j / (j! m^k)
y pedir que eso sea O(m) obliga  k = j - 1:
    j = 1  ⟹  k = 0   trivial               (y el enunciado es el Lema 2 = Turan, PROBADO)
    j = 2  ⟹  k = 1   SEGUNDO momento       (= la identidad Krawtchouk = casi-gemelos, CERRADO
                                              hoy condicional a B_spec)
    j = 3  ⟹  k = 2   CUARTO momento        ← el objeto nuevo, y es de la familia tr(X^4),
                                              que (RAM) ya tiene probada (lema B.1/B.2)
⟹ explica POR QUE j=2 salio con el segundo momento y dice exactamente que falta en j=3.

Este script mide los momentos y los compara con las cotas de Markov y con el conteo real.

─────────────────────────────────────────────────────────────────────────────────
CRITERIOS, FIJADOS ANTES DE CORRER
 (M-1) CONTROL DE VERDAD: para gnp, M_2 ~ 1/m y M_4 ~ 3/m^2 (gaussiano) dentro de un factor
       1,5. Si no, la normalizacion esta mal y no se lee nada mas.
 (M-2) DIENTES: explotado (m/2 pares de gemelos plantados) tiene que dar conteo j=2 ~ m y
       M_2(j=2) muy por encima de 1/m. Si un host con gemelos no mueve el nivel 2, el
       observable no discrimina.
 (M-3) VEREDICTO: la cota de Markov con el momento k = j-1 tiene que dar O(m) para j=3 en los
       hosts EN CLASE (gnp, aks, y los adversariales j3_* con hom certificado), y el conteo
       real tiene que quedar por debajo. Si la cota con k=2 da m^2 o mas, el momento cuarto
       NO alcanza y hace falta k=3.
 (M-4) ESCALADO: m = 128 y 256. Se reporta el exponente de cada cantidad.
─────────────────────────────────────────────────────────────────────────────────
"""
import itertools
import json
import math
import sys
import time


def leer(path):
    ls = [l.strip() for l in open(path) if l.strip()]
    m = int(ls[0])
    filas = []
    for i in range(m):
        filas.append(int(ls[1 + i][::-1], 2))
    return filas, m


def gnp(m, seed):
    import random
    rng = random.Random(seed)
    f = [0] * m
    for i in range(m):
        for j in range(i + 1, m):
            if rng.random() < 0.5:
                f[i] |= 1 << j
                f[j] |= 1 << i
    return f


def aks(m, seed):
    import random
    rng = random.Random(seed)
    p = [0.25 + i / (2.0 * m) for i in range(m)]
    f = [0] * m
    for i in range(m):
        for j in range(i + 1, m):
            if rng.random() < (p[i] + p[j]) / 2:
                f[i] |= 1 << j
                f[j] |= 1 << i
    return f


def explotado(m, seed):
    import random
    rng = random.Random(seed)
    h = m // 2
    b = gnp(h, seed)
    f = [0] * m
    for i in range(h):
        for j in range(h):
            if (b[i] >> j) & 1:
                for x in (2 * i, 2 * i + 1):
                    for y in (2 * j, 2 * j + 1):
                        f[x] |= 1 << y
    return f


def analizar(filas, m, j, theta):
    """momentos y conteo exactos sobre TODOS los W de tamano j."""
    s2 = s4 = s6 = 0.0
    cnt = 0
    n = 0
    for W in itertools.combinations(range(m), j):
        x = 0
        for i in W:
            x ^= filas[i]
        f = 1.0 - 2.0 * bin(x).count("1") / m
        f2 = f * f
        s2 += f2
        s4 += f2 * f2
        s6 += f2 * f2 * f2
        if abs(f) >= theta:
            cnt += 1
        n += 1
    return dict(j=j, n=n, M2=s2 / n, M4=s4 / n, M6=s6 / n, conteo=cnt,
                markov2=s2 / theta ** 2, markov4=s4 / theta ** 4, markov6=s6 / theta ** 6)


def main():
    salida = sys.argv[1] if len(sys.argv) > 1 else "momentos_j.json"
    casos = []
    for m in (128, 256):
        casos += [("gnp", m, lambda mm=m: gnp(mm, 82)),
                  ("aks", m, lambda mm=m: aks(mm, 82)),
                  ("explotado", m, lambda mm=m: explotado(mm, 82))]
    casos.append(("j3_m128_d9", 128, lambda: leer("j3_m128_d9.txt")[0]))
    casos.append(("j3_m256_d11", 256, lambda: leer("j3_m256_d11.txt")[0]))
    casos.append(("B_adv_m128", 128, lambda: leer("rec2_128_clase.txt")[0]))
    casos.append(("B_adv_m256", 256, lambda: leer("rec2_256_clase.txt")[0]))
    res = []
    print(f"{'host':>12} {'m':>5} {'j':>2} {'#W':>10} {'M2*m':>8} {'M4*m^2':>8} "
          f"{'conteo':>8} {'Markov k=j-1':>13} {'/m':>8}")
    for (nb, m, f) in casos:
        filas = f()
        theta = 1.0 - 2.0 / math.log2(m)
        for j in (1, 2, 3):
            t0 = time.time()
            r = analizar(filas, m, j, theta)
            mk = {1: r["conteo"], 2: r["markov2"], 3: r["markov4"]}[j]
            r.update(host=nb, m=m, theta=theta, markov_kj=mk, seg=time.time() - t0)
            res.append(r)
            print(f"{nb:>12} {m:>5} {j:>2} {r['n']:>10} {r['M2']*m:>8.3f} "
                  f"{r['M4']*m*m:>8.3f} {r['conteo']:>8} {mk:>13.4g} {mk/m:>8.3f}"
                  f"   ({r['seg']:.0f}s)")
            with open(salida, "w") as fh:
                json.dump(res, fh, indent=1)
            sys.stdout.flush()
    print("\n(M-1) gnp: M2*m ~ 1 y M4*m^2 ~ 3 (gaussiano)")
    print("(M-2) explotado: conteo j=2 ~ m")
    print("(M-3) j=3: Markov con el CUARTO momento tiene que dar O(m)")


if __name__ == "__main__":
    main()
