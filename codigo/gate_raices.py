# -*- coding: utf-8 -*-
"""
GATE adversarial de documentos/iteracion_raices_2026-09-04.md.

Instrumento propio, escrito desde las definiciones de iteracion_MW_2026-09-03.md §1
(compat, tipo, estado, admisibilidad, mu_bar, N_T, e_T, a/b/c).  NO importa ni el DP
del autor (iteracion_mw_producto.jl) ni su port (test_iteracion_host.py).

Bloques:
  G1  witness §8.1 recertificado desde cero (enteros exactos + Decimal 60 digitos)
  G2  (A-raiz) sobre HOSTS reales CON admisibilidad: identidad + cadena de cotas
  G3  N_ell = |Omega \\ T| medido contra las dos formulas en circulacion
  G4  familia a/c vs familia a/b en el producto: "nunca es peor" a nivel de MAXIMO
  G5  (RF): cota fina/uniforme, tension, y preservacion de max/masa con pesos REALES
  G6  brecha modelo-de-filas vs producto real (cuanto falta al transporte)
"""
import sys, math, random, itertools
from fractions import Fraction
from decimal import Decimal, getcontext
from functools import lru_cache

getcontext().prec = 80
OUT = sys.stdout


def say(*a):
    print(*a, file=OUT)
    OUT.flush()


# =====================================================================================
# Nucleo: compat / estado / admisibilidad en el modelo producto (p = 1/2), desde §1
# =====================================================================================
class Slice:
    def __init__(self, k, q, pa, pb):
        self.k, self.q, self.pa, self.pb = k, q, pa, pb
        self.alpha = q - pa          # |N(a) cap F|
        self.beta = q - pb           # |N(b) cap F|
        self.nlow = q + 1 - pa - pb  # #{u : D_u = q}

    def maxdef(self, l):
        # deficit maximo con esperanza de cerrar desde el nivel l
        return self.k - l + 1


def estado_desde_grafo(S, adj, abits, bbits, T):
    """T: lista de vertices. adj: dict v -> set. abits/bbits: dict v -> 0/1."""
    defs = []
    for u in T:
        deg = sum(1 for v in T if v != u and v in adj[u])
        defs.append(S.q + 1 - deg - abits[u] - bbits[u])
    da = S.alpha - sum(abits[u] for u in T)
    db = S.beta - sum(bbits[u] for u in T)
    return canon(defs, da, db, S, len(T))


def canon(defs, da, db, S, l):
    top = S.maxdef(l)
    if da < 0 or db < 0:
        return None
    cnt = [0] * (top + 1)
    for d in defs:
        if d < 0 or d > top:
            return None
        cnt[d] += 1
    return (tuple(cnt), da, db)


def transiciones(S, l, st):
    """Todas las (estado_siguiente, peso_mu) al agregar un vertice fresco, p=1/2.
    Devuelve dict estado -> multiplicidad entera (numero de patrones pi)."""
    cnt, da, db = st
    top_next = S.maxdef(l + 1)
    out = {}
    rangos = [range(0, c + 1) for c in cnt]
    for ea in (0, 1):
        if ea > da:
            continue
        for eb in (0, 1):
            if eb > db:
                continue
            for pick in itertools.product(*rangos):
                # pick[j] vertices de deficit j reciben arista -> pasan a j-1
                if pick[0] > 0:
                    continue  # deficit 0 no puede bajar
                tot = sum(pick)
                dx = S.q + 1 - tot - ea - eb
                if dx < 0 or dx > top_next:
                    continue
                nuevo = [0] * (top_next + 1)
                ok = True
                for j, c in enumerate(cnt):
                    q_ = c - pick[j]
                    if q_:
                        if j > top_next:
                            ok = False
                            break
                        nuevo[j] += q_
                    if pick[j]:
                        nuevo[j - 1] += pick[j]
                if not ok:
                    continue
                nuevo[dx] += 1
                mult = 1
                for j, c in enumerate(cnt):
                    mult *= math.comb(c, pick[j])
                key = (tuple(nuevo), da - ea, db - eb)
                out[key] = out.get(key, 0) + mult
    return out


def es_compat(S, st):
    cnt, da, db = st
    if da or db:
        return False
    if sum(cnt[2:]) if len(cnt) > 2 else 0:
        return False
    return cnt[1] == S.nlow


