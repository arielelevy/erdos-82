"""C4, segunda mitad: el GREEDY con k-swaps enumerados (no la bajada inmediata).

La primera mitad (c4_kswaps_enumerados.py) mide DISPONIBILIDAD: fraccion de S desde
los que existe una bajada. Pasa: 52 % -> 99 % -> 100 % -> 100 % en k = 1..4 a
m = 40, y = 12 (c = 2.255), con el control k=1 en 0.0 % de exito end-to-end.

Pero disponibilidad no es exito: a k=1 el 52 % de los S tiene bajada inmediata y aun
asi el greedy termina en 0 %. La pregunta del teorema de umbral movil es la otra:

  K3/C4  el steering, MUERTO a k=1 arriba del umbral (0-4 %), debe REVIVIR al subir
         la granularidad. Criterio prefijado (medir_kswaps, K3): exito >= 50 % para
         el primer k con c_k > c, y control k=1 <= 10 %.

Aca el greedy usa la MISMA politica que medir_steering (baja o plateau, desempate
aleatorio, mismo phi con paridad) pero con el movimiento de granularidad <=1 de k
vertices, enumerado completo.
"""
import json
import math
import random
import sys
import time

from c4_kswaps_enumerados import gnp, greedy, c_umbral


def main():
    m = int(sys.argv[1]) if len(sys.argv) > 1 else 40
    y = int(sys.argv[2]) if len(sys.argv) > 2 else 12
    ks = tuple(int(x) for x in sys.argv[3].split(",")) if len(sys.argv) > 3 else (1, 2, 3)
    T = int(sys.argv[4]) if len(sys.argv) > 4 else 30
    tope = int(sys.argv[5]) if len(sys.argv) > 5 else math.ceil(6 * (12 ** 1.5))

    rng = random.Random(82)
    c = y / math.log2(m)
    hosts = [gnp(m, rng) for _ in range(3)]
    print(f"C4-greedy   m={m} y={y} c={c:.3f}  tope={tope} pasos  {T} ensayos/k")
    print("umbral predicho c_k = " + "  ".join(f"k{k}:{c_umbral(k):.3f}" for k in (1, 2, 3, 4)))
    print(f"\n{'k':>2} {'c_k':>6} {'exito':>7} {'pasos_med':>10} {'motivos':>40} {'seg':>7}")
    salida = {"m": m, "y": y, "c": c, "tope": tope, "T": T, "filas": []}
    for k in ks:
        t0 = time.time()
        ex, pasos, mot = 0, [], {}
        for t in range(T):
            adj = hosts[t % 3]
            S = rng.sample(range(m), y)
            ok, p, mo = greedy(adj, m, S, k, rng, tope)
            mot[mo] = mot.get(mo, 0) + 1
            if ok:
                ex += 1
                pasos.append(p)
        dt = time.time() - t0
        med = sorted(pasos)[len(pasos) // 2] if pasos else -1
        fila = {"k": k, "c_k": c_umbral(k), "exito": ex / T, "pasos_med": med,
                "motivos": mot, "seg": dt}
        salida["filas"].append(fila)
        print(f"{k:2d} {c_umbral(k):6.3f} {100.0*ex/T:6.1f}% {med:10d} {str(mot):>40} {dt:7.1f}",
              flush=True)
        json.dump(salida, open(f"resultados_funsearch/c4_greedy_m{m}_y{y}.json", "w"), indent=1)
    print("\nLECTURA: control k=1 <= 10 % (esta medido en 0 %). C4/K3 cierra si el "
          "exito CRECE con k y pasa 50 % en algun k enumerable.")


if __name__ == "__main__":
    main()
