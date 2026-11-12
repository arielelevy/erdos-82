# G2_b1_adversario.py -- frente G2 (gate), blanco 1: Teorema B+ de A2 contra Teorema B de C.
# Adversario ESCALAR propio, escrito desde los enunciados (no importa ni ejecuta codigo de A2 ni de C).
#
# Modelo.  Logaritmos naturales, c0 = 1/(2 ln 2).  Host = (x = log|H|, sp = log(cota de spread), d = #descensos).
#   G inicial: x = u = log n, sp = u, F(G) <= K u.
#   Contraccion (theta = 1/2, rho = (1+eps)/2):  x -= log(1/rho), sp -= log 2.
#   Descenso (libre):  x -= log p, sp := x (reinicio total), d += 1, cota de F:  cap_d = K u / lam^d.
#     Admisible solo si el resultado puede existir como grafo:  max(1, c0 x') <= cap_{d+1}   (Ramsey + F >= 1).
#   En cada host se mira, en este orden:
#     (X)  L x < cap_d      -> el adversario puede declarar F(H) en (L x, cap_d]: sale de clase SIN contradecir
#                              F(H) <= F(G)/lam^d <= K log n / lam^d.   VICTORIA-X (criterio de la prueba).
#     (N)  x < logN         -> host por debajo del umbral de "H grande": VICTORIA-N (efecto de tamano finito).
#     (T)  sp <= 0          -> terminal de spread <= 1, grande y en clase: lo mata (Q).  Rama muerta.
#     si no: el adversario elige contraccion o descenso.
#   Diagnostico aparte (NO es criterio): winC = existe host alcanzable con x/u <= K/L (criterio de C).
#
# Exhaustivo: el estado es (d, T0, t) con T0 = contracciones antes de la fase y t = contracciones en la fase;
# x y sp son funciones de (d, T0, t).  Se recorren TODOS los (d, T0, t) alcanzables.
# Tardia: en cada fase se contrae hasta el ultimo host no terminal y se desciende (valida para u enorme).
import math, sys
import numpy as np

C0 = 1.0 / (2.0 * math.log(2.0))
LN2 = math.log(2.0)


def params(eps, lam, p, K, L):
    a = math.log2(1.0 + eps)
    lr = math.log(2.0 / (1.0 + eps))
    lp = math.log(p)
    la = lam * a
    DB = math.floor(math.log(2 * K / C0) / math.log(la)) if la > 1 else None
    return a, lr, lp, la, DB


def ustar(eps, lam, p, K, L, logN):
    """umbral explicito de la prueba de B+ (None si no hay hipotesis)."""
    a, lr, lp, la, DB = params(eps, lam, p, K, L)
    if DB is None or L * a <= K:
        return None
    cp = lp / (1 - a)
    DBe = max(DB, 0)
    u = max(2 * cp / a ** (DBe + 1), (logN + cp + lr) / a ** (DBe + 1))
    for j in range(0, DBe + 1):
        # L (a^{j+1} u - cp - lr) >= K u / lam^j
        den = L * a ** (j + 1) - K / lam ** j
        u = max(u, L * (cp + lr) / den)
    return u


def exhaustivo(eps, lam, p, K, L, u, logN):
    a, lr, lp, la, DB = params(eps, lam, p, K, L)
    starts = {0}            # T0 de los comienzos de fase d
    d = 0
    winX = winN = winC = False
    xmin = u
    dmax = 0
    nstates = 0
    firstX = None
    while starts:
        cap = K * u / lam ** d
        capn = cap / lam
        nxt = set()
        T0s = np.fromiter(starts, dtype=np.int64)
        for T0 in T0s:
            x0 = u - T0 * lr - d * lp
            tmax = int(x0 / LN2) + 2
            t = np.arange(0, tmax + 1)
            x = x0 - t * lr
            sp = x0 - t * LN2
            # un host existe en la fase si todos los anteriores (t' < t) fueron no-parada
            isX = L * x < cap
            isN = x < logN
            isT = sp <= 0
            stop = isX | isN | isT
            first = int(np.argmax(stop)) if stop.any() else len(t)
            # hosts vivos: t < first ; host de parada: t = first
            nstates += first + 1
            if first < len(t):
                xs = x[first]
                xmin = min(xmin, xs)
                if xs / u <= K / L:
                    winC = True
                if isX[first]:
                    winX = True
                    if firstX is None:
                        firstX = (d, int(T0), first, float(xs))
                elif isN[first]:
                    winN = True
            if first > 0:
                xl = x[:first]
                xmin = min(xmin, float(xl.min()))
                if (xl / u <= K / L).any():
                    winC = True
                xd = xl - lp
                ok = (xd >= 0) & (np.maximum(1.0, C0 * xd) <= capn)
                if ok.any():
                    for tt in t[:first][ok]:
                        nxt.add(int(T0 + tt))
        dmax = d
        starts = nxt
        d += 1
        if d > 400:
            break
    return dict(winX=winX, winN=winN, winC=winC, xmin_rel=xmin / u, dmax=dmax, nstates=nstates, firstX=firstX)


