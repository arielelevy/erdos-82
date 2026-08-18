"""EL ADVERSARIO PROPIO DE (B): recocer un host para SUPRIMIR el conteo de patrones.

DE DONDE VIENE. R1_B_sobrevive midio (B) en la banda y sobrevivio, pero contra hosts recocidos
para OTRO objetivo (el conteo j=3 de la familia F2). Falta el adversario propio.

EL PROBLEMA DE INSTRUMENTO. El observable real —d_min sobre ternas (S,v,r) FACTIBLES— cuesta
40-300 s por host (hay que cazar conjuntos de spread chico): imposible dentro de un recocido.

EL SUSTITUTO, en las MISMAS UNIDADES:
    D(G) = E_{R,tau} [ min_w Hamming( A_w|_R , tau ) ]
sobre (y-1)-conjuntos R al azar y tau al azar de peso r = (y-1)//2. Es el mismo objeto que el
observable real, promediado sobre TODOS los tau en vez del que el host determina: si el
adversario no puede alejar a todos los patrones prescritos posibles, tampoco al verdadero.

MOVIMIENTOS FUERTES, a proposito. La palanca del adversario es hacer COLISIONAR las filas sobre
conjuntos chicos (2cliques: ~2 patrones distintos ⟹ d_min = (y-1)/2). Asi que ademas del flip de
arista se le dan movimientos de COPIA DE FILA (fabricar casi-gemelos), que es exactamente su
palanca. Si con esos movimientos y sin restriccion sube y con restriccion no, el "no encontro"
significa algo.

PREDICCION, DECLARADA ANTES DE MEDIR: dos filas que coinciden en muchos conjuntos son
casi-gemelos, y eso es lo que (CASI-GEMELOS)/B_spec controla ⟹ predigo subida GRANDE sin
restriccion (> 2 bits) y CHICA con hom <= k (< 0,5 bits).

─────────────────────────────────────────────────────────────────────────────────
CRITERIOS, FIJADOS ANTES DE CORRER
 (Z-1) CONTROL DE PODER, obligatorio: la corrida SIN restriccion tiene que subir D >= 2 bits
       sobre gnp. Si no, el recocido no tiene poder y un "no encontro" con restriccion NO
       SIGNIFICA NADA. (Cazo dos disenos muertos el 17/08.)
 (Z-2) hom CERTIFICADO por CP-SAT en todo host cuyo numero se lea: el greedy es cota INFERIOR
       y el optimizador lo explota (tres mordidas registradas el 17/08).
 (Z-3) VEREDICTO con el instrumento REAL sobre el finalista:
         delta_real < 0,3 bits ⟹ (B) sobrevive al adversario PROPIO
         delta_real > 1,0 bits ⟹ (B) suprimida, la ruta de switchings muere
 (Z-4) ESCALADO: m = 128 y m = 256.
 (Z-5) el sustituto tiene que CORRELACIONAR con el real: se reportan los dos para gnp,
       2cliques y el finalista. Si no correlacionan, el sustituto no sirve.
─────────────────────────────────────────────────────────────────────────────────
"""
import json
import math
import sys
import time

import numpy as np


def gnp(m, seed):
    r = np.random.default_rng(seed)
    A = r.random((m, m)) < 0.5
    A = np.triu(A, 1)
    return A | A.T


def dos_cliques(m):
    h = m // 2
    A = np.zeros((m, m), dtype=bool)
    A[:h, :h] = True
    A[h:, h:] = True
    np.fill_diagonal(A, False)
    return A


def umbral(m):
    i = np.arange(m)
    A = (i[:, None] + i[None, :]) > m
    np.fill_diagonal(A, False)
    return A


def blowup(m, t, seed, interno="indep"):
    """H = gnp(t) inflado: cada vertice -> m/t copias. Si interno='indep' cada clase es un
    INDEPENDIENTE de tamano m/t (⟹ alpha >= m/t); si 'clique', un clique (⟹ omega >= m/t).
    Con t = m/k la clase queda justo en el borde de la hipotesis."""
    H = gnp(t, seed)
    s = m // t
    A = np.kron(H, np.ones((s, s), dtype=bool))
    if interno == "clique":
        for i in range(t):
            A[i*s:(i+1)*s, i*s:(i+1)*s] = True
    else:
        for i in range(t):
            A[i*s:(i+1)*s, i*s:(i+1)*s] = False
    np.fill_diagonal(A, False)
    if A.shape[0] < m:                      # relleno si t no divide a m
        falta = m - A.shape[0]
        B = np.zeros((m, m), dtype=bool)
        B[:A.shape[0], :A.shape[0]] = A
        g = gnp(m, seed + 9)
        B[A.shape[0]:, :] = g[A.shape[0]:, :]
        B[:, A.shape[0]:] = g[:, A.shape[0]:]
        np.fill_diagonal(B, False)
        A = B
    return A


