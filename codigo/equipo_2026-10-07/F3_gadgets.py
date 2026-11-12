"""F3 — costo de primalizar: minimo de F(G') sobre gadgets aleatorios. SIN GATE.
Para cada extremal certificado de O2 genera R gadgets W de k = ceil(log2(n+1)) + 1 vertices (cota de
Brignall–Ruskuc–Vatter 2011 mas 1) con codigos aleatorios distintos (sin peso constante) y aristas internas
de W aleatorias (p = 0, 1/2, 1); conserva solo los G' PRIMOS (test de clausura de F3_primos.py) y escribe
las filas como enteros para que F3_F_gadgets.jl calcule F exacto.
Salida: F3_resultados/gadgets_<archivo>.rows  (linea: n_total k  fila_0 ... fila_{n'-1} en decimal)
"""
import sys, os, json, random, math
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from F3_primos import es_primo, leer_edgelist, HERE, OUT

def gadget(A, k, pW, rng):
    n = A.shape[0]; N = n + k
    B = np.zeros((N, N), dtype=np.int8); B[:n, :n] = A
    cods = set()
    while len(cods) < n:
        cods.add(rng.getrandbits(k))
    cods = list(cods); rng.shuffle(cods)
    for j, c in enumerate(cods):
        for i in range(k):
            if (c >> i) & 1: B[j, n + i] = B[n + i, j] = 1
    for i in range(k):
        for i2 in range(i + 1, k):
            if rng.random() < pW: B[n + i, n + i2] = B[n + i2, n + i] = 1
    return B

def main(R=60):
    rng = random.Random(7)
    cert = os.path.join(HERE, "O2_extremales", "certificados.jsonl")
    for line in open(cert):
        d = json.loads(line)
        A = leer_edgelist(os.path.join(HERE, "O2_extremales", d["archivo"]))
        n = A.shape[0]; k = math.ceil(math.log2(n + 1)) + 1
        out = os.path.join(OUT, "gadgets_" + d["archivo"].replace(".edgelist", ".rows"))
        primos = 0; tot = 0
        with open(out, "w") as f:
            for pW in (0.0, 0.5, 1.0):
                for r in range(R):
                    B = gadget(A, k, pW, rng); tot += 1
                    if not es_primo(B): continue
                    primos += 1
                    filas = [int(sum(int(B[i, j]) << j for j in range(n + k))) for i in range(n + k)]
                    f.write(f"{n + k} {k} {pW} " + " ".join(map(str, filas)) + "\n")
        print(json.dumps(dict(archivo=d["archivo"], n=n, k=k, F=d["F_decl"], gadgets=tot, primos=primos)), flush=True)

if __name__ == "__main__":
    main(int(sys.argv[1]) if len(sys.argv) > 1 else 60)
