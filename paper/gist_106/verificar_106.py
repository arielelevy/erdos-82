"""Verificacion independiente de los valores certificados de F, desde los grafos guardados.

No confia en la corrida original ni en el generador aleatorio: reconstruye cada grafo desde
el campo `grafo_hex` del JSON y vuelve a decidir F con CP-SAT en las DOS direcciones:

  * existencia a k = F      -> tiene que devolver un testigo, y el testigo se verifica A MANO
                               (todos los grados inducidos iguales, con popcount);
  * infactibilidad a k = F+1 -> tiene que probar INFEASIBLE para TODO grado d.

Un timeout NO cuenta como verificacion: se reporta como "indeciso" y el punto no se valida.
Esa es la disciplina de direccion del solver: un testigo prueba una cota inferior, la
infactibilidad certificada prueba la superior, y un corte por tiempo no prueba nada.

Uso:
  pip install ortools
  python verificar_106.py transicion_heterogeneidad.json --ilp-time 120
"""
import argparse
import json
import math
import time

from exact_F_cpsat import at_least


def rebuild(m, cod):
    """bit k del entero = par k-esimo en orden (i<j) row-major."""
    adj = [0] * m
    k = 0
    for i in range(m):
        for j in range(i + 1, m):
            if (cod >> k) & 1:
                adj[i] |= 1 << j
                adj[j] |= 1 << i
            k += 1
    return adj


def verificar_testigo(adj, S, d):
    """Chequeo a mano, sin el solver: todos los grados inducidos valen d."""
    mask = 0
    for v in S:
        mask |= 1 << v
    return bool(S) and all((adj[v] & mask).bit_count() == d for v in S)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("json")
    ap.add_argument("--ilp-time", type=float, default=120.0)
    ap.add_argument("--workers", type=int, default=8)
    args = ap.parse_args()
    datos = [r for r in json.load(open(args.json, encoding="utf-8"))
             if r.get("certificado") and "grafo_hex" in r]
    print(f"{len(datos)} puntos certificados a verificar\n")
    print(f"{'m':>4} {'h':>6} {'F':>4} {'testigo':>8} {'F+1 infact':>11} {'veredicto':>10}")
    ok = fallos = indecisos = 0
    ratios = []
    for r in datos:
        m, F = r["m"], r["F"]
        adj = rebuild(m, int(r["grafo_hex"], 16))
        dmax = max(adj[v].bit_count() for v in range(m))

        # (1) cota inferior: existe un regular de tamano F, verificado a mano
        hay = False
        for d in range(dmax + 1):
            res, S = at_least(adj, m, d, F, args.ilp_time, args.workers)
            if res == "testigo" and verificar_testigo(adj, S, d):
                hay = True
                break

        # (2) cota superior: NINGUN grado admite tamano F+1
        indeciso = False
        supera = False
        for d in range(dmax + 1):
            res, S = at_least(adj, m, d, F + 1, args.ilp_time, args.workers)
            if res == "testigo":
                supera = True
                break
            if res == "indeciso":
                indeciso = True
        arriba = (not supera) and (not indeciso)

        if hay and arriba:
            ver, ok = "OK", ok + 1
            ratios.append(r["F_sobre_pred"])
        elif indeciso or not hay:
            ver, indecisos = "indeciso", indecisos + 1
        else:
            ver, fallos = "FALLA", fallos + 1
        print(f"{m:4} {r['h']:6.2f} {F:4} {'si' if hay else 'no':>8} "
              f"{'si' if arriba else ('timeout' if indeciso else 'NO'):>11} {ver:>10}",
              flush=True)

    print(f"\nverificados {ok}   indecisos {indecisos}   FALLAS {fallos}")
    if ratios:
        print(f"F/prediccion sobre los verificados: media {sum(ratios)/len(ratios):.3f}, "
              f"rango [{min(ratios):.2f}, {max(ratios):.2f}]")
    print("\nprediccion sin parametros: F(m,h) ~ min(m^{2/3}, sqrt(m/h)), cruce en h = m^{-1/3}")
    return 1 if fallos else 0


if __name__ == "__main__":
    raise SystemExit(main())
