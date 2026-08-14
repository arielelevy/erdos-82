# -*- coding: utf-8 -*-
# Chequeo de IDENTIDAD (tolerancia maquina) de la expansion de TRANS-rebanado:
#   Sum_{u in P'} Z_c(u)  =  Sum_{S subset L} (Prod_{L\S} mu_v) * Sum_{u fuera} Z_c(u) Prod_{v in S} eps_v(u)
# con eps_v(u) = 1[u~v = pi*_v] - mu_v. Es binomio puro: si no da 0, el algebra esta mal.
import numpy as np, itertools
rng = np.random.default_rng(7)
m = 60
A = (rng.random((m,m)) < 0.5).astype(int); A = np.triu(A,1); A = A + A.T
q = A.sum(1)/m
for trial in range(200):
    L = list(rng.choice(m, size=3, replace=False))
    ustar = int(rng.choice([u for u in range(m) if u not in L]))
    pi = A[ustar, L]
    mu = np.array([q[v] if pi[i]==1 else 1-q[v] for i,v in enumerate(L)])
    # c: dos vertices fuera de L
    resto = [u for u in range(m) if u not in L]
    c = list(rng.choice(resto, size=2, replace=False))
    z = lambda v,x: (x - q[v])/np.sqrt(q[v]*(1-q[v]))
    # dominio: u fuera de L, u not in c (Z_c definido alli)
    dom = [u for u in range(m) if u not in L and u not in c]
    Zc = np.array([z(c[0],A[u,c[0]])*z(c[1],A[u,c[1]]) for u in dom])
    ind = np.array([1.0 if all(A[u,v]==pi[i] for i,v in enumerate(L)) else 0.0 for u in dom])
    lhs = float((Zc*ind).sum())
    # rhs por expansion
    eps = {v: np.array([ (1.0 if A[u,v]==pi[i] else 0.0) - mu[i] for u in dom]) for i,v in enumerate(L)}
    rhs = 0.0
    for r in range(len(L)+1):
        for S in itertools.combinations(range(len(L)), r):
            coef = np.prod([mu[i] for i in range(len(L)) if i not in S])
            term = Zc.copy()
            for i in S: term = term * eps[L[i]]
            rhs += coef * float(term.sum())
    assert abs(lhs-rhs) < 1e-9, (trial, lhs, rhs)
print("IDENTIDAD de expansion: 200/200 casos a tolerancia 1e-9  OK")
