"""F5_modular_validar.py — compara la descomposición modular de F5_modular.jl (bitsets, Gallai) contra el
instrumento de C1 (C1_filtro_modular.cores, fuerza bruta sobre 2^n subconjuntos) en TODOS los grafos
etiquetados con n <= 6 y en 900 muestras n = 7..9. F5 (Claude Fable 5.1), sin gate.
Los dos ordenan los representantes del cociente con convenciones distintas, así que se compara la
lista de cocientes primos MÓDULO ISOMORFISMO: forma canónica exacta por permutaciones (orden <= 7) y,
para órdenes 8-9, invariante fuerte (grados, grados de vecinos ordenados, triángulos) declarado como tal.
uso: python F5_modular_validar.py salida_julia.txt"""
import sys, itertools
sys.path.insert(0, r"D:\Apps\Teorema\codigo\equipo_2026-10-07")
from C1_filtro_modular import cores

def rows_from_code(n, code):
    es = [(u, v) for u in range(n) for v in range(u + 1, n)]
    rows = [0] * n
    for j, (u, v) in enumerate(es):
        if code >> j & 1:
            rows[u] |= 1 << v; rows[v] |= 1 << u
    return tuple(rows)

def canon(rows):
    k = len(rows)
    adj = [[rows[u] >> v & 1 for v in range(k)] for u in range(k)]
    if k <= 7:
        best = None
        for p in itertools.permutations(range(k)):
            code = tuple(adj[p[u]][p[v]] for u in range(k) for v in range(u + 1, k))
            if best is None or code < best: best = code
        return ("exact", k, best)
    deg = [sum(r) for r in adj]
    tri = sum(adj[u][v] and adj[v][w] and adj[u][w] for u, v, w in itertools.combinations(range(k), 3))
    inv = sorted((deg[u], tuple(sorted(deg[v] for v in range(k) if adj[u][v]))) for u in range(k))
    return ("inv", k, tri, tuple(inv))

def main(path):
    tot = malos = exact = 0
    for line in open(path, encoding="utf-8"):
        line = line.strip()
        if not line or line.startswith("#"): continue
        head, _, body = line.partition("|")
        n, code = map(int, head.split())
        rows = rows_from_code(n, code)
        c1 = sorted(canon(tuple(q)) for q in cores(rows))
        f5 = sorted(canon(tuple(int(x) for x in q.split(","))) for q in body.split(";") if q.strip()) if body.strip() else []
        tot += 1; exact += all(c[0] == "exact" for c in c1)
        if c1 != f5:
            malos += 1
            if malos <= 5: print("DISCREPANCIA", n, code, c1, f5)
    print(f"comparados={tot} (forma canonica exacta en {exact}) discrepancias={malos}")

if __name__ == "__main__":
    main(sys.argv[1])
