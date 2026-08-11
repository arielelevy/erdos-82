# -*- coding: utf-8 -*-
"""Bloque 1 de la linea k-swaps: la clausura para k-testigos. Lema P transfiere?

DERIVACION (previa, escrita antes de medir):
  x*_k = 1 - 2^{-k/c*_k}         [break-even: m^k testigos de peso (1-x)^y, y = c log2 m
                                  => k + c log2(1-x) > 0. Reproduce k=1 exacto.]
  La restriccion que FIJA c*_k es 2(1-x*) < x*, y viene del Lema P:
      D(c, z_a) = m - D(a,c)   con z_a = 1 - A_a
  o sea la INVOLUCION COMPLEMENTO de {0,1}^m. Para k >= 2 el estadistico de acuerdo es
  |T cap N(w)| in {0..k}: no hay antipoda. La desigualdad triangular SI sobrevive
  (el acuerdo es transitivo por w => d_k es pseudometrica), pero sin antipoda no hay
  bola donde aplicarla.

LO QUE SE MIDE: si el conjunto LEJANO a un T_out fijo esta o no contenido en una bola
chica. Es lo unico que decide si el mecanismo del Lema P transfiere.
    d_k(T,T') := fraccion de w con |T cap N(w)| != |T' cap N(w)|

CRITERIO FIJADO ANTES DE MEDIR (2026-08-11):
  D0  d_k es pseudometrica: triangular en >= 20000 tripletas, 0 fallas. Es teorema; si
      falla, el codigo esta mal y no se lee nada mas.
  D1  CONTROL DE COMPARABILIDAD: en k=1, diam(W) <= 2(1-x*) con W el conjunto lejano.
      Es el Lema P + triangulo, PROBADO. Si el script no lo reproduce no es comparable
      con el teorema y el resto no se lee. (Novena vez que se pide control antes de leer.)
  D2  EL QUE DECIDE: para k=2,3, medir diam(W)/(1-x*).
        <= 2.0  => el mecanismo transfiere (sorpresa favorable, c*_k = k/log2 3 queda vivo)
        >= 3.0  => NO transfiere; la bola no existe y hay que matar el caso pobre por
                   conteo, no por geometria.
      Zona (2,3) = NO RESUELTO, no se declara nada.
  D3  CONTROL POSITIVO: en un host de gemelos d_k colapsa (fraccion grande de pares a
      distancia 0). Sin esto no se sabe si d_k mide algo.

Uso:  python3.13 verificar_kswaps_clausura.py
"""
import io
import json
import random


def host(m, tipo, seed, ncl=4):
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
            else:
                cu, cv = u % ncl, v % ncl
                bit = rng.randint(0, 1) if cu == cv else base[cu][cv]
            if bit:
                A[u] |= 1 << v
                A[v] |= 1 << u
    return A


def perfil(A, m, T):
    """(|T cap N(w)|)_{w} — el vector que el k-swap tiene que preservar."""
    Tm = 0
    for u in T:
        Tm |= 1 << u
    return [bin(A[w] & Tm).count("1") for w in range(m)]


def dk(p, q, m):
    return sum(1 for i in range(m) if p[i] != q[i]) / m


def corrida():
    print("Bloque 1 k-swaps: transfiere el Lema P?  D0-D3 prefijados\n", flush=True)
    M = 96
    NT = 700          # k-sets muestreados por celda
    filas = []
    rng = random.Random(20260811)

    # ---------- D0: pseudometrica ----------
    A = host(M, "gnp", 11)
    fallas = 0
    pruebas = 0
    for k in (1, 2, 3):
        ps = [perfil(A, M, rng.sample(range(M), k)) for _ in range(40)]
        for i in range(40):
            for j in range(40):
                for l in range(0, 40, 3):
                    if dk(ps[i], ps[l], M) > dk(ps[i], ps[j], M) + dk(ps[j], ps[l], M) + 1e-12:
                        fallas += 1
                    pruebas += 1
    print(f"  D0 triangular: {fallas} fallas / {pruebas} tripletas "
          f"{'OK' if fallas == 0 else 'FALLA'}", flush=True)

    # ---------- D1/D2: diametro del conjunto lejano ----------
    for tipo in ("gnp", "twin"):
        A = host(M, tipo, 11 if tipo == "gnp" else 23)
        for k in (1, 2, 3):
            # x* del break-even, con c*=0.63 para k=1 (el probado) y el analogo k/c*
            cstar = 0.63093 * k          # x*_k = 1 - 2^{-k/c*_k}: uso c*_k = k/log2(3)
            xstar = 1 - 2 ** (-k / cstar)
            Ts = [tuple(sorted(rng.sample(range(M), k))) for _ in range(NT)]
            ps = {T: perfil(A, M, T) for T in Ts}
            T0 = Ts[0]
            lejanos = [T for T in Ts[1:] if dk(ps[T0], ps[T], M) >= xstar]
            cero = sum(1 for T in Ts[1:] if dk(ps[T0], ps[T], M) == 0.0) / (NT - 1)
            if len(lejanos) < 5:
                print(f"  {tipo:5s} k={k} x*={xstar:.4f} | lejanos={len(lejanos)} "
                      f"(muy pocos, celda no leible) | frac d=0: {cero:.3f}", flush=True)
                continue
            sub = lejanos if len(lejanos) <= 160 else rng.sample(lejanos, 160)
            diam = max(dk(ps[u], ps[v], M) for u in sub for v in sub)
            med = sum(dk(ps[u], ps[v], M) for u in sub for v in sub) / len(sub) ** 2
            ratio = diam / (1 - xstar)
            filas.append({"tipo": tipo, "k": k, "xstar": xstar, "nlej": len(lejanos),
                          "diam": diam, "med": med, "ratio": ratio, "frac_d0": cero})
            print(f"  {tipo:5s} k={k} x*={xstar:.4f} | lejanos={len(lejanos):4d} | "
                  f"diam(W)={diam:.4f} med={med:.4f} | diam/(1-x*)={ratio:.2f} | "
                  f"frac d=0: {cero:.3f}", flush=True)

    print("\nRESUMEN", flush=True)
    g1 = [f for f in filas if f["tipo"] == "gnp" and f["k"] == 1]
    if g1:
        r = g1[0]["ratio"]
        print(f"  D1 comparabilidad (k=1): diam/(1-x*) = {r:.2f} "
              f"{'OK (<= 2, Lema P)' if r <= 2.0 + 1e-9 else 'FALLA — script no comparable'}")
    for f in [f for f in filas if f["tipo"] == "gnp" and f["k"] >= 2]:
        v = ("TRANSFIERE" if f["ratio"] <= 2.0 else
             "NO TRANSFIERE" if f["ratio"] >= 3.0 else "NO RESUELTO")
        print(f"  D2 k={f['k']}: diam/(1-x*) = {f['ratio']:.2f} -> {v}")
    tw = [f for f in filas if f["tipo"] == "twin"]
    if tw:
        print(f"  D3 control gemelos: frac(d=0) = "
              + " ".join(f"k={f['k']}:{f['frac_d0']:.3f}" for f in tw)
              + f"  {'OK' if max(f['frac_d0'] for f in tw) > 0.05 else 'FALLA'}")
    with io.open("resultados_funsearch/kswaps_clausura.json", "w", encoding="utf-8") as fh:
        json.dump(filas, fh, ensure_ascii=False, indent=1)
    print("\n-> resultados_funsearch/kswaps_clausura.json", flush=True)


if __name__ == "__main__":
    corrida()
