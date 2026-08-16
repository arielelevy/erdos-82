"""C4: greedy sobre k-swaps de granularidad <=1 ENUMERADOS (no muestreados).

Criterio prefijado (kswaps_plan_2026-08-11 seccion 4, y PARA_EL_QUE_SIGA seccion 4):

  C4  Con enumeracion COMPLETA, la fraccion de conjuntos desde los que existe una
      bajada debe CRECER con k, a c fija en la escala dura (y = 12).
      CONTROL DE VALIDEZ: k=1 debe reproducir el 0-4 % de medir_steering (el
      colapso del steering arriba del umbral, RAM_clausura seccion 5bis).
      Si k=1 no lo reproduce, el script NO es comparable y no se lee nada mas.
      Y no se lee ningun numero de k>=3 si la enumeracion no es completa (la falla
      de K3' fue cobertura 0.8 % / 0.06 % -- la sexta barra mal calibrada).

Punto de operacion: y = 12, m = 80  =>  c = y/log2(m) = 1.898.
  c_k = k/log2(1/p_k) con p_k = C(2k,k)/4^k:
      k     1      2      3      4
      c_k 1.000  1.414  1.788  2.138
  => a c = 1.898 la prediccion es que k = 1,2,3 estan MUERTOS y k = 4 es el
  PRIMER k vivo. O sea: el cruce cae dentro del rango enumerable.

Enumeracion completa por meet-in-the-middle (sin muestreo):
  un k-swap de granularidad <=1 es (T_out subset S, T_in subset V\\S, |T|=k) tal
  que el vector de contribuciones a resto = S \\ T_out cambia en <= 1 coordenada:
      sum_{v in T_in} 1[v in N(w)]  ==  |N(w) & T_out|  para todo w in resto,
      salvo a lo sumo un w donde difiere en exactamente 1.
  Empaquetando el vector de contribuciones en campos de 4 bits (max 2k+1 = 9 < 16,
  con sesgo +k por campo para que la resta nunca pida prestado), la condicion es
  una igualdad de enteros y el problema es un k-SUM exacto:
      k=1  directo          k=2  singles          k=3  pares + single
      k=4  pares + pares (con orden impuesto para no contar dos veces)
"""
import json
import math
import random
import sys
import time
from itertools import combinations
from math import comb

B = 4                      # bits por campo
MASKF = (1 << B) - 1


def gnp(m, rng):
    adj = [0] * m
    for i in range(m):
        for j in range(i + 1, m):
            if rng.random() < 0.5:
                adj[i] |= 1 << j
                adj[j] |= 1 << i
    return adj


def p_k(k):
    return comb(2 * k, k) / 4.0 ** k


def c_umbral(k):
    return k / math.log2(1.0 / p_k(k))


def phi(degs):
    """Identico a medir_steering.phi: distancia^2 al target constante FACTIBLE."""
    y = len(degs)
    rs = range(0, y) if y % 2 == 0 else range(0, y, 2)
    return min(sum((d - r) ** 2 for d in degs) for r in rs)


def empacar(vec):
    p = 0
    for i, v in enumerate(vec):
        p |= v << (B * i)
    return p


def swaps_gran1(adj, m, S, k, maskS):
    """TODOS los k-swaps de granularidad <=1 desde S. Devuelve lista de
    (T_out, T_in, degs_nuevos). Enumeracion completa, sin muestreo."""
    fuera = [v for v in range(m) if not (maskS >> v) & 1]
    res = []
    for T_out in combinations(S, k):
        resto = [v for v in S if v not in T_out]
        r = len(resto)
        bias = empacar([k] * r)
        mask_out = 0
        for v in T_out:
            mask_out |= 1 << v
        cout = [(adj[w] & mask_out).bit_count() for w in resto]

        objetivos = [empacar(cout)]
        for i in range(r):
            for d in (-1, 1):
                v = cout[i] + d
                if 0 <= v <= k:
                    nv = list(cout)
                    nv[i] = v
                    objetivos.append(empacar(nv))

        # contribucion de cada vertice de fuera a las coordenadas de resto
        cvec = {}
        for v in fuera:
            p = 0
            for i, w in enumerate(resto):
                if (adj[w] >> v) & 1:
                    p |= 1 << (B * i)
            cvec[v] = p

        hallados = []
        if k == 1:
            objs = set(objetivos)
            for v in fuera:
                if cvec[v] in objs:
                    hallados.append((v,))
        elif k == 2:
            D1 = {}
            for v in fuera:
                D1.setdefault(cvec[v] + bias, []).append(v)
            for v in fuera:
                for tg in objetivos:
                    clave = tg + bias - cvec[v]
                    for u in D1.get(clave, ()):
                        if u > v:
                            hallados.append((v, u))
        elif k == 3:
            D2 = {}
            for i, u in enumerate(fuera):
                cu = cvec[u]
                for v in fuera[i + 1:]:
                    D2.setdefault(cu + cvec[v] + bias, []).append((u, v))
            for w in fuera:
                cw = cvec[w]
                for tg in objetivos:
                    clave = tg + bias - cw
                    for (u, v) in D2.get(clave, ()):
                        if v < w:
                            hallados.append((u, v, w))
        elif k == 4:
            D2 = {}
            for i, u in enumerate(fuera):
                cu = cvec[u]
                for v in fuera[i + 1:]:
                    D2.setdefault(cu + cvec[v] + bias, []).append((u, v))
            for i, a in enumerate(fuera):
                ca = cvec[a]
                for b in fuera[i + 1:]:
                    s = ca + cvec[b]
                    for tg in objetivos:
                        clave = tg + bias - s
                        for (u, v) in D2.get(clave, ()):
                            if v < a:
                                hallados.append((u, v, a, b))
        else:
            raise ValueError("k > 4 no implementado (el meet-in-the-middle escala)")

        for T_in in hallados:
            mask_in = 0
            for v in T_in:
                mask_in |= 1 << v
            nmask = (maskS & ~mask_out) | mask_in
            nS = resto + list(T_in)
            degs = [(adj[v] & nmask).bit_count() for v in nS]
            res.append((T_out, T_in, nS, nmask, degs))
    return res


