"""SWITCHINGS: el ULTIMO paso, y su precio en el exponente — la cuenta que decide.

EL ALGEBRA (elemental, y hay que verificarla antes de creerla). Con T = S - v + w y
u in S\{v}:   deg_T(u) = deg_S(u) - A_uv + A_uw.  Pedir que T sea r'-regular obliga
        A_uw  =  r' - deg_S(u) + A_uv     para TODO u in S\{v}
o sea que el PATRON ENTERO de w sobre S\{v} esta PRESCRITO (y-1 bits), mas
deg_T(w) = r'. Consecuencias:
  (a) una (v,r') es FACTIBLE solo si deg_S(u) - A_uv in {r'-1, r'} para todo u  ← condicion
      sobre S, no sobre w. Por eso la mayoria de los S no tiene ningun swap a phi=0.
  (b) dada una (v,r') factible, los w que sirven son los que matchean y-1 bits
      ⟹ E[#w] = (m-y) * 2^{-(y-1)} en un host balanceado.
  ⟹ avg_a  ~  c * m * 2^{-y}:  el ultimo paso cuesta  y*log2 + O(1)  en el exponente.

Y EL PRESUPUESTO es log C(m,y) ~ y*log(m/y). Entonces la fraccion del exponente que el
switching consume es
        (y*log2 + log max_b) / (y*log(m/y))  ->  log2 / log(m/y)  -> 0
o sea que el margen NO es una constante: crece como log m. Eso es lo que este script mide.
⚠ En un host adversarial, «cuantos w matchean un patron prescrito» NO es 2^{-(y-1)}: es
exactamente la anti-concentracion conjunta de grados, o sea la familia (LOW-W) de
R1_familia_unica. Aca se mide el host balanceado, que es el control.

─────────────────────────────────────────────────────────────────────────────────
CRITERIOS, FIJADOS ANTES DE CORRER
 (F-1) VALIDACION, tolerancia 0: a(S) por el algebra de patrones == a(S) por enumeracion
       bruta de los y(m-y) swaps, sobre 300 S al azar en (16,6) y (20,7). Si difiere en
       uno solo, el algebra esta mal y no se lee nada mas.
 (F-2) VEREDICTO: pendiente de log2(avg_a) contra y, a m fijo. Prediccion: -1 por unidad
       de y (un bit prescrito mas por vertice). Si la pendiente es ~ -1, el costo del
       ultimo paso es y*log2 y la fraccion consumida es log2/log(m/y) -> 0.
       Si la pendiente fuera mas negativa que -1, el costo crece mas rapido y hay que
       rehacer la cuenta.
 (F-3) CONTROL DE m: a y fijo, avg_a debe crecer PROPORCIONAL a (m-y) (un candidato w mas
       por vertice de mas). Si no escala lineal, el modelo esta mal.
 (F-4) CONTROL DE PODER del muestreo: se reporta #hits (S con a(S)>0). Si #hits < 30 la
       celda se marca SIN PODER y no se usa en el ajuste. Declarado antes de medir.
─────────────────────────────────────────────────────────────────────────────────
"""
import json
import math
import random
import sys
import time
from itertools import combinations


def gnp(m, rng):
    a = [0] * m
    for i in range(m):
        for j in range(i + 1, m):
            if rng.random() < 0.5:
                a[i] |= 1 << j
                a[j] |= 1 << i
    return a


def phi_de(degs, y):
    rs = range(0, y) if y % 2 == 0 else range(0, y, 2)
    return min(sum((d - r) ** 2 for d in degs) for r in rs)


def a_patron(A, m, S, y):
    """#(v,w) tales que S-v+w es regular, por el algebra de patrones."""
    maskS = 0
    for v in S:
        maskS |= 1 << v
    deg = {u: (A[u] & maskS).bit_count() for u in S}
    tot = 0
    for v in S:
        resto = [u for u in S if u != v]
        maskR = maskS ^ (1 << v)
        # d'_u = deg_S(u) - A_uv  = grado de u dentro de S\{v}
        dp = {u: deg[u] - ((A[u] >> v) & 1) for u in resto}
        for rp in range(0, y):
            if (y * rp) % 2:
                continue
            req = 0
            ok = True
            for u in resto:
                b = rp - dp[u]
                if b == 1:
                    req |= 1 << u
                elif b != 0:
                    ok = False
                    break
            if not ok:
                continue
            for w in range(m):
                if (maskS >> w) & 1:
                    continue
                if (A[w] & maskR) == req and req.bit_count() == rp:
                    tot += 1
    return tot