def make_admisible(S):
    memo = {}

    def adm(l, st):
        if st is None:
            return False
        key = (l, st)
        if key in memo:
            return memo[key]
        if l == S.k:
            r = es_compat(S, st)
        else:
            r = any(adm(l + 1, nx) for nx in transiciones(S, l, st))
        memo[key] = r
        return r
    return adm


def masa(S, adm):
    """M_l(st) exacta (Fraction) en el modelo producto p=1/2."""
    memo = {}

    def M(l, st):
        key = (l, st)
        if key in memo:
            return memo[key]
        if l == S.k:
            r = Fraction(1) if es_compat(S, st) else Fraction(0)
        else:
            npat = Fraction(1, 2 ** (l + 2))
            r = Fraction(0)
            for nx, mult in transiciones(S, l, st).items():
                if adm(l + 1, nx):
                    r += npat * mult * M(l + 1, nx)
        memo[key] = r
        return r
    return M


# =====================================================================================
# G1: recertificacion del witness de §8.1, desde la definicion de compat
# =====================================================================================
def G1():
    say("\n===== G1: witness §8.1 (k=8, q=3, pa=0, pb=1, |J0|=5) recertificado =====")
    k, q, pa, pb = 8, 3, 0, 1
    alpha, beta, nlow = q - pa, q - pb, q + 1 - pa - pb
    edges = {(0, 1), (0, 2), (0, 3), (1, 2)}          # (1,2),(1,3),(1,4),(2,3) en base 1
    ab = [1, 0, 0, 0, 0]
    bb = [0, 0, 0, 1, 0]
    D0 = [sum(1 for e in edges if u in e) + ab[u] + bb[u] for u in range(5)]
    say("  D(J0) =", D0, " (esperado [4,2,2,2,0])")
    assert D0 == [4, 2, 2, 2, 0]
    say("  deficit(J0) =", [q + 1 - d for d in D0], " da =", alpha - sum(ab), " db =", beta - sum(bb))

    # enumeracion literal de los 3 vertices nuevos x (5+2 bits), y (6+2), z (7+2)
    # M7(x,y) = #completaciones z / 2^9 ;  contamos enteros.
    pure = {}   # x -> sum_y count      (proporcional a a(a(1_compat)))
    root = {}   # x -> sum_y sqrt(count) (proporcional a a(c(1_compat)))
    total_completions = 0
    for xm in range(1 << 7):
        xa, xb = (xm >> 5) & 1, (xm >> 6) & 1
        d6 = [D0[i] + ((xm >> i) & 1) for i in range(5)]
        d6.append(bin(xm & 31).count("1") + xa + xb)
        acc_p, acc_r = 0, Decimal(0)
        for ym in range(1 << 8):
            ya, yb = (ym >> 6) & 1, (ym >> 7) & 1
            if 1 + xa + ya > alpha or 1 + xb + yb > beta:
                continue
            za, zb = alpha - 1 - xa - ya, beta - 1 - xb - yb
            if za not in (0, 1) or zb not in (0, 1):
                continue
            d7 = [d6[i] + ((ym >> i) & 1) for i in range(6)]
            d7.append(bin(ym & 63).count("1") + ya + yb)
            cnt = 0
            for zm in range(1 << 7):
                dz = bin(zm).count("1") + za + zb
                if dz not in (q, q + 1):
                    continue
                lows = 1 if dz == q else 0
                ok = True
                for i in range(7):
                    d = d7[i] + ((zm >> i) & 1)
                    if d not in (q, q + 1):
                        ok = False
                        break
                    lows += 1 if d == q else 0
                if ok and lows == nlow:
                    cnt += 1
            acc_p += cnt
            acc_r += Decimal(cnt).sqrt()
            total_completions += cnt
        if acc_p:
            pure[xm] = acc_p
            root[xm] = acc_r
    say("  completaciones compatibles totales =", total_completions, "(autor: 558)")

    # Q(w)^2 = 2^{l+2} * sum_x w^2 / (sum_x w)^2  con l=5 -> 2^7 = 128
    npat = 1 << 7
    qp2 = Fraction(npat * sum(v * v for v in pure.values()), sum(pure.values()) ** 2)
    sr = sum(root.values())
    qm2 = Decimal(npat) * sum(v * v for v in root.values()) / (sr * sr)
    say("  Q_puro^2 exacto =", qp2, "=", float(qp2))
    say("  Q_puro  = %.15f   (autor 2.769215616670982)" % math.sqrt(float(qp2)))
    say("  Q_mixto = %s   (autor 2.785518379860966)" % str(qm2.sqrt())[:17])
    sep = qm2 > Decimal(qp2.numerator) / Decimal(qp2.denominator)
    say("  MIXTO > PURO:", sep, "  exceso = %.12f" % float(qm2.sqrt() / Decimal(math.sqrt(float(qp2)))))
    say("  autor: max_Q_ratio = 1.005887141143")
    return sep


