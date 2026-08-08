"""Validacion numerica de la exposicion en dos rondas (nota_dos_rondas_2026-08-07).

Enumeracion COMPLETA sobre pares (T, R): T de tamano y-t, R de tamano t en V\\T.
Un R es valido si G[T u R] es r-regular, o sea (a) |N(v) n R| = def(v) := r - deg_T(v)
para v en T, y (b) deg_T(u) + deg_R(u) = r para u en R.

Controles y mediciones:
  * identidad exacta:  Sigma_T #R_validos = N_r * C(y, t)   (N_r del conteo exhaustivo);
  * tasa de exito de ronda 1 (todos los defectos en [0, t] -- filtro exacto: si falla,
    ningun R puede existir);
  * distribucion de ronda 2: E[#R | ronda 1 OK], y que fraccion de los R validos es
    monocromatica (clique/independiente) o regular interna -- la familia estructurada
    de la nota, seccion 3.

Uso:  python medir_P7.py --m 20 --t 4
"""
import argparse
import json
import math
from itertools import combinations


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


def analizar(nombre, adj, m, y, t, r):
    yt = y - t
    tot_T = ok1 = 0
    tot_R = 0
    R_mono = R_reg = 0
    ejemplo = None
    for T in combinations(range(m), yt):
        tot_T += 1
        maskT = 0
        for v in T:
            maskT |= 1 << v
        ok = True
        for v in T:
            defv = r - (adj[v] & maskT).bit_count()
            if defv < 0 or defv > t:
                ok = False
                break
        if not ok:
            continue
        ok1 += 1
        resto = [u for u in range(m) if not (maskT >> u) & 1]
        for R in combinations(resto, t):
            maskS = maskT
            for u in R:
                maskS |= 1 << u
            valido = True
            for v in T:
                if (adj[v] & maskS).bit_count() != r:
                    valido = False
                    break
            if valido:
                for u in R:
                    if (adj[u] & maskS).bit_count() != r:
                        valido = False
                        break
            if not valido:
                continue
            tot_R += 1
            grados_R = [(adj[u] & sum(1 << w for w in R)).bit_count() for u in R]
            if len(set(grados_R)) == 1:
                R_reg += 1
                if grados_R[0] in (0, t - 1):
                    R_mono += 1
            if ejemplo is None:
                ejemplo = (T, R)
    rec = {"grafo": nombre, "m": m, "y": y, "t": t, "r": r,
           "tasa_ronda1": round(ok1 / tot_T, 4),
           "suma_R": tot_R,
           "E_R_dado_ronda1": round(tot_R / ok1, 6) if ok1 else None,
           "N_r_implicado": tot_R / math.comb(y, t),
           "R_regular_interno": R_reg, "R_monocromatico": R_mono}
    print(rec, flush=True)
    return rec


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--m", type=int, default=20)
    ap.add_argument("--t", type=int, default=4)
    ap.add_argument("--dir", default="resultados_funsearch")
    args = ap.parse_args()
    m, t = args.m, args.t
    y = round(1.4 * m ** (2 / 3))

    b1 = json.load(open(f"{args.dir}/medir_B1_m{m}.json", encoding="utf-8"))
    cert = json.load(open(f"{args.dir}/spread1_certified.json", encoding="utf-8"))
    cands = sorted((rr for rr in cert if rr["m"] == m and rr.get("certificado")
                    and "upper" in rr), key=lambda rr: rr["F"])[:2]
    res = []
    for i, rec in enumerate(cands):
        nombre = f"cert_m{m}_F{rec['F']}_{i}"
        adj = rebuild(m, rec["upper"])
        targets = [fila for fila in b1 if fila["grafo"] == nombre and fila["N_y"] > 0]
        for fila in targets:
            out = analizar(nombre, adj, m, y, t, fila["r"])
            out["N_r_exacto"] = fila["N_y"]
            out["identidad_ok"] = abs(out["N_r_implicado"] - fila["N_y"]) < 1e-9
            print(f"   identidad: implicado {out['N_r_implicado']} vs exacto "
                  f"{fila['N_y']}  -> {'OK' if out['identidad_ok'] else 'FALLA'}",
                  flush=True)
            res.append(out)
    with open(f"{args.dir}/medir_P7_m{m}.json", "w", encoding="utf-8") as fh:
        json.dump(res, fh, indent=1)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
