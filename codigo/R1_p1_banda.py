"""AUDITORIA de (P-1): el costo de la heterogeneidad, y si la BANDA DE GRADOS lo repara.

POR QUE. (P-1) esta etiquetada HECHA, y su derivacion (R1_lemas_2026-08-16 §(P-1)) usa
covarianza EXCHANGEABLE Sigma = (s^2 - rho)I + rho J con media mu*1, y dice explicitamente
"para el host PURO s^2 = (y-1)/4 y rho = 1/4 exacto". O sea que esta derivada para el host
HOMOGENEO. Con p_u variable la media no es mu*1 y el exponente no colapsa.

LA PREDICCION, DERIVADA Y ESCRITA ANTES DE MEDIR. Con d_u ~ Bin(y-1, p_u):
    log P(todos los grados = r)  =  -(2/(y-1)) sum_u ( r - (y-1)p_u )^2 + (parte homogenea)
minimizado en r = (y-1)*pbar da
    penalizacion  =  exp( -2(y-1)*y*var(p) )  ~  exp( -2 y^2 var(p) )
⟹ si var(p) = Theta(1) el primer momento MUERE en y = Theta(log m), justo donde #82 pide
   omega(log m). Y aks (que ES C-Ramsey) tiene var(p) = 1/48.

EL ARREGLO, y su ancho correcto. Restringir S a una banda de p de ancho w. La penalizacion
pasa a 2y^2 var_banda = 2y^2 w^2/12 = y^2 w^2/6, y pedirla O(1) obliga
    w = O(1/y)      (NO 1/sqrt(y): con 1/sqrt(y) queda y/6, que es Theta(y))
La banda tiene Theta(m/y) vertices ⟹ cuesta y*ln(y) en el exponente contra un presupuesto
y*ln(m/y) ⟹ GRATIS. Y preserva C-Ramsey: hom del inducido <= hom(G), y log(m/y) ~ log m.

─────────────────────────────────────────────────────────────────────────────────
CRITERIOS, FIJADOS ANTES DE CORRER
 (A-1) CONTROL DE VERDAD: para gnp la tasa medida tiene que dar el p_eq del CLT dentro de un
       factor 2. Si no, el estimador esta mal y no se lee nada mas.
 (A-2) VEREDICTO: tasa_full/tasa_gnp tiene que coincidir con exp(-2(y-1)y var(p)) dentro de
       un factor 2, en los dos hosts heterogeneos y los dos y. Si no coincide, mi derivacion
       del costo de la heterogeneidad esta mal.
 (A-3) EL ARREGLO: con la banda de ancho 1/y, tasa_banda/tasa_gnp >= 0,5 y la separacion
       tasa_banda/tasa_full >= 5 a y=8. Si la banda no recupera, el arreglo no sirve.
 (A-4) PODER: >= 50 aciertos por celda; si no, la celda se marca SIN PODER y no se lee.
       Declarado: hetero09 a y=8 tiene tasa ~2,6e-7 y NO se corre (haria falta 2e8).
─────────────────────────────────────────────────────────────────────────────────
"""
import json
import math
import sys
import time

import numpy as np


def perfil(nb, m):
    if nb == "gnp":
        return np.full(m, 0.5)
    if nb == "aks":
        return 0.25 + np.arange(m) / (2.0 * m)          # [0,25 , 0,75)
    if nb == "hetero09":
        return 0.1 + 0.8 * np.arange(m) / m             # [0,1 , 0,9)
    raise ValueError(nb)


def construir(p, rng):
    m = len(p)
    P = (p[:, None] + p[None, :]) / 2.0
    A = rng.random((m, m)) < P
    A = np.triu(A, 1)
    return (A | A.T)


def tasa(A, idx, y, n, rng):
    """P(el y-conjunto inducido es regular), muestreando y-conjuntos DENTRO de idx."""
    k = len(idx)
    if k < y:
        return 0.0, 0, 0
    sub = A[np.ix_(idx, idx)]
    hits = 0
    lote = 200000
    hecho = 0
    while hecho < n:
        b = min(lote, n - hecho)
        S = np.argsort(rng.random((b, k)), axis=1)[:, :y]        # b muestras de y indices
        for i in range(b):
            s = S[i]
            d = sub[np.ix_(s, s)].sum(axis=1)
            if d.min() == d.max():
                hits += 1
        hecho += b
    return hits / n, hits, n


