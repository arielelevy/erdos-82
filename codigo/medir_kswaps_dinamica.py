"""K3 corregido: dinamica greedy con k-movimientos, presupuesto JUSTO por paso.

La primera corrida (medir_kswaps.py) confundio el test: muestreaba 4000
candidatos por paso para todo k, lo que para k=1 es enumeracion completa
(10*30 = 300 movimientos) y para k=3 es el 0.8% del espacio (487k). El
resultado (exito plano en k) medía el muestreo, no el mecanismo.

Correccion: presupuesto identico de candidatos EVALUADOS por paso para todo k
(la dinamica ve la misma cantidad de opciones; lo unico que cambia es la
granularidad del movimiento), plateau permitido (como el steering original de
RAM_clausura seccion 5bis, donde el potencial ciego a paridad fue el bug), y
registro del modo de falla.

CRITERIO FIJADO ANTES DE MEDIR (2026-08-09):
  K3'  a c ~ 1.9-2.0 (1-swaps muertos: exito 0-4% medido en la corrida original
       de medir_steering con enumeracion completa), el exito debe CRECER
       monotonamente con k y superar 50% en algun k <= 4.
  K3'' el modo de falla dominante para k=1 debe ser 'atascado' (escasez de
       movimientos), y debe desaparecer al crecer k.
"""
import json
import math
import random
import sys

PRESUPUESTO = 6000      # candidatos evaluados por paso, igual para todo k
TOPE_PASOS = 40
ENSAYOS = 15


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


def gnp(m, rng):
    adj = [0] * m
    for i in range(m):
        for j in range(i + 1, m):
            if rng.random() < 0.5:
                adj[i] |= 1 << j
                adj[j] |= 1 << i
    return adj


def phi(degs):
    y = len(degs)
    rs = range(0, y) if y % 2 == 0 else range(0, y, 2)
    return min(sum((d - r) ** 2 for d in degs) for r in rs)


def greedy_k(adj, m, y, k, rng):
    S = rng.sample(range(m), y)
    mask = 0
    for v in S:
        mask |= 1 << v

    def degs_de(S_, mask_):
        return [(adj[v] & mask_).bit_count() for v in S_]

    d = degs_de(S, mask)
    p_act = phi(d)
    if p_act == 0:
        return True, 0, "inicial"
    for paso in range(1, TOPE_PASOS + 1):
        fuera = [v for v in range(m) if not (mask >> v) & 1]
        mejores, mejorp = [], None
        for _ in range(PRESUPUESTO):
            T_out = rng.sample(S, k)
            T_in = rng.sample(fuera, k)
            nS = [v for v in S if v not in T_out] + list(T_in)
            nmask = mask
            for v in T_out:
                nmask &= ~(1 << v)
            for v in T_in:
                nmask |= 1 << v
            p = phi(degs_de(nS, nmask))
            if mejorp is None or p < mejorp:
                mejores, mejorp = [(nS, nmask)], p
                if p == 0:
                    break
            elif p == mejorp and len(mejores) < 20:
                mejores.append((nS, nmask))
        if mejorp > p_act:                      # ni bajada ni plateau
            return False, paso, "atascado"
        S, mask = rng.choice(mejores)
        d = degs_de(S, mask)
        p_act = phi(d)
        if p_act == 0:
            return True, paso, "ok"
    return False, TOPE_PASOS, "tope"


def main():
    rng = random.Random(8282)
    hosts = []
    try:
        datos = [r for r in json.load(
            open("resultados_funsearch/transicion_heterogeneidad.json"))
            if r.get("certificado")]
    except Exception:
        datos = []
    for m_obj in (32, 40):
        cand = [r for r in datos if r.get("m") == m_obj]
        if cand:
            r = cand[0]
            clave = "grafo_hex" if "grafo_hex" in r else "hex"
            if clave in r:
                hosts.append((f"cert m={m_obj}", m_obj, decodificar(r[clave], m_obj)))
    for m_obj in (32, 40):
        hosts.append((f"G({m_obj},1/2)", m_obj, gnp(m_obj, rng)))

    print(f"presupuesto={PRESUPUESTO} candidatos/paso (igual para todo k), "
          f"tope={TOPE_PASOS} pasos, {ENSAYOS} ensayos\n")
    print(f"{'host':14s} {'y':>3s} {'c':>5s} {'k':>2s} {'exito':>7s} "
          f"{'atascado':>9s} {'tope':>5s} {'pasos_med':>10s}")
    for nombre, m, adj in hosts:
        for y in (10, 12):
            c = y / math.log2(m)
            for k in (1, 2, 3, 4):
                ok, pasos, modos = 0, [], {"atascado": 0, "tope": 0}
                for _ in range(ENSAYOS):
                    e, p, modo = greedy_k(adj, m, y, k, rng)
                    if e:
                        ok += 1
                        pasos.append(p)
                    else:
                        modos[modo] = modos.get(modo, 0) + 1
                med = sorted(pasos)[len(pasos) // 2] if pasos else -1
                print(f"{nombre:14s} {y:3d} {c:5.2f} {k:2d} "
                      f"{100.0*ok/ENSAYOS:6.1f}% {modos['atascado']:9d} "
                      f"{modos['tope']:5d} {med:10d}")
                sys.stdout.flush()


if __name__ == "__main__":
    main()