# =====================================================================================
# G2: (A-raiz) sobre hosts reales CON admisibilidad
# =====================================================================================
def host_random(m, seed):
    rng = random.Random(seed)
    adj = {v: set() for v in range(m)}
    for u in range(m):
        for v in range(u + 1, m):
            if rng.random() < 0.5:
                adj[u].add(v)
                adj[v].add(u)
    return adj


def G2(niveles_max=3):
    say("\n===== G2: (A-raiz) en HOSTS reales, con admisibilidad y pesos con signo =====")
    k, q, pa, pb = 6, 3, 0, 1
    S = Slice(k, q, pa, pb)
    adm = make_admisible(S)
    Mm = masa(S, adm)
    tot_id = 0
    peor_id = 0.0
    peor_ratio_local = 0.0
    peor_ratio_unif = 0.0
    n_niv = 0
    for m in (13, 14, 15):
        for seed in (1, 2, 3):
            adj = host_random(m, seed)
            a, b = 0, 1
            abits = {v: (1 if v in adj[a] else 0) for v in range(m)}
            bbits = {v: (1 if v in adj[b] else 0) for v in range(m)}
            for J0 in ([], [2], [2, 3]):
                if any(v in (a, b) for v in J0):
                    continue
                w0 = len(J0)
                Om = [v for v in range(m) if v not in (a, b) and v not in J0]
                mO = len(Om)
                # densidades de columna
                pcol = {}
                for i in list(range(m)):
                    pcol[i] = len([x for x in Om if x in adj[i]]) / mO
                if any(pcol[i] in (0.0, 1.0) for i in [a, b] + list(J0)):
                    continue
                for l in range(w0, min(w0 + niveles_max, k)):
                    n_niv += 1
                    Ts = [tuple(sorted(list(J0) + list(c)))
                          for c in itertools.combinations(Om, l - w0)]
                    Ts = [T for T in Ts if adm(l, estado_desde_grafo(S, adj, abits, bbits, list(T)))]
                    if not Ts:
                        continue
                    Rs = [tuple(sorted(list(J0) + list(c)))
                          for c in itertools.combinations(Om, l + 1 - w0)]
                    Rs = [R for R in Rs if adm(l + 1, estado_desde_grafo(S, adj, abits, bbits, list(R)))]
                    # peso sobre el ESTADO del nivel l+1 (bien definido en tipos)
                    rng = random.Random((m * 1000 + seed * 100 + w0 * 10 + l) & 0xffffff)
                    wf = {}
                    wbar = {}

                    def peso(st):
                        # peso ALEATORIO con signo, funcion del ESTADO (bien definido en tipos)
                        if st not in wf:
                            r2 = random.Random(hash((m, seed, w0, l, st)) & 0x7fffffff)
                            wf[st] = r2.uniform(-1, 1)
                            wbar[st] = abs(wf[st])
                        return wf[st]
                    # --- lado izquierdo
                    lhs = (l + 1 - w0) * sum(peso(estado_desde_grafo(S, adj, abits, bbits, list(R))) for R in Rs)
                    # --- lado derecho
                    rhs = 0.0
                    Nset = set()
                    Fa = Fb = Fc = Fone = 0.0
                    E = 0.0
                    ebar = 0.0
                    suma_local = 0.0
                    for T in Ts:
                        SS = list(T) + [a, b]
                        libres = [x for x in Om if x not in T]
                        Nset.add(len(libres))
                        Nl = len(libres)
                        conteo = {}
                        for x in libres:
                            pi = tuple(1 if i in adj[x] else 0 for i in SS)
                            conteo[pi] = conteo.get(pi, 0) + 1
                        # mu_bar y energia sobre TODOS los patrones
                        eT = 0.0
                        aT = bT = 0.0
                        for pi in itertools.product((0, 1), repeat=len(SS)):
                            mu = 1.0
                            for i, bit in zip(SS, pi):
                                mu *= pcol[i] if bit else (1 - pcol[i])
                            if mu <= 0:
                                continue
                            N = conteo.get(pi, 0)
                            D = N / (Nl * mu) - 1.0
                            eT += mu * D * D
                            # admisible?
                            defs = []
                            for idx, u in enumerate(T):
                                deg = sum(1 for v in T if v != u and v in adj[u]) + pi[idx]
                                defs.append(q + 1 - deg - abits[u] - bbits[u])
                            degx = sum(pi[:len(T)])
                            defs.append(q + 1 - degx - pi[-2] - pi[-1])
                            da = S.alpha - sum(abits[u] for u in T) - pi[-2]
                            db = S.beta - sum(bbits[u] for u in T) - pi[-1]
                            st1 = canon(defs, da, db, S, l + 1)
                            if st1 is None or not adm(l + 1, st1):
                                continue
                            val = peso(st1)
                            vb = wbar[st1]
                            aT += mu * val
                            bT += mu * vb * vb
                            E += mu * D * val
                            rhs += N * val
                        Fa += aT
                        Fb += bT
                        Fc += math.sqrt(bT)
                        Fone += 1.0
                        ebar = max(ebar, eT)
                        suma_local += math.sqrt(eT * bT)
                    assert len(Nset) == 1, ("N_l depende de T!", Nset)
                    Nl = Nset.pop()
                    tot_id += 1
                    err_id = abs(lhs - rhs) / max(abs(lhs), 1e-12)
                    peor_id = max(peor_id, err_id)
                    # identidad con normalizacion:  (l+1-w0) F_{l+1} = N_l [F(a) + E]
                    err_norm = abs(lhs - Nl * (Fa + E)) / max(abs(lhs), 1e-9)
                    peor_id = max(peor_id, err_norm)
                    unif = math.sqrt(ebar) * Fc
                    glob = math.sqrt(ebar * Fone * Fb)
                    assert abs(E) <= suma_local + 1e-9, "CS por tipo VIOLADA"
                    assert suma_local <= unif + 1e-9, "paso e_T<=ebar VIOLADO"
                    assert unif <= glob + 1e-9, "F(c)^2<=F(1)F(b) VIOLADO"
                    peor_ratio_local = max(peor_ratio_local, abs(E) / max(suma_local, 1e-15))
                    peor_ratio_unif = max(peor_ratio_unif, unif / max(glob, 1e-15))
    say("  niveles probados = %d ; identidades = %d" % (n_niv, tot_id))
    say("  peor error relativo de la IDENTIDAD (con admisibilidad) = %.3e" % peor_id)
    say("  peor |E| / sum_T sqrt(e_T b_T)  = %.6f  (<=1 exigido)" % peor_ratio_local)
    say("  peor  sqrt(ebar)F(c) / sqrt(ebar F(1) F(b)) = %.6f  (<=1 exigido)" % peor_ratio_unif)
    return peor_id


