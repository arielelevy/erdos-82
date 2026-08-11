# -*- coding: utf-8 -*-
"""(CV-c): CV(n_j - g(d_.)) = o(1/y). El enunciado vivo que dejo la rama R2.

REDUCCION EXACTA. De perfiles_local (Lema Pi), un vertice v es compatible con (F,pi) sii
    deg_F(v) + 1[v~a] + 1[v~b]  in  {q, q+1},        q = alpha(F) + p_a
o sea n_j(v) = #{(F,pi) en la familia : |N(v) cap F| cae en una VENTANA DE 2 VALORES}.
La parte suave g(v) es la prediccion hipergeometrica que usa SOLO d_v (y los dos
indicadores, que toman 4 valores): TD_reparacion §5 ya probo que sum_v xi_v g(d_v) se
descuenta gratis (sesgo anclado, margen m^{1/2}). Lo que queda por probar es el residuo.

LA PREDICCION QUE SE TESTEA. Al segundo momento,
    Var_v(n_j - g) = sum_{F,F'} Cov_v( 1[v comp F] , 1[v comp F'] | d_v )
y si esa covarianza esta gobernada por el solapamiento r = |F cap F'| (dos cores casi
disjuntos cortan a N(v) casi independientemente DADO d_v), el conteo de pares por r da
    CV_c^2 ~ c * k^2/m      =>     CV_c ~ k/sqrt(m) ,
que cumple o(1/y) con margen sqrt(m)/polylog. El modo de falla es que la covarianza NO
este gobernada por r: eso es alineacion sistematica no-grado = modulo del host = rama boost
(y es lo que el control de gemelos tiene que mostrar).

CRITERIO FIJADO ANTES DE MEDIR (2026-08-11):
  W0  CONSISTENCIA: sum_v n_j(v) = sum_{(F,pi)} |T_pi|. Tolerancia CERO.
  W1  ESCALA: en hosts sanos, CV_c * sqrt(m)/k constante en m dentro de un factor 2
      (max/min <= 2.0) sobre m = 24,32,40,48. Es LA prediccion del mecanismo de pares.
  W2  DEMANDA: CV_c * y <= 1/3 en hosts sanos (y = k+3), o sea la demanda o(1/y) con
      margen 3x. Barra puesta en 3x y no en 1x porque a m <= 48 el piso de muestreo y el
      tamano finito de la familia inflan CV_c; el margen tiene que sobrevivir a eso.
  W3  CONTROL: en twin, CV_c*y >= 3x el del sano al mismo (m,k). Sin esto la medicion no
      discrimina y W1/W2 no significan nada.
  W4  MECANISMO: la varianza residual dominada por pares de solapamiento r=1: la
      contribucion de r=1 debe ser >= 50% del total sum_{r>=1}. Si domina r=0, el
      centrado por g no alcanzo y la prediccion k/sqrt(m) es falsa.
  ⚠ NO se lee ningun valor absoluto de epsilon a esta escala: solo la LEY en m y la
    separacion contra el control.

Uso:  python3.13 verificar_CVc.py
"""
import io
import json
import random
from itertools import combinations
from math import comb


