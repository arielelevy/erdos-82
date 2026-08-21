"""
Verificación exhaustiva del PASO 1 del Lema L2.2-ventana (paper A, Lemas 4.5/4.6).

QUÉ VERIFICA
------------
El paso 1 afirma que, para un kernel ADITIVO  p_uv = q + (f_u + f_v)/2  con  Sum f_u = 0,
el cociente de Radon-Nikodym

    RN(A) = Prod_{u<v} (p_uv/q)^{A_uv} * ((1-p_uv)/(1-q))^{1-A_uv}

es una FUNCIÓN DE LA SECUENCIA DE GRADOS salvo un factor e^{O(L^2)} -- constante en k.
La razón: en (f_u+f_v)^2 = f_u^2 + f_v^2 + 2 f_u f_v el único término no aditivo en los
extremos es 2 f_u f_v, y |Sum_{u<v} A_uv f_u f_v| <= (Sum_u |f_u|)^2 / 2 <= k^2 w^2 / 8.

El OBSERVABLE es entonces, sobre cada fibra {A : deg(A) = d} (secuencia ETIQUETADA),

    residuo(d) = max_{A in fibra} log RN(A)  -  min_{A in fibra} log RN(A)

y el paso 1 predice  max_d residuo(d) <= C * L^2  con C independiente de k.
La cota derivada en la nota es  L^2 / (8 q^2)  (a q = 1/2 vale L^2/2).

CONVENCIÓN (explícita, porque el enunciado del lema y el kernel se escriben distinto)
------------------------------------------------------------------------------------
El lema pide  p_uv en [q - w/2, q + w/2]  con  w * sqrt(k) <= L.  Con el kernel aditivo
p_uv = q + (f_u+f_v)/2 eso se consigue con |f_u| <= w/2, que es la convención que usa
este script (perfil equiespaciado y centrado). El flag --amp permite |f_u| <= w para
comparar con la otra lectura.

USO
---
    python l22ventana_paso1.py                 # la tabla de la nota (k=5,6; L=0.5,1,1.5)
    python l22ventana_paso1.py --ks 5 6 7 --Ls 0.5 1.0 1.5 2.0 --q 0.5
    python l22ventana_paso1.py --q 0.3         # otra densidad

Referencia: documentos/L22ventana_paso1_2026-08-21.md
"""

import argparse
import itertools
import math


def perfil(k, w, amp):
    """Perfil aditivo centrado y equiespaciado con max|f_u| = w * amp."""
    if k == 1:
        return [0.0]
    hi = w * amp
    return [hi * (2.0 * i / (k - 1) - 1.0) for i in range(k)]