def main():
    salida = sys.argv[1] if len(sys.argv) > 1 else "p1_banda.json"
    m = 64
    res = []
    print(f"m={m}   banda de ancho w = 1/y   (A-4) poder = 50 aciertos")
    print(f"{'host':>9} {'y':>3} {'var(p)':>8} {'tasa_full':>11} {'hits':>6} "
          f"{'tasa_banda':>11} {'hits':>6} {'pred full':>10} {'pred banda':>10}")
    base = {}
    for y in (6, 8):
        for nb in ("gnp", "aks", "hetero09"):
            if nb == "hetero09" and y == 8:
                print(f"{nb:>9} {y:>3}  --- NO SE CORRE (A-4): tasa ~2,6e-7, harian falta 2e8")
                continue
            n = 1000000 if y == 6 else (2000000 if nb == "gnp" else 12000000)
            rng = np.random.default_rng(7)
            p = perfil(nb, m)
            A = construir(p, rng)
            t0 = time.time()
            tf, hf, _ = tasa(A, np.arange(m), y, n, rng)
            # banda de ancho 1/y centrada donde haya mas vertices (perfil lineal: cualquiera)
            w = 1.0 / y
            c0 = p.mean()
            idx = np.where((p >= c0 - w / 2) & (p <= c0 + w / 2))[0]
            tb, hb, _ = tasa(A, idx, y, n, rng)
            vp = float(p.var())
            vb = float(p[idx].var()) if len(idx) else 0.0
            pf = math.exp(-2 * (y - 1) * y * vp)
            pb = math.exp(-2 * (y - 1) * y * vb)
            if nb == "gnp":
                base[y] = tf
            r = dict(host=nb, y=y, var_p=vp, var_banda=vb, nbanda=int(len(idx)),
                     tasa_full=tf, hits_full=hf, tasa_banda=tb, hits_banda=hb,
                     pred_full=pf, pred_banda=pb, n=n)
            res.append(r)
            print(f"{nb:>9} {y:>3} {vp:>8.5f} {tf:>11.3e} {hf:>6} {tb:>11.3e} {hb:>6} "
                  f"{pf:>10.4f} {pb:>10.4f}   (|banda|={len(idx)}, {time.time()-t0:.0f}s)")
            with open(salida, "w") as f:
                json.dump(res, f, indent=1)
            sys.stdout.flush()

    print("\n(A-1) control: gnp contra el p_eq del CLT")
    for y in (6, 8):
        b = [math.comb(y - 1, d) / 2.0 ** (y - 1) for d in range(y)]
        peq = 2 * sum(b[d] ** y for d in range(y) if (y * d) % 2 == 0)
        print(f"      y={y}: medido {base.get(y, float('nan')):.3e}  CLT {peq:.3e}  "
              f"razon {base.get(y, float('nan'))/peq:.3f}")
    print("\n(A-2)/(A-3) razones contra gnp, y contra la prediccion")
    print(f"{'host':>9} {'y':>3} {'full/gnp':>9} {'pred':>8} {'x':>6} | "
          f"{'banda/gnp':>10} {'pred':>8} {'x':>6} | {'banda/full':>10}")
    for r in res:
        if r["host"] == "gnp":
            continue
        g = base[r["y"]]
        rf, rb = r["tasa_full"] / g, r["tasa_banda"] / g
        print(f"{r['host']:>9} {r['y']:>3} {rf:>9.4f} {r['pred_full']:>8.4f} "
              f"{rf/r['pred_full']:>6.2f} | {rb:>10.4f} {r['pred_banda']:>8.4f} "
              f"{rb/r['pred_banda']:>6.2f} | {r['tasa_banda']/r['tasa_full']:>10.2f}")
    print(f"\nlisto -> {salida}")


if __name__ == "__main__":
    main()
