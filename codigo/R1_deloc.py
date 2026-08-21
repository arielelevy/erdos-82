"""LA DESLOCALIZACION DEL TOP-r, CUANTIFICADA: dos lemas la prueban salvo en lambda = Theta(m),
y ahi el cap de densidad de la clase capea el residuo por debajo del umbral.

EL MARCO. La cadena deflactada (R1_bspec_falsa_en_clase) es
    #casigem <= Markov(tr(X_d^4)) + #{pares (u,v): aporte del top-r a (B^2)_uv >= m/32}
(el segundo termino cuenta los pares que la deflaccion podria ESCONDER; m/16 es el umbral
de casi-gemelo en unidades de B^2, la mitad va al top-r). B = A - d d^T / 2|E| (modularidad),
X_c = -2B. Lo que era "hipotesis de deslocalizacion" se parte en TRES piezas:

  LEMA E1 (L-infinito gratis; Probado, 2 lineas). Para todo autovector unitario (lambda, v):
      lambda^2 v(u)^2 <= (B^2)_uu = sum_w B_uw^2 <= m
      (porque (B^2)_uu = sum_i lambda_i^2 v_i(u)^2 >= lambda^2 v(u)^2)
    ⟹ "autovector localizado en O(1) coordenadas" es IMPOSIBLE para lambda >> sqrt(m):
    v(u)^2 <= m/lambda^2. El miedo de R1_bspec_falsa (localizacion en O(1)) muere aca.

  LEMA E2 (para lambda <= m^{3/4} no hace falta NINGUNA hipotesis; Probado). Por autovector,
    N_i := #{u : lambda_i^2 v_i(u)^2 >= m/(32r)}  <=  32 r lambda_i^2 / m      (Chebyshev)
    y los pares escondibles son <= (sum_i N_i)^2 <= (32 r^2 lambda_max^2/m)^2.
    Con lambda_max <= m^{3/4}: <= (32 r^2)^2 m = O(m polylog).

  LEMA E3 (la ventana lambda = Theta(m), y el cap de la clase). Un aporte por entrada
    >= m/32 con autovector de perfil w = sqrt(m) v pide kappa^2 w(u)w(v) >= 1/32 con
    kappa = lambda/m; para perfil plano (w ~ 1, que es lo que E1+soporte fuerzan a gran
    escala) eso es kappa >= 1/sqrt(32) = 0,177. Y kappa viene del residuo de modularidad
    de la estructura de comunidades, que la CLASE capea: hom <= C log2 m ⟹ toda comunidad
    Theta(m) tiene densidad en [1 - 2^{-1/C}, 2^{-1/C}] (greedy de clique/independiente:
    clique >= log s/log(1/p)) ⟹ con C = 2,5: p en [0,242, 0,758] ⟹ el residuo por bloques
    (p - d_i d_j/2|E|) queda capeado. ESTE SCRIPT computa el kappa maximo alcanzable por la
    familia de dos bloques bajo ese cap (grid exhaustivo del quotient 2x2) y lo compara
    con 0,177.

─────────────────────────────────────────────────────────────────────────────────
CRITERIOS, FIJADOS ANTES DE CORRER
 (V-1) E1 numerico: max_i max_u lambda_i^2 v_i(u)^2 <= max_u (B^2)_uu en TODOS los hosts
       (es teorema: el chequeo caza bugs).
 (V-2) hosts EN CLASE (gnp, 2com, 4com, aks, explotado, j3, advb, B_adv): pares con aporte
       top-r >= m/32: CERO. (Si explotado flaggea, el flag serian los gemelos REALES
       visibles al espectro — reportar aparte, no es fallo.)
 (V-3) PODER (diente): 2cliques (fuera de clase, kappa = 1/2) tiene que flaggear Theta(m^2)
       pares. Sin esto, los ceros de (V-2) no significan nada.
 (V-4) GRID dos bloques bajo el cap de clase [0,242, 0,758] (todas las densidades):
       kappa_max < 0,177. Prediccion derivada a mano antes de correr: el balanceado con
       cross 1/2 topa en ~0,10; el grid completo puede subir algo pero no llegar a 0,177.
 (V-5) el corner SIN cap (p_cross -> 0, p_in -> 1) tiene que dar kappa -> 1/2 (2cliques):
       control de que el grid mide lo que dice medir.
─────────────────────────────────────────────────────────────────────────────────
"""
import json
import sys
import time

import numpy as np


def leer(path):
    ls = [l.strip() for l in open(path) if l.strip()]
    m = int(ls[0])
    A = np.zeros((m, m), dtype=np.int8)
    for i in range(m):
        A[i] = np.frombuffer(ls[1 + i].encode(), dtype=np.uint8) == ord("1")
    return A


def gnp(m, seed):
    r = np.random.default_rng(seed)
    A = np.triu(r.random((m, m)) < 0.5, 1)
    return (A | A.T).astype(np.int8)


def aks(m, seed):
    r = np.random.default_rng(seed)
    p = 0.25 + np.arange(m) / (2.0 * m)
    A = np.triu(r.random((m, m)) < (p[:, None] + p[None, :]) / 2.0, 1)
    return (A | A.T).astype(np.int8)


def explotado(m, seed):
    r = np.random.default_rng(seed)
    h = m // 2
    B = np.triu(r.random((h, h)) < 0.5, 1)
    B = (B | B.T)
    A = np.kron(B, np.ones((2, 2), dtype=bool))
    np.fill_diagonal(A, False)
    return A.astype(np.int8)