def arrancar(nombre, m, k, seed):
    if nombre == "gnp":
        return gnp(m, seed + 1)
    if nombre == "2cliques":
        return dos_cliques(m)
    if nombre == "umbral":
        return umbral(m)
    if nombre.startswith("blowup"):
        t = int(nombre[6:]) if len(nombre) > 6 else max(2, m // k)
        return blowup(m, t, seed + 3, "indep")
    if nombre.startswith("blowc"):
        t = int(nombre[5:]) if len(nombre) > 5 else max(2, m // k)
        return blowup(m, t, seed + 3, "clique")
    raise ValueError(nombre)


class Obj:
    """D(G) vectorizado sobre un pool fijo de (R,tau) — numeros aleatorios comunes."""

    def __init__(self, m, y, npares, rng):
        self.m, self.y, self.n = m, y, npares
        self.Rs = np.array([rng.choice(m, size=y - 1, replace=False)
                            for _ in range(npares)])
        r = (y - 1) // 2
        self.taus = np.zeros((npares, y - 1), dtype=bool)
        for i in range(npares):
            self.taus[i, rng.choice(y - 1, size=r, replace=False)] = True
        self.flat = self.Rs.reshape(-1)
        self.tb = self.taus[None, :, :]

    def __call__(self, A):
        sub = A[:, self.flat].reshape(self.m, self.n, self.y - 1)
        d = (sub != self.tb).sum(axis=2)
        return float(d.min(axis=0).mean())


def hom_greedy(A, reps, rng):
    """cota INFERIOR de hom: max clique y max independiente por greedy con ordenes al azar."""
    m = A.shape[0]
    mejor = 0
    for _ in range(reps):
        for compl in (False, True):
            B = ~A if compl else A
            cl = []
            for v in rng.permutation(m):
                ok = True
                for u in cl:
                    if not B[v, u]:
                        ok = False
                        break
                if ok:
                    cl.append(v)
            if len(cl) > mejor:
                mejor = len(cl)
    return mejor


def es_homogeneo(A, S):
    """verifica en O(|S|^2) si S es clique o independiente."""
    sub = A[np.ix_(S, S)]
    n = len(S)
    tot = int(sub.sum())
    return tot == n * (n - 1) or tot == 0


class HomGuard:
    """Plano de corte: recuerda los conjuntos homogeneos ya encontrados y los re-chequea
    barato antes de gastar greedy. El greedy solo es cota INFERIOR y el optimizador lo
    explota (mordio CUATRO veces); la memoria de violaciones lo hace mucho mas difícil."""

    def __init__(self, k, reps=6, tope=400):
        self.k, self.reps, self.tope = k, reps, tope
        self.viol = []

    def cota(self, A, rng):
        peor = 0
        vivos = []
        for S in self.viol:
            if es_homogeneo(A, S):
                vivos.append(S)
                if len(S) > peor:
                    peor = len(S)
        self.viol = vivos[-self.tope:]
        if peor > self.k:
            return peor
        h = hom_greedy_set(A, self.reps, rng)
        if len(h) > peor:
            peor = len(h)
        if len(h) > self.k:
            self.viol.append(h)
        return peor


def hom_greedy_set(A, reps, rng):
    m = A.shape[0]
    mejor = []
    for _ in range(reps):
        for compl in (False, True):
            B = ~A if compl else A
            cl = []
            for v in rng.permutation(m):
                ok = True
                for u in cl:
                    if not B[v, u]:
                        ok = False
                        break
                if ok:
                    cl.append(v)
            if len(cl) > len(mejor):
                mejor = cl
    return mejor


def mover(A, m, rng):
    """devuelve una funcion de deshacer. Tres tipos: flip, copia parcial, copia total."""
    u = rng.integers(0, m)
    p = rng.random()
    if p < 0.45:                                   # flip de arista
        v = rng.integers(0, m)
        while v == u:
            v = rng.integers(0, m)
        A[u, v] = ~A[u, v]
        A[v, u] = A[u, v]
        return lambda: (A.__setitem__((u, v), ~A[u, v]),
                        A.__setitem__((v, u), A[u, v]))
    v = rng.integers(0, m)
    while v == u:
        v = rng.integers(0, m)
    frac = 0.25 if p < 0.8 else 1.0                # copia parcial o total (casi-gemelos)
    cols = rng.random(m) < frac
    cols[u] = False
    cols[v] = False
    viejo = A[u, cols].copy()
    idx = np.nonzero(cols)[0]
    A[u, idx] = A[v, idx]
    A[idx, u] = A[u, idx]

    def deshacer():
        A[u, idx] = viejo
        A[idx, u] = viejo
    return deshacer


def recocer(m, y, k, pasos, restringir, seed, obj_rec, A0, T0=0.8, T1=0.01):
    rng = np.random.default_rng(seed)
    A = A0.copy()
    D = obj_rec(A)
    guard = HomGuard(k) if restringir else None
    hg = guard.cota(A, rng) if restringir else 0
    pen = lambda h: 40.0 * max(0, h - k)
    o = D - pen(hg)
    hist = []
    for t in range(pasos):
        T = T0 * (T1 / T0) ** (t / max(1, pasos - 1))
        des = mover(A, m, rng)
        D2 = obj_rec(A)
        if D2 < D - 0.06:                     # rechazo rapido: no gasta hom_greedy
            des()
            continue
        hg2 = guard.cota(A, rng) if restringir else 0
        o2 = D2 - pen(hg2)
        if o2 >= o or rng.random() < math.exp(min(0.0, (o2 - o) / T)):
            D, o, hg = D2, o2, hg2
        else:
            des()
        if (t + 1) % max(1, pasos // 15) == 0:
            hist.append((t + 1, round(D, 4), int(hg)))
            print(f"    paso {t+1:>7}  D={D:.4f}  hom_greedy={hg}  T={T:.3f}", flush=True)
    return A, D, hg, hist


def guardar(A, path):
    m = A.shape[0]
    with open(path, "w") as f:
        f.write(f"{m}\n")
        for i in range(m):
            f.write("".join("1" if A[i, j] else "0" for j in range(m)) + "\n")


def main():
    m, y, pasos = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    modo, salida = sys.argv[4], sys.argv[5]
    inicio = sys.argv[6] if len(sys.argv) > 6 else "gnp"
    semilla = int(sys.argv[7]) if len(sys.argv) > 7 else 1234
    k = math.ceil(2 * math.log2(m))
    ev = Obj(m, y, 1200, np.random.default_rng(7))          # pool de EVALUACION
    rec = Obj(m, y, 400, np.random.default_rng(555))         # pool de RECOCIDO (distinto)
    base = ev(gnp(m, 82))
    dosc = ev(dos_cliques(m))
    print(f"m={m} y={y} k={k} modo={modo} pasos={pasos}  D(gnp)={base:.4f}  "
          f"D(2cliques)={dosc:.4f}", flush=True)
    t0 = time.time()
    A0 = arrancar(inicio, m, k, semilla)
    print(f"  arranque={inicio} semilla={semilla}  D(inicio)={ev(A0):.4f}  "
          f"hom_greedy(inicio)={hom_greedy(A0, 20, np.random.default_rng(3))}", flush=True)
    A, D, hg, hist = recocer(m, y, k, pasos, modo == "clase", semilla, rec, A0)
    Dev = ev(A)
    hgf = hom_greedy(A, 80, np.random.default_rng(99))
    guardar(A, salida.replace(".json", ".txt"))
    r = dict(m=m, y=y, k=k, modo=modo, pasos=pasos, inicio=inicio, semilla=semilla, D_gnp=base, D_2cliques=dosc,
             D_final=Dev, subida=Dev - base, hom_greedy_final=hgf, hist=hist,
             seg=time.time() - t0, host=salida.replace(".json", ".txt"))
    print(f"\nFINAL m={m} modo={modo} ini={inicio} sem={semilla}: D={Dev:.4f}  subida sobre gnp={Dev-base:+.4f} bits  "
          f"hom_greedy={hgf} (k={k})  D(2cliques)={dosc:.4f}  ({r['seg']:.0f}s)")
    print("  ⚠ hom_greedy es cota INFERIOR: certificar con CP-SAT antes de leer (Z-2)")
    with open(salida, "w") as f:
        json.dump(r, f, indent=1)


if __name__ == "__main__":
    main()
