"""
selfreference_scale.py — ¿el umbral de la autorreferencia es CONSTANTE al crecer |P|?

Esta es LA pregunta que decide la rama. selfreference_attack.py barrio ratios y encontro el
umbral: razon |W|/|P| = 9 da 100% de exito, tanto en |P|=4 como en |P|=6. Es el MISMO umbral en
los dos, o sea que no crece... con dos puntos.

Dos puntos no son una tendencia. Este test fija la razon en el umbral (9) y hace crecer |P|:

    si a |P| = 8, 10, 12, 14 la tasa sigue en 100%  => el umbral es una razon CONSTANTE
                                                       => el precio de la autorreferencia es un
                                                          factor constante (3x sobre el 3 de
                                                          Davenport puro), y la torre lo tolera
                                                          => LA RAMA VIVE

    si la tasa se derrumba al crecer |P|            => el umbral crece con |P|, o sea la
                                                       autorreferencia cuesta un factor que
                                                       depende del tamano => LA RUTA MUERE
                                                       como las otras siete

Se mide tambien ratio 12 como control: si 9 falla pero 12 salva, el umbral crecio pero sigue
acotado y habria que buscar donde se estabiliza.

Reusa solve() de selfreference_attack para que sea exactamente el mismo criterio (incluida la
verificacion explicita de TODAS las condiciones antes de contar un exito).
"""
import json
import numpy as np

from selfreference_attack import solve

OUT = "resultados_funsearch/selfreference_scale.json"
RATIOS = [9.0, 12.0]
PS = [8, 10, 12, 14]
TRIALS = 8
TLIM = 120.0


if __name__ == "__main__":
    from joblock import single_instance
    single_instance(__file__)
    rng = np.random.default_rng(97531)
    print("¿ES CONSTANTE EL UMBRAL DE LA AUTORREFERENCIA?", flush=True)
    print(flush=True)
    print("Umbral hallado antes: razon 9 da 100%% en |P|=4 y en |P|=6 (el mismo).", flush=True)
    print("Aca se fija la razon y se hace crecer |P|. Si sigue en 100%%, es constante.", flush=True)
    print(flush=True)
    print("%4s %6s %5s %5s | %9s %11s | %s" %
          ("|P|", "ratio", "|W|", "n", "soloP", "completo", "lectura"), flush=True)
    print("-" * 74, flush=True)
    rows = []
    for p in PS:
        for ratio in RATIOS:
            w = int(round(ratio * p))
            n = p + w + 10
            base = 0
            full = 0
            for t in range(TRIALS):
                A = (rng.random((n, n)) < 0.5).astype(int)
                A = np.triu(A, 1)
                G = A + A.T
                perm = rng.permutation(n)
                P = perm[:p].tolist()
                W = perm[p:p + w].tolist()
                ok0, _ = solve(G, P, W, "soloP", TLIM)
                ok1, _ = solve(G, P, W, "completo", TLIM)
                base += 1 if ok0 else 0
                full += 1 if ok1 else 0
            tag = "constante" if full == TRIALS else ("cae" if full < TRIALS * 0.6 else "parcial")
            print("%4d %6.1f %5d %5d | %6d/%2d %8d/%2d | %s" %
                  (p, ratio, w, n, base, TRIALS, full, TRIALS, tag), flush=True)
            rows.append({"P": p, "ratio": ratio, "W": w, "n": n, "trials": TRIALS,
                         "soloP": base, "completo": full, "tasa": full / TRIALS})
            json.dump(rows, open(OUT, "w"), indent=2)

    print(flush=True)
    print("=== VEREDICTO ===", flush=True)
    r9 = [r for r in rows if r["ratio"] == 9.0]
    print("  a razon 9:", ", ".join("|P|=%d: %.0f%%" % (r["P"], 100 * r["tasa"]) for r in r9),
          flush=True)
    r12 = [r for r in rows if r["ratio"] == 12.0]
    print("  a razon 12:", ", ".join("|P|=%d: %.0f%%" % (r["P"], 100 * r["tasa"]) for r in r12),
          flush=True)
    print(flush=True)
    if r9 and all(r["tasa"] == 1.0 for r in r9):
        print("  EL UMBRAL ES CONSTANTE. La autorreferencia cuesta un factor constante (3x sobre",
              flush=True)
        print("  el 3 de Davenport puro), no un factor que crece con el tamano. Eso es justo lo",
              flush=True)
        print("  que la torre absorbe => la rama |L| chico deja de estar bloqueada por aca.",
              flush=True)
    elif r12 and all(r["tasa"] >= 0.9 for r in r12):
        print("  el umbral crecio de 9 a 12 pero sigue acotado: hay que localizar donde se",
              flush=True)
        print("  estabiliza antes de declarar nada.", flush=True)
    else:
        print("  EL UMBRAL CRECE CON |P|. La autorreferencia cuesta un factor dependiente del",
              flush=True)
        print("  tamano y esta ruta muere como las otras siete. Habria que atacar por la via",
              flush=True)
        print("  recursiva (R internamente mod-4-regular via bloques) en vez de pedir las dos",
              flush=True)
        print("  condiciones a la vez.", flush=True)
