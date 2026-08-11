# -*- coding: utf-8 -*-
"""Control de (CV-c) con gemelos DE VERDAD: clases de tamano m/ncl >> k.
Criterio prefijado (mismo bloque): con ncl = 4 (clases de 6-12 vertices, contra k=3,4),
  W3'  CV_c*y del control >= 3x el del sano al mismo (m,k), en >= 3 de 4 valores de m.
  W1'  el control NO debe cumplir la ley m^{-1/2} (max/min > 2.0): si la cumple igual,
       la ley no es propiedad de los hosts sanos y W1 no dice nada.
"""
import json, random
import verificar_CVc as V

filas = []
for ncl in (4, 3):
    for k in (3, 4):
        esc = []
        for m in (24, 32, 40, 48):
            A = V.host(m, "twin", seed=1000 + m + 7 * k, ncl=ncl)
            rng = random.Random(m * 31 + k)
            a = rng.randrange(m)
            b = None
            for _ in range(400):
                t = rng.randrange(m)
                if t != a and not ((A[a] >> t) & 1):
                    b = t; break
            if b is None:
                print(f"  ncl={ncl} m={m} k={k}: sin b no-vecino, salteo", flush=True); continue
            fam = V.familia(A, m, k, a, b)
            if len(fam) < 30:
                print(f"  ncl={ncl} m={m} k={k}: familia {len(fam)}, salteo", flush=True); continue
            r = V.medir(A, m, k, a, b, fam)
            if r is None: continue
            y = k + 3
            r.update({"ncl": ncl, "m": m, "k": k, "CVc_x_y": r["CV_c"]*y,
                      "CVc_esc": r["CV_c"]*(m**0.5)/k})
            filas.append(r); esc.append(r["CVc_esc"])
            print(f"  twin ncl={ncl} m={m:3d} k={k} nfam={r['nfam']:6d} clase={m//ncl:3d} | "
                  f"CV_0={r['CV_0']:.4f} CV_c={r['CV_c']:.4f} | CV_c*y={r['CVc_x_y']:.4f} | "
                  f"CV_c*sqrt(m)/k={r['CVc_esc']:.4f}", flush=True)
        if len(esc) >= 2:
            rz = max(esc)/min(esc)
            print(f"    -> ncl={ncl} k={k}: escala max/min = {rz:.2f} "
                  f"{'W1-prime OK (rompe la ley = discrimina)' if rz > 2.0 else 'W1-prime FALLA (cumple la ley igual)'}",
                  flush=True)
json.dump(filas, open("resultados_funsearch/CVc_ctrl.json","w",encoding="utf-8"),
          ensure_ascii=False, indent=1)
print("\n-> resultados_funsearch/CVc_ctrl.json", flush=True)