# =====================================================================================
# G3: la formula de N_l
# =====================================================================================
def G3():
    say("\n===== G3: N_l = |Omega \\ T| =====")
    m, k, q = 14, 6, 3
    adj = host_random(m, 7)
    a, b = 0, 1
    for J0 in ([], [2], [2, 3], [2, 3, 4]):
        Om = [v for v in range(m) if v not in (a, b) and v not in J0]
        mO = len(Om)
        w0 = len(J0)
        for l in range(w0, k):
            T = list(J0) + Om[:l - w0]
            real = len([x for x in Om if x not in T])
            say("  |J0|=%d l=%d :  |Omega\\T| = %2d ;  m_Omega - l = %2d ;  m_Omega-(l-|J0|) = %2d  %s"
                % (w0, l, real, mO - l, mO - (l - w0),
                   "OK->raices" if real == mO - (l - w0) else "??"))
        if w0 == 3:
            break


# =====================================================================================
# G4: familia a/c vs familia a/b en el producto (claim (i) a nivel de MAXIMO)
# =====================================================================================
def familia(S, adm, semillas=True):
    """Devuelve, por nivel l, el max de x_w para la familia a/c y para la familia a/b."""
    k = S.k
    # forward: P_l sobre estados
    P = [dict() for _ in range(k + 1)]
    st0 = canon([], S.alpha, S.beta, S, 0)
    P[0][st0] = Fraction(1)
    for l in range(k):
        for st, pr in P[l].items():
            npat = Fraction(1, 2 ** (l + 2))
            for nx, mult in transiciones(S, l, st).items():
                P[l + 1][nx] = P[l + 1].get(nx, Fraction(0)) + pr * npat * mult
    ind_adm = [{st: (1.0 if adm(l, st) else 0.0) for st in P[l]} for l in range(k + 1)]
    ind_compat = {st: (1.0 if es_compat(S, st) else 0.0) for st in P[k]}

    def push(w, l):
        A, B = {}, {}
        for st in P[l]:
            npat = 1.0 / 2 ** (l + 2)
            s1 = s2 = 0.0
            for nx, mult in transiciones(S, l, st).items():
                v = w.get(nx, 0.0)
                s1 += npat * mult * v
                s2 += npat * mult * v * v
            A[st], B[st] = s1, s2
        return A, B

    best_ac = {}
    best_ab = {}
    nodos = [0, 0]

    def rec(w, level, modo, prof):
        if level == 0 or prof > 9:
            return
        l = level - 1
        A, B = push(w, l)
        Fa = sum(float(P[l][st]) * A[st] for st in P[l])
        if Fa <= 0:
            return
        Fb = sum(float(P[l][st]) * B[st] for st in P[l])
        Fc = sum(float(P[l][st]) * math.sqrt(B[st]) for st in P[l])
        F1 = sum(float(P[l][st]) for st in P[l] if ind_adm[l][st] > 0)
        if modo == "ac":
            R = (Fc / Fa) ** 2
        else:
            R = F1 * Fb / Fa ** 2
        x = (l + 2 + math.log2(R)) / (2 * S.k)
        d = best_ac if modo == "ac" else best_ab
        nodos[0 if modo == "ac" else 1] += 1
        if l not in d or x > d[l]:
            d[l] = x
        mA = max(A.values())
        if mA > 0:
            rec({st: A[st] / mA for st in A}, l, modo, prof + 1)
        if modo == "ac":
            mC = math.sqrt(max(B.values()))
            if mC > 0:
                rec({st: math.sqrt(B[st]) / mC for st in B}, l, modo, prof + 1)
        else:
            mB = max(B.values())
            if mB > 0:
                rec({st: B[st] / mB for st in B}, l, modo, prof + 1)

    seeds = [(ind_compat, k)]
    if semillas:
        seeds += [(ind_adm[l], l) for l in range(1, k)]
    for w, lv in seeds:
        rec(w, lv, "ac", 0)
        rec(w, lv, "ab", 0)
    return best_ac, best_ab, nodos


