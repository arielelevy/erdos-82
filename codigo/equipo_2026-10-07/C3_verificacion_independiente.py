"""Contraste independiente de certificados C3, sin importar su evaluador."""
import itertools
import json
from pathlib import Path


def inspect_graph(n, edge_mask):
    edges = [pair for i, pair in enumerate(itertools.combinations(range(n), 2))
             if edge_mask & (1 << i)]
    result = []
    for mask in range(1 << n):
        chosen = [v for v in range(n) if mask & (1 << v)]
        degrees = {v: 0 for v in chosen}
        for u, v in edges:
            if u in degrees and v in degrees:
                degrees[u] += 1
                degrees[v] += 1
        vals = list(degrees.values())
        width = max(vals) - min(vals) if vals else 0
        result.append((len(chosen), width))
    return result


def validate_saved(data):
    checked = 0
    for summary in data["exhaustive"]:
        witness = summary["min_halving_witness"]
        if witness is None:
            continue
        stats = inspect_graph(witness["n"], witness["edge_mask"])
        for key, limit, mask_key in [("F", 0, "regular_mask"),
                                     ("B1", 1, "terminal_mask"),
                                     ("halving", witness["spread"] // 2, "step_mask")]:
            optimum = max(size for size, width in stats if width <= limit)
            assert optimum == witness[key]
            assert stats[witness[mask_key]][0] == optimum
            assert stats[witness[mask_key]][1] <= limit
            checked += 1
    return checked


def compare_all():
    # Importa sólo para CONTRASTAR después de evaluar por aristas explícitas.
    from C3_superlog import adjacency, statistics
    graphs = subsets = 0
    for n in range(1, 6):
        for edge_mask in range(1 << (n * (n - 1) // 2)):
            independent = inspect_graph(n, edge_mask)
            author = [(size, width) for size, width, _ in statistics(adjacency(n, edge_mask))]
            assert independent == author
            graphs += 1
            subsets += len(independent)
    return graphs, subsets


def graft_controls():
    checked = 0
    for n in range(1, 5):
        core_pairs = list(itertools.combinations(range(n), 2))
        for source in range(1 << len(core_pairs)):
            core = inspect_graph(n, source)
            target = core[-1][1] // 2
            size, chosen = max((size, mask) for mask, (size, width) in enumerate(core)
                               if mask and width <= target)
            for t in range(1, 4):
                block_pairs = list(itertools.combinations(range(t), 2))
                for block in range(1 << len(block_pairs)):
                    edges = {pair for bit, pair in enumerate(core_pairs) if source & (1 << bit)}
                    edges.update((u + n, v + n) for bit, (u, v) in enumerate(block_pairs)
                                 if block & (1 << bit))
                    union_mask = sum(1 << bit for bit, pair in
                                     enumerate(itertools.combinations(range(n + t), 2)) if pair in edges)
                    union = inspect_graph(n + t, union_mask)
                    assert union[-1][1] >= core[-1][1]
                    assert union[chosen] == core[chosen]
                    assert union[chosen][1] <= union[-1][1] // 2
                    assert union[chosen][0] == size
                    checked += 1
    return checked


def main():
    if not __debug__:
        raise RuntimeError("Los asserts deben estar activos")
    root = Path(__file__).resolve().parent
    data = json.loads((root / "C3_pruebas/resultados/exactos.json").read_text(encoding="utf-8"))
    certificates = validate_saved(data)
    graphs, subsets = compare_all()
    grafts = graft_controls()
    result = {"graphs_independent": graphs, "subsets_independent": subsets,
              "certificate_quantities": certificates, "disjoint_grafts": grafts, "failures": 0,
              "independent_gate": False}
    path = root / "C3_pruebas/resultados/independiente.json"
    path.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(result), flush=True)


if __name__ == "__main__":
    main()
