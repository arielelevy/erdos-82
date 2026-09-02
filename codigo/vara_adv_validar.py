"""(A-0) Validacion del port Julia (vara_adversario_host.jl) contra el instrumento Python
(vara_1r_host.py): mismo host, mismas celdas => T por tau y #F IDENTICOS, tolerancia 0.

Genera 2 hosts gnp (m=28, 32) y 8 celdas cada uno, escribe host/celdas en texto, computa
la referencia con el predicado de medir_host copiado literal, corre el Julia en modo
validar y compara linea a linea. Cualquier diferencia => FALLA (y nada del adversario se lee).
"""
import itertools
import os
import random
import subprocess
import sys

JULIA = "C:/Users/ArielLevy/AppData/Local/Programs/Julia-1.12.6/bin/julia.exe"
AQUI = os.path.dirname(os.path.abspath(__file__))
TMP = os.path.join(AQUI, "resultados_funsearch", "adv_validar")


def gnp(m, seed):
    rng = random.Random(seed)
    A = [[0] * m for _ in range(m)]
    for i in range(m):
        for j in range(i + 1, m):
            if rng.random() < 0.5:
                A[i][j] = A[j][i] = 1
    return A


def medir_celda_py(A, a, b, J0, k, w):
    """Copia literal del cuerpo de medir_host (vara_1r_host.py), para UNA celda."""
    m = len(A)
    adj = [sum(A[u][v] << v for v in range(m)) for u in range(m)]
    pop = int.bit_count
    resto = [v for v in range(m) if v not in (a, b)]
    libres = [v for v in resto if v not in J0]
    J0mask = sum(1 << v for v in J0)
    S = {}
    nF = 0
    for combo in itertools.combinations(libres, k - w):
        Fmask = J0mask
        for v in combo:
            Fmask |= 1 << v
        alpha = pop(adj[a] & Fmask)
        beta = pop(adj[b] & Fmask)
        delta = alpha - beta
        if delta > 1 or delta < -1:
            continue
        Fv = list(J0) + list(combo)
        degs = [pop(adj[u] & Fmask) for u in Fv]
        au = [(adj[a] >> u) & 1 for u in Fv]
        bu = [(adj[b] >> u) & 1 for u in Fv]
        cand = ((0, 1),) if delta == 1 else ((1, 0),) if delta == -1 else ((0, 0), (1, 1))
        hit = None
        for pa, pb in cand:
            q = alpha + pa
            s = 0
            ok = True
            for i in range(k):
                ti = q + 1 - (degs[i] + au[i] + bu[i])
                if ti != 0 and ti != 1:
                    ok = False
                    break
                s += ti
            if ok and s + pa + pb == q + 1:
                hit = (pa, pb)
                break
        if hit is None:
            continue
        sg = -1 if (sum(pop(adj[i] & Fmask) for i in J0) & 1) else 1
        key = (delta, hit[0])
        S[key] = S.get(key, 0) + sg
        nF += 1
    Ts = []
    for tau in range(4):
        t1, t2 = tau & 1, (tau >> 1) & 1
        T = 0
        for (delta, pa), ssum in S.items():
            pb = {1: 1, -1: 0, 0: pa}[delta]
            sig = -1 if (((w + t1) * pa + t2 * pb) & 1) else 1
            T += sig * ssum
        Ts.append(T)
    return Ts, nF


def main():
    os.makedirs(TMP, exist_ok=True)
    k, w = 6, 2
    fallas = 0
    total = 0
    for m, seed in ((28, 11), (32, 12)):
        A = gnp(m, seed)
        hp = os.path.join(TMP, f"host_m{m}.txt")
        with open(hp, "w") as f:
            f.write(f"{m}\n")
            for i in range(m):
                f.write("".join(str(x) for x in A[i]) + "\n")
        rng = random.Random(seed + 500)
        celdas = []
        for _ in range(8):
            a, b = rng.sample(range(m), 2)
            resto = [v for v in range(m) if v not in (a, b)]
            J0 = rng.sample(resto, w)
            celdas.append((a, b, J0))
        cp = os.path.join(TMP, f"celdas_m{m}.txt")
        with open(cp, "w") as f:
            for a, b, J0 in celdas:
                f.write(" ".join(str(x) for x in [a, b] + J0) + "\n")
        ref = [medir_celda_py(A, a, b, J0, k, w) for a, b, J0 in celdas]
        out = subprocess.run([JULIA, os.path.join(AQUI, "vara_adversario_host.jl"), "validar",
                              "--host", hp, "--celdas", cp, "--k", str(k), "--w", str(w)],
                             capture_output=True, text=True)
        if out.returncode != 0:
            print("julia fallo:", out.stderr)
            sys.exit(2)
        lines = [l for l in out.stdout.strip().splitlines() if l.strip()]
        for (Ts, nF), ln in zip(ref, lines):
            got = [int(x) for x in ln.split()]
            total += 1
            ok = got[:4] == Ts and got[4] == nF
            if not ok:
                fallas += 1
            print(f"m={m}  py T={Ts} nF={nF}   jl T={got[:4]} nF={got[4]}   {'OK' if ok else '!! FALLA'}")
    print(f"\n(A-0) {total} celdas comparadas, {fallas} fallas  ->  {'PORT VALIDADO (tolerancia 0)' if fallas == 0 else 'FALLA: NO LEER NADA'}")
    sys.exit(0 if fallas == 0 else 1)


if __name__ == "__main__":
    main()
