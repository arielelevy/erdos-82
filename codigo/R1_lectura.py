"""R1, lectura: aplica los criterios de documentos/R1_criterios_2026-08-16.md.

NO se edita despues de ver numeros. Calcula:
  varrho(host,m,y) = [N/Npred](host) / [N/Npred](gnp)     con las DOS predicciones
  s = pendiente de log(varrho) contra y, por (host,m), por minimos cuadrados
y aplica (V) control de verdad, (D) control de dientes, (P) criterio principal.
"""
import json
import math
from collections import defaultdict

D = json.load(open("resultados_funsearch/R1_llt.json"))
por = {(r["host"], r["m"], r["y"]): r for r in D}
ms = sorted({r["m"] for r in D})
ys = sorted({r["y"] for r in D})
hosts = [h for h in ["gnp2", "aks", "logi", "spike", "twin", "2cliques"]
         if any(r["host"] == h for r in D)]


def pendiente(xs, ys_):
    n = len(xs)
    mx = sum(xs) / n
    my = sum(ys_) / n
    num = sum((x - mx) * (y - my) for x, y in zip(xs, ys_))
    den = sum((x - mx) ** 2 for x in xs)
    return num / den if den else float("nan")


for campo, etiq in (("rperf", "P-perf (la correcta si el host es heterogeneo)"),
                    ("rint", "P-int (intercambiable)")):
    print(f"\n{'='*78}\nOBSERVABLE con {etiq}\n{'='*78}")
    print(f"{'host':10s} {'m':>3s} " + " ".join(f"y={y:<7d}" for y in ys) + "  pendiente")
    slopes = defaultdict(list)
    for h in hosts:
        for m in ms:
            fila, lg = [], []
            for y in ys:
                a = por.get((h, m, y))
                b = por.get(("gnp", m, y))
                if not a or not b or b[campo] <= 0 or a[campo] <= 0:
                    fila.append(float("nan"))
                    continue
                v = a[campo] / b[campo]
                fila.append(v)
                lg.append((y, math.log(v)))
            s = pendiente([p[0] for p in lg], [p[1] for p in lg]) if len(lg) >= 3 else float("nan")
            slopes[h].append(s)
            print(f"{h:10s} {m:3d} " + " ".join(f"{v:<9.3f}" for v in fila) + f"  {s:+.3f}")
        print()

    print(f"{'-'*78}\nVEREDICTO ({etiq})")
    # (V) control de verdad
    vs = [por[("gnp2", m, y)][campo] / por[("gnp", m, y)][campo] for m in ms for y in ys]
    okV = all(0.7 <= v <= 1.4 for v in vs)
    print(f"(V) gnp' en [0,7 , 1,4]: min={min(vs):.3f} max={max(vs):.3f}  "
          f"-> {'CUMPLE' if okV else 'NO CUMPLE — no se lee nada'}")
    # (D) control de dientes
    dv = [abs(math.log(por[("2cliques", m, y)][campo] / por[("gnp", m, y)][campo]))
          for m in ms for y in ys]
    frac = sum(1 for v in dv if v >= 2.0) / len(dv)
    okD = frac >= 0.5
    print(f"(D) 2cliques con |log varrho| >= 2 en {100*frac:.0f}% de la franja  "
          f"-> {'CUMPLE' if okD else 'NO CUMPLE — el observable no tiene dientes'}")
    # (P) criterio principal
    print("(P) pendientes por host C-Ramsey (se decide con los certificados de hom):")
    for h in hosts:
        if h == "2cliques":
            continue
        ss = [s for s in slopes[h] if not math.isnan(s)]
        muertes = sum(1 for s in ss if s <= -0.30)
        grises = sum(1 for s in ss if -0.30 < s <= -0.15)
        est = ("MUERE" if muertes >= 3 else ("GRIS" if muertes + grises >= 3 else "PASA"))
        print(f"    {h:10s} pendientes {['%+.3f' % s for s in ss]}  "
              f"media {sum(ss)/len(ss):+.3f}  -> {est}")