def a_bruto(A, m, S, y):
    maskS = 0
    for v in S:
        maskS |= 1 << v
    tot = 0
    for i in range(y):
        base = tuple(u for q, u in enumerate(S) if q != i)
        for w in range(m):
            if (maskS >> w) & 1:
                continue
            T = base + (w,)
            mk = 0
            for u in T:
                mk |= 1 << u
            if phi_de([(A[u] & mk).bit_count() for u in T], y) == 0:
                tot += 1
    return tot


def validar(rng):
    print("(F-1) validacion patron vs bruto, tolerancia 0")
    for (m, y) in ((16, 6), (20, 7)):
        A = gnp(m, random.Random(82))
        mal = 0
        for _ in range(300):
            S = tuple(sorted(rng.sample(range(m), y)))
            if a_patron(A, m, S, y) != a_bruto(A, m, S, y):
                mal += 1
        print(f"      m={m} y={y}: discrepancias = {mal}  "
              f"{'OK' if mal == 0 else 'ALGEBRA MAL -> no leer nada mas'}")
        if mal:
            sys.exit(1)


def medir(A, m, y, nmu, rng):
    t0 = time.time()
    sa = 0
    hits = 0
    for _ in range(nmu):
        S = tuple(sorted(rng.sample(range(m), y)))
        c = a_patron(A, m, S, y)
        sa += c
        if c:
            hits += 1
    avg = sa / nmu
    pred = (m - y) * 2.0 ** (-(y - 1))
    print(f"  m={m:>3} y={y:>2}  n={nmu}  avg_a={avg:.6g}  hits={hits:>6}  "
          f"pred (m-y)2^-(y-1)={pred:.4g}  avg_a/pred={avg/pred if pred else 0:.3g}  "
          f"{'' if hits >= 30 else '<< SIN PODER (F-4)'}  ({time.time()-t0:.0f}s)")
    return dict(m=m, y=y, n=nmu, avg_a=avg, hits=hits, pred=pred)


def main():
    salida = sys.argv[1] if len(sys.argv) > 1 else "switch_ultimo.json"
    rng = random.Random(7)
    validar(rng)
    res = []
    print("\n(F-2) escalado en y, m=24 y m=32")
    for m in (24, 32):
        A = gnp(m, random.Random(82))
        for y in range(6, 15):
            n = 20000 if y <= 9 else (80000 if y <= 12 else 300000)
            res.append(medir(A, m, y, n, rng))
            with open(salida, "w") as f:
                json.dump(res, f, indent=1)
            sys.stdout.flush()
    print("\n(F-3) control de m a y=8")
    for m in (20, 24, 28, 32, 40):
        A = gnp(m, random.Random(82))
        res.append(medir(A, m, 8, 20000, rng))
        with open(salida, "w") as f:
            json.dump(res, f, indent=1)
        sys.stdout.flush()

    print("\n--- ajuste (F-2): pendiente de log2(avg_a) vs y (solo celdas con poder) ---")
    for m in (24, 32):
        pts = [(r["y"], r["avg_a"]) for r in res
               if r["m"] == m and r["hits"] >= 30 and r["avg_a"] > 0]
        if len(pts) >= 3:
            xs = [p[0] for p in pts]
            ys = [math.log2(p[1]) for p in pts]
            n = len(xs)
            mx = sum(xs) / n
            my = sum(ys) / n
            sl = sum((x - mx) * (yv - my) for x, yv in zip(xs, ys)) / sum((x - mx) ** 2 for x in xs)
            print(f"  m={m}: pendiente = {sl:.4f}  (prediccion -1)  y en {xs}")
    print(f"\nlisto -> {salida}")


if __name__ == "__main__":
    main()