def tardia(eps, lam, p, K, L, u, logN):
    a, lr, lp, la, DB = params(eps, lam, p, K, L)
    x = u
    d = 0
    winC = False
    while True:
        cap = K * u / lam ** d
        # hosts t = 0..: parar en el primero con X, N o T
        # X: L (x - t lr) < cap ; N: x - t lr < logN ; T: x - t ln2 <= 0
        tX = 0 if L * x < cap else math.floor((x - cap / L) / lr) + 1
        tN = 0 if x < logN else math.floor((x - logN) / lr) + 1
        tT = math.ceil(x / LN2)
        ts = min(tX, tN, tT)
        xs = x - ts * lr
        if xs / u <= K / L:
            winC = True
        if ts == tX and L * xs < cap:
            return dict(res="X", d=d, x_rel=xs / u, winC=winC)
        if ts == tN and xs < logN:
            return dict(res="N", d=d, x_rel=xs / u, winC=winC)
        # terminal en ts: descender desde el ultimo host vivo, t = ts-1
        if ts == 0:
            return dict(res="T", d=d, x_rel=xs / u, winC=winC)
        xl = x - (ts - 1) * lr
        if xl / u <= K / L:
            winC = True
        xd = xl - lp
        if xd < 0 or max(1.0, C0 * xd) > cap / lam:
            # descenso tardio imposible por Ramsey: probar el descenso mas temprano que lo permita no ayuda
            # (x mayor => Ramsey mas exigente): la cadena muere en el terminal
            return dict(res="T", d=d, x_rel=xs / u, winC=winC)
        x = xd
        d += 1
        if d > 5000:
            return dict(res="?", d=d, x_rel=x / u, winC=winC)


def linea(tag, eps, lam, p, K, L, logN):
    a, lr, lp, la, DB = params(eps, lam, p, K, L)
    us = ustar(eps, lam, p, K, L, logN)
    hip = (la > 1) and (L * a > K)
    cB = (la > 1) and (L * a ** (DB + 1) > K) if DB is not None else False
    print(f"## {tag}: eps={eps} lam0={lam} p={p} K={K:.6g} L={L:.6g} | lam0*a={la:.4f} L*a={L*a:.4f} "
          f"D_B={DB} L*a^(D_B+1)={(L*a**(DB+1)) if DB is not None else float('nan'):.4f} "
          f"| hipotesis B+={hip} hipotesis B(C)={cB} | u*={us if us is None else round(us,1)}", flush=True)
    return us, hip