def G4():
    say("\n===== G4: max_w x_w/k -- familia a/c contra familia a/b (producto) =====")
    for (k, q, pa, pb) in [(6, 3, 0, 1), (8, 3, 0, 1), (7, 3, 1, 1), (8, 3, 1, 1)]:
        S = Slice(k, q, pa, pb)
        adm = make_admisible(S)
        ac, ab, nodos = familia(S, adm)
        if not ac or not ab:
            say("  k=%d q=%d pa=%d pb=%d  rebanada vacia (sin cores compatibles)" % (k, q, pa, pb))
            continue
        say("  k=%d q=%d pa=%d pb=%d  nodos ac=%d ab=%d" % (k, q, pa, pb, nodos[0], nodos[1]))
        peor = None
        for l in sorted(set(ac) | set(ab), reverse=True):
            va, vb = ac.get(l, float("-inf")), ab.get(l, float("-inf"))
            flag = "  <-- a/c PEOR" if va > vb + 1e-12 else ""
            if va > vb + 1e-12:
                peor = l
            say("    l=%2d  max x/k (a/c) = %.8f   max x/k (a/b) = %.8f%s" % (l, va, vb, flag))
        say("    max global a/c = %.8f ; a/b = %.8f ; a/c peor en algun nivel: %s"
            % (max(ac.values()), max(ab.values()), peor is not None))