def comunidades(m, dens, seed):
    """bloques iguales con densidades internas dens y cross 1/2.
    ⚠ BUG CORREGIDO (gate B, 21/08): con len(dens)=1 el codigo viejo hacia k=1 => h=m =>
    P[0:m,0:m]=dens[0], o sea un G(m,p) HOMOGENEO en vez de dos comunidades. La fila '2com'
    de R1_deloc_cuantificada §5 midio ese host equivocado. Ahora el numero de bloques es
    len(dens)+1 cuando se pasa una sola densidad (el resto queda a 1/2)."""
    r = np.random.default_rng(seed)
    k = max(2, len(dens))
    h = m // k
    P = np.full((m, m), 0.5)
    for i, p in enumerate(dens):
        P[i * h:(i + 1) * h, i * h:(i + 1) * h] = p
    A = np.triu(r.random((m, m)) < P, 1)
    return (A | A.T).astype(np.int8)


def dos_cliques(m):
    h = m // 2
    A = np.zeros((m, m), dtype=np.int8)
    A[:h, :h] = 1
    A[h:, h:] = 1
    np.fill_diagonal(A, 0)
    return A


def umbral(m):
    i = np.arange(m)
    A = ((i[:, None] + i[None, :]) >= m).astype(np.int8)
    np.fill_diagonal(A, 0)
    return A


def analizar(A, m, r=8):
    d = A.sum(1).astype(np.float64)
    S = d.sum()                                   # 2|E|
    B = A.astype(np.float64) - np.outer(d, d) / S
    lam, V = np.linalg.eigh(B)
    orden = np.argsort(-np.abs(lam))
    lam_r, V_r = lam[orden[:r]], V[:, orden[:r]]
    # (V-1) Lema E1
    B2diag = (B * B).sum(1)
    e1_lhs = float((lam_r[None, :] ** 2 * V_r ** 2).max())
    e1_rhs = float(B2diag.max())
    # aporte del top-r a las entradas de B^2, y pares flaggeados (umbral m/32)
    C = (V_r * lam_r[None, :] ** 2) @ V_r.T
    np.fill_diagonal(C, 0.0)
    flag = int((np.abs(C) >= m / 32.0).sum() // 2)
    aporte_max = float(np.abs(C).max()) / (m / 16.0)   # en unidades del umbral de gemelo
    # N_i del Lema E2 (umbral por autovector: v^2 >= m/(32 r lambda^2))
    N = [int((V_r[:, i] ** 2 >= m / (32.0 * r * lam_r[i] ** 2)).sum()) for i in range(r)]
    return dict(m=m, kappa1=float(np.abs(lam_r[0]) / m), kappa2=float(np.abs(lam_r[1]) / m),
                e1_ok=bool(e1_lhs <= e1_rhs * (1 + 1e-9)),
                flag_pares=flag, aporte_max_rel=aporte_max, sumN=int(sum(N)), N=N)


def grid_dos_bloques(cap_lo, cap_hi, npts=41):
    """kappa maximo del quotient 2x2 de la modularidad esperada, dos bloques."""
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


def main():
    salida = sys.argv[1] if len(sys.argv) > 1 else "deloc.json"
    res = {"hosts": [], "grid": {}}
    casos = [("gnp", 1024, lambda: gnp(1024, 82)),
             ("2com", 2048, lambda: comunidades(2048, [0.75], 82)),
             ("4com", 2048, lambda: comunidades(2048, [0.75, 0.65, 0.55, 0.45], 82)),
             ("aks", 1024, lambda: aks(1024, 82)),
             ("explotado", 1024, lambda: explotado(1024, 82)),
             ("j3_m256_d11", 256, lambda: leer("j3_m256_d11.txt")),
             ("advb_p5000", 256, lambda: leer("advb_j3_m256_piso5000.txt")),
             ("B_adv_m256", 256, lambda: leer("B_adv_m256_clase.txt")),
             ("2cliques", 1024, lambda: dos_cliques(1024)),        # FUERA de clase: diente
             ("umbral", 1024, lambda: umbral(1024))]               # FUERA de clase
    print(f"{'host':>13} {'m':>5} {'kap1':>6} {'kap2':>6} {'E1':>4} {'flags':>8} "
          f"{'aporte/umbral':>13} {'sumN':>5}")
    for nb, m, f in casos:
        t0 = time.time()
        r = analizar(f(), m)
        r["host"] = nb
        r["seg"] = time.time() - t0
        res["hosts"].append(r)
        print(f"{nb:>13} {m:>5} {r['kappa1']:>6.3f} {r['kappa2']:>6.3f} "
              f"{str(r['e1_ok']):>4} {r['flag_pares']:>8} {r['aporte_max_rel']:>13.4f} "
              f"{r['sumN']:>5}  ({r['seg']:.0f}s)")
        with open(salida, "w") as fh:
            json.dump(res, fh, indent=1, default=float)
        sys.stdout.flush()

    print("\n── (V-4) grid dos bloques bajo el cap de clase ──")
    for C in (2.0, 2.5, 3.0):
        lo, hi = 1 - 2 ** (-1 / C), 2 ** (-1 / C)
        k, arg = grid_dos_bloques(lo, hi)
        res["grid"][f"C={C}"] = dict(cap=[lo, hi], kappa_max=k, argmax=arg,
                                     margen=0.17678 / k if k else float("inf"))
        print(f"C = {C}: densidades en [{lo:.3f}, {hi:.3f}]  kappa_max = {k:.4f} "
              f"en {arg}  margen vs 0,1768 = {0.17678 / k:.2f}x")
    k_libre, arg_libre = grid_dos_bloques(0.001, 0.999, npts=61)
    res["grid"]["libre"] = dict(kappa_max=k_libre, argmax=arg_libre)
    print(f"(V-5) SIN cap: kappa_max = {k_libre:.4f} en {arg_libre}  (tiene que ir a ~1/2)")
    with open(salida, "w") as fh:
        json.dump(res, fh, indent=1, default=float)


if __name__ == "__main__":
    main()
