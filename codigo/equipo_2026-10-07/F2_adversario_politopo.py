"""F2 — Adversario sobre los politopos del nodo primo.

Para Q primo con k vértices, maximiza  Phi_p(a,b) = sum_i (a_i b_i)^p  sujeto a
   a en QSTAB(complemento Q): sum_{i in I} a_i <= 1 para todo independiente I de Q,
   b en QSTAB(Q):             sum_{i in C} b_i <= 1 para todo clique C de Q,
por hill-climbing multiplicativo con reescalado a la frontera (muchos reinicios).
Phi_p es convexa en a (b fijo) y en b (a fijo): el máximo está en vértices del producto, así que
el reescalado a la frontera no pierde nada; el hill-climbing es cota INFERIOR del sup verdadero.

Reporta por Q:
  - p_emp(Q): menor p con max_hallado Phi_p <= 1 (cota INFERIOR del p*(Q) verdadero);
  - p_hom(Q) = ln k / ln(alpha(Q) omega(Q)) (solución homogénea, cota inferior analítica);
  - p_lema(k): el p* del lema 1-D (F2_exponente_1d), cota SUPERIOR probada;
  - control: Phi_{p_lema}(mejor punto) <= 1  (debe valer siempre).
Criterio prefijado: 0 violaciones de Phi_{p_lema} <= 1; y p_emp <= p_lema siempre.
"""
import sys, math, random, json, itertools
sys.path.insert(0, "codigo/equipo_2026-10-07")
from F2_exponente_1d import p_star

def is_prime(k, adj):
    for r in range(2, k):
        for M in itertools.combinations(range(k), r):
            Ms = set(M)
            ok = True
            for v in range(k):
                if v in Ms:
                    continue
                c = sum(1 for u in M if adj[v][u])
                if c not in (0, r):
                    ok = False
                    break
            if ok:
                return False
    return True

def random_prime(k, rng):
    while True:
        p = rng.uniform(0.25, 0.75)
        adj = [[0] * k for _ in range(k)]
        for i in range(k):
            for j in range(i + 1, k):
                if rng.random() < p:
                    adj[i][j] = adj[j][i] = 1
        if is_prime(k, adj):
            return adj

def max_sets(k, adj, clique):
    """Cliques (o independientes) maximales, por fuerza bruta sobre subconjuntos."""
    out = []
    want = 1 if clique else 0
    for r in range(k, 0, -1):
        for S in itertools.combinations(range(k), r):
            if all(adj[a][b] == want for a, b in itertools.combinations(S, 2)):
                Ss = set(S)
                if not any(Ss <= T for T in out):
                    out.append(Ss)
    return out

def scale(u, fams):
    m = max(sum(u[i] for i in S) for S in fams)
    return [ui / m for ui in u]

def phi(a, b, p):
    return sum((ai * bi) ** p for ai, bi in zip(a, b))

def climb(k, cl, ind, p, rng, iters=1500):
    u = [rng.random() + 0.05 for _ in range(k)]
    v = [rng.random() + 0.05 for _ in range(k)]
    a, b = scale(u, ind), scale(v, cl)
    best = phi(a, b, p)
    step = 0.5
    for it in range(iters):
        u2 = [ui * math.exp(rng.gauss(0, step)) if rng.random() < 0.4 else ui for ui in u]
        v2 = [vi * math.exp(rng.gauss(0, step)) if rng.random() < 0.4 else vi for vi in v]
        a2, b2 = scale(u2, ind), scale(v2, cl)
        val = phi(a2, b2, p)
        if val >= best:
            best, u, v, a, b = val, u2, v2, a2, b2
        if it % 300 == 299:
            step *= 0.6
    return best, a, b

def p_emp_for(k, cl, ind, rng, restarts):
    # busca el menor p tal que max Phi_p <= 1, por bisección con el mejor punto por p
    def maxphi(p):
        return max(climb(k, cl, ind, p, rng)[0] for _ in range(restarts))
    lo, hi = 1.0, 6.0
    while maxphi(hi) > 1.0:
        hi *= 1.5
    for _ in range(14):
        mid = 0.5 * (lo + hi)
        if maxphi(mid) > 1.0:
            lo = mid
        else:
            hi = mid
    return hi

if __name__ == "__main__":
    rng = random.Random(20261007)
    plema = {k: p_star(k) for k in range(4, 13)}
    out = []
    viol = 0
    print("k  p_lema(k)  log2k  | por Q: alpha omega  p_hom   p_emp  Phi_plema(best)", flush=True)
    for k in range(4, 13):
        nQ = 6 if k <= 9 else 3
        for q in range(nQ):
            adj = random_prime(k, rng)
            cl, ind = max_sets(k, adj, True), max_sets(k, adj, False)
            al, om = max(len(S) for S in ind), max(len(S) for S in cl)
            p_hom = math.log(k) / math.log(al * om)
            pe = p_emp_for(k, cl, ind, rng, restarts=6 if k <= 8 else 3)
            best = max(climb(k, cl, ind, plema[k], rng)[0] for _ in range(8))
            if best > 1.0 + 1e-9 or pe > plema[k] + 1e-6:
                viol += 1
            out.append(dict(k=k, alpha=al, omega=om, p_hom=p_hom, p_emp=pe, p_lema=plema[k], phi_plema=best))
            print(f"{k:2d} {plema[k]:8.3f} {math.log2(k):6.3f}  |  {al:2d} {om:2d}  {p_hom:6.3f}  {pe:6.3f}  {best:8.5f}", flush=True)
    print("violaciones:", viol)
    with open("codigo/equipo_2026-10-07/F2_resultados/adversario_politopo.json", "w") as f:
        json.dump(dict(viol=viol, rows=out), f, indent=1)
