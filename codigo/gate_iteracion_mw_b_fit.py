# -*- coding: utf-8 -*-
"""GATE B, punto 5: tendencia con k de x_d/k de la torre.  Parsea los logs de
codigo/resultados_funsearch/iteracion_mw/ y ajusta a + b/k  y  a + b*log2(k)/k.
Sin inventar datos: solo k con log presente."""
import re, sys, glob, math, os
import numpy as np

DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "resultados_funsearch", "iteracion_mw")


def parsear(path):
    """Devuelve lista de (k, q, pa, pb, ab, {d: x_d/k})."""
    txt = open(path, encoding="utf-8", errors="replace").read()
    bloques = re.split(r"\n(?==== k=)", txt)
    out = []
    for bl in bloques:
        mh = re.search(r"=== k=(\d+)\s+rebanada \(q,pa,pb\)=\((\d+),(\d+),(\d+)\)\s+ab=(\w+)", bl)
        if not mh:
            continue
        k = int(mh.group(1)); q = int(mh.group(2)); pa = int(mh.group(3)); pb = int(mh.group(4))
        ab = mh.group(5) == "true"
        mt = re.search(r"TORRE de momentos.*?\n(.*?)\n\s*torre: peor", bl, re.S)
        if not mt:
            continue
        d2x = {}
        for ln in mt.group(1).split("\n"):
            m = re.match(r"\s+(\d+)\s+(\d+)\s+(-?[\d.]+)\s+(-?[\d.]+)", ln)
            if m:
                d2x[int(m.group(2))] = float(m.group(4))
        if d2x:
            out.append((k, q, pa, pb, ab, d2x))
    return out


def ajustar(ks, ys, base):
    """y = a + b*base(k). Devuelve a, b, residuo rms, y a por leave-one-out (min,max)."""
    X = np.column_stack([np.ones(len(ks)), np.array([base(k) for k in ks])])
    y = np.array(ys)
    beta, *_ = np.linalg.lstsq(X, y, rcond=None)
    res = float(np.sqrt(np.mean((X @ beta - y) ** 2)))
    aloo = []
    if len(ks) > 2:
        for i in range(len(ks)):
            Xi = np.delete(X, i, 0); yi = np.delete(y, i)
            bi, *_ = np.linalg.lstsq(Xi, yi, rcond=None)
            aloo.append(bi[0])
    return float(beta[0]), float(beta[1]), res, (min(aloo), max(aloo)) if aloo else (float("nan"),) * 2


