"""
zerosum_absorption.py — LEMA 7.3 CANDIDATO: absorcion por suma cero (Davenport), no por
vecinos privados.

DE DONDE SALE. Leyendo Scott, "On graph decompositions modulo k", su Lema 2 usa el teorema de
van Emde Boas-Kruyswijk / Meshulam sobre la constante de Davenport de un grupo abeliano finito:
toda sucesion suficientemente larga tiene una subsucesion de suma cero. Esa herramienta es
nueva para este ataque y es distinta de todo lo que fallo:

  - NO necesita cuerpo. Funciona sobre Z_4 directamente => ataca de frente la falla (2)
    (la dualidad "delta perp ker(M) => delta en Im(M)" que se rompe porque Z/4 no es cuerpo).
  - MANEJA Omega(n) vertices malos. El Lema 7.1 (vecinos privados) solo aguanta O(1), y ese era
    el asesino de la rama: tras Gallai mod 2 quedan ~s/4 malos, que es lineal en s.

LO QUE SE TESTEA. La forma cruda que necesitariamos:

    dado B (vertices malos), W (absorbedor, disjunto de B) y objetivos arbitrarios t_v en Z_4,
    existe R incluido en W con |N(v) cap R| ≡ t_v (mod 4) para todo v en B?

La prediccion de Davenport es D(Z_4^b) ≈ 3b + 1, o sea que |W| ≈ 3|B| deberia alcanzar. Eso es
lo que se mide: la razon |W|/|B| a partir de la cual la correccion SIEMPRE existe.

QUE NO SE TESTEA (y no hay que confundir). Esto NO cierra la rama: falta la autorreferencia
(los vertices de R tambien deben terminar con el grado correcto), que no es un problema de suma
cero puro. Esto mide si el motor de absorcion aguanta Omega(n) malos, que es el paso previo.

Se resuelve por ILP de factibilidad con HiGHS (2^|W| por fuerza bruta es inviable para |W|>20).
Cada R hallado se VERIFICA contra los objetivos antes de contarse como exito.
"""
import json
import numpy as np
import pulp

OUT = "resultados_funsearch/zerosum_absorption.json"


def can_absorb(G, W, B, targets, tlim=30.0):
    """
    ¿Existe R incluido en W con |N(v) cap R| ≡ targets[i] (mod 4) para cada B[i]?
    Devuelve (existe, R). El R devuelto se verifica antes de reportarse.
    """
    W = list(W)
    B = list(B)
    prob = pulp.LpProblem("absorb", pulp.LpMinimize)
    x = {u: pulp.LpVariable("x%d" % u, cat="Binary") for u in W}
    prob += 0                                            # solo factibilidad
    for i, v in enumerate(B):
        nb = [u for u in W if G[v, u]]
        kv = pulp.LpVariable("k%d" % v, lowBound=0, upBound=len(nb) // 4 + 1, cat="Integer")
        prob += pulp.lpSum(x[u] for u in nb) - 4 * kv == targets[i]
    prob.solve(pulp.HiGHS(msg=False, timeLimit=tlim))
    if pulp.LpStatus[prob.status] != "Optimal":
        return False, None
    R = [u for u in W if (x[u].value() or 0) > 0.5]
    for i, v in enumerate(B):                            # verificacion
        if sum(1 for u in R if G[v, u]) % 4 != targets[i] % 4:
            return False, None
    return True, R


def sweep(n, b, ratios, trials, rng, tlim=30.0):
    """Para cada razon |W|/|B|, medir en que fraccion de instancias existe la correccion."""
    out = []
    for ratio in ratios:
        w = int(round(ratio * b))
        if w + b > n:
            continue
        ok = 0
        tried = 0
        for t in range(trials):
            G = (rng.random((n, n)) < 0.5).astype(int)
            G = np.triu(G, 1)
            G = G + G.T
            perm = rng.permutation(n)
            B = perm[:b].tolist()
            W = perm[b:b + w].tolist()
            targets = [int(z) for z in rng.integers(0, 4, size=b)]
            feasible, R = can_absorb(G, W, B, targets, tlim)
            tried += 1
            if feasible:
                ok += 1
        out.append({"b": b, "ratio": ratio, "w": w, "exitos": ok, "de": tried,
                    "tasa": ok / max(tried, 1)})
        print("    |B|=%3d  |W|=%3d  (|W|/|B|=%.2f) -> exito %2d/%2d  (%.0f%%)" %
              (b, w, ratio, ok, tried, 100 * ok / max(tried, 1)), flush=True)
    return out


if __name__ == "__main__":
    from joblock import single_instance
    single_instance(__file__)
    rng = np.random.default_rng(2024)
    print("LEMA 7.3 CANDIDATO: absorcion por suma cero sobre Z_4", flush=True)
    print("Prediccion de Davenport: D(Z_4^b) ~ 3b+1, o sea |W| ~ 3|B| deberia alcanzar.",
          flush=True)
    print("Lo decisivo: que el umbral sea una RAZON CONSTANTE, no que crezca con b.", flush=True)
    print(flush=True)
    rows = []
    for b in [3, 5, 8, 12, 16, 20]:
        n = max(90, 6 * b + 20)
        print("  b=%d (n=%d):" % (b, n), flush=True)
        rows += sweep(n, b, [0.5, 1.0, 1.5, 2.0, 3.0, 4.0], trials=12, rng=rng)
        json.dump(rows, open(OUT, "w"), indent=2)
        print(flush=True)

    print("=== UMBRAL POR b ===", flush=True)
    print("(menor razon |W|/|B| con 100%% de exito)", flush=True)
    thr = {}
    for b in sorted(set(r["b"] for r in rows)):
        full = [r["ratio"] for r in rows if r["b"] == b and r["tasa"] == 1.0]
        thr[b] = min(full) if full else None
        print("  b=%3d -> %s" % (b, ("%.1f" % thr[b]) if thr[b] else "ninguna razon probada alcanza"),
              flush=True)
    print(flush=True)
    vals = [v for v in thr.values() if v]
    if vals and max(vals) <= 4.0 and len(vals) == len(thr):
        print("VEREDICTO: el umbral se mantiene en una razon CONSTANTE (<=%.1f) al crecer b."
              % max(vals), flush=True)
        print("Eso es exactamente lo que el Lema 7.1 no podia dar: absorcion de Omega(n) malos",
              flush=True)
        print("con absorbedor solo un factor constante mas grande. La herramienta aguanta.",
              flush=True)
    else:
        print("VEREDICTO: el umbral NO es una razon constante (crece con b, o no alcanza).",
              flush=True)
        print("Entonces la suma cero tampoco escala y esta ruta muere como las otras siete.",
              flush=True)
    print(flush=True)
    print("RECORDATORIO: esto mide el MOTOR de absorcion. Falta la autorreferencia (los", flush=True)
    print("vertices de R tambien deben quedar con grado correcto). No cierra la rama.", flush=True)
