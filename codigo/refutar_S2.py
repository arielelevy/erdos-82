# Test del Lema S2: |E_{|S|=y}[(-1)^{e_B(S)}]| <= E[prod_j g_j] ?
# g_j = |1-2*pi_j(S_{j-1})|, pi_j = P_{v_j}(L_j impar | S_{j-1}), exposicion uniforme sin reemplazo.
# Exhaustivo en m=5 (1024 grafos), muestra en m=6 y m=7.
import itertools, random

def popcount(x):
    return bin(x).count('1')

def lhs_rhs(adj, m, y):
    # LHS: |media sobre subconjuntos de tamano y de (-1)^{e_B(S)}|
    tot = 0; cnt = 0
    for S in itertools.combinations(range(m), y):
        mask = 0; e = 0
        for v in S:
            e += popcount(adj[v] & mask)
            mask |= 1 << v
        tot += -1 if (e & 1) else 1
        cnt += 1
    lhs = abs(tot) / cnt

    # RHS: DP sobre prefijos (g_j depende solo del conjunto S_{j-1})
    memo = {}
    def h(mask, size):
        if size == y:
            return 1.0
        if mask in memo:
            return memo[mask]
        odd = 0
        for v in range(m):
            if not (mask >> v) & 1 and popcount(adj[v] & mask) & 1:
                odd += 1
        rem = m - size
        g = abs(1.0 - 2.0 * odd / rem)
        s = 0.0
        for v in range(m):
            if not (mask >> v) & 1:
                s += h(mask | (1 << v), size + 1)
        r = g * (s / rem)
        memo[mask] = r
        return r
    rhs = h(0, 0)
    return lhs, rhs

def scan(m, graphs, ys, tag):
    worst = None  # peor violacion (lhs - rhs)
    nviol = 0; ntest = 0
    for adj in graphs:
        for y in ys:
            lhs, rhs = lhs_rhs(adj, m, y)
            ntest += 1
            if lhs > rhs + 1e-9:
                nviol += 1
                if worst is None or lhs - rhs > worst[0]:
                    worst = (lhs - rhs, lhs, rhs, y, tuple(adj))
    print(f"[{tag}] m={m} tests={ntest} violaciones={nviol}")
    if worst:
        d, lhs, rhs, y, adj = worst
        print(f"  PEOR: y={y} LHS={lhs:.6f} RHS={rhs:.6f} (exceso {d:.6f})")
        print(f"  adj bitmasks = {list(adj)}")
        # aristas legibles
        m_ = len(adj)
        edges = [(u, v) for u in range(m_) for v in range(u+1, m_) if (adj[u] >> v) & 1]
        print(f"  aristas = {edges}")
    return worst

def all_graphs(m):
    pairs = list(itertools.combinations(range(m), 2))
    for bits in range(1 << len(pairs)):
        adj = [0] * m
        for i, (u, v) in enumerate(pairs):
            if (bits >> i) & 1:
                adj[u] |= 1 << v
                adj[v] |= 1 << u
        yield adj

def random_graphs(m, k, seed):
    rng = random.Random(seed)
    pairs = list(itertools.combinations(range(m), 2))
    for _ in range(k):
        adj = [0] * m
        for (u, v) in pairs:
            if rng.random() < 0.5:
                adj[u] |= 1 << v
                adj[v] |= 1 << u
        yield adj

if __name__ == '__main__':
    scan(4, all_graphs(4), [3, 4], 'exhaustivo')
    scan(5, all_graphs(5), [3, 4, 5], 'exhaustivo')
    scan(6, random_graphs(6, 3000, 82), [3, 4, 5, 6], 'muestra p=1/2')
    scan(7, random_graphs(7, 500, 82), [4, 5, 6], 'muestra p=1/2')
