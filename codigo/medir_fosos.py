"""Sondeo de fosos (moats) para M2 del flujo de switching (RAM).

Contexto: RAM_switching_flow_2026-08-08.md §3. Un foso en el nivel t: ningun S
con Phi(S)=t tiene bajada (ni en 1 paso ni en 2). El nivel minimo poblado es un
foso automaticamente, asi que M2 ("no hay fosos grandes, o foso => estructura")
es el nucleo del teorema. Firma de un foso: TODO swap disponible tiene suma de
deficiencias (evicto u + tocado w) <= 1 en su direccion — disponibilidad
sign-bipartita.

Este sondeo: steering greedy estricto (solo bajadas de 1 paso); al atascarse
con Phi > 0, probar TODAS las composiciones de 2 pasos. Clasificar:
  rescatado_2p   : alguna composicion baja Phi
  FOSO_2p        : ninguna composicion de <= 2 pasos baja Phi  -> volcar autopsia

CRITERIO FIJADO ANTES DE MEDIR (2026-08-08):
  P1: la composicion de 2 pasos rescata >= 95% de los atascados de 1 paso.
  P2: fosos verdaderos (2 pasos) < 1% de los ensayos.
  Cualquier foso verdadero se vuelca completo (S, Delta, signos de los swaps
  disponibles) — es el objeto estructural que M2 necesita ver.
"""
import json
import math
import random
import sys


def decodificar(hex_str, m):
    cod = int(hex_str, 16)
    adj = [0] * m
    k = 0
    for i in range(m):
        for j in range(i + 1, m):
            if (cod >> k) & 1:
                adj[i] |= 1 << j
                adj[j] |= 1 << i
            k += 1
    return adj


def grados(adj, S_list, mask):
    return [(adj[v] & mask).bit_count() for v in S_list]


def phi(degs):
    y = len(degs)
    rs = range(0, y) if y % 2 == 0 else range(0, y, 2)
    return min(sum((d - r) ** 2 for d in degs) for r in rs)


def swaps(adj, m, S_list, mask):
    out = []
    fuera = [c for c in range(m) if not (mask >> c) & 1]
    for u in S_list:
        m_sin_u = mask & ~(1 << u)
        for c in fuera:
            dif = (adj[u] ^ adj[c]) & m_sin_u
            if dif.bit_count() == 1:
                out.append((u, c, dif.bit_length() - 1))
    return out


def aplicar(S_list, mask, u, c):
    return [v for v in S_list if v != u] + [c], (mask & ~(1 << u)) | (1 << c)


def mejor_phi_1paso(adj, m, S_list, mask):
    ph = phi(grados(adj, S_list, mask))
    mejor, arg = ph, None
    for (u, c, w) in swaps(adj, m, S_list, mask):
        S2, k2 = aplicar(S_list, mask, u, c)
        p2 = phi(grados(adj, S2, k2))
        if p2 < mejor:
            mejor, arg = p2, (u, c, w)
    return mejor, arg


def main():
    ruta = sys.argv[1] if len(sys.argv) > 1 else \
        "resultados_funsearch/transicion_heterogeneidad.json"
    datos = [r for r in json.load(open(ruta))
             if r["certificado"] and r["m"] in (36, 40)]
    rng = random.Random(82)
    ENSAYOS, TOPE = 20, 60
    tot = atasc = resc = fosos = exitos = 0
    autopsias = []
    for r in datos:
        m = r["m"]
        adj = decodificar(r["grafo_hex"], m)
        for y in (4, 5, 6):
            for _ in range(ENSAYOS):
                tot += 1
                S = rng.sample(range(m), y)
                mask = 0
                for v in S:
                    mask |= 1 << v
                for _ in range(TOPE):
                    ph = phi(grados(adj, S, mask))
                    if ph == 0:
                        exitos += 1
                        break
                    p1, arg = mejor_phi_1paso(adj, m, S, mask)
                    if arg is not None:
                        S, mask = aplicar(S, mask, arg[0], arg[1])
                        continue
                    # atascado en 1 paso: probar todas las composiciones de 2
                    atasc += 1
                    rescatado = False
                    for (u, c, w) in swaps(adj, m, S, mask):
                        S2, k2 = aplicar(S, mask, u, c)
                        p2, arg2 = mejor_phi_1paso(adj, m, S2, k2)
                        if p2 < ph:
                            S, mask = aplicar(S2, k2, arg2[0], arg2[1])
                            rescatado = True
                            break
                    if rescatado:
                        resc += 1
                        continue
                    fosos += 1
                    degs = grados(adj, S, mask)
                    autopsias.append({
                        "m": m, "h": r["h"], "muestra": r["muestra"], "y": y,
                        "phi": ph, "S": sorted(S), "grados_S": degs})
                    break
    print(f"ensayos {tot}  exitos(Phi=0) {exitos}  atascados-1p {atasc}  "
          f"rescatados-2p {resc}  FOSOS-2p {fosos}")
    if atasc:
        print(f"P1 (rescate 2p >= 95%): "
              f"{'CUMPLE' if resc / atasc >= 0.95 else 'FALLA'} "
              f"[{100 * resc / atasc:.1f}%]")
    print(f"P2 (fosos < 1%): {'CUMPLE' if fosos / tot < 0.01 else 'FALLA'} "
          f"[{100 * fosos / tot:.2f}%]")
    for a in autopsias:
        print("AUTOPSIA:", a)


if __name__ == "__main__":
    main()
