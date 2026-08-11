# -*- coding: utf-8 -*-
"""rho_typ SOBRE LA CURVA OPERATIVA k = c*log2(m) - 3. El numero que (TD) nunca midio.

CONTEXTO. TD_lambda_deriva_2026-08-11 establecio dos cosas:
 (i) E[s^2] = Lambda_1, la cantidad que cierra (TD), con Sigma^{1/k} ~ 1 + rho_typ y
     rho_typ = E[s^2]^{1/(2(k-1))} contra la vara 0.947;
 (ii) rho_typ DERIVA hacia la vara al crecer k (0.70 -> 0.78 -> 0.82 en k=5,6,7), medido
     a m = 36-40, o sea con el core ocupando 15-20% del host.
El regimen real es k = y-3 con y = c*log2(m): a m=40 el k operativo es < 0. Todas las
mediciones del proyecto estan FUERA de la curva.

DOS CAMBIOS QUE HACEN ALCANZABLE LA CURVA:
 (a) MUESTREO de cores en vez de enumerar => desaparece el C(m-4, k-1) que topaba m ~ 40.
 (b) HOST PEREZOSO POR HASH: A[u][v] = mix(seed,u,v)&1, sin construir ni guardar el grafo
     => memoria O(1) y consulta O(1); m = 2^20 cuesta lo mismo que m = 40.
Y entonces la curva operativa cae en el rango medible:
     m = 2^12, 2^14, 2^16, 2^18, 2^20  ->  k_op = 3, 4, 5, 6, 7.

CRITERIO FIJADO ANTES DE MEDIR (2026-08-11):
  S1  CURVA: sobre la curva operativa, rho_typ no debe crecer con k (pendiente <= +0.02
      por unidad de k) y debe cumplir rho_typ <= 0.947 en todo el rango.
      Si crece con pendiente comparable a la de m fijo (+0.06/k), la deriva es en k y
      (TD) no cierra asintoticamente: hay que re-arquitecturar.
  S2  SEPARACION: a m fijo (2^16) la pendiente en k debe ser ESTRICTAMENTE MAYOR que
      sobre la curva. Eso es lo que separa "deriva en k" de "deriva en k/log2 m".
  S3  CONTROL: twin sobre la curva debe dar rho_typ mayor que el sano a cada k y cruzar
      0.947 en el rango.
  S4  PISO: E[s^2] >= 3x el piso E[1/den]; si no, la senal es fluctuacion del estimador.

Uso:  python3.13 verificar_TD_curva.py [gnp|spread|twin]
"""
import math
import random
import sys

M64 = (1 << 64) - 1
K1 = 0x9E3779B97F4A7C15
K2 = 0xC2B2AE3D27D4EB4F


def mix(x):
    x &= M64
    x ^= x >> 30
    x = (x * 0xBF58476D1CE4E5B9) & M64
    x ^= x >> 27
    x = (x * 0x94D049BB133111EB) & M64
    return x ^ (x >> 31)


class Host:
    """Grafo perezoso: A[u][v] se calcula por hash, no se guarda. Memoria O(1)."""

    def __init__(self, m, seed, tipo="gnp", ncl=8):
        self.m, self.seed, self.tipo, self.ncl = m, seed, tipo, ncl
        self.cache = {}

    def adj(self, u, v):
        if u == v:
            return 0
        if u > v:
            u, v = v, u
        key = (u << 32) ^ v
        r = self.cache.get(key)
        if r is None:
            h = mix((u * K1) ^ (v * K2) ^ (self.seed * 0x9E3779B1))
            if self.tipo == "gnp":
                r = h & 1
            elif self.tipo == "spread":
                pu = 0.30 if u < self.m // 2 else 0.70
                pv = 0.30 if v < self.m // 2 else 0.70
                r = 1 if (h >> 11) / 9007199254740992.0 < (pu + pv) / 2 else 0
            else:  # twin: blow-up de ncl clases (control positivo)
                cu, cv = u % self.ncl, v % self.ncl
                if cu == cv:
                    r = h & 1
                else:
                    hb = mix((min(cu, cv) * K1) ^ (max(cu, cv) * K2) ^ self.seed)
                    r = hb & 1
            if len(self.cache) < 200_000:
                self.cache[key] = r
        return r


def perfiles_local(H, F, a, b):
    """Perfiles admisibles del core F (Lema Pi). Sin mascaras: k^2/2 consultas."""
    k = len(F)
    degF = [0] * k
    for i in range(k):
        for j in range(i + 1, k):
            if H.adj(F[i], F[j]):
                degF[i] += 1
                degF[j] += 1
    ua = [H.adj(u, a) for u in F]
    ub = [H.adj(u, b) for u in F]
    alpha = sum(ua)
    beta = sum(ub)
    out = []
    for pa in (0, 1):
        for pb in (0, 1):
            q = alpha + pa
            if beta + pb != q:
                continue
            pis = []
            ok = True
            for i in range(k):
                t = q + 1 - (degF[i] + ua[i] + ub[i])
                if t not in (0, 1):
                    ok = False
                    break
                pis.append(t)
            if not ok or sum(pis) + pa + pb != q + 1:
                continue
            out.append((pis, pa, pb, q))
    return out


def plantilla(H, rng):
    """(a,b,c) con b vecino de c y no de a."""
    m = H.m
    for _ in range(200):
        a = rng.randrange(m)
        c = rng.randrange(m)
        if c == a:
            continue
        for _ in range(60):
            b = rng.randrange(m)
            if b in (a, c):
                continue
            if H.adj(c, b) and not H.adj(a, b):
                return a, b, c
    return None


