"""Validacion de la enumeracion de C4 contra fuerza bruta (tolerancia 0).

Regla del repo: todo criterio nuevo se corre PRIMERO sobre el caso exacto. Aca el
caso exacto es la enumeracion ingenua de TODOS los pares (T_out, T_in) con el test
de granularidad aplicado directo. Si el meet-in-the-middle no coincide vertice por
vertice, el conteo de C4 no se lee.
"""
import random
from itertools import combinations

from c4_kswaps_enumerados import gnp, swaps_gran1


def bruta(adj, m, S, k, maskS):
    fuera = [v for v in range(m) if not (maskS >> v) & 1]
    out = []
    for T_out in combinations(S, k):
        resto = [v for v in S if v not in T_out]
        mask_out = 0
        for v in T_out:
            mask_out |= 1 << v
        cout = [(adj[w] & mask_out).bit_count() for w in resto]
        for T_in in combinations(fuera, k):
            mask_in = 0
            for v in T_in:
                mask_in |= 1 << v
            cin = [(adj[w] & mask_in).bit_count() for w in resto]
            dif = sum(abs(a - b) for a, b in zip(cout, cin))
            if dif <= 1:
                out.append((T_out, T_in))
    return sorted(out)


def main():
    rng = random.Random(7)
    fallas = 0
    casos = 0
    for m in (18, 20, 24):
        for y in (6, 7, 8):
            adj = gnp(m, rng)
            for _ in range(3):
                S = rng.sample(range(m), y)
                maskS = 0
                for v in S:
                    maskS |= 1 << v
                for k in (1, 2, 3, 4):
                    if k > y - 2:
                        continue
                    ref = bruta(adj, m, S, k, maskS)
                    mit = sorted((tuple(a), tuple(sorted(b)))
                                 for a, b, _, _, _ in swaps_gran1(adj, m, S, k, maskS))
                    casos += 1
                    if ref != mit:
                        fallas += 1
                        print(f"FALLA m={m} y={y} k={k}: bruta={len(ref)} mit={len(mit)}")
                        sb, sm = set(ref), set(mit)
                        print("  solo en bruta:", list(sb - sm)[:3])
                        print("  solo en mit  :", list(sm - sb)[:3])
    print(f"\n{casos - fallas}/{casos} celdas coinciden EXACTO (par por par).")
    print("VALIDA" if fallas == 0 else "NO VALIDA — no se lee C4")


if __name__ == "__main__":
    main()