# =====================================================================================
# G5: (RF) -- cota, tension y preservacion con pesos reales
# =====================================================================================
def rf_test():
    say("\n===== G5: lema (RF) del modelo por filas =====")
    rng = random.Random(20260905)
    peor_fina = 0.0
    peor_unif = 0.0
    viol_f = viol_u = 0
    n = 0
    # (a) perfiles unimodales aleatorios con max/masa <= 1/2, p arbitrario
    for _ in range(200000):
        L = rng.randint(2, 9)
        pico = rng.randrange(L)
        g = [0.0] * L
        cur = rng.random() + 1e-3
        for j in range(pico, -1, -1):
            g[j] = cur
            cur *= rng.random()
        cur = g[pico]
        for j in range(pico + 1, L):
            cur *= rng.random()
            g[j] = cur
        s, M = sum(g), max(g)
        if M > s / 2 + 1e-15:
            continue
        p = rng.random()
        q_ = 1 - p
        a = [q_ * (g[j] if j < L else 0) + p * (g[j - 1] if j >= 1 else 0) for j in range(L + 1)]
        c = [math.sqrt(q_ * (g[j] if j < L else 0) ** 2 + p * (g[j - 1] if j >= 1 else 0) ** 2)
             for j in range(L + 1)]
        r = sum(c) / sum(a)
        fina = 1 + (math.sqrt(p) + math.sqrt(q_) - 1) * M / s
        n += 1
        if r > fina + 1e-12:
            viol_f += 1
        if r > (1 + math.sqrt(2)) / 2 + 1e-12:
            viol_u += 1
        peor_fina = max(peor_fina, r - fina)
        peor_unif = max(peor_unif, r)
    say("  (a) perfiles unimodales con max/masa<=1/2 : n=%d viol_fina=%d viol_unif=%d" % (n, viol_f, viol_u))
    say("      peor exceso sobre la cota fina = %.3e ; peor cociente = %.12f (cap %.12f)"
        % (peor_fina, peor_unif, (1 + math.sqrt(2)) / 2))
    # (b) SIN la hipotesis max/masa: cuanto se rompe
    peor_sin = 0.0
    arg = None
    for _ in range(200000):
        L = rng.randint(1, 6)
        g = [rng.random() for _ in range(L)]
        pico = max(range(L), key=lambda j: g[j])
        for j in range(pico - 1, -1, -1):
            g[j] = min(g[j], g[j + 1])
        for j in range(pico + 1, L):
            g[j] = min(g[j], g[j - 1])
        s = sum(g)
        p = 0.5
        a = [0.5 * (g[j] if j < L else 0) + 0.5 * (g[j - 1] if j >= 1 else 0) for j in range(L + 1)]
        c = [math.sqrt(0.5 * (g[j] if j < L else 0) ** 2 + 0.5 * (g[j - 1] if j >= 1 else 0) ** 2)
             for j in range(L + 1)]
        r = sum(c) / sum(a)
        if r > peor_sin:
            peor_sin, arg = r, list(g)
    say("  (b) unimodales SIN max/masa<=1/2, p=1/2 : peor cociente = %.12f  (sqrt2=%.12f)"
        % (peor_sin, math.sqrt(2)))
    say("      perfil que lo alcanza (normalizado):", [round(v / max(arg), 4) for v in arg])
    say("  => la hipotesis max<=masa/2 no es tecnica: separa 1.2071 de 1.4142 por FILA")


