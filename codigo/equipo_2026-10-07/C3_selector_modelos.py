"""Medición exacta del selector C3; no certifica F ni halving combinatorio.

El corpus es exclusivamente el inventario certificados.jsonl de O2.
Los controles usan 200 semillas apareadas por orden, uniformes por arista.
Modelo DM corregido: p=.25+(i+j+1)/(4n); nunca se recortan probabilidades.
"""
import argparse
import hashlib
import itertools
import json
import random
from fractions import Fraction as F
from pathlib import Path


def read_graph(path, n):
    rows = [0] * n
    seen = set()
    for line in path.read_text(encoding="utf-8").splitlines():
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        u, v = map(int, line.split())
        if not 0 <= u < v < n or (u, v) in seen:
            raise ValueError(f"Arista inválida o repetida: {path}: {u},{v}")
        seen.add((u, v))
        rows[u] |= 1 << v
        rows[v] |= 1 << u
    return rows


def selector(rows):
    n = len(rows)
    d = [row.bit_count() for row in rows]
    fn = [n * value - sum(d) for value in d]
    vn = sum(value * value for value in fn)
    s = max(d) - min(d)
    if not s:
        return {"n": n, "s": 0, "estado": "regular", "lambda": None,
                "R": None, "Sigma": None}
    qn = [sum(fn[v] for v in range(n) if row & (1 << v)) for row in rows]
    lam = F(sum(a * b for a, b in zip(fn, qn)), vn)
    residual = [F(qn[u], n) - F(vn, n**3) - lam * F(fn[u], n)
                for u in range(n)]
    assert sum(residual) == 0
    assert sum(F(a, n) * b for a, b in zip(fn, residual)) == 0
    width = max(residual) - min(residual)
    slope, cost = abs(lam) / s, width / s**2
    sigma = (slope - cost) / max(F(1), slope)
    return {"n": n, "s": s, "estado": "no_regular", "lambda": lam,
            "R": width, "Sigma": sigma, "pendiente": slope, "residuo": cost}


def independent_check(rows, result):
    if result["estado"] == "regular":
        return
    n = len(rows)
    d = [r.bit_count() for r in rows]
    f = [F(x) - F(sum(d), n) for x in d]
    moment = 2 * sum(f[u] * f[v] for u, v in itertools.combinations(range(n), 2)
                     if rows[u] & (1 << v))
    assert result["lambda"] == moment / sum(x*x for x in f)
    m = [sum((row ^ other).bit_count() for other in rows) for row in rows]
    q = [(F(n)-2*F(sum(d), n))*d[u]/2 + F(sum(d)-m[u], 2)
         for u in range(n)]
    r = [q[u] - sum(q)/n - result["lambda"]*f[u] for u in range(n)]
    assert result["R"] == max(r)-min(r)


def complement(rows):
    mask = (1 << len(rows)) - 1
    return [mask ^ row ^ (1 << u) for u, row in enumerate(rows)]


def union(left, right):
    return left + [row << len(left) for row in right]


def join(left, right):
    n, t = len(left), len(right)
    return [row | (((1 << t)-1) << n) for row in left] + [
        (row << n) | ((1 << n)-1) for row in right]


def transformations(rows):
    original = selector(rows)
    changed = {"copias2": union(rows, rows), "complemento": complement(rows),
               "G_union_coG": union(rows, complement(rows)),
               "G_union_joinGG": union(rows, join(rows, rows))}
    values = {name: selector(graph) for name, graph in changed.items()}
    assert values["copias2"]["Sigma"] == original["Sigma"]
    if original["estado"] != "regular":
        assert values["complemento"]["lambda"] == -original["lambda"]-1
        assert values["complemento"]["R"] == original["R"]
    for name, graph in changed.items():
        independent_check(graph, values[name])
    return values


def graft_check(rows):
    full = union(rows, [6, 5, 3])  # K3 disjunto
    n, t = len(rows), len(full)
    d, df = [r.bit_count() for r in rows], [r.bit_count() for r in full]
    delta = F(sum(d), n)-F(sum(df), t)
    qcore = [sum(F(d[v])-F(sum(d), n) for v in range(n) if row & (1<<v))
             for row in rows]
    qfull = [sum(F(df[v])-F(sum(df), t) for v in range(t) if row & (1<<v))
             for row in full]
    assert all(qfull[u]-delta*d[u] == qcore[u] for u in range(n))
    return {"global": selector(full), "core_recentrado": selector(rows),
            "delta": delta, "correccion_q_verificada": True}