def s2_muestreado(H, a, b, c, rng, K, nsamp, ncomp_obj=600):
    """s^2 = (|num|/den)^2 en el estrato dominante, por muestreo de cores."""
    m = H.m
    u0 = rng.randrange(m)
    while u0 in (a, b, c):
        u0 = rng.randrange(m)
    estr = {}
    hechas = 0
    while hechas < nsamp:
        for _ in range(2000):
            hechas += 1
            F = [u0]
            while len(F) < K:
                v = rng.randrange(m)
                if v in (a, b, c) or v in F:
                    continue
                F.append(v)
            Pi = perfiles_local(H, F, a, b)
            if not Pi:
                continue
            z = sum(1 for u in F if H.adj(a, u) != H.adj(c, u))
            n_, d_ = estr.get(z, (0, 0))
            for (pis, pa, pb, q) in Pi:
                n_ += (-1) ** pis[0]
                d_ += 1
            estr[z] = (n_, d_)
        if estr:
            dom = max(estr.values(), key=lambda t: t[1])
            if dom[1] >= ncomp_obj:
                break
    if not estr:
        return None
    num, den = max(estr.values(), key=lambda t: t[1])
    if den < 300:
        return None
    return (abs(num) / den) ** 2, den


def celda(nombre, H, K, seed, npl, nsamp):
    rng = random.Random(seed * 1000 + K)
    ss, dd = [], []
    intentos = 0
    while len(ss) < npl and intentos < npl * 12:
        intentos += 1
        pl = plantilla(H, rng)
        if pl is None:
            continue
        r = s2_muestreado(H, pl[0], pl[1], pl[2], rng, K, nsamp)
        if r:
            ss.append(r[0])
            dd.append(r[1])
    if len(ss) < 6:
        print(f"  {nombre:22s} k={K} n={len(ss)} insuficiente", flush=True)
        return None
    E = sum(ss) / len(ss)
    piso = sum(1.0 / d for d in dd) / len(dd)
    Ec = max(E - piso, 1e-9)
    rho = Ec ** (1.0 / (2 * (K - 1)))
    alta = sum(1 for s in ss if s > 0.947 ** (2 * (K - 1))) / len(ss)
    print(f"  {nombre:22s} k={K} n={len(ss):2d} den_med={sorted(dd)[len(dd)//2]:5d} | "
          f"E[s2]={E:.4f} piso={piso:.4f} corr={Ec:.4f} | rho={rho:.4f} "
          f"{'OK   ' if rho <= 0.947 else 'SOBRE'} | q_alta={100*alta:4.1f}% "
          f"| S4 {'OK' if E >= 3 * piso else 'FALLA'}", flush=True)
    return rho


def pend(ks, rs):
    n = len(ks)
    mk, mr = sum(ks) / n, sum(rs) / n
    sxx = sum((k - mk) ** 2 for k in ks)
    return (sum((k - mk) * (r - mr) for k, r in zip(ks, rs)) / sxx) if sxx else 0.0


if __name__ == "__main__":
    tipo = sys.argv[1] if len(sys.argv) > 1 else "gnp"
    C = 0.52
    print(f"host={tipo} | curva operativa k = {C}*log2(m) - 3 | vara rho <= 0.947",
          flush=True)
    print("S1 curva (pendiente <= +0.02) - S2 separacion - S3 control - S4 piso\n",
          flush=True)
    # la fraccion compatible cae ~4.8x por unidad de k (medido: 0.0242 a k=5, 0.0050 a
    # k=6) => el presupuesto de muestras tiene que crecer a esa tasa, no linealmente.
    NPL = {3: 24, 4: 24, 5: 20, 6: 12, 7: 10}
    NSA = {3: 40000, 4: 80000, 5: 200000, 6: 900000, 7: 4000000}

    print("--- SOBRE LA CURVA", flush=True)
    ks, rs = [], []
    for lg in (12, 14, 16, 18, 20):
        K = int(round(C * lg - 3))
        if K < 3:
            continue
        H = Host(1 << lg, 4000 + lg, tipo)
        r = celda(f"m=2^{lg} (curva)", H, K, 4000 + lg, NPL[K], NSA[K])
        if r:
            ks.append(K)
            rs.append(r)
    pc_ = pend(ks, rs) if len(ks) >= 3 else float("nan")

    print("\n--- A m FIJO = 2^16 (separacion)", flush=True)
    kf, rf = [], []
    H16 = Host(1 << 16, 4016, tipo)
    for K in (3, 4, 5, 6, 7):
        r = celda("m=2^16 (fijo)", H16, K, 4016, NPL[K], NSA[K])
        if r:
            kf.append(K)
            rf.append(r)
    pf_ = pend(kf, rf) if len(kf) >= 3 else float("nan")

    print(f"\nRESUMEN {tipo}")
    print(f"  pendiente SOBRE LA CURVA : {pc_:+.4f}/k   "
          f"{'S1 OK' if pc_ <= 0.02 else 'S1 FALLA'}")
    print(f"  pendiente a m FIJO 2^16  : {pf_:+.4f}/k   "
          f"{'S2 OK (separa)' if pf_ > pc_ + 0.005 else 'S2 FALLA (no separa)'}")
    if rs:
        print(f"  rho sobre la curva       : " + " ".join(f"k={k}:{r:.3f}"
                                                          for k, r in zip(ks, rs)))
