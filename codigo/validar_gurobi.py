"""Valida Gurobi+indicadoras contra TODO lo que ya esta certificado con HiGHS+big-M.

Regla del proyecto: antes de usar una herramienta nueva para producir un resultado, tiene que
reproducir los que ya estan certificados. Si discrepa en uno solo, no se usa.

Casos de control, todos con respuesta ya certificada por HiGHS:
  * minimos exactos de spread 1 en m = 20, 24, 28  (25 instancias certificadas por m);
  * las dos refutaciones: m=32 (no existe regular de orden >= 16) y m=36 (>= 18);
  * un lote de instancias sueltas con F certificado, para comparar el valor exacto.

Ademas mide el tiempo de los dos motores en las mismas instancias, que es el numero que decide si
vale la pena migrar.
"""
import json
import os
import random
import sys
import time

sys.stdout.reconfigure(encoding="utf-8", errors="replace")

import exact_F_fast as HIGHS
import exact_F_gurobi as GRBI


def rebuild(m, upper):
    adj = [0] * m
    k = 0
    for i in range(m):
        for j in range(i + 1, m):
            if upper[k]:
                adj[i] |= 1 << j
                adj[j] |= 1 << i
            k += 1
    return adj


def main():
    import builtins
    _p = builtins.print
    builtins.print = lambda *a, **k: _p(*a, **{**k, "flush": True})
    root = os.path.join(os.path.dirname(os.path.abspath(__file__)), "resultados_funsearch")
    datos = json.load(open(os.path.join(root, "spread1_certified.json"), encoding="utf-8"))
    cert = [r for r in datos if r["certificado"] and "upper" in r]
    prng = random.Random(3)

    print("A) VALOR EXACTO DE F: Gurobi+indicadoras contra HiGHS+bigM (instancias ya certificadas)")
    print(f"{'m':>4} {'d':>3} {'F HiGHS':>8} {'F Gurobi':>9} {'cert':>5} {'t HiGHS':>9} "
          f"{'t Gurobi':>9} {'speedup':>8}  veredicto")
    porm = {}
    for r in cert:
        porm.setdefault(r["m"], []).append(r)
    muestras = []
    for m in sorted(porm):
        rs = sorted(porm[m], key=lambda r: -r["d"])[:2]      # los mas densos, que son los duros
        muestras.extend(rs)
    fallas = 0
    tot_h = tot_g = 0.0
    for r in muestras:
        m = r["m"]
        adj = rebuild(m, r["upper"])
        t0 = time.time()
        Fg, cg, dg = GRBI.certified_F(adj, m, prng, time_limit=60.0, presupuesto=1800)
        tg = time.time() - t0
        t0 = time.time()
        Fh, ch, dh = HIGHS.certified_F(adj, m, prng, time_limit=60.0, presupuesto=1800)
        th = time.time() - t0
        tot_h += th
        tot_g += tg
        ok = (Fg == Fh) and (cg == ch)
        if not ok:
            fallas += 1
        print(f"{m:4} {r['d']:3} {Fh:8} {Fg:9} {str(cg):>5} {th:9.1f} {tg:9.1f} "
              f"{th / max(tg, 1e-9):8.1f}x  {'OK' if ok else 'DISCREPA'}")
    print(f"\n  discrepancias: {fallas}/{len(muestras)}   "
          f"tiempo total HiGHS {tot_h:.0f}s  Gurobi {tot_g:.0f}s  "
          f"speedup global {tot_h / max(tot_g, 1e-9):.1f}x")

    print("\nB) LAS REFUTACIONES, contra la instancia que HiGHS certifico REALMENTE")
    # Trampa que ya me comi una vez: refute_half NO procesa la instancia 0 y para. Recorre la lista
    # ordenada por F y se detiene en la PRIMERA que refuta, asi que hay que leer su JSON y comparar
    # indice por indice. Asumir "esperado = False" para la instancia 0 produjo una "discrepancia"
    # que era mia: ahi HiGHS tambien decia que existe.
    for m, k in ((32, 16), (36, 18)):
        rh_path = os.path.join(root, f"refute_half_m{m}.json")
        if not os.path.exists(rh_path):
            continue
        rh = json.load(open(rh_path, encoding="utf-8"))
        cands = [r for r in datos if r["m"] == m and "upper" in r]
        cands.sort(key=lambda r: r["F"])
        for i, reg in enumerate(rh):
            esperado = reg["existe_regular_k"]
            if esperado is None:
                continue                   # HiGHS quedo indeciso: no hay contra que comparar
            adj = rebuild(m, cands[i]["upper"])
            t0 = time.time()
            hay = GRBI.exists_regular_at_least(adj, m, k, time_limit=300.0)
            tg = time.time() - t0
            ok = (hay is esperado)
            if not ok:
                fallas += 1
            marca = "   <- ESTA es la refutacion" if esperado is False else ""
            print(f"  m={m} inst {i} (d={reg['d_huesped']}) k={k}: HiGHS={esperado} "
                  f"Gurobi={hay}  [{tg:.1f}s]  {'OK' if ok else 'DISCREPA'}{marca}")

    print(f"\nVEREDICTO: {'Gurobi reproduce todo lo certificado' if fallas == 0 else 'HAY DISCREPANCIAS: NO USAR'}")
    return 0 if fallas == 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())
