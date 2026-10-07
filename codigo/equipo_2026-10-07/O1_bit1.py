"""O1 — Ruta O1-B, primer test (criterio fijado en O1_literatura_rutas §4.2).

Pregunta: dentro de un testigo de paridad U0 (G[U0] con todos los grados pares), ¿el bit 1 del
grado, b(v,S) = (d_S(v)/2) mod 2, sobre los S ⊆ U0 que también son testigos pares y contienen
a v, es LINEAL en S?  i.e. ¿existen g'_{vu} ∈ F2 (u ∈ U0∖v) y λ_v con
     b(v,S) = Σ_{u∈S∖v} g'_{vu} + λ_v   (mod 2)   para todo tal S?
Relajación por vértice (G' no simétrico): si falla aun así, la reducción del bit 1 a una
paridad de GRAFO con etiquetas prescritas muere. Corte: falla con testigo explícito a n <= 10
⟹ ENTIERRO en el día.
"""
import random, sys, itertools

def rank_consistent(rows):
    """rows: lista de (mask_coef, rhs) sobre F2. Devuelve True si el sistema es consistente."""
    piv = {}  # bit -> (mask, rhs)
    for m, r in rows:
        while m:
            b = m.bit_length() - 1
            if b in piv:
                pm, pr = piv[b]; m ^= pm; r ^= pr
            else:
                piv[b] = (m, r); break
        if m == 0 and r == 1:
            return False
    return True

def test_graph(n, adj, rng):
    # testigo par grande: greedy aleatorio sobre todos los subconjuntos (n chico: exhaustivo)
    best = 0
    for S in range(1, 1 << n):
        if bin(S).count("1") <= bin(best).count("1"):
            continue
        ok = all(bin(adj[v] & S).count("1") % 2 == 0 for v in range(n) if S >> v & 1)
        if ok:
            best = S
    U0 = best
    verts = [v for v in range(n) if U0 >> v & 1]
    # todos los S ⊆ U0 testigos pares
    subs = []
    k = len(verts)
    for t in range(1, 1 << k):
        S = 0
        for i in range(k):
            if t >> i & 1:
                S |= 1 << verts[i]
        if all(bin(adj[v] & S).count("1") % 2 == 0 for v in verts if S >> v & 1):
            subs.append(S)
    fails = []
    for v in verts:
        idx = {u: i for i, u in enumerate(x for x in verts if x != v)}
        lam = len(idx)
        rows = []
        for S in subs:
            if not S >> v & 1:
                continue
            d = bin(adj[v] & S).count("1")
            b = (d // 2) % 2
            m = 1 << lam
            for u, i in idx.items():
                if S >> u & 1:
                    m |= 1 << i
            rows.append((m, b))
        if not rank_consistent(rows):
            fails.append((v, len(rows)))
    return U0, len(subs), fails

def main():
    rng = random.Random(82)
    tot = 0; nfail = 0; first = None
    for n in (8, 9, 10):
        for it in range(40):
            adj = [0] * n
            for i in range(n):
                for j in range(i + 1, n):
                    if rng.random() < 0.5:
                        adj[i] |= 1 << j; adj[j] |= 1 << i
            U0, ns, fails = test_graph(n, adj, rng)
            tot += 1
            if fails:
                nfail += 1
                if first is None:
                    first = (n, adj, U0, ns, fails)
        print(f"n={n}: grafos={tot} con falla={nfail}", flush=True)
    if first:
        n, adj, U0, ns, fails = first
        print("TESTIGO: n=", n, "adj=", adj, "U0=", bin(U0), "#S pares en U0=", ns, "fallas (v,#ecs)=", fails)

if __name__ == "__main__":
    main()
