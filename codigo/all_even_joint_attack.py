"""Ataque exhaustivo al borrado total sobre hosts todo-par.

Enumera todos los grafos etiquetados eulerianos hasta el orden indicado y compara:

* M4: mayor soporte con un residuo comun modulo 4;
* paired-tail: ademas, cada traza de la cola sobre el soporte aparece un numero par de veces;
* gallai-cut: soporte y complemento son todo-par (A x = 0 sobre F_2).

Los dos ultimos son mecanismos suficientes tentativos, no cotas conocidas para M4.
"""
import argparse


def eulerian_graphs(n):
    """Todos los grafos eulerianos etiquetados; dimension C(n-1,2)."""
    free = [(i, j) for i in range(n - 1) for j in range(i + 1, n - 1)]
    for mask in range(1 << len(free)):
        adj = [0] * n
        parity = [0] * (n - 1)
        for bit, (i, j) in enumerate(free):
            if mask >> bit & 1:
                adj[i] |= 1 << j
                adj[j] |= 1 << i
                parity[i] ^= 1
                parity[j] ^= 1
        for i, odd in enumerate(parity):
            if odd:
                adj[i] |= 1 << (n - 1)
                adj[n - 1] |= 1 << i
        assert all((adj[v].bit_count() & 1) == 0 for v in range(n))
        yield adj


def common_residue(adj, support):
    residues = {(adj[v] & support).bit_count() & 3
                for v in range(len(adj)) if support >> v & 1}
    return next(iter(residues)) if len(residues) == 1 else None


def paired_tail(adj, support):
    """Cada clase de igual traza N(t) interseccion soporte tiene multiplicidad par."""
    counts = {}
    all_vertices = (1 << len(adj)) - 1
    tail = all_vertices ^ support
    while tail:
        lsb = tail & -tail
        v = lsb.bit_length() - 1
        trace = adj[v] & support
        counts[trace] = counts.get(trace, 0) ^ 1
        tail ^= lsb
    return not any(counts.values())


def gallai_cut(adj, support):
    """Todo vertice tiene grado par al otro lado del corte."""
    all_vertices = (1 << len(adj)) - 1
    tail = all_vertices ^ support
    for v, row in enumerate(adj):
        other = tail if support >> v & 1 else support
        if (row & other).bit_count() & 1:
            return False
    return True


def graph_upper(adj):
    return [[1 if i < j and (adj[i] >> j & 1) else 0
             for j in range(len(adj))] for i in range(len(adj))]


def audit(n):
    minimum = {"M4": n, "paired": n, "gallai": n}
    minimum_counts = {"all": (1 << n) - 1, "r0": (1 << n) - 1}
    witnesses = {}
    graphs = 0
    for adj in eulerian_graphs(n):
        graphs += 1
        best = {"M4": 0, "paired": 0, "gallai": 0}
        counts = {"all": 0, "r0": 0}
        for support in range(1, 1 << n):
            size = support.bit_count()
            residue = common_residue(adj, support)
            if residue is None:
                continue
            counts["all"] += 1
            if residue == 0:
                counts["r0"] += 1
            if size > best["M4"]:
                best["M4"] = size
            if size > best["paired"] and paired_tail(adj, support):
                best["paired"] = size
            if size > best["gallai"] and gallai_cut(adj, support):
                best["gallai"] = size
        for key in minimum:
            if best[key] < minimum[key]:
                minimum[key] = best[key]
                witnesses[key] = graph_upper(adj)
        for key in minimum_counts:
            minimum_counts[key] = min(minimum_counts[key], counts[key])
    return graphs, minimum, minimum_counts, witnesses


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-n", type=int, default=7)
    args = parser.parse_args()
    print("HOSTS TODO-PAR: mecanismos conjuntos de borrado total", flush=True)
    print("n  grafos     min M4   min paired-tail   min gallai-cut", flush=True)
    print("-" * 62, flush=True)
    for n in range(2, args.max_n + 1):
        graphs, minimum, counts, _ = audit(n)
        print("%d  %7d    %3d %.3f      %3d %.3f        %3d %.3f" % (
            n, graphs,
            minimum["M4"], minimum["M4"] / n,
            minimum["paired"], minimum["paired"] / n,
            minimum["gallai"], minimum["gallai"] / n), flush=True)
        print("   min numero de soportes: cualquier residuo=%d, residuo 0=%d" %
              (counts["all"], counts["r0"]), flush=True)