def host(m, tipo, seed, ncl=8):
    """Matriz de adyacencia como lista de bitmasks."""
    rng = random.Random(seed)
    A = [0] * m
    if tipo == "twin":
        base = [[rng.randint(0, 1) for _ in range(ncl)] for _ in range(ncl)]
        for i in range(ncl):
            for j in range(i + 1, ncl):
                base[j][i] = base[i][j]
    for u in range(m):
        for v in range(u + 1, m):
            if tipo == "gnp":
                bit = rng.randint(0, 1)
            elif tipo == "spread":
                p = 0.30 if (u < m // 2) == (v < m // 2) else 0.70
                bit = 1 if rng.random() < p else 0
            else:  # twin: blow-up de ncl clases
                cu, cv = u % ncl, v % ncl
                bit = rng.randint(0, 1) if cu == cv else base[cu][cv]
            if bit:
                A[u] |= 1 << v
                A[v] |= 1 << u
    return A


def popcount(x):
    return bin(x).count("1")


def familia(A, m, k, a, b):
    """Todos los cores compatibles (enumeracion exacta) con sus perfiles admisibles.
    Devuelve lista de (Fmask, q). Un core aporta un elemento por perfil admisible."""
    out = []
    verts = [v for v in range(m) if v not in (a, b)]
    for F in combinations(verts, k):
        Fm = 0
        for u in F:
            Fm |= 1 << u
        deg = [popcount(A[u] & Fm) for u in F]
        ua = [1 if (A[a] >> u) & 1 else 0 for u in F]
        ub = [1 if (A[b] >> u) & 1 else 0 for u in F]
        alpha, beta = sum(ua), sum(ub)
        for pa in (0, 1):
            for pb in (0, 1):
                q = alpha + pa
                if beta + pb != q:
                    continue
                pis, ok = [], True
                for i in range(k):
                    t = q + 1 - (deg[i] + ua[i] + ub[i])
                    if t not in (0, 1):
                        ok = False
                        break
                    pis.append(t)
                if not ok or sum(pis) + pa + pb != q + 1:
                    continue
                out.append((Fm, q))
    return out


def hipergeom_ventana(m, d, k, lo, hi):
    """P(|N(v) cap F| in [lo,hi]) con F uniforme entre los k-subconjuntos: hipergeometrica."""
    tot = comb(m, k)
    if tot == 0:
        return 0.0
    s = 0
    for t in range(max(0, lo), min(k, hi) + 1):
        if 0 <= t <= d and 0 <= k - t <= m - d:
            s += comb(d, t) * comb(m - d, k - t)
    return s / tot


def medir(A, m, k, a, b, fam):
    """n_j(v) exacto, g(v) del modelo hipergeometrico, y CV centrado."""
    U0 = [v for v in range(m) if v not in (a, b)]
    n = {v: 0 for v in U0}
    g = {v: 0.0 for v in U0}
    # agrupo la familia por q para no repetir la cuenta hipergeometrica
    porq = {}
    for (Fm, q) in fam:
        porq[q] = porq.get(q, 0) + 1
    for v in U0:
        dv = popcount(A[v])
        uav = (A[a] >> v) & 1
        ubv = (A[b] >> v) & 1
        off = uav + ubv
        for (Fm, q) in fam:
            if popcount(A[v] & Fm) + off in (q, q + 1):
                n[v] += 1
        for q, cnt in porq.items():
            g[v] += cnt * hipergeom_ventana(m, dv, k, q - off, q + 1 - off)
    vals = [n[v] for v in U0]
    res = [n[v] - g[v] for v in U0]
    mu = sum(vals) / len(vals)
    if mu <= 0:
        return None
    var_c = sum((r - sum(res) / len(res)) ** 2 for r in res) / len(res)
    var_0 = sum((x - mu) ** 2 for x in vals) / len(vals)
    return {"mu": mu, "CV_c": var_c ** 0.5 / mu, "CV_0": var_0 ** 0.5 / mu,
            "suma_n": sum(vals), "nfam": len(fam)}


def descomponer_r(A, m, k, a, b, fam, tope=400):
    """W4: contribucion a Var_v(n) por solapamiento r = |F cap F'|, sobre v uniforme."""
    U0 = [v for v in range(m) if v not in (a, b)]
    sub = fam if len(fam) <= tope else random.Random(7).sample(fam, tope)
    ind = {}
    for idx, (Fm, q) in enumerate(sub):
        col = []
        for v in U0:
            off = ((A[a] >> v) & 1) + ((A[b] >> v) & 1)
            col.append(1 if popcount(A[v] & Fm) + off in (q, q + 1) else 0)
        ind[idx] = col
    nv = len(U0)
    porr = {}
    for i in range(len(sub)):
        mi = sum(ind[i]) / nv
        for j in range(len(sub)):
            r = popcount(sub[i][0] & sub[j][0])
            cov = sum(ind[i][t] * ind[j][t] for t in range(nv)) / nv
            cov -= mi * (sum(ind[j]) / nv)
            porr[r] = porr.get(r, 0.0) + cov
    return porr


def corrida():
    MS = [24, 32, 40, 48]
    KS = [3, 4]
    TIPOS = ["gnp", "spread", "twin"]
    filas = []
    print("(CV-c): CV(n_j - g(d_.)) contra la demanda o(1/y).  W0-W4 prefijados\n",
          flush=True)
    for tipo in TIPOS:
        for k in KS:
            fila_t = []
            for m in MS:
                A = host(m, tipo, seed=1000 + m + 7 * k)
                # plantilla (a,b) con b no vecino de a (como en el pipeline)
                rng = random.Random(m * 31 + k)
                a = rng.randrange(m)
                b = None
                for _ in range(200):
                    t = rng.randrange(m)
                    if t != a and not ((A[a] >> t) & 1):
                        b = t
                        break
                if b is None:
                    continue
                fam = familia(A, m, k, a, b)
                if len(fam) < 30:
                    print(f"  {tipo:7s} m={m:3d} k={k} | familia chica ({len(fam)}), salteo",
                          flush=True)
                    continue
                r = medir(A, m, k, a, b, fam)
                if r is None:
                    continue
                y = k + 3
                r.update({"tipo": tipo, "m": m, "k": k, "y": y,
                          "CVc_x_y": r["CV_c"] * y,
                          "CVc_esc": r["CV_c"] * (m ** 0.5) / k})
                filas.append(r)
                fila_t.append(r)
                print(f"  {tipo:7s} m={m:3d} k={k} nfam={r['nfam']:6d} mu={r['mu']:8.1f} | "
                      f"CV_0={r['CV_0']:.4f} CV_c={r['CV_c']:.4f} | "
                      f"CV_c*y={r['CVc_x_y']:.4f} | CV_c*sqrt(m)/k={r['CVc_esc']:.4f}",
                      flush=True)
            if len(fila_t) >= 2:
                e = [f["CVc_esc"] for f in fila_t]
                print(f"    -> {tipo} k={k}: escala max/min = {max(e)/min(e):.2f} "
                      f"{'W1 OK' if max(e)/min(e) <= 2.0 else 'W1 FALLA'}", flush=True)

    print("\nRESUMEN", flush=True)
    for k in KS:
        san = [f for f in filas if f["tipo"] != "twin" and f["k"] == k]
        con = [f for f in filas if f["tipo"] == "twin" and f["k"] == k]
        if san:
            peor = max(f["CVc_x_y"] for f in san)
            print(f"  W2 demanda k={k}: max CV_c*y (sanos) = {peor:.4f} "
                  f"{'OK' if peor <= 1 / 3 else 'FALLA'}  (barra 0.3333)")
        if san and con:
            for f in con:
                par = [g for g in san if g["m"] == f["m"]]
                if par:
                    rz = f["CVc_x_y"] / max(min(g["CVc_x_y"] for g in par), 1e-12)
                    print(f"  W3 control k={k} m={f['m']}: twin/sano = {rz:.2f} "
                          f"{'OK' if rz >= 3.0 else 'FALLA'}")
    # W4 sobre una celda sana representativa
    m, k, tipo = 32, 3, "gnp"
    A = host(m, tipo, seed=1000 + m + 7 * k)
    rng = random.Random(m * 31 + k)
    a = rng.randrange(m)
    b = next(t for t in range(m) if t != a and not ((A[a] >> t) & 1))
    fam = familia(A, m, k, a, b)
    porr = descomponer_r(A, m, k, a, b, fam)
    tot = sum(v for r, v in porr.items() if r >= 1)
    r1 = porr.get(1, 0.0)
    print(f"\n  W4 mecanismo (gnp m=32 k=3): por solapamiento r -> "
          + " ".join(f"r={r}:{v:+.3f}" for r, v in sorted(porr.items())))
    print(f"     r=1 / sum_{{r>=1}} = {r1/tot if tot else float('nan'):.3f} "
          f"{'OK' if tot and r1 / tot >= 0.5 else 'FALLA'}")

    with io.open("resultados_funsearch/CVc.json", "w", encoding="utf-8") as fh:
        json.dump(filas, fh, ensure_ascii=False, indent=1)
    print("\n-> resultados_funsearch/CVc.json", flush=True)


if __name__ == "__main__":
    corrida()