def hay_bajada(adj, m, S, k, maskS):
    """(existe bajada estricta, #swaps disponibles, mejor phi)."""
    degs0 = [(adj[v] & maskS).bit_count() for v in S]
    p0 = phi(degs0)
    sw = swaps_gran1(adj, m, S, k, maskS)
    if not sw:
        return False, 0, p0
    mejor = min(phi(d[4]) for d in sw)
    return mejor < p0, len(sw), mejor


def greedy(adj, m, S, k, rng, tope):
    """Greedy con k-swaps ENUMERADOS: baja o plateau, corta si sube."""
    maskS = 0
    for v in S:
        maskS |= 1 << v
    degs = [(adj[v] & maskS).bit_count() for v in S]
    p = phi(degs)
    if p == 0:
        return True, 0, "inicial"
    for paso in range(1, tope + 1):
        sw = swaps_gran1(adj, m, S, k, maskS)
        if not sw:
            return False, paso, "sin_swaps"
        mejorp, mejores = None, []
        for cand in sw:
            pc = phi(cand[4])
            if mejorp is None or pc < mejorp:
                mejorp, mejores = pc, [cand]
            elif pc == mejorp:
                mejores.append(cand)
        if mejorp > p:
            return False, paso, "atascado"
        elegido = rng.choice(mejores)
        S, maskS, p = elegido[2], elegido[3], mejorp
        if p == 0:
            return True, paso, "ok"
    return False, tope, "tope"


def main():
    m = int(sys.argv[1]) if len(sys.argv) > 1 else 80
    y = int(sys.argv[2]) if len(sys.argv) > 2 else 12
    ks = tuple(int(x) for x in sys.argv[3].split(",")) if len(sys.argv) > 3 else (1, 2, 3, 4)
    N = int(sys.argv[4]) if len(sys.argv) > 4 else 40
    NH = int(sys.argv[5]) if len(sys.argv) > 5 else 3

    rng = random.Random(82)
    c = y / math.log2(m)
    print(f"C4 — k-swaps de granularidad <=1 ENUMERADOS   m={m} y={y} c={c:.3f}")
    print("umbral predicho c_k = " + "  ".join(f"k{k}:{c_umbral(k):.3f}" for k in (1, 2, 3, 4)))
    primer_vivo = min((k for k in (1, 2, 3, 4, 5, 6) if c_umbral(k) > c), default=None)
    print(f"=> primer k con c_k > c (prediccion: el primero VIVO): k = {primer_vivo}")
    hosts = [gnp(m, rng) for _ in range(NH)]
    print(f"{NH} hosts G({m},1/2), {N} conjuntos S por (host,k)\n", flush=True)

    # ---- CONTROL DE VALIDEZ: greedy k=1 debe reproducir el 0-4 % ----
    tope = math.ceil(6 * y ** 1.5)
    ex, motivos = 0, {}
    T = 100
    t0 = time.time()
    for t in range(T):
        adj = hosts[t % NH]
        S = rng.sample(range(m), y)
        ok, pasos, mot = greedy(adj, m, S, 1, rng, tope)
        ex += ok
        motivos[mot] = motivos.get(mot, 0) + 1
    ctrl = 100.0 * ex / T
    print(f"CONTROL k=1 (greedy enumerado, {T} ensayos, tope {tope}): "
          f"exito {ctrl:.1f}%   motivos={motivos}   [{time.time()-t0:.1f}s]")
    print(f"  criterio: debe caer en 0-4 %  -> "
          f"{'CUMPLE' if ctrl <= 4.0 else 'NO CUMPLE (no se lee nada mas)'}\n", flush=True)

    # ---- C4: fraccion de conjuntos con bajada, por k ----
    print(f"{'k':>2} {'c_k':>6} {'frac_bajada':>12} {'swaps_medios':>13} "
          f"{'frac_con_swap':>14} {'seg':>7}")
    salida = {"m": m, "y": y, "c": c, "control_k1_greedy": ctrl, "filas": []}
    for k in ks:
        t0 = time.time()
        baja, conswap, tot = 0, 0, 0
        n = 0
        for h in range(NH):
            adj = hosts[h]
            for _ in range(N):
                S = rng.sample(range(m), y)
                maskS = 0
                for v in S:
                    maskS |= 1 << v
                b, cnt, _ = hay_bajada(adj, m, S, k, maskS)
                baja += b
                conswap += (cnt > 0)
                tot += cnt
                n += 1
        dt = time.time() - t0
        fila = {"k": k, "c_k": c_umbral(k), "n": n,
                "frac_bajada": baja / n, "swaps_medios": tot / n,
                "frac_con_swap": conswap / n, "seg": dt}
        salida["filas"].append(fila)
        print(f"{k:2d} {c_umbral(k):6.3f} {100*baja/n:11.1f}% {tot/n:13.2f} "
              f"{100*conswap/n:13.1f}% {dt:7.1f}", flush=True)

    ruta = f"resultados_funsearch/c4_kswaps_m{m}_y{y}.json"
    json.dump(salida, open(ruta, "w"), indent=1)
    print(f"\nguardado: {ruta}")
    print("LECTURA: C4 pide frac_bajada CRECIENTE en k. El salto debe caer en "
          f"k = {primer_vivo} si la ley del umbral movil gobierna la dinamica.")


if __name__ == "__main__":
    main()