if __name__ == "__main__":
    logN = 10 * LN2
    print("G2 blanco 1 -- adversario escalar propio.  logN = 10 ln 2.  Unidades: nats, c0 = 1/(2 ln 2).")
    casos = [
        ("caso1", 0.5, 4, 2, 1.0, 1.8),
        ("caso2", 0.5, 3, 2, 1.0, 1.75),
        ("caso3", 0.5, 4, 2, 2.0, 3.5),
        ("caso4", 0.5, 6, 2, 2.0, 3.45),
        ("caso5", 0.5, 8, 3, 3.0, 5.2),
        ("caso6", 0.25, 4, 2, 2.0, 7.0),
        ("caso7(C,log2->nats)", 0.25, 4, 2, 2.0 / LN2, 1000.0 / LN2),
    ]
    print("\n=== A. Los casos donde C y A2 discrepan (C predice 'gana'; A2 predice 'pierde') ===")
    for (tag, eps, lam, p, K, L) in casos:
        us, hip = linea(tag, eps, lam, p, K, L, logN)
        for u in (300.0, 700.0, 1400.0, 3000.0):
            r = exhaustivo(eps, lam, p, K, L, u, logN)
            print(f"   exhaustivo u={u:>8.0f}  winX={r['winX']} winN={r['winN']} winC(diag)={r['winC']} "
                  f"dmax={r['dmax']} xmin/u={r['xmin_rel']:.6f} estados={r['nstates']} firstX={r['firstX']}"
                  f"  [{'u>=u*' if us is not None and u >= us else 'u<u*'}]", flush=True)
        for u in (1e4, 1e6, 1e8, 1e10, 1e13):
            r = tardia(eps, lam, p, K, L, u, logN)
            print(f"   tardia     u={u:>8.0e}  res={r['res']} d={r['d']} x/u={r['x_rel']:.7f} winC(diag)={r['winC']}"
                  f"  [{'u>=u*' if us is not None and u >= us else 'u<u*'}]", flush=True)

    print("\n=== B. Controles del otro lado (falta una hipotesis de B+): el adversario debe ganar a u grande ===")
    ctrl = [
        ("lam0*a<1", 0.25, 2, 2, 2.0, 1e3),
        ("lam0*a<1", 0.25, 3, 2, 2.0, 1e9),
        ("lam0*a<1", 0.5, 1.6, 2, 1.0, 1e6),
        ("lam0*a<1", 0.1, 7, 3, 2.0, 1e12),
        ("L*a<K, lam0*a>1", 0.5, 4, 2, 2.0, 3.3),
        ("L*a<K, lam0*a>1", 0.25, 4, 2, 2.0, 6.0),
        ("L*a<K, lam0*a>1", 0.5, 8, 3, 3.0, 5.0),
    ]
    for (tag, eps, lam, p, K, L) in ctrl:
        linea(tag, eps, lam, p, K, L, logN)
        for u in (700.0, 1400.0):
            r = exhaustivo(eps, lam, p, K, L, u, logN)
            print(f"   exhaustivo u={u:>8.0f}  winX={r['winX']} winN={r['winN']} dmax={r['dmax']} "
                  f"xmin/u={r['xmin_rel']:.6f} firstX={r['firstX']}", flush=True)
        for u in (1e4, 1e6, 1e8, 1e10, 1e13):
            r = tardia(eps, lam, p, K, L, u, logN)
            print(f"   tardia     u={u:>8.0e}  res={r['res']} d={r['d']} x/u={r['x_rel']:.7f}", flush=True)

    print("\n=== C. Barrido: hipotesis de B+ verdadera y u >= u* (explicito de la prueba): debe haber 0 victorias ===")
    rng = np.random.default_rng(20261111)
    tot = viol = 0
    sep = 0  # casos que separan B+ de B (L a^{D_B+1} <= K)
    tries = 0
    hist = {}      # dmax -> corridas (todas)
    histsep = {}   # dmax -> corridas que separan
    sepC = 0       # separan Y el criterio de C (x/u <= K/L) se dispara en un host alcanzable
    while tot < 400 and tries < 200000:
        tries += 1
        eps = float(rng.choice([0.3, 0.4, 0.5, 0.6, 0.75, 0.9]))
        a = math.log2(1 + eps)
        lam = float(rng.uniform(1.15 / a, 12.0))
        p = float(rng.choice([2, 3, 5, 10]))
        K = float(rng.uniform(C0, 4.0))
        L = K / a * float(rng.uniform(1.02, 1.6))
        us = ustar(eps, lam, p, K, L, logN)
        if us is None or us > 2500:
            continue
        _, _, _, la, DB = params(eps, lam, p, K, L)
        issep = L * a ** (DB + 1) <= K
        for mult in (1.0, 1.7):
            u = us * mult
            r = exhaustivo(eps, lam, p, K, L, u, logN)
            tot += 1
            sep += issep
            hist[r["dmax"]] = hist.get(r["dmax"], 0) + 1
            if issep:
                histsep[r["dmax"]] = histsep.get(r["dmax"], 0) + 1
                sepC += r["winC"]
            if r["winX"] or r["winN"]:
                viol += 1
                print(f"   VIOLACION eps={eps} lam={lam} p={p} K={K} L={L} u={u} {r}", flush=True)
    print(f"   corridas={tot} (de ellas separan B+ de B: {sep})  victorias del adversario={viol}", flush=True)
    print(f"   #descensos alcanzados (dmax -> corridas): todas={sorted(hist.items())} separan={sorted(histsep.items())}; "
          f"separan y el criterio de C se dispara: {sepC}", flush=True)

    print("\n=== D. Barrido: hipotesis falsa (L a < K con lam0 a > 1; o lam0 a < 1): tardia a u = 1e9 ===")
    tot = wins = 0
    for _ in range(400):
        eps = float(rng.choice([0.1, 0.25, 0.5, 0.75]))
        a = math.log2(1 + eps)
        modo = int(rng.integers(0, 2))
        K = float(rng.uniform(C0, 4.0))
        p = float(rng.choice([2, 3, 5, 10]))
        if modo == 0:
            lam = float(rng.uniform(1.15 / a, 12.0 / a))
            L = K / a * float(rng.uniform(0.5, 0.97))
        else:
            lam = float(rng.uniform(1.05, 0.95 / a)) if 0.95 / a > 1.05 else 1.05
            if lam * a >= 0.97:
                continue
            L = K / a * float(rng.uniform(1.5, 1e6))
        r = tardia(eps, lam, p, K, L, 1e9, logN)
        tot += 1
        if r["res"] in ("X", "N"):
            wins += 1
        else:
            print(f"   NO GANA: modo={modo} eps={eps} lam={lam:.4f} p={p} K={K:.4f} L={L:.4f} {r}", flush=True)
    print(f"   corridas={tot}  gana={wins}", flush=True)
    print("FIN", flush=True)