# =====================================================================================
# G6: brecha entre el modelo por filas y el producto real
# =====================================================================================
def G6():
    say("\n===== G6: cociente REAL F(c)/F(a) por nivel contra el modelo por filas =====")
    say("  modelo por filas: F(c)/F(a) <= ((1+sqrt2)/2)^(#filas) = 1.2071^l")
    say("  J0 forzado (raices_J0_forzado): F(c)/F(a) = mu^-1/2 = 2^((l+2)/2) = 1.4142^(l+2)")
    for (k, q, pa, pb) in [(6, 3, 0, 1), (8, 3, 0, 1)]:
        S = Slice(k, q, pa, pb)
        adm = make_admisible(S)
        # cadena M desde 1_compat, sin condicionar (J0 vacio)
        P = [dict() for _ in range(k + 1)]
        P[0][canon([], S.alpha, S.beta, S, 0)] = Fraction(1)
        for l in range(k):
            for st, pr in P[l].items():
                npat = Fraction(1, 2 ** (l + 2))
                for nx, mult in transiciones(S, l, st).items():
                    P[l + 1][nx] = P[l + 1].get(nx, Fraction(0)) + pr * npat * mult
        w = {st: (1.0 if es_compat(S, st) else 0.0) for st in P[k]}
        say("  --- k=%d q=%d (pa,pb)=(%d,%d)" % (k, q, pa, pb))
        for l in range(k - 1, -1, -1):
            A, B = {}, {}
            for st in P[l]:
                npat = 1.0 / 2 ** (l + 2)
                s1 = s2 = 0.0
                for nx, mult in transiciones(S, l, st).items():
                    v = w.get(nx, 0.0)
                    s1 += npat * mult * v
                    s2 += npat * mult * v * v
                A[st], B[st] = s1, s2
            Fa = sum(float(P[l][st]) * A[st] for st in P[l])
            if Fa <= 0:
                break
            Fc = sum(float(P[l][st]) * math.sqrt(B[st]) for st in P[l])
            ratio = Fc / Fa
            filas = 1.2071067811865475 ** l
            say("     l=%d  F(c)/F(a) = %.6f ;  filas^l = %.6f ;  real/filas = %.4f ; x/k=%.6f"
                % (l, ratio, filas, ratio / filas, (l + 2 + 2 * math.log2(ratio)) / (2 * k)))
            mA = max(A.values())
            w = {st: A[st] / mA for st in A}


if __name__ == "__main__":
    G1()
    G3()
    G2()
    G4()
    rf_test()
    G6()
    say("\n===== FIN GATE =====")


# =====================================================================================
# G7: escala en k del tope a/c contra el tope a/b y contra el modelo por filas
# =====================================================================================
def G7(ks=(6, 7, 8, 9, 10, 11, 12)):
    say("\n===== G7: tope (l=k-1) -- a/c, a/b y el modelo por filas, escalando en k =====")
    say("  fila = ((1+sqrt2)/2)^l ; a/b -> 0,7925 probado ; modelo por filas predice a/c -> 0,771553")
    say("   k  q  pa pb |   x_top/k (a/c)   x_top/k (a/b)   dif      F(c)/F(a)   /1.2071^l")
    prev = None
    for k in ks:
        q = k // 2
        hecho = False
        for (pa, pb) in [(0, 1), (1, 1), (0, 0), (1, 0)]:
            S = Slice(k, q, pa, pb)
            adm = make_admisible(S)
            st0 = canon([], S.alpha, S.beta, S, 0)
            if not adm(0, st0):
                continue
            P = [dict() for _ in range(k + 1)]
            P[0][st0] = Fraction(1)
            for l in range(k):
                for st, pr in P[l].items():
                    npat = Fraction(1, 2 ** (l + 2))
                    for nx, mult in transiciones(S, l, st).items():
                        P[l + 1][nx] = P[l + 1].get(nx, Fraction(0)) + pr * npat * mult
            l = k - 1
            w = {st: (1.0 if es_compat(S, st) else 0.0) for st in P[k]}
            A, B = {}, {}
            for st in P[l]:
                npat = 1.0 / 2 ** (l + 2)
                s1 = s2 = 0.0
                for nx, mult in transiciones(S, l, st).items():
                    v = w.get(nx, 0.0)
                    s1 += npat * mult * v
                    s2 += npat * mult * v * v
                A[st], B[st] = s1, s2
            Fa = sum(float(P[l][st]) * A[st] for st in P[l])
            if Fa <= 0:
                continue
            Fb = sum(float(P[l][st]) * B[st] for st in P[l])
            Fc = sum(float(P[l][st]) * math.sqrt(B[st]) for st in P[l])
            F1 = sum(float(P[l][st]) for st in P[l] if adm(l, st))
            xac = (l + 2 + 2 * math.log2(Fc / Fa)) / (2 * k)
            xab = (l + 2 + math.log2(F1 * Fb / Fa ** 2)) / (2 * k)
            ratio = Fc / Fa
            say("  %3d %2d  %d  %d | %14.8f %14.8f  %+8.5f  %11.4f  %8.4f"
                % (k, q, pa, pb, xac, xab, xac - xab, ratio, ratio / 1.2071067811865475 ** l))
            hecho = True
            break
        if not hecho:
            say("  %3d %2d  -- ninguna rebanada realizable" % (k, q))


if __name__ == "__main__":
    G7()
