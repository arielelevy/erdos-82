"""Exporta los inputs EXACTOS de medir_kswaps.main() para validar el port a Julia.

Replica el consumo del RNG de main() paso a paso (mismo random.Random(82), mismo
orden de llamadas) y graba:
  - los 5 hosts (adyacencia como mascaras UInt64, decimal en string)
  - las 5 muestras de S por punto (host, y, k), 0-indexadas
  - obs_python y el flag de submuestreo de cada punto

Con eso Julia corre sobre entradas identicas => la comparacion es numero contra
numero, no "el criterio pasa".
"""
import json
import math
import random
import sys
from math import comb

import medir_kswaps as MK


def main():
    rng = random.Random(82)

    ruta = "resultados_funsearch/transicion_heterogeneidad.json"
    try:
        datos = [r for r in json.load(open(ruta)) if r.get("certificado")]
    except Exception:
        datos = []
    hosts = []
    for m_obj in (32, 40):
        cand = [r for r in datos if r.get("m") == m_obj]
        if cand:
            r = cand[0]
            clave = "grafo_hex" if "grafo_hex" in r else "hex"
            if clave in r:
                hosts.append((f"cert m={m_obj}", m_obj, MK.decodificar(r[clave], m_obj)))
    for m_obj in (32, 40, 64):
        hosts.append((f"G({m_obj},1/2)", m_obj, MK.gnp(m_obj, rng)))

    out = {"hosts": [], "puntos": []}
    for nombre, m, adj in hosts:
        out["hosts"].append({"nombre": nombre, "m": m,
                             "adj": [str(a) for a in adj]})

    # Mismo orden de recorrido que main(): host -> y -> k -> R muestras de S.
    for hi, (nombre, m, adj) in enumerate(hosts):
        for y in (6, 8, 10):
            if y >= m // 2:
                continue
            for k in (1, 2, 3):
                if y - k - 1 < 0:
                    continue
                pred = MK.pred_kswaps(m, y, k)
                ins_all = comb(m - y, k)
                sub = ins_all > 20000
                Ss, obss = [], []
                for _ in range(5):
                    S = rng.sample(range(m), y)
                    Ss.append(sorted(S))
                    obss.append(MK.contar_kswaps(adj, m, S, k, rng))
                out["puntos"].append({
                    "host_i": hi, "nombre": nombre, "m": m, "y": y, "k": k,
                    "c": y / math.log2(m), "pred": pred,
                    "ins_all": ins_all, "submuestreo": sub,
                    "S": Ss, "obs_py": obss,
                    "obs_py_media": sum(obss) / len(obss),
                })
                print(f"{nombre:14s} y={y:2d} k={k} sub={int(sub)} "
                      f"pred={pred:12.1f} obs={sum(obss)/len(obss):12.1f}")
                sys.stdout.flush()

    with open("resultados_funsearch/kswaps_inputs.json", "w") as f:
        json.dump(out, f)

    # Volcado plano para Julia (cero dependencias: sin parser JSON).
    #   H <nombre_sin_espacios> <m> <adj_0> ... <adj_{m-1}>
    #   P <host_i> <m> <y> <k> <pred> <ins_all> <sub> <v1,v2,...> <obs_py>
    with open("resultados_funsearch/kswaps_inputs.txt", "w") as f:
        f.write(f"HOSTS {len(out['hosts'])}\n")
        for h in out["hosts"]:
            f.write("H {} {} {}\n".format(h["nombre"].replace(" ", "_"),
                                          h["m"], " ".join(h["adj"])))
        filas = sum(len(p["S"]) for p in out["puntos"])
        f.write(f"PUNTOS {filas}\n")
        for p in out["puntos"]:
            for S, o in zip(p["S"], p["obs_py"]):
                f.write("P {} {} {} {} {!r} {} {} {} {!r}\n".format(
                    p["host_i"], p["m"], p["y"], p["k"], p["pred"],
                    p["ins_all"], int(p["submuestreo"]),
                    ",".join(str(v) for v in S), o))

    print(f"\n{len(out['hosts'])} hosts, {len(out['puntos'])} puntos "
          f"-> resultados_funsearch/kswaps_inputs.{{json,txt}}")


if __name__ == "__main__":
    main()
