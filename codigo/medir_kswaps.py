"""El umbral de swaps como funcion de la GRANULARIDAD k (RAM -> mas alla de log).

El teorema de umbral (RAM_umbral_swaps_2026-08-08 seccion 3) esta probado y medido
SOLO para k=1: #1-swaps ~ y^2 m^{1-c}, umbral en c=1. El proyecto lo leyo como
"los argumentos constructivos son imposibles arriba de y = log2 m" y con eso
explico cuatro negativos. Pero la granularidad es un parametro libre.

Un k-swap: intercambiar T_out (k vertices de S) por T_in (k vertices de fuera)
de modo que el vector de grados sobre S \\ T_out quede intacto salvo en <= 1
coordenada (granularidad 1, memoria nula: la misma algebra +-(e_w + e_slot),
mismo subretículo de suma par, misma paridad).

PREDICCION (host q ~ 1/2, vecindades tipo independientes). La contribucion de un
k-set T al grado de w es |T & N(w)| ~ Bin(k,1/2). Matcheo por coordenada:
    p_k = P(Bin(k,1/2) = Bin'(k,1/2)) = C(2k,k)/4^k
    q_k = P(difieren en exactamente 1)  = 2*C(2k,k-1)/4^k
    #k-swaps(gran<=1) ~ C(y,k)*C(m-y,k) * [ p_k^{y-k} + (y-k)*q_k*p_k^{y-k-1} ]
Con y = c*log2(m) el termino dominante es m^k * p_k^y = m^{k - c*log2(1/p_k)}:

    UMBRAL   c_k = k / log2(1/p_k)  ~  2k / log2(pi*k)  ->  INFINITO

    k:    1      2      3      4      5      6      8     12
    c_k:  1.000  1.414  1.788  2.138  2.470  2.789  3.399  4.503

k=1 reproduce el teorema probado (c_1 = 1 exacto). Si la ley vale, la barrera
"y = log2 m" no es del problema: es de la granularidad, y el metodo constructivo
alcanza y = c_k*log2(m) con c_k -> infinito. Es la unica ruta conocida a
f/log n -> infinito que no pasa por Ramsey (que topea en 2*log2 n).

CRITERIO FIJADO ANTES DE MEDIR (2026-08-09):
  K1 (ley de conteo)  obs/pred en [0.4, 2.5] para k = 1,2,3 en todos los puntos
      con pred >= 1, sobre hosts certificados y G(m,1/2).
  K2 (umbral movil)   a (m,y) fijo con c entre c_1 y c_3 (o sea 1-swaps muertos):
      la densidad de k-swaps debe CRECER con k y cruzar 1 cerca del k predicho.
  K3 (dinamica)       greedy con k-movimientos a c ~ 1.9 (donde 1-swaps dan
      0-4% de exito, medido en RAM_clausura seccion 5bis): exito >= 50% para el
      primer k con c_k > c, y control k=1 <= 10%.
Si K1+K2+K3 cumplen: el umbral es movil y el techo log de (RAM) es del movimiento.
"""
import json
import math
import random
import sys
from math import comb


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


def p_k(k):
    return comb(2 * k, k) / 4.0 ** k


def q_k(k):
    return 2.0 * comb(2 * k, k - 1) / 4.0 ** k if k >= 1 else 0.0


def c_umbral(k):
    return k / math.log2(1.0 / p_k(k))


def pred_kswaps(m, y, k):
    p, q = p_k(k), q_k(k)
    return comb(y, k) * comb(m - y, k) * (p ** (y - k) + (y - k) * q * p ** (y - k - 1))


def contrib(adj, mask_T, resto):
    """Vector de contribuciones de T a los grados de 'resto' (lista de vertices)."""
    return [(adj[w] & mask_T).bit_count() for w in resto]


def contar_kswaps(adj, m, S, k, rng, tope_pares=20000):
    """Cuenta k-swaps de granularidad <=1. Subsamplea T_in si hay demasiados."""
    fuera = [v for v in range(m) if v not in S]
    outs = list(_combos(S, k))
    ins_all = comb(len(fuera), k)
    submuestreo = ins_all > tope_pares
    total = 0
    for T_out in outs:
        resto = [v for v in S if v not in T_out]
        mask_out = 0
        for v in T_out:
            mask_out |= 1 << v
        cout = contrib(adj, mask_out, resto)
        if submuestreo:
            ins = [tuple(rng.sample(fuera, k)) for _ in range(tope_pares)]
        else:
            ins = list(_combos(fuera, k))
        acc = 0
        for T_in in ins:
            mask_in = 0
            for v in T_in:
                mask_in |= 1 << v
            dif = 0
            for a, w in zip(cout, resto):
                d = abs(a - (adj[w] & mask_in).bit_count())
                dif += d
                if dif > 1:
                    break
            if dif <= 1:
                acc += 1
        total += acc * (ins_all / len(ins)) if submuestreo else acc
    return total