def sample_pair(n, seed, model):
    rng = random.Random(seed)
    additive, gnp = [0]*n, [0]*n
    for u, v in itertools.combinations(range(n), 2):
        p = F(1, 4)+F(u+v+1, 4*n) if model == "dm" else F(u+v, 2*n)
        if not 0 <= p <= 1:
            raise ValueError(f"Probabilidad inválida {p}")
        uniform = rng.random()
        for rows, threshold in ((additive, float(p)), (gnp, 0.5)):
            if uniform < threshold:
                rows[u] |= 1 << v
                rows[v] |= 1 << u
    return additive, gnp


def summary(values):
    nonregular = [v for v in values if v["estado"] != "regular"]
    sigmas = sorted(float(v["Sigma"]) for v in nonregular)
    return {"total": len(values), "regular": len(values)-len(nonregular),
            "positivos": sum(v["Sigma"] > 0 for v in nonregular),
            "Sigma_min": sigmas[0] if sigmas else None,
            "Sigma_mediana": sigmas[len(sigmas)//2] if sigmas else None,
            "Sigma_max": sigmas[-1] if sigmas else None}


def corpus(folder):
    inventory = folder / "certificados.jsonl"
    records = [json.loads(x) for x in inventory.read_text().splitlines() if x.strip()]
    if len(records) != 9 or len({x["archivo"] for x in records}) != 9:
        raise ValueError("Se esperaba el inventario autorizado de nueve hosts distintos")
    output = []
    for item in records:
        if item["F_certificado"] is not True or item["sin_decidir"]:
            raise ValueError("Host sin certificado completo de O2")
        path = folder / item["archivo"]
        if path.parent.resolve() != folder.resolve():
            raise ValueError("Ruta de corpus fuera de carpeta")
        rows = read_graph(path, item["n"])
        result = selector(rows)
        independent_check(rows, result)
        output.append({"archivo": item["archivo"], "F_atribuido_O2": item["F_decl"],
                       "sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
                       "selector": result, "operaciones": transformations(rows),
                       "injerto": graft_check(rows)})
    return output


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--model", choices=["dm", "aditivo01"], required=True)
    args = parser.parse_args()
    graphs = corpus(Path("O2_extremales"))
    witnesses = {}
    for name, rows in {"X": [14,13,11,7,32,16],
                       "Y": [28,44,11,7,1,2], "regular": [6,5,3]}.items():
        value = selector(rows)
        independent_check(rows, value)
        witnesses[name] = {"selector": value, "operaciones": transformations(rows)}
    assert witnesses["X"]["selector"]["Sigma"] == F(5,6)
    assert witnesses["Y"]["selector"]["Sigma"] == F(-5,12)
    orders = sorted({v["selector"]["n"] for v in graphs})
    controls = {}
    for n in orders:
        values = {"aditivo": [], "gnp": []}
        for index in range(200):
            seed = 20261007 + 1000*n + index
            pair = sample_pair(n, seed, args.model)
            for name, rows in zip(values, pair):
                value = selector(rows)
                independent_check(rows, value)
                values[name].append({"seed": seed, **value})
        controls[n] = {"muestras": values,
                       "resumen": {name: summary(v) for name, v in values.items()}}
        print(n, controls[n]["resumen"], flush=True)
    all_add = [v for item in controls.values() for v in item["muestras"]["aditivo"]]
    all_gnp = [v for item in controls.values() for v in item["muestras"]["gnp"]]
    result = {"modelo": args.model, "minimizadores": graphs, "controles": controls,
              "testigos": witnesses,
              "criterio_previo": "9/9 Sigma>0; aditivo>=90%; gnp no positivo mayoritario",
              "resumen_aditivo": summary(all_add), "resumen_gnp": summary(all_gnp),
              "minimizadores_positivos": sum(x["selector"]["Sigma"] > 0 for x in graphs),
              "limitaciones": ["F certificado por O2, no recertificado por C3",
                                "No prueba de halving combinatorio ni asintótica",
                                "200 muestras POR orden distinto; semillas apareadas",
                                "No aceptación humana ni baseline fijado"]}
    destination = Path("C3_pruebas/resultados/selector_modelos.json")
    destination.write_text(json.dumps(result, indent=2, default=str), encoding="utf-8")
    print("MINIMIZADORES", result["minimizadores_positivos"], "de", len(graphs), flush=True)
    print("ADITIVO", result["resumen_aditivo"], "GNP", result["resumen_gnp"], flush=True)


if __name__ == "__main__":
    main()
