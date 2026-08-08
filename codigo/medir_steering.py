"""Test end-to-end del steering por 1-swaps (RAM).

Contexto: RAM_clausura_dicotomia_2026-08-08.md §5-6. Sobre los minimizadores
certificados la clausura es vacia (0 vertices pobres en 57 grafos), asi que el
steering se puede testear completo SIN resolver el Caso B: partir de S aleatorio
y ver si los 1-swaps llevan el vector de grados a constante (G[S] regular).

Dinamica: en cada paso se enumeran todos los 1-swaps (u in S, c notin S con
|(N(c) xor N(u)) & (S sin u)| = 1; el simbolo de diferencia cae en w). El swap
mueve el vector de grados en +-(e_w + e_slot) (algebra probada, sintesis_RAM §5).
Politica: greedy sobre Phi(S) = sum_v (deg_S(v) - media)^2, plateau permitido,
desempate aleatorio.

CRITERIO FIJADO ANTES DE MEDIR (2026-08-08):
  E1  exito (Phi = 0) >= 90% para y <= log2(m)  [c <= 1, el lado constructivo
      del umbral] dentro de 6*y^1.5 pasos.
  E2  mediana de pasos entre los exitos <= y^1.5.
  CONTROL  para y > log2(m) (c > 1) se espera caida clara del exito respecto
      de y <= log2(m): escasez de swaps arriba del umbral (teorema de umbral).
Si E1+E2 cumplen y el control cae: el b-matching se realiza en la practica y
(RAM) queda empiricamente completa sobre instancias reales; el unico frente
teorico es el Caso B adversarial.
"""
import json
import math
import random
import statistics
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
    """Distancia^2 al target constante FACTIBLE mas cercano.

    Correccion 2026-08-08, posterior a la primera corrida: con y impar solo los
    r pares son alcanzables (paridad probada: los swaps generan el subretículo
    de suma par y sum deg = 2e es par). El potencial ingenuo (media) apuntaba a
    targets infactibles y y=5 caia a 40% por tope. Apuntar al r factible es lo
    que la teoria del b-matching prescribe, no un parche.
    """
    y = len(degs)
    rs = range(0, y) if y % 2 == 0 else range(0, y, 2)
    return min(sum((d - r) ** 2 for d in degs) for r in rs)


def enumerar_swaps(adj, m, S_list, mask):
    """Devuelve [(u, c, w, signo)]: signo = +1 si w gana la arista (c~w, u!~w)."""
    out = []
    fuera = [c for c in range(m) if not (mask >> c) & 1]
    for u in S_list:
        m_sin_u = mask & ~(1 << u)
        for c in fuera:
            dif = (adj[u] ^ adj[c]) & m_sin_u
            if dif.bit_count() == 1:
                w = dif.bit_length() - 1
                signo = 1 if (adj[c] >> w) & 1 else -1
                out.append((u, c, w, signo))
    return out


def steer(adj, m, y, rng, tope):
    S_list = rng.sample(range(m), y)
    mask = 0
    for v in S_list:
        mask |= 1 << v
    degs = grados(adj, S_list, mask)
    if phi(degs) == 0:
        return True, 0, "inicial"
    for paso in range(1, tope + 1):
        cands = enumerar_swaps(adj, m, S_list, mask)
        if not cands:
            return False, paso, "sin_swaps"
        mejor, mejor_phi = [], None
        for (u, c, w, s) in cands:
            nd = []
            for v, d in zip(S_list, degs):
                if v == u:
                    continue
                nd.append(d + s if v == w else d)
            du = degs[S_list.index(u)]
            nd.append(du + s)          # el recien llegado hereda deg(u)+-1
            p = phi(nd)
            if mejor_phi is None or p < mejor_phi:
                mejor, mejor_phi = [(u, c, w, s)], p
            elif p == mejor_phi:
                mejor.append((u, c, w, s))
        if mejor_phi > phi(degs):      # solo bajar o plateau
            return False, paso, "atascado"
        u, c, w, s = rng.choice(mejor)
        mask = (mask & ~(1 << u)) | (1 << c)
        S_list = [v for v in S_list if v != u] + [c]
        degs = grados(adj, S_list, mask)
        if mejor_phi == 0:
            return True, paso, "ok"
    return False, tope, "tope"


def main():
    ruta = sys.argv[1] if len(sys.argv) > 1 else \
        "resultados_funsearch/transicion_heterogeneidad.json"
    ys = tuple(int(x) for x in sys.argv[2].split(",")) if len(sys.argv) > 2 \
        else (4, 5, 6)
    ensayos_arg = int(sys.argv[3]) if len(sys.argv) > 3 else 30
    datos = [r for r in json.load(open(ruta))
             if r["certificado"] and r["m"] >= 32]
    rng = random.Random(82)
    ENSAYOS = ensayos_arg
    print(f"{len(datos)} grafos (m>=32), {ENSAYOS} ensayos por (grafo, y)\n")
    print(f"{'m':>4} {'y':>3} {'c':>5} {'exito%':>7} {'ya_reg%':>8} "
          f"{'med_pasos':>9} {'tope':>5} {'sin_swaps':>9} {'atascado':>9}")
    resumen = {}
    for r in datos:
        m = r["m"]
        adj = decodificar(r["grafo_hex"], m)
        for y in ys:
            tope = math.ceil(6 * y ** 1.5)
            ex, ya, pasos, fallas = 0, 0, [], {"tope": 0, "sin_swaps": 0,
                                               "atascado": 0}
            for _ in range(ENSAYOS):
                ok, p, motivo = steer(adj, m, y, rng, tope)
                if ok:
                    ex += 1
                    if motivo == "inicial":
                        ya += 1
                    else:
                        pasos.append(p)
                else:
                    fallas[motivo] += 1
            clave = (m, y)
            resumen.setdefault(clave, []).append(
                (ex / ENSAYOS, ya / ENSAYOS,
                 statistics.median(pasos) if pasos else float("nan"),
                 fallas))
    for (m, y), vals in sorted(resumen.items()):
        c = y / math.log2(m)
        exi = 100 * sum(v[0] for v in vals) / len(vals)
        yar = 100 * sum(v[1] for v in vals) / len(vals)
        meds = [v[2] for v in vals if not math.isnan(v[2])]
        med = statistics.median(meds) if meds else float("nan")
        tp = sum(v[3]["tope"] for v in vals)
        ss = sum(v[3]["sin_swaps"] for v in vals)
        at = sum(v[3]["atascado"] for v in vals)
        print(f"{m:4} {y:3} {c:5.2f} {exi:6.1f}% {yar:7.1f}% {med:9.1f} "
              f"{tp:5} {ss:9} {at:9}")
    print("\nE1: exito >= 90% para c <= 1.   E2: mediana pasos <= y^1.5 "
          f"(y=4: {4**1.5:.0f}, y=5: {5**1.5:.1f}, y=6: {6**1.5:.1f}).")
    print("CONTROL: caida clara de exito para c > 1.")


if __name__ == "__main__":
    main()