def _combos(lst, k):
    import itertools
    return itertools.combinations(lst, k)


def phi(degs):
    y = len(degs)
    rs = range(0, y) if y % 2 == 0 else range(0, y, 2)
    return min(sum((d - r) ** 2 for d in degs) for r in rs)


def greedy_k(adj, m, y, k, rng, tope_pasos=40, muestras=4000):
    """Greedy con k-movimientos muestreados (dinamica MAS DEBIL que la completa:
    el exito medido es cota inferior del alcanzable)."""
    S = rng.sample(range(m), y)
    mask = 0
    for v in S:
        mask |= 1 << v
    def degs_de(S_, mask_):
        return [(adj[v] & mask_).bit_count() for v in S_]
    d = degs_de(S, mask)
    if phi(d) == 0:
        return True, 0
    for paso in range(1, tope_pasos + 1):
        fuera = [v for v in range(m) if not (mask >> v) & 1]
        mejor, mejorp = None, phi(d)
        for _ in range(muestras):
            T_out = rng.sample(S, k)
            T_in = rng.sample(fuera, k)
            nS = [v for v in S if v not in T_out] + list(T_in)
            nmask = mask
            for v in T_out:
                nmask &= ~(1 << v)
            for v in T_in:
                nmask |= 1 << v
            p = phi(degs_de(nS, nmask))
            if p < mejorp:
                mejor, mejorp = (nS, nmask), p
                if p == 0:
                    break
        if mejor is None:
            return False, paso           # atascado (ningun k-movimiento baja)
        S, mask = mejor
        d = degs_de(S, mask)
        if phi(d) == 0:
            return True, paso
    return False, tope_pasos


def main():
    rng = random.Random(82)
    print("umbral predicho c_k = k/log2(1/p_k):")
    print("  " + "  ".join(f"k={k}:{c_umbral(k):.3f}" for k in range(1, 9)))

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
                hosts.append((f"cert m={m_obj}", m_obj, decodificar(r[clave], m_obj)))
    for m_obj in (32, 40, 64):
        hosts.append((f"G({m_obj},1/2)", m_obj, gnp(m_obj, rng)))

    print("\n== K1/K2: ley de conteo y umbral movil (5 muestras de S por punto) ==")
    print(f"{'host':14s} {'y':>3s} {'c':>5s} {'k':>2s} {'c_k':>5s} {'pred':>12s} {'obs':>12s} {'o/p':>6s}")
    for nombre, m, adj in hosts:
        for y in (6, 8, 10):
            if y >= m // 2:
                continue
            c = y / math.log2(m)
            for k in (1, 2, 3):
                if y - k - 1 < 0:
                    continue
                pred = pred_kswaps(m, y, k)
                obs = 0.0
                R = 5
                for _ in range(R):
                    S = rng.sample(range(m), y)
                    obs += contar_kswaps(adj, m, S, k, rng)
                obs /= R
                ratio = obs / pred if pred > 0 else float("nan")
                print(f"{nombre:14s} {y:3d} {c:5.2f} {k:2d} {c_umbral(k):5.2f} "
                      f"{pred:12.1f} {obs:12.1f} {ratio:6.2f}")
        sys.stdout.flush()

    print("\n== K3: dinamica greedy con k-movimientos (20 ensayos) ==")
    print(f"{'host':14s} {'y':>3s} {'c':>5s} {'k':>2s} {'c_k':>5s} {'exito':>7s} {'pasos_med':>10s}")
    for nombre, m, adj in hosts:
        if m > 40:
            continue
        for y in (10,):
            c = y / math.log2(m)
            for k in (1, 2, 3, 4):
                ok, pasos = 0, []
                for _ in range(20):
                    e, p = greedy_k(adj, m, y, k, rng)
                    if e:
                        ok += 1
                        pasos.append(p)
                med = sorted(pasos)[len(pasos) // 2] if pasos else -1
                print(f"{nombre:14s} {y:3d} {c:5.2f} {k:2d} {c_umbral(k):5.2f} "
                      f"{100.0*ok/20:6.1f}% {med:10d}")
            sys.stdout.flush()


if __name__ == "__main__":
    main()
