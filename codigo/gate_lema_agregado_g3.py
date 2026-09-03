"""Gate G3 del Lema Agregado bajo (H-inf) -- documentos/lema_agregado_Hinf_2026-09-03.md.

Vector: la HIPOTESIS (H-inf), el SWITCHING de par.3bis y el CONSUMO (par.5, par.6).
Predicado de compatibilidad: copia LITERAL de lema_host_anclas.celda (misma logica, devuelve ademas
la rebanada (q, pa, pb, delta) y el vector D de grados), cruzada contra celda en cada celda usada.

CRITERIOS PREFIJADOS
 (A-ii)  gnp m=48,96,192: max_{|J|=j}|bias~_J| <= 1,3*sqrt(2 j ln m / m) para j=2..5 (muestreo) => (H-inf) con eta=o(1) OK.
 (A-iii) host con perfil de densidades en [0,4, 0,65] (modelo aditivo, sesgos centrados por columna):
         identidad EXACTA  sum_{i!=j} bias~_ij = (1/m) sum_u r_u^2 - m  (r_u = fila centrada), |dif| < 1e-9;
         y max_ij |bias~_ij| >= 4 Var_u(p_u) - 1/m  (cota inferior que no baja con m) => (H-inf) incompatible
         con heterogeneidad rms de grados fija.
 (A-iv)  biparticion plantada con delta = m^{-1/4}: max|bias~_J| (j=2,3) <= 1,3*sqrt(2 j ln m/m) pero
         lambda_2(X~) >= 0,5*m^{3/4}  => (H-inf) NO implica (H2).
 (C-3)   e(S) <= 2^s m^{-1+2eta} con eta=0,02 para S al azar |S|=k+1=7 en gnp m=96,192.
 (B)     switching de par.3bis, m=32,40,48, k=6, w=2, 6 celdas/m, TODOS los cores y TODOS los (x,u,y):
         0 fallas en (b1) compat de F' en la MISMA rebanada, (b2) h_i flipea 1->0, (b3) h_{i'} identicos,
         (b4) biyeccion: #forward == #backward y la inversa cae en el conjunto backward (0 fallas).
         Ademas: fraccion de (R,x) sin u admisible; y cuantos "y" de F u {a,b} (o de J0) tendrian el
         patron (V\\R vs V\\(F u {a,b})).
 (D)     dev/(m mu(target)) == sum_J c_J bias~_{J u a} a 1e-10 con  (i) texto literal;  (ii) con sqrt(p_a q_a);
         (iii) ademas sumando sobre TODO v (sin excluir F0 u {a,b});  (iv) q_a := p_a vs q_a := 1/2.
"""
import itertools
import math
import random
import sys

import numpy as np

PY = sys.executable


# ---------------------------------------------------------------- hosts
def gnp(m, seed, p=0.5):
    rng = np.random.default_rng(seed)
    U = rng.random((m, m)) < p
    A = np.triu(U, 1)
    A = (A | A.T).astype(int)
    return A


def perfil_aditivo(m, seed, lo=0.4, hi=0.65):
    """P(A_uv=1) = p_u + p_v - pbar  =>  densidad esperada de la columna i = p_i."""
    rng = np.random.default_rng(seed)
    p = rng.uniform(lo, hi, m)
    P = p[:, None] + p[None, :] - p.mean()
    U = rng.random((m, m)) < P
    A = np.triu(U, 1)
    return (A | A.T).astype(int), p


