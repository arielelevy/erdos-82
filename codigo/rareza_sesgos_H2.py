"""(RB) Rareza de sesgos de TODO orden desde (H2), y uniformidad k-local de patrones por Parseval.

Identidad (En-K del repo, aqui re-verificada):   sum_{|J|=j} bias_J^2 = (1/m^2) sum_{u,v} K_j(N_uv; m),
   bias_J = (1/m) |sum_u prod_{i in J} sigma_ui|, sigma = 1-2A,  N_uv = dist. Hamming(fila u, fila v).
Cota:  avg_J bias_J^2 <= 1/m + (1/(m^2 C(m,j))) sum_{u != v} |K_j(N_uv;m)|,  con |K_j|/C(m,j) <= W1(beta_uv)
       W1(beta) := e*sqrt(j)*exp(j^2/(m-j)) * max(|beta|, sqrt(2j/m))^j  (Corolario W1 del repo)
       y sum_{u!=v} beta_uv^2 = ||sigma sigma^T||_F^2/m^2 - 1 <= ||sigma||_op^2 ... (H2): B = ||X~||_op^2/m.
Parseval sobre patrones de un k-conjunto S:  (1/2^s) sum_pi (N_S(pi)/(M/2^s) - 1)^2 = sum_{J subset S, J != 0} bias_J^2
   => RMS relativo de los conteos de patrones sobre S = sqrt(sum_{J subset S} bias_J^2).

CRITERIOS, FIJADOS ANTES DE MEDIR
 (RB-1) identidad exacta (enteros) en hosts chicos (m<=14), j<=5: 0 fallas.
 (RB-2) avg_J bias_J^2 medido (enumeracion) vs cota W1: cota >= medido en TODOS los (host, j).
 (RB-3) escalado: avg_J bias_J^2 * m en gnp ~ O(1) constante (la cota da e*sqrt(j)*B_sigma/m con B_sigma~4);
        en hosts estructurados (twin, adv) sube pero sigue <= cota.
 (RB-4) Parseval: para S al azar de tamano s=k+2, RMS relativo de conteos de patrones medido directamente
        (contando vertices por patron) == sqrt(sum_{J subset S} bias_J^2) (identidad, tolerancia 1e-9), y su
        mediana sobre S se reporta contra sqrt(2^s * avg bias^2) (la cota de primer momento).
Uso: python rareza_sesgos_H2.py host.txt [...] [--jmax 5] [--s 8]
"""
import argparse
import itertools
import math
import os
import random

import numpy as np


def leer(path):
    ls = [l.strip() for l in open(path) if l.strip()]
    m = int(ls[0])
    A = np.array([[1 if c == '1' else 0 for c in ls[1 + i][:m]] for i in range(m)])
    return np.maximum(A, A.T)


def kraw(j, N, m):
    return sum((-1) ** l * math.comb(N, l) * math.comb(m - N, j - l) for l in range(0, j + 1))


def biases(sig, j):
    """array de bias_J (con signo) para todos los J de tamano j (sig: m x m de +-1)."""
    m = sig.shape[0]
    out = []
    for J in itertools.combinations(range(m), j):
        out.append(np.prod(sig[:, list(J)], axis=1).sum() / m)
    return np.array(out)