def main():
    reg = {}
    for f in sorted(glob.glob(os.path.join(DIR, "*.log"))):
        for (k, q, pa, pb, ab, d2x) in parsear(f):
            reg[(k, q, pa, pb, ab)] = (d2x, os.path.basename(f))
    print("Series de torre disponibles (de los logs del repo + las corridas del gate):")
    for key in sorted(reg):
        k, q, pa, pb, ab = key
        d2x, src = reg[key]
        print("  k=%2d (%d,%d,%d) ab=%-5s  d0=%.4f d1=%.4f d2=%.4f d3=%.4f d4=%.4f   [%s]"
              % (k, q, pa, pb, ab, d2x.get(0, float('nan')), d2x.get(1, float('nan')),
                 d2x.get(2, float('nan')), d2x.get(3, float('nan')), d2x.get(4, float('nan')), src))

    for etiq, filtro in (("CON anclas (rebanada central pa=0,pb=1)",
                          lambda key: key[4] and key[2] == 0 and key[3] == 1 and
                                      abs(key[1] - (key[0] + 1) // 2) <= 1),
                         ("SIN anclas (--noab, pa=pb=0)", lambda key: not key[4])):
        sel = sorted([key for key in reg if filtro(key)])
        # una entrada por k (la de mayor P(compat) si hay varias -> tomamos la primera)
        vistos = {}
        for key in sel:
            if key[0] not in vistos:
                vistos[key[0]] = key
        ks = sorted(vistos)
        print("\n" + "=" * 92)
        print("AJUSTE  %s   k = %s" % (etiq, ks))
        print("=" * 92)
        for d in (0, 1, 2, 3, 4):
            ys = [reg[vistos[k]][0].get(d) for k in ks]
            kk = [k for k, y in zip(ks, ys) if y is not None]
            yy = [y for y in ys if y is not None]
            if len(kk) < 3:
                continue
            a1, b1, r1, loo1 = ajustar(kk, yy, lambda k: 1.0 / k)
            a2, b2, r2, loo2 = ajustar(kk, yy, lambda k: math.log2(k) / k)
            print("  d=%d  datos %s" % (d, ["%.4f" % v for v in yy]))
            print("        a + b/k       : a = %.4f  b = %+.3f  rms = %.4f  LOO a in [%.4f, %.4f]"
                  % (a1, b1, r1, loo1[0], loo1[1]))
            print("        a + b*log2k/k : a = %.4f  b = %+.3f  rms = %.4f  LOO a in [%.4f, %.4f]"
                  % (a2, b2, r2, loo2[0], loo2[1]))


if __name__ == "__main__":
    main()


# --- extension: theta, log2<mu>/k, y la BRECHA tope - max(torre d>=1) --------------------------
def parsear_tope(path):
    txt = open(path, encoding="utf-8", errors="replace").read()
    out = []
    for bl in re.split(r"\n(?==== k=)", txt):
        mh = re.search(r"=== k=(\d+)\s+rebanada \(q,pa,pb\)=\((\d+),(\d+),(\d+)\)\s+ab=(\w+)", bl)
        mt = re.search(r"tope l=k-1: <mu> = ([\d.eE+-]+)\s+log2<mu>/k = (-?[\d.]+)\s+"
                       r"log2<mu>/\(k-1\) = (-?[\d.]+)\s+theta\(libres\) = ([\d.]+)", bl)
        if mh and mt:
            out.append((int(mh.group(1)), int(mh.group(2)), int(mh.group(3)), int(mh.group(4)),
                        mh.group(5) == "true", float(mt.group(2)), float(mt.group(3)), float(mt.group(4))))
    return out


def extra():
    import glob as _g
    reg = {}
    for f in sorted(_g.glob(os.path.join(DIR, "*.log"))):
        for t in parsear_tope(f):
            reg[t[:5]] = t[5:]
    tor = {}
    for f in sorted(_g.glob(os.path.join(DIR, "*.log"))):
        for (k, q, pa, pb, ab, d2x) in parsear(f):
            tor[(k, q, pa, pb, ab)] = d2x
    for etiq, filt in (("ab central (pa=0,pb=1)",
                        lambda K: K[4] and K[2] == 0 and K[3] == 1 and abs(K[1] - (K[0] + 1) // 2) <= 1),
                       ("noab", lambda K: not K[4])):
        sel = {}
        for K in sorted(reg):
            if filt(K) and K[0] not in sel:
                sel[K[0]] = K
        ks = sorted(sel)
        if len(ks) < 3:
            continue
        print("\n" + "=" * 92)
        print("TOPE / theta / BRECHA  --  %s   k = %s" % (etiq, ks))
        print("=" * 92)
        print("   k   log2<mu>/k  log2<mu>/(k-1)   theta    x_top/k   max_{d>=1} x_d/k   brecha")
        filas = []
        for k in ks:
            K = sel[k]
            lmk, lmk1, th = reg[K]
            d2x = tor.get(K, {})
            xt = d2x.get(0, float("nan"))
            resto = [v for d, v in d2x.items() if d >= 1]
            mx = max(resto) if resto else float("nan")
            filas.append((k, lmk, lmk1, th, xt, mx, xt - mx))
            print("  %3d  %9.4f  %13.4f  %7.4f  %8.4f  %14.4f  %8.4f" % filas[-1])
        for nom, col in (("log2<mu>/k", 1), ("log2<mu>/(k-1)", 2), ("theta", 3),
                         ("x_top/k", 4), ("brecha tope-torre", 6)):
            yy = [f[col] for f in filas]
            kk = [f[0] for f in filas]
            if any(math.isnan(v) for v in yy):
                kk = [k for k, v in zip(kk, yy) if not math.isnan(v)]
                yy = [v for v in yy if not math.isnan(v)]
            if len(kk) < 3:
                continue
            a1, b1, r1, loo1 = ajustar(kk, yy, lambda k: 1.0 / k)
            a2, b2, r2, loo2 = ajustar(kk, yy, lambda k: math.log2(k) / k)
            print("   %-18s  a+b/k: a=%+.4f b=%+.3f rms=%.4f LOO[%+.4f,%+.4f] | a+b log2k/k: a=%+.4f rms=%.4f"
                  % (nom, a1, b1, r1, loo1[0], loo1[1], a2, r2))


if "--extra" in sys.argv:
    extra()


# --- ajuste con la forma TEORICA: <mu> ~ k^{-C} 2^{-kappa k}  =>  log2<mu> = -kappa k - C log2 k + c0
def teorico():
    import glob as _g
    reg = {}
    for f in sorted(_g.glob(os.path.join(DIR, "*.log"))):
        for t in parsear_tope(f):
            reg[t[:5]] = t[5:]
    for etiq, filt in (("ab central", lambda K: K[4] and K[2] == 0 and K[3] == 1 and abs(K[1] - (K[0] + 1) // 2) <= 1),
                       ("noab", lambda K: not K[4])):
        sel = {}
        for K in sorted(reg):
            if filt(K) and K[0] not in sel:
                sel[K[0]] = K
        ks = sorted(sel)
        for kmin in (min(ks), 10, 12):
            kk = [k for k in ks if k >= kmin]
            if len(kk) < 4:
                continue
            y = np.array([reg[sel[k]][0] * k for k in kk])          # log2<mu>
            X = np.column_stack([np.array(kk, float), np.log2(kk), np.ones(len(kk))])
            b, *_ = np.linalg.lstsq(X, y, rcond=None)
            res = float(np.sqrt(np.mean((X @ b - y) ** 2)))
            kap = -b[0]
            print("  %-10s k>=%2d (n=%2d): log2<mu> = -%.4f k %+.3f log2k %+.3f   rms=%.4f"
                  "  => kappa=%.4f  (1+kappa)/2 = %.4f" % (etiq, kmin, len(kk), kap, b[1], b[2], res, kap, (1 + kap) / 2))
        # control: forzar kappa = log2(3/2) y ver el residuo
        kk = ks
        y = np.array([reg[sel[k]][0] * k for k in kk])
        kap0 = math.log2(1.5)
        X = np.column_stack([np.log2(kk), np.ones(len(kk))])
        b, *_ = np.linalg.lstsq(X, y + kap0 * np.array(kk, float), rcond=None)
        r = float(np.sqrt(np.mean((X @ b - (y + kap0 * np.array(kk, float))) ** 2)))
        print("  %-10s control kappa:=log2(3/2)=0.5850 forzado: C=%.3f c0=%.3f rms=%.4f"
              % (etiq, -b[0], b[1], r))


if "--teorico" in sys.argv:
    print("\n" + "=" * 92)
    print("AJUSTE TEORICO  log2<mu> = -kappa*k - C*log2 k + c0   (la nota hermana predice kappa=log2(3/2)=0.5850)")
    print("=" * 92)
    teorico()


# --- forma teorica para la torre: x_d/k = a + (b log2k + c)/k   (a = (1+kappa_d)/2)
def torre_teorico():
    import glob as _g
    tor, reg = {}, {}
    for f in sorted(_g.glob(os.path.join(DIR, "*.log"))):
        for (k, q, pa, pb, ab, d2x) in parsear(f):
            tor[(k, q, pa, pb, ab)] = d2x
    for etiq, filt in (("ab central", lambda K: K[4] and K[2] == 0 and K[3] == 1 and abs(K[1] - (K[0] + 1) // 2) <= 1),
                       ("noab", lambda K: not K[4])):
        sel = {}
        for K in sorted(tor):
            if filt(K) and K[0] not in sel:
                sel[K[0]] = K
        ks = sorted(sel)
        print("\n  --- %s   k = %s" % (etiq, ks))
        series = {}
        for d in (0, 1, 2, 3):
            series["d=%d" % d] = [(k, tor[sel[k]][d]) for k in ks if d in tor[sel[k]]]
        series["max_{d>=1}"] = [(k, max(v for dd, v in tor[sel[k]].items() if dd >= 1)) for k in ks]
        series["max TODO"] = [(k, max(tor[sel[k]].values())) for k in ks]
        for nom, pares in series.items():
            kk = np.array([p[0] for p in pares], float)
            yy = np.array([p[1] for p in pares])
            if len(kk) < 4:
                continue
            X = np.column_stack([np.ones(len(kk)), np.log2(kk) / kk, 1.0 / kk])
            b, *_ = np.linalg.lstsq(X, yy, rcond=None)
            r = float(np.sqrt(np.mean((X @ b - yy) ** 2)))
            X2 = np.column_stack([np.ones(len(kk)), 1.0 / kk])
            b2, *_ = np.linalg.lstsq(X2, yy, rcond=None)
            r2 = float(np.sqrt(np.mean((X2 @ b2 - yy) ** 2)))
            # con k >= 10 solamente
            msk = kk >= 10
            a3 = float("nan")
            if msk.sum() >= 4:
                b3, *_ = np.linalg.lstsq(X[msk], yy[msk], rcond=None)
                a3 = float(b3[0])
            print("     %-11s a+(b log2k+c)/k: a=%.4f rms=%.4f | a+b/k: a=%.4f rms=%.4f | (k>=10, 3par) a=%.4f"
                  % (nom, b[0], r, b2[0], r2, a3))
        print("     [referencia: tope asintotico de la nota (1+kappa)/2 = 0.7925 con kappa=log2(3/2)]")


if "--torreteo" in sys.argv:
    print("\n" + "=" * 92)
    print("TORRE, forma teorica  x_d/k = a + (b log2 k + c)/k")
    print("=" * 92)
    torre_teorico()
