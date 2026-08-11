# -*- coding: utf-8 -*-
"""La ley en k de s: identidad de primer momento (k-2L) y el test de 1/k.

TESIS. El s que mide (TD) -- s = |E[(-1)^{pi_u0}]| sobre la familia compatible -- no es
un problema de cancelacion de caracteres sino un DESVIO DE PRIMER MOMENTO. De las dos
restricciones que impone perfiles_local (Lema Pi):
     pi_u in {0,1} para todo u en F      y      sum(pi) + p_a + p_b = q + 1,  q = alpha+p_a
sale, por core admisible y sin ninguna aproximacion,
     sum_{u in F} (-1)^{pi_u} = k - 2L ,   L := sum pi_u = alpha + 1 - p_b
     ==>  k - 2L = k - 2*alpha - 2 + 2*p_b .
Promediando sobre el vertice marcado u0 (que el host simetriza),
     s_prom = | k - 2 - 2 E[alpha] + 2 E[p_b] | / k .
El numerador es Theta(1) generico ==> s ~ C/k: decaimiento POLINOMIAL. La vara de (TD)
pide 0.947^{k-w}, o sea EXPONENCIAL. Y rho_typ = E[s^2]^{1/(2(k-1))} -> 1 para cualquier
ley polinomial: la "deriva hacia la vara" de TD_lambda_deriva es lo que cualquier 1/k^2
produce, no una senal.

CRITERIO FIJADO ANTES DE MEDIR (2026-08-11):
  L0  IDENTIDAD: en cada (F,pi) admisible, sum_u (-1)^{pi_u} = k-2L y k-2L = k-2a-2+2pb.
      Tolerancia CERO. Una sola falla y el lema es falso.
  L1  PRIMER MOMENTO: s_prom (promediando el vertice marcado dentro de cada plantilla)
      coincide con |k-2-2E[alpha]+2E[pb]|/k con error relativo <= 1e-9 (es algebra, pero
      se verifica sobre el pipeline real, con estratos y todo).
  L2  LEY 1/k en el host sano: s_prom * k constante en k=3..7 dentro de un factor 2
      (max/min <= 2.0). Si se cumple, la lectura "rho_typ deriva" queda explicada.
  L3  CONTROL: en twin, s_prom * k CRECE con k (factor >= 2.0 entre k=3 y k=7), o sea
      s = Theta(1). Sin esto el test no discrimina y L2 no significa nada.
  L4  NUMERADOR: |k-2-2E[alpha]+2E[pb]| <= 2.0 en todo k medido del host sano
      (Theta(1)), y > 2.0 en twin a k>=5.

Uso:  python3.13 verificar_TD_leyk.py [gnp|twin] [m_log2]
"""
import json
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
    x ^= x >> 31
    return x & M64


class HostPerezoso:
    """A[u][v] = f(hash(u,v)): memoria O(1), consulta O(1)."""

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
    """Perfiles admisibles del core F (Lema Pi). Identico a verificar_TD_curva.py."""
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
            out.append((pis, pa, pb, q, alpha))
    return out


def plantilla(H, rng):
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


def celda_plantilla(H, a, b, c, rng, K, nsamp, ncomp_obj=400):
    """Acumula por estrato z: el numerador con u0 FIJO, el promediado sobre u in F,
    y los primeros momentos de alpha y p_b. Devuelve el estrato dominante."""
    m = H.m
    u0 = rng.randrange(m)
    while u0 in (a, b, c):
        u0 = rng.randrange(m)
    # estr[z] = [num_fijo, num_prom, den, suma_alpha, suma_pb, fallas_L0]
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
            e = estr.setdefault(z, [0, 0, 0, 0, 0, 0])
            for (pis, pa, pb, q, alpha) in Pi:
                signos = sum((-1) ** t for t in pis)
                L = sum(pis)
                if signos != K - 2 * L or K - 2 * L != K - 2 * alpha - 2 + 2 * pb:
                    e[5] += 1                      # L0: falla de identidad
                e[0] += (-1) ** pis[0]             # u0 fijo (protocolo viejo)
                e[1] += signos                     # promediado sobre u in F
                e[2] += 1
                e[3] += alpha
                e[4] += pb
        if estr:
            dom = max(estr.values(), key=lambda t: t[2])
            if dom[2] >= ncomp_obj:
                break
    if not estr:
        return None
    dom = max(estr.values(), key=lambda t: t[2])
    if dom[2] < 200:
        return None
    return dom