def bipart_plantada(m, seed, delta):
    rng = np.random.default_rng(seed)
    s = np.ones(m); s[m // 2:] = -1
    P = 0.5 - delta * np.outer(s, s)  # dentro 1/2-delta, cruzado 1/2+delta
    U = rng.random((m, m)) < P
    A = np.triu(U, 1)
    return (A | A.T).astype(int)


def centrada(A):
    m = len(A)
    p = A.sum(0) / m
    X = (A - p[None, :]) / np.sqrt(p * (1 - p))[None, :]
    return X, p


def bias_J(X, J):
    return np.prod(X[:, list(J)], axis=1).mean()


def max_bias(X, j, rng, nmax=20000):
    m = X.shape[1]
    tot = math.comb(m, j)
    if tot <= nmax:
        it = itertools.combinations(range(m), j)
    else:
        it = (tuple(sorted(rng.sample(range(m), j))) for _ in range(nmax))
    return max(abs(bias_J(X, J)) for J in it)


# ---------------------------------------------------------------- A
def parte_A():
    print("=" * 100)
    print("(A-ii) gnp: max_{|J|=j} |bias~_J| contra sqrt(2 j ln m / m)   [criterio: <= 1,3 x]")
    rng = random.Random(3)
    for m in (48, 96, 192):
        X, p = centrada(gnp(m, 100 + m))
        fila = []
        for j in (2, 3, 4, 5):
            mb = max_bias(X, j, rng)
            ref = math.sqrt(2 * j * math.log(m) / m)
            eta = math.log(mb * math.sqrt(m)) / math.log(m)
            fila.append(f"j={j}: {mb:.4f}/{ref:.4f}={mb/ref:.2f} eta_eff={eta:+.3f} {'OK' if mb <= 1.3*ref else 'X'}")
        print(f"  m={m:>3}  " + " | ".join(fila))

    print("\n(A-iii) host con perfil [0,4, 0,65]: identidad sum_{i!=j} bias~_ij = (1/m) sum_u r_u^2 - m, y cota 4 Var(p)")
    for m in (96, 192, 384, 768):
        A, pobj = perfil_aditivo(m, 200 + m)
        X, p = centrada(A)
        B = X.T @ X / m
        off = B.sum() - np.trace(B)
        r = X.sum(1)
        ident = (r ** 2).sum() / m - m
        var_p = p.var()
        mx = np.abs(B - np.eye(m)).max()
        med = np.abs(B - np.eye(m))[~np.eye(m, dtype=bool)].mean()
        mx3 = max_bias(X, 3, random.Random(m), 5000)
        print(f"  m={m:>3} p in [{p.min():.3f},{p.max():.3f}] sd(p)={p.std():.4f} | ident |dif|={abs(off-ident):.1e} "
              f"| sum_offdiag/(m(m-1))={off/(m*(m-1)):+.4f} vs 4Var(p)={4*var_p:.4f} | max|bias~_2|={mx:.4f} "
              f"mean|.|={med:.4f} vs sqrt(4 ln m/m)={math.sqrt(4*math.log(m)/m):.4f} | max|bias~_3|={mx3:.4f} "
              f"| cota inferior max >= 4Var-1/m = {4*var_p-1/m:.4f}")
    # el mismo test en un gnp regular: la identidad da sum ~ -m + fluct
    A = gnp(384, 7); X, p = centrada(A); B = X.T @ X / 384
    print(f"  control gnp m=384: sd(p)={p.std():.4f} sum_offdiag/(m(m-1))={(B.sum()-np.trace(B))/(384*383):+.5f} "
          f"4Var(p)={4*p.var():.5f} max|bias~_2|={np.abs(B-np.eye(384)).max():.4f}")

    print("\n(A-iv) biparticion plantada delta=m^{-1/4}: sesgos chicos pero lambda_2 ~ m^{3/4}  [(H-inf) no implica (H2)]")
    for m in (192, 384, 768):
        delta = m ** -0.25
        A = bipart_plantada(m, 300 + m, delta)
        X, p = centrada(A)
        ev = np.sort(np.abs(np.linalg.eigvalsh((X + X.T) / 2)))[::-1]
        mb2 = max_bias(X, 2, random.Random(1), 20000)
        mb3 = max_bias(X, 3, random.Random(2), 20000)
        ref2 = math.sqrt(4 * math.log(m) / m); ref3 = math.sqrt(6 * math.log(m) / m)
        print(f"  m={m:>3} delta={delta:.3f} sd(p)={p.std():.4f} | max|bias~_2|={mb2:.4f} ({mb2/ref2:.2f}x ref) "
              f"max|bias~_3|={mb3:.4f} ({mb3/ref3:.2f}x ref) | lambda_1(X~sym)={ev[0]:.1f}  m^{{1/2}}={m**0.5:.1f} "
              f"m^{{3/4}}={m**0.75:.1f} 2*sqrt(m)={2*m**0.5:.1f} | {'OK' if mb2<=1.3*ref2 and mb3<=1.3*ref3 and ev[0]>=0.5*m**0.75 else 'X'}")
    A = gnp(384, 9); X, p = centrada(A)
    ev = np.sort(np.abs(np.linalg.eigvalsh((X + X.T) / 2)))[::-1]
    print(f"  control gnp m=384: lambda_1={ev[0]:.1f} vs 2 sqrt(m)={2*384**0.5:.1f}")

    print("\n(C-3) e(S) = sum_{J<=S,|J|>=2} bias~_J^2 para S al azar, |S|=7, contra 2^7 m^{-1+0,04}")
    for m in (96, 192):
        X, p = centrada(gnp(m, 400 + m))
        rng = random.Random(m)
        es = []
        for _ in range(200):
            S = rng.sample(range(m), 7)
            e = sum(bias_J(X, J) ** 2 for j in range(2, 8) for J in itertools.combinations(S, j))
            es.append(e)
        es = np.array(es)
        cota = 2 ** 7 * m ** (-1 + 0.04)
        print(f"  m={m:>3}: e(S) media={es.mean():.4f} max={es.max():.4f} | 2^7 m^-0.96={cota:.4f} | "
              f"(2^7-8)/m={(128-8)/m:.4f} (valor esperado gnp) | {'OK' if es.max() <= cota else 'X'}")


# ---------------------------------------------------------------- B: predicado literal + switching
def compat(adj, a, b, Fv, k, w):
    """Copia literal del cuerpo de lema_host_anclas.celda para UN core Fv (lista, anclas primero).
    Devuelve None o (q, pa, pb, delta, D, h)."""
    pop = int.bit_count
    Fmask = 0
    for v in Fv:
        Fmask |= 1 << v
    alpha = pop(adj[a] & Fmask)
    beta = pop(adj[b] & Fmask)
    delta = alpha - beta
    if delta > 1 or delta < -1:
        return None
    D = [pop(adj[u] & Fmask) + ((adj[a] >> u) & 1) + ((adj[b] >> u) & 1) for u in Fv]
    cand = ((0, 1),) if delta == 1 else ((1, 0),) if delta == -1 else ((0, 0), (1, 1))
    for pa, pb in cand:
        q = alpha + pa
        ok = True
        s = 0
        for i in range(k):
            ti = q + 1 - D[i]
            if ti != 0 and ti != 1:
                ok = False
                break
            s += ti
        if ok and s + pa + pb == q + 1:
            return (q, pa, pb, delta, D, [1 if D[i] == q + 1 else 0 for i in range(w)])
    return None


def celda_literal(adj, m, a, b, J0, k, w):
    """Igual que lema_host_anclas.celda pero devolviendo los cores con su rebanada."""
    resto = [v for v in range(m) if v not in (a, b)]
    libres = [v for v in resto if v not in J0]
    out = []
    for combo in itertools.combinations(libres, k - w):
        Fv = list(J0) + list(combo)
        r = compat(adj, a, b, Fv, k, w)
        if r is not None:
            out.append((Fv, r))
    return out


def patron(adj, v, S):
    return tuple((adj[v] >> s) & 1 for s in S)


def parte_B():
    sys.path.insert(0, r"D:\Apps\Teorema\codigo")
    from lema_host_anclas import celda as celda_ref
    print("=" * 100)
    print("(B) switching de par.3bis: k=6, w=2. Para cada core con h_i=1, TODOS los x in R n N(i), u in R\\x bajo, x!~u, y con"
          " A_y|Sx = A_x|Sx xor e_i xor e_u")
    k, w = 6, 2
    tot = dict(mov=0, f_compat=0, f_slice=0, f_hi=0, f_hother=0, f_inv=0, f_hlow_i=0, rx=0, rx_sin_u=0,
               y_en_FaB=0, y_en_R=0, cel=0, fwd=0, bwd=0, biy_fallas=0, ctrl_dif=0, fw_dif_bw=0)
    for m in (32, 40, 48):
        A = gnp(m, 500 + m)
        adj = [int(sum(int(A[u][v]) << v for v in range(m))) for u in range(m)]
        rng = random.Random(m)
        ncel = 6
        hecho = 0
        while hecho < ncel:
            a, b = rng.sample(range(m), 2)
            J0 = rng.sample([v for v in range(m) if v not in (a, b)], w)
            cores = celda_literal(adj, m, a, b, J0, k, w)
            hs_ref = celda_ref(adj, m, a, b, J0, k, w)
            hs_mio = [r[5] for _, r in cores]
            if hs_ref != hs_mio:
                tot['ctrl_dif'] += 1
            if len(cores) < 20:
                continue
            hecho += 1
            tot['cel'] += 1
            # indice de cores por frozenset
            idx = {frozenset(Fv): (Fv, r) for Fv, r in cores}
            for ii in range(w):
                i = J0[ii]
                # ---- forward
                fwd = set()
                for Fv, (q, pa, pb, delta, D, h) in cores:
                    if h[ii] != 1:
                        continue
                    R = Fv[w:]
                    Fset = set(Fv) | {a, b}
                    for x in R:
                        if not (adj[i] >> x) & 1:
                            continue
                        Sx = [v for v in Fv if v != x] + [a, b]
                        pix = patron(adj, x, Sx)
                        us = [u for u in R if u != x and D[Fv.index(u)] == q and not (adj[x] >> u) & 1]
                        tot['rx'] += 1
                        if not us:
                            tot['rx_sin_u'] += 1
                        for u in us:
                            tgt = list(pix)
                            tgt[Sx.index(i)] ^= 1
                            tgt[Sx.index(u)] ^= 1
                            tgt = tuple(tgt)
                            # y en F u {a,b} o en R con el patron? (solo se cuenta)
                            for z in Fset:
                                if z != x and patron(adj, z, Sx) == tgt:
                                    tot['y_en_FaB'] += 1
                                    if z in R:
                                        tot['y_en_R'] += 1
                            for y in range(m):
                                if y in Fset or patron(adj, y, Sx) != tgt:
                                    continue
                                tot['mov'] += 1
                                Fp = [v if v != x else y for v in Fv]
                                rp = compat(adj, a, b, Fp, k, w)
                                if rp is None:
                                    tot['f_compat'] += 1
                                    continue
                                q2, pa2, pb2, d2, D2, h2 = rp
                                if (q2, pa2, pb2, d2) != (q, pa, pb, delta):
                                    tot['f_slice'] += 1
                                if h2[ii] != 0:
                                    tot['f_hi'] += 1
                                if any(h2[j] != h[j] for j in range(w) if j != ii):
                                    tot['f_hother'] += 1
                                # grado de i debe bajar exactamente 1 y el de u subir 1; y hereda D[x]
                                fwd.add((frozenset(Fv), x, u, y))
                # ---- backward, enumerado independientemente
                bwd = set()
                for Fv, (q, pa, pb, delta, D, h) in cores:
                    if h[ii] != 0:
                        continue
                    R = Fv[w:]
                    Fset = set(Fv) | {a, b}
                    for y in R:
                        if (adj[i] >> y) & 1:
                            continue
                        Sy = [v for v in Fv if v != y] + [a, b]
                        piy = patron(adj, y, Sy)
                        us = [u for u in R if u != y and D[Fv.index(u)] == q + 1 and (adj[y] >> u) & 1]
                        for u in us:
                            tgt = list(piy)
                            tgt[Sy.index(i)] ^= 1
                            tgt[Sy.index(u)] ^= 1
                            tgt = tuple(tgt)
                            for x in range(m):
                                if x in Fset or patron(adj, x, Sy) != tgt:
                                    continue
                                # el core de origen del forward es F' = Fv - y + x
                                Fo = frozenset(v if v != y else x for v in Fv)
                                bwd.add((Fo, x, u, y))
                tot['fwd'] += len(fwd)
                tot['bwd'] += len(bwd)
                if fwd != bwd:
                    tot['fw_dif_bw'] += 1
                    tot['biy_fallas'] += len(fwd ^ bwd)
        print(f"  m={m}: acumulado -> {tot}")
    print(f"\n  RESUMEN (B): celdas={tot['cel']} control celda literal dif={tot['ctrl_dif']} | movimientos={tot['mov']} "
          f"fallas compat={tot['f_compat']} misma rebanada={tot['f_slice']} h_i no flipea={tot['f_hi']} "
          f"h_i' cambia={tot['f_hother']} | forward={tot['fwd']} backward={tot['bwd']} "
          f"conjuntos distintos={tot['fw_dif_bw']} elementos sin pareja={tot['biy_fallas']} | "
          f"(R,x) sin u admisible={tot['rx_sin_u']}/{tot['rx']}={tot['rx_sin_u']/max(tot['rx'],1):.3f} | "
          f"z in F u {{a,b}} con el patron objetivo={tot['y_en_FaB']} (de ellos en R={tot['y_en_R']})")
    ok = (tot['f_compat'] == tot['f_slice'] == tot['f_hi'] == tot['f_hother'] == tot['biy_fallas'] == tot['ctrl_dif'] == 0)
    print(f"  VEREDICTO (B): {'OK, 0 fallas' if ok else 'FALLA'}")


# ---------------------------------------------------------------- C-2: masas condicionales (w=2) y cociente condicional
def parte_C2():
    print("=" * 100)
    print("(C-2) w=2, k=6: cociente de dos puntos de h_1 condicionado a h_2 = tau, contra el incondicional; masas P(tau)")
    k, w = 6, 2
    for m in (40, 48):
        A = gnp(m, 500 + m)
        adj = [int(sum(int(A[u][v]) << v for v in range(m))) for u in range(m)]
        rng = random.Random(m + 1)
        filas = []
        hecho = 0
        while hecho < 12:
            a, b = rng.sample(range(m), 2)
            J0 = rng.sample([v for v in range(m) if v not in (a, b)], w)
            cores = celda_literal(adj, m, a, b, J0, k, w)
            if len(cores) < 40:
                continue
            hecho += 1
            H = np.array([r[5] for _, r in cores])
            n = len(H)
            p1 = H[:, 0].mean()
            rho = p1 / (1 - p1) if 0 < p1 < 1 else float('nan')
            out = [f"#F={n:>4} rho={rho:.2f}"]
            for tau in (0, 1):
                sel = H[H[:, 1] == tau]
                pt = len(sel) / n
                if len(sel) and 0 < sel[:, 0].mean() < 1:
                    r_t = sel[:, 0].mean() / (1 - sel[:, 0].mean())
                else:
                    r_t = float('nan')
                out.append(f"tau={tau}: P={pt:.2f} rho|tau={r_t:.2f} log(rho|tau/rho)={math.log(r_t/rho) if r_t==r_t and rho==rho else float('nan'):+.2f}")
            filas.append(" | ".join(out))
        print(f"  m={m}:")
        for f in filas:
            print("   ", f)


# ---------------------------------------------------------------- D: identidad de E.2-B
def parte_D():
    print("=" * 100)
    print("(D) E.2-B: dev = sum_{v not in F0 u {a,b}} 1[A_v|S = target] (A_av - qbar_a), S = F0 u {b}, contra"
          " m mu(target) sum_{J<=S} c_J bias~_{J u a}")
    m, k1 = 40, 4
    A = gnp(m, 77)
    X, p = centrada(A)
    rng = random.Random(5)
    peor = {}
    for trial in range(30):
        a, b = rng.sample(range(m), 2)
        F0 = rng.sample([v for v in range(m) if v not in (a, b)], k1)
        S = F0 + [b]
        target = tuple(rng.randint(0, 1) for _ in S)
        excl = set(F0) | {a, b}
        mu = np.prod([p[i] if t == 1 else 1 - p[i] for i, t in zip(S, target)])
        match = np.all(A[:, S] == np.array(target)[None, :], axis=1)

        def rhs():
            tot = 0.0
            for j in range(0, len(S) + 1):
                for J in itertools.combinations(range(len(S)), j):
                    cJ = 1.0
                    for idx in J:
                        i, t = S[idx], target[idx]
                        cJ *= (math.sqrt(p[i] * (1 - p[i])) / p[i]) if t == 1 else (-math.sqrt(p[i] * (1 - p[i])) / (1 - p[i]))
                    tot += cJ * bias_J(X, [S[idx] for idx in J] + [a])
            return m * mu * tot

        R = rhs()
        for nombre, qa, excluir in (("literal (qbar=p_a, excluye F0 u ab)", p[a], True),
                                    ("qbar=1/2, excluye", 0.5, True),
                                    ("qbar=p_a, TODO v", p[a], False)):
            vs = [v for v in range(m) if (not excluir or v not in excl)]
            dev = sum((A[a, v] - qa) for v in vs if match[v])
            d1 = abs(dev - R)                                        # texto literal
            d2 = abs(dev - R * math.sqrt(p[a] * (1 - p[a])))         # con el factor sqrt(p_a q_a)
            peor.setdefault(nombre, [0, 0])
            peor[nombre][0] = max(peor[nombre][0], d1)
            peor[nombre][1] = max(peor[nombre][1], d2)
    for nombre, (d1, d2) in peor.items():
        print(f"  {nombre:<40}: max|dev - RHS literal|={d1:.3e}   max|dev - sqrt(p_a q_a) RHS|={d2:.3e} "
              f"{'OK 1e-10' if d2 < 1e-10 else 'X'}")
    print("  (los terminos de borde v in F0 u {a,b}: k1+2 vertices, cada uno aporta <= 1 si su patron coincide)")


if __name__ == "__main__":
    partes = sys.argv[1:] or ["A", "B", "C2", "D"]
    if "A" in partes:
        parte_A()
    if "D" in partes:
        parte_D()
    if "C2" in partes:
        parte_C2()
    if "B" in partes:
        parte_B()


# ---------------------------------------------------------------- A2: refinamientos (tras la primera corrida)
def parte_A2():
    print("=" * 100)
    print("(A-iii bis) desigualdad EXACTA: Var_u(p_u) = (1/m^3) sum_u (d_u - m pbar)^2 <= sigma_+^2 (1/m + max|bias~_2|)"
          "  [sigma_+^2 = max p_i q_i <= 1/4]; y max|bias~_2| a m=3072 en el host con perfil")
    for m in (192, 768, 3072):
        A, _ = perfil_aditivo(m, 200 + m)
        X, p = centrada(A)
        B = X.T @ X / m
        mx = np.abs(B - np.eye(m)).max()
        off = (B.sum() - np.trace(B)) / (m * (m - 1))
        s2 = (p * (1 - p)).max()
        lhs = p.var()
        rhs = s2 * (1 / m + mx)
        ref = math.sqrt(4 * math.log(m) / m)
        print(f"  m={m:>4} sd(p)={p.std():.4f} Var(p)={lhs:.5f} <= {rhs:.5f} {'OK' if lhs <= rhs else 'FALLA'} | "
              f"max|bias~_2|={mx:.4f} = {mx/ref:.2f} x sqrt(4 ln m/m) | media bias~_2={off:+.4f} (4Var={4*lhs:.4f})")
    print("\n(A-iv bis) biparticion plantada delta = m^{-1/4}/2 (=> bias~_2 sistematico = 4 delta^2 = m^{-1/2}, lambda = 2 delta m = m^{3/4})")
    for m in (192, 384, 768, 1536):
        delta = 0.5 * m ** -0.25
        A = bipart_plantada(m, 300 + m, delta)
        X, p = centrada(A)
        ev = np.sort(np.abs(np.linalg.eigvalsh((X + X.T) / 2)))[::-1]
        mb2 = np.abs(X.T @ X / m - np.eye(m)).max()
        ref2 = math.sqrt(4 * math.log(m) / m)
        print(f"  m={m:>4} delta={delta:.3f} sd(p)={p.std():.4f} | max|bias~_2|={mb2:.4f} ({mb2/ref2:.2f}x ref, "
              f"eta_eff={math.log(mb2*math.sqrt(m))/math.log(m):+.3f}) | lambda_1={ev[0]:.1f} m^{{3/4}}={m**0.75:.1f} "
              f"m^{{0,6}} (H2, b0=0,2)={m**0.6:.1f} | {'OK: (H-inf)_2 si, (H2) no' if mb2<=1.3*ref2 and ev[0]>m**0.6 else 'X'}")


if __name__ == "__main__" and "A2" in sys.argv[1:]:
    parte_A2()
