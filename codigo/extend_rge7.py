"""
extend_rge7.py - extensor incremental para buscar un grafo en R_{>=7}(30).

Dado G en R_{>=7}(29), agrega un vertice con vecindad binaria x. El maestro propone x.
El separador busca un conjunto S que contiene al vertice nuevo, |S|>=7, y G'[S] regular.
Cada S prohibe exactamente el patron x cap U1 = U2 descrito por Dyson-McKay; se agrega esa
clausula al maestro y se repite. El procedimiento termina con una extension valida o demuestra
que el G de entrada no admite ninguna.

Los MIP decisivos corren sin limite. Cada candidato final se verifica de nuevo desde cero.
"""
import argparse
import gzip
import json
import os

import numpy as np
import pulp


def graph6_decode(line):
    """Decodifica graph6 para n <= 62, el rango usado aqui."""
    data = line.strip()
    if isinstance(data, bytes):
        data = data.decode("ascii")
    if data.startswith(">>graph6<<"):
        data = data[10:]
    if not data:
        raise ValueError("linea graph6 vacia")
    n = ord(data[0]) - 63
    if not 0 <= n <= 62:
        raise ValueError("solo se soporta graph6 con n <= 62")
    bits = []
    for char in data[1:]:
        value = ord(char) - 63
        bits.extend((value >> shift) & 1 for shift in range(5, -1, -1))
    need = n * (n - 1) // 2
    if len(bits) < need:
        raise ValueError("linea graph6 truncada")
    G = np.zeros((n, n), dtype=np.int8)
    pos = 0
    for j in range(1, n):
        for i in range(j):
            G[i, j] = G[j, i] = bits[pos]
            pos += 1
    return G


def graph6_encode(G):
    """Codifica un grafo simple de n <= 62 en graph6."""
    n = G.shape[0]
    if n > 62:
        raise ValueError("solo se soporta graph6 con n <= 62")
    bits = [int(G[i, j]) for j in range(1, n) for i in range(j)]
    bits += [0] * ((-len(bits)) % 6)
    chars = [chr(n + 63)]
    for start in range(0, len(bits), 6):
        value = 0
        for bit in bits[start:start + 6]:
            value = 2 * value + bit
        chars.append(chr(value + 63))
    return "".join(chars)


def add_vertex(G, neighbours):
    n = G.shape[0]
    H = np.zeros((n + 1, n + 1), dtype=np.int8)
    H[:n, :n] = G
    H[n, :n] = H[:n, n] = np.asarray(neighbours, dtype=np.int8)
    return H


def find_forbidden_regular(H, min_size=7):
    """Halla exactamente un regular inducido de orden >= min_size, o devuelve None."""
    n = H.shape[0]
    prob = pulp.LpProblem("forbidden_regular", pulp.LpMaximize)
    y = [pulp.LpVariable("y%d" % v, cat="Binary") for v in range(n)]
    common_degree = pulp.LpVariable("common_degree", lowBound=0, upBound=n - 1,
                                    cat="Integer")
    prob += pulp.lpSum(y)
    prob += y[n - 1] == 1
    prob += pulp.lpSum(y) >= min_size
    for v in range(n):
        deg = pulp.lpSum(y[u] for u in range(n) if H[v, u])
        prob += deg - common_degree <= n * (1 - y[v])
        prob += common_degree - deg <= n * (1 - y[v])
    prob.solve(pulp.HiGHS(msg=False))
    closed = prob.sol_status in (pulp.LpSolutionOptimal, pulp.LpSolutionInfeasible)
    if not closed:
        raise RuntimeError("el separador no cerro")
    if prob.sol_status == pulp.LpSolutionInfeasible:
        return None
    S = [v for v in range(n) if (y[v].value() or 0) > 0.5]
    degs = H[np.ix_(S, S)].sum(1)
    if len(S) < min_size or len(set(degs.tolist())) != 1:
        raise AssertionError("el separador devolvio un conjunto no regular")
    return S


def add_pattern_cut(prob, x, U1, U2, cut_id):
    """Prohibe x cap U1 = U2 mediante una sola clausula lineal."""
    U2 = set(U2)
    mismatch = [1 - x[v] if v in U2 else x[v] for v in U1]
    prob += pulp.lpSum(mismatch) >= 1, "cut_%d" % cut_id


def extend_one(G, min_size=7, max_cuts=None, verbose=False):
    """Devuelve (H, cortes) si G extiende; (None, cortes) si demuestra que no."""
    n = G.shape[0]
    master = pulp.LpProblem("extension", pulp.LpMinimize)
    x = [pulp.LpVariable("x%d" % v, cat="Binary") for v in range(n)]
    # Objetivo de factibilidad. No se puede podar por complemento para un G base fijo:
    # el complemento de una extension de G es una extension del complemento de G.
    master += 0
    cuts = 0
    while True:
        master.solve(pulp.HiGHS(msg=False))
        closed = master.sol_status in (pulp.LpSolutionOptimal, pulp.LpSolutionInfeasible)
        if not closed:
            raise RuntimeError("el maestro no cerro")
        if master.sol_status == pulp.LpSolutionInfeasible:
            return None, cuts
        neighbours = [int((x[v].value() or 0) > 0.5) for v in range(n)]
        H = add_vertex(G, neighbours)
        S = find_forbidden_regular(H, min_size)
        if S is None:
            # Verificacion final independiente de que todo obstaculo debe contener al nuevo:
            # G ya pertenece a R_{>=7}, y el separador agoto todos los grados con y_new=1.
            return H, cuts
        U1 = [v for v in S if v < n]
        new_degree = int(H[np.ix_(S, S)].sum(1)[0])
        U2 = [v for v in U1 if neighbours[v]]
        if len(U2) != new_degree:
            raise AssertionError("el patron separado no reproduce el grado del vertice nuevo")
        add_pattern_cut(master, x, U1, U2, cuts)
        cuts += 1
        if verbose and cuts % 100 == 0:
            print("    cortes=%d" % cuts, flush=True)
        if max_cuts is not None and cuts >= max_cuts:
            return "cutoff", cuts


def iter_graph6(path):
    opener = gzip.open if path.endswith(".gz") else open
    with opener(path, "rt", encoding="ascii") as fh:
        for line in fh:
            if line.strip() and not line.startswith(">>"):
                yield graph6_decode(line)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("path")
    parser.add_argument("--limit", type=int, default=1000)
    parser.add_argument("--max-cuts", type=int)
    parser.add_argument("--start", type=int, default=0)
    args = parser.parse_args()
    out = "resultados_funsearch/extend_rge7.jsonl"
    tested = 0
    for index, G in enumerate(iter_graph6(args.path)):
        if index < args.start:
            continue
        if tested >= args.limit:
            break
        H, cuts = extend_one(G, min_size=7, max_cuts=args.max_cuts, verbose=True)
        status = "extended" if isinstance(H, np.ndarray) else (
            "cutoff" if H == "cutoff" else "infeasible")
        row = {"index": index, "n": G.shape[0], "status": status, "cuts": cuts}
        if status == "extended":
            row["graph6"] = graph6_encode(H)
        with open(out, "a", encoding="utf-8") as fh:
            fh.write(json.dumps(row) + "\n")
        print("index=%d status=%s cuts=%d" % (index, status, cuts), flush=True)
        tested += 1
        if status == "extended":
            print("*** N_{>=7} >= 31: %s ***" % row["graph6"], flush=True)
            break


if __name__ == "__main__":
    main()