def verificar(k, L, q, amp):
    """Enumera los 2^C(k,2) grafos y devuelve el residuo máximo sobre las fibras."""
    w = L / math.sqrt(k)
    f = perfil(k, w, amp)
    pares = list(itertools.combinations(range(k), 2))

    # log-pesos por arista: presente y ausente
    lp_on, lp_off, pmin, pmax = [], [], 1.0, 0.0
    for (u, v) in pares:
        p = q + (f[u] + f[v]) / 2.0
        if not (0.0 < p < 1.0):
            raise ValueError(
                f"k={k} L={L} q={q} amp={amp}: p_uv={p:.4f} sale de (0,1); "
                "bajar L, subir k, o usar --amp 0.5"
            )
        pmin, pmax = min(pmin, p), max(pmax, p)
        lp_on.append(math.log(p / q))
        lp_off.append(math.log((1.0 - p) / (1.0 - q)))

    base = sum(lp_off)  # el grafo vacío
    delta = [on - off for on, off in zip(lp_on, lp_off)]

    # por fibra (secuencia de grados ETIQUETADA) guardamos min y max de log RN
    fibras = {}
    for mask in range(1 << len(pares)):
        deg = [0] * k
        lr = base
        m = mask
        idx = 0
        while m:
            if m & 1:
                u, v = pares[idx]
                deg[u] += 1
                deg[v] += 1
                lr += delta[idx]
            m >>= 1
            idx += 1
        d = tuple(deg)
        prev = fibras.get(d)
        if prev is None:
            fibras[d] = [lr, lr, lr, 1]  # min, max, suma, conteo
        else:
            if lr < prev[0]:
                prev[0] = lr
            if lr > prev[1]:
                prev[1] = lr
            prev[2] += lr
            prev[3] += 1

    # dos observables, porque miden cosas distintas:
    #  amplitud  = max-min sobre la fibra  (lo que el paso 1 acota: RN no depende de A|d)
    #  desviacion= max |log RN - media de la fibra|  (la mitad, si la fibra es simetrica)
    amplitud = max(hi - lo for lo, hi, _, _ in fibras.values())
    desviacion = max(max(hi - s / c, s / c - lo) for lo, hi, s, c in fibras.values())
    cota = L * L / (8.0 * q * q)
    return {
        "k": k, "L": L, "q": q, "w": w,
        "p_rango": (pmin, pmax),
        "fibras": len(fibras),
        "grafos": 1 << len(pares),
        "residuo": amplitud,
        "desviacion": desviacion,
        "residuo_sobre_L2": amplitud / (L * L),
        "desv_sobre_L2": desviacion / (L * L),
        "cota": cota,
        "holgura": (cota / amplitud) if amplitud > 0 else float("inf"),
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--ks", type=int, nargs="+", default=[5, 6])
    ap.add_argument("--Ls", type=float, nargs="+", default=[0.5, 1.0, 1.5])
    ap.add_argument("--q", type=float, default=0.5)
    ap.add_argument("--amp", type=float, default=0.5,
                    help="max|f_u| = amp * w. 0.5 => p_uv en [q-w/2, q+w/2] (el lema).")
    a = ap.parse_args()

    print(f"PASO 1 del Lema L2.2-ventana -- q={a.q}, max|f_u| = {a.amp}*w, w = L/sqrt(k)")
    print(f"observable: max_d [ max-min de log RN sobre la fibra deg=d ]")
    print()
    print(f"{'k':>3} {'L':>6} {'w':>7} {'grafos':>9} {'fibras':>7} "
          f"{'amplitud':>12} {'amp/L^2':>9} {'desviacion':>12} {'desv/L^2':>9} "
          f"{'cota':>9} {'holg':>6}")
    print("-" * 106)

    filas = []
    for k in a.ks:
        for L in a.Ls:
            try:
                r = verificar(k, L, a.q, a.amp)
            except ValueError as e:
                print(f"{k:>3} {L:>6.2f}  SALTEADA: {e}")
                continue
            filas.append(r)
            print(f"{r['k']:>3} {r['L']:>6.2f} {r['w']:>7.4f} "
                  f"{r['grafos']:>9} {r['fibras']:>7} "
                  f"{r['residuo']:>12.4e} {r['residuo_sobre_L2']:>9.4f} "
                  f"{r['desviacion']:>12.4e} {r['desv_sobre_L2']:>9.4f} "
                  f"{r['cota']:>9.4f} {r['holgura']:>5.1f}x")

    print()
    # [C1] la cota CLAIMED por la nota del 21/08: residuo <= L^2/(8q^2), constante en k
    ok_cota = all(r["residuo"] <= r["cota"] for r in filas)
    print(f"[C1] residuo <= L^2/(8q^2)  (la cota AFIRMADA, constante en k): "
          f"{'no violada en este rango' if ok_cota else 'VIOLADA'}")

    # [C2] el CONTENIDO de la afirmacion: res/L^2 tiene que ser PLANO en k.
    #      Con w = L/sqrt(k), la cota k^2 w^2 / 8 vale k*L^2/8, NO L^2/8: crece lineal en k.
    print("[C2] la afirmacion 'res/L^2 no crece con k' -- y la ley en k:")
    for L in a.Ls:
        serie = sorted((r["k"], r["residuo_sobre_L2"]) for r in filas
                       if abs(r["L"] - L) < 1e-12 and r["residuo_sobre_L2"] > 0)
        if len(serie) < 2:
            continue
        # ajuste de una ley de potencia res/L^2 ~ c * k^alpha por minimos cuadrados en log
        n = len(serie)
        lx = [math.log(k) for k, _ in serie]
        ly = [math.log(v) for _, v in serie]
        mx, my = sum(lx) / n, sum(ly) / n
        den = sum((x - mx) ** 2 for x in lx)
        alpha = sum((x - mx) * (y - my) for x, y in zip(lx, ly)) / den if den else 0.0
        c = math.exp(my - alpha * mx)
        print(f"     L={L}: " + ", ".join(f"k={k}:{v:.4f}" for k, v in serie)
              + f"   ->  ley  {c:.5f}*k^{alpha:.2f}")
        pred = [(k, c * k ** alpha) for k, _ in serie]
        err = max(abs(v - p) / v for (k, v), (_, p) in zip(serie, pred))
        print(f"            ajuste con error relativo max {100*err:.1f}%"
              + ("   ==> LINEAL en k, no constante" if alpha > 0.6 else ""))

    print()
    print("NOTA: con w = L/sqrt(k) la cota del paso 1 es  k^2 w^2 / 8 = k*L^2/8,")
    print("      NO L^2/8 (eso pediria k*w = L, no w*sqrt(k) = L). Ver el writeup.")


if __name__ == "__main__":
    main()