def corrida(tipo, mlog, ks, npl_map, nsa_map, seed0=4016, ncl=8):
    m = 1 << mlog
    print(f"host={tipo} m=2^{mlog} | identidad k-2L, ley 1/k, primer momento",
          flush=True)
    print("L0 identidad (0 fallas) - L1 primer momento - L2 ley 1/k - L3 control "
          "- L4 numerador\n", flush=True)
    filas = []
    for K in ks:
        H = HostPerezoso(m, seed0 + K, tipo, ncl)
        rng = random.Random(seed0 * 977 + K)
        npl, nsamp = npl_map[K], nsa_map[K]
        acc = []
        intentos = 0
        while len(acc) < npl and intentos < npl * 12:
            intentos += 1
            pl = plantilla(H, rng)
            if pl is None:
                continue
            r = celda_plantilla(H, pl[0], pl[1], pl[2], rng, K, nsamp)
            if r is not None:
                acc.append(r)
        if not acc:
            continue
        fallas = sum(r[5] for r in acc)
        den = sum(r[2] for r in acc)
        s_fijo = sum(abs(r[0]) for r in acc) / den            # |.| por plantilla
        s_prom = abs(sum(r[1] for r in acc)) / (K * den)      # promediado en u
        Ealpha = sum(r[3] for r in acc) / den
        Epb = sum(r[4] for r in acc) / den
        num = abs(K - 2 - 2 * Ealpha + 2 * Epb)
        s_pred = num / K
        err = abs(s_prom - s_pred) / max(s_pred, 1e-12)
        filas.append({"k": K, "n_plantillas": len(acc), "den": den,
                      "s_fijo": s_fijo, "s_prom": s_prom, "s_pred": s_pred,
                      "numerador": num, "E_alpha": Ealpha, "E_pb": Epb,
                      "s_prom_x_k": s_prom * K, "s_fijo_x_k": s_fijo * K,
                      "fallas_L0": fallas, "err_L1": err})
        print(f"  k={K} n={len(acc):3d} den={den:6d} | s_prom={s_prom:.4f} "
              f"s_pred={s_pred:.4f} err={err:.1e} | s*k={s_prom*K:.3f} | "
              f"num={num:.3f} E[a]={Ealpha:.3f} E[pb]={Epb:.3f} | "
              f"s_fijo={s_fijo:.4f} (s_fijo*k={s_fijo*K:.3f}) | "
              f"L0 {'OK' if fallas == 0 else f'FALLA x{fallas}'}", flush=True)

    if not filas:
        return filas
    print(f"\nRESUMEN {tipo} m=2^{mlog}", flush=True)
    f0 = sum(f["fallas_L0"] for f in filas)
    print(f"  L0 identidad k-2L        : {'OK (0 fallas)' if f0 == 0 else f'FALLA x{f0}'}")
    e1 = max(f["err_L1"] for f in filas)
    print(f"  L1 primer momento        : err_max={e1:.2e} "
          f"{'OK' if e1 <= 1e-9 else 'FALLA'}")
    v = [f["s_prom_x_k"] for f in filas]
    rz = max(v) / max(min(v), 1e-12)
    if tipo == "gnp":
        print(f"  L2 ley 1/k (s*k const)   : {' '.join(f'{x:.2f}' for x in v)} "
              f"| max/min={rz:.2f} {'OK' if rz <= 2.0 else 'FALLA'}")
        nmax = max(f["numerador"] for f in filas)
        print(f"  L4 numerador Theta(1)    : max={nmax:.2f} "
              f"{'OK' if nmax <= 2.0 else 'FALLA'}")
    else:
        cr = v[-1] / max(v[0], 1e-12)
        print(f"  L3 control (s*k crece)   : {' '.join(f'{x:.2f}' for x in v)} "
              f"| k7/k3={cr:.2f} {'OK' if cr >= 2.0 else 'FALLA'}")
        alt = [f["numerador"] for f in filas if f["k"] >= 5]
        print(f"  L4 numerador crece       : {' '.join(f'{x:.2f}' for x in alt)} "
              f"{'OK' if alt and min(alt) > 2.0 else 'FALLA'}")
    return filas


if __name__ == "__main__":
    tipo = sys.argv[1] if len(sys.argv) > 1 else "gnp"
    mlog = int(sys.argv[2]) if len(sys.argv) > 2 else 14
    KS = [3, 4, 5, 6, 7]
    NPL = {3: 10, 4: 10, 5: 8, 6: 8, 7: 6}
    NSA = {3: 60_000, 4: 90_000, 5: 150_000, 6: 250_000, 7: 400_000}
    fil = corrida(tipo, mlog, KS, NPL, NSA)
    salida = f"resultados_funsearch/TD_leyk_{tipo}_m{mlog}.json"
    with open(salida, "w", encoding="utf-8") as fh:
        json.dump(fil, fh, ensure_ascii=False, indent=1)
    print(f"\n-> {salida}", flush=True)