def analizar(nombre, A, jmax, s, nS, rng):
    m = len(A)
    sig = 1 - 2 * A
    # Hamming entre filas
    N = np.array([[int((A[u] != A[v]).sum()) for v in range(m)] for u in range(m)])
    beta = 1 - 2 * N / m
    # espectro de la centrada por columna (H2) y de la de signos
    X = sig - sig.mean(axis=0, keepdims=True)
    Bx = np.linalg.norm(X, 2) ** 2 / m
    Bs = np.linalg.norm(sig.astype(float), 2) ** 2 / m
    print(f"== {nombre}: m={m} dens={A.sum()/(m*(m-1)):.3f} B_spec(centrada)={Bx:.2f} B_sigma={Bs:.2f} "
          f"sum_(u!=v) beta^2={((beta**2).sum()-m):.2f}  max|beta|={np.abs(beta - np.eye(m)).max():.3f}")
    for j in range(2, jmax + 1):
        Cmj = math.comb(m, j)
        # identidad En-K
        ident = sum(kraw(j, N[u, v], m) for u in range(m) for v in range(m)) / m ** 2 / Cmj
        # cota W1
        w1 = 0.0
        for u in range(m):
            for v in range(m):
                if u == v:
                    continue
                w1 += math.e * math.sqrt(j) * math.exp(j * j / (m - j)) * max(abs(beta[u, v]), math.sqrt(2 * j / m)) ** j
        cota = 1 / m + w1 / m ** 2
        if Cmj <= 3_000_000:
            b = biases(sig, j)
            med = (b ** 2).mean()
            frac = {t: float((np.abs(b) >= t).mean()) for t in (0.3, 0.5, 0.7)}
            ok = "OK" if abs(med - ident) < 1e-9 else "!! IDENTIDAD FALLA"
            print(f"   j={j}: avg bias^2 = {med:.3e} (identidad {ident:.3e} {ok})  cota W1 = {cota:.3e}  "
                  f"{'<= OK' if med <= cota + 1e-12 else '!! VIOLA'}  | avg*m = {med*m:.2f} | frac>=0.3: {frac[0.3]:.4f}  >=0.5: {frac[0.5]:.5f}  >=0.7: {frac[0.7]:.5f}")
        else:
            print(f"   j={j}: avg bias^2 (identidad) = {ident:.3e}  cota W1 = {cota:.3e}  avg*m = {ident*m:.2f}")
    # Parseval sobre patrones de S
    rms_dir, rms_par = [], []
    for _ in range(nS):
        S = sorted(rng.sample(range(m), s))
        pats = {}
        for u in range(m):
            key = tuple(int(A[u][i]) for i in S)
            pats[key] = pats.get(key, 0) + 1
        base = m / 2 ** s
        dev2 = sum((pats.get(key, 0) / base - 1) ** 2 for key in itertools.product((0, 1), repeat=s)) / 2 ** s
        rms_dir.append(math.sqrt(dev2))
        tot = 0.0
        for jj in range(1, s + 1):
            for J in itertools.combinations(S, jj):
                tot += (np.prod(sig[:, list(J)], axis=1).sum() / m) ** 2
        rms_par.append(math.sqrt(tot))
    rms_dir, rms_par = np.array(rms_dir), np.array(rms_par)
    print(f"   (RB-4) Parseval s={s}: max|RMS_directo - sqrt(sum bias^2)| = {np.abs(rms_dir-rms_par).max():.2e}; "
          f"RMS relativo de conteos de patrones: med={np.median(rms_dir):.3f} max={rms_dir.max():.3f}  (M/2^s = {m/2**s:.2f})")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("hosts", nargs="*")
    ap.add_argument("--jmax", type=int, default=5)
    ap.add_argument("--s", type=int, default=8)
    ap.add_argument("--nS", type=int, default=40)
    a = ap.parse_args()
    rng = random.Random(1)
    # (RB-1) identidad exacta en hosts chicos
    fallas = 0
    for m in (10, 12, 14):
        for seed in range(3):
            r2 = random.Random(100 * m + seed)
            A = np.zeros((m, m), int)
            for i in range(m):
                for j in range(i + 1, m):
                    if r2.random() < 0.5:
                        A[i, j] = A[j, i] = 1
            sig = 1 - 2 * A
            N = np.array([[int((A[u] != A[v]).sum()) for v in range(m)] for u in range(m)])
            for j in range(1, 6):
                lhs = sum(int(np.prod(sig[:, list(J)], axis=1).sum()) ** 2 for J in itertools.combinations(range(m), j))
                rhs = sum(kraw(j, N[u, v], m) for u in range(m) for v in range(m))
                if lhs != rhs:
                    fallas += 1
    print(f"(RB-1) identidad En-K en enteros, m=10,12,14 x 3 seeds x j=1..5: {fallas} fallas")
    for h in a.hosts:
        analizar(os.path.basename(h).replace("_final.txt", "").replace(".txt", ""), leer(h), a.jmax, a.s, a.nS, rng)
    for m in (28, 48):
        r2 = random.Random(7 + m)
        G = np.zeros((m, m), int)
        for i in range(m):
            for j in range(i + 1, m):
                if r2.random() < 0.5:
                    G[i, j] = G[j, i] = 1
        analizar(f"gnp_m{m}", G, a.jmax if m <= 32 else 4, a.s, a.nS, rng)


if __name__ == "__main__":
    main()
