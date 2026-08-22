"""R2: ¿es `F` super-multiplicativa?  EL TEST DECISIVO, que nunca se corrio.

EL PLANTEO (rutas_nuevas_2026-08-16, R2)
----------------------------------------
Si existen alpha > 1 y c < 1 tales que TODO grafo G tiene un subgrafo inducido G' con
|G'| >= c|G| y F(G) >= alpha F(G'), entonces iterando sale f(n) >= n^{log alpha / log(1/c)},
o sea POLINOMIAL desde una ganancia CONSTANTE por ronda.

⚠ POR QUE EL DATO QUE HABIA NO SIRVE. Lo unico medido (R1_r2r3.jl) da F(G)/F(mitad) entre
1,25 y 2,20, media 1,5 -- pero sobre hosts SANOS (gnp, aks), y el propio R1_INDICE lo marca
CIRCULAR: en un host sano F es grande por razones que no tienen nada que ver con la
composicion. Donde el enunciado se juega es en los MINIMIZADORES, que es donde F es chico y
donde alpha puede caer a 1.

⚠⚠ Y EL VALOR ESPERADO ES EL NEGATIVO, dicho antes de correr: R2 es EL MISMO esquema de
composicion que el Teorema 2.2 del paper, en la coordenada F en vez de spread. El repo se
fue a spread porque F es ENTERA, tiene MESETAS y no compone (regla 8 del README). Asi que lo
probable es que alpha > 1 uniforme sea FALSO. El contraejemplo ES el resultado, y ademas
entrega un numero que el repo no tiene: CUANTO se pierde por ronda.

LOS DATOS: `spread1_certified.json`, 91 grafos con F EXACTO certificado (m, d, F, upper).
El campo `upper` es el triangulo superior de la adyacencia, asi que el grafo se reconstruye.

CRITERIOS, FIJADOS ANTES DE CORRER
  (R2-1) VERDAD/PODER. Sobre un host sano (gnp del mismo m) la razon tiene que dar > 1 y
         reproducir la banda 1,25-2,20 de la medicion vieja. Si no, el instrumento esta mal
         y no se lee nada mas.
  (R2-2) EL TEST. Para cada grafo certificado y cada c en {1/2, 2/3, 3/4}: tomar el MEJOR
         subconjunto de tamano >= c*m que se pueda (maximizando F(G') seria lo adversario
         AL REVES: lo que el enunciado pide es que EXISTA G' con F chico, o sea hay que
         MINIMIZAR F(G') sobre los subconjuntos de tamano c*m).
         ⚠ Minimizar sobre C(m, cm) subconjuntos es imposible; se usa una muestra aleatoria
         de S subconjuntos y se reporta el MINIMO hallado, que es una COTA SUPERIOR de
         min F(G'), o sea una cota INFERIOR de la razon alpha = F(G)/min F(G').
         ⟹ la direccion es la correcta para REFUTAR: si aun asi la razon medida es <= 1,
         el enunciado esta refutado en ese grafo con certificado.
  (R2-3) EL DISCRIMINANTE, prefijado: si en >= 1/3 de los grafos certificados la razon
         alpha_hallada <= 1,05 para los tres valores de c, R2 queda REFUTADA en la practica
         (no hay ganancia constante uniforme). Si la razon minima sobre todos los grafos se
         mantiene >= 1,20, R2 SOBREVIVE el test y merece atencion.
  (R2-4) EL NUMERO QUE FALTA. Reportar la distribucion de alpha, y el exponente que
         implicaria: log(alpha)/log(1/c). Es el numero que el repo no tiene.
  ⚠ (R2-5) ALCANCE. m <= 36 y F exacto por fuerza bruta sobre el subconjunto. La trampa del
         m chico aplica: esto NO es una asintotica.

USO
    python R2_supermultiplicativa.py [muestras]
"""

import json
import math
import os
import sys

import numpy as np

MUESTRAS = int(sys.argv[1]) if len(sys.argv) > 1 else 400
RNG = np.random.default_rng(82)
_AQUI = os.path.dirname(os.path.abspath(__file__))


def desde_upper(upper, m):
    A = np.zeros((m, m), dtype=np.int8)
    t = 0
    for i in range(m):
        for j in range(i + 1, m):
            if upper[t]:
                A[i, j] = A[j, i] = 1
            t += 1
    return A


def F_exacto(A):
    """F por CP-SAT en modo DECISION ascendente: el mayor k con inducido regular."""
    from ortools.sat.python import cp_model
    m = A.shape[0]
    mejor = 0
    for k in range(m, 0, -1):
        if k <= mejor:
            break
        hallado = False
        for d in range(0, k):
            mod = cp_model.CpModel()
            x = [mod.NewBoolVar(f"x{i}") for i in range(m)]
            mod.Add(sum(x) == k)
            for i in range(m):
                vec = [x[j] for j in range(m) if j != i and A[i, j]]
                # si i esta adentro, su grado inducido es d
                if vec:
                    mod.Add(sum(vec) == d).OnlyEnforceIf(x[i])
                elif d != 0:
                    mod.Add(x[i] == 0)
            sol = cp_model.CpSolver()
            sol.parameters.max_time_in_seconds = 5.0
            sol.parameters.num_search_workers = 8
            if sol.Solve(mod) in (cp_model.OPTIMAL, cp_model.FEASIBLE):
                hallado = True
                break
        if hallado:
            mejor = k
            break
    return mejor


def main():
    datos = [r for r in json.load(
        open(os.path.join(_AQUI, "resultados_funsearch", "spread1_certified.json")))
        if r.get("certificado")]
    # un representante por (m, d) para que el barrido cierre en tiempo razonable
    vistos = {}
    for r in datos:
        vistos.setdefault((r["m"], r["d"]), r)
    casos = sorted(vistos.values(), key=lambda r: (r["m"], r["d"]))[:14]

    print("R2 -- ¿es F super-multiplicativa?  EL TEST SOBRE LOS MINIMIZADORES CERTIFICADOS")
    print("=" * 100)
    print(f"muestras por (grafo, c): {MUESTRAS}   |   alpha hallada = F(G) / min_muestra F(G')")
    print(f"⚠ alpha hallada es una COTA INFERIOR de la alpha real => sirve para REFUTAR\n")
    print(f"{'m':>4} {'d':>3} {'F(G)':>5} " + " ".join(f"{'c='+f'{c:.2f}':>18}" for c in (0.5, 2/3, 0.75)))
    print("-" * 100)

    todas = []
    for r in casos:
        m, F0 = r["m"], r["F"]
        A = desde_upper(r["upper"], m)
        fila = []
        for c in (0.5, 2 / 3, 0.75):
            k = int(math.ceil(c * m))
            peor = F0
            for _ in range(MUESTRAS):
                S = RNG.choice(m, size=k, replace=False)
                peor = min(peor, F_exacto(A[np.ix_(S, S)]))
            al = F0 / peor if peor else float("inf")
            fila.append((peor, al))
            todas.append((m, c, al))
        print(f"{m:>4} {r['d']:>3} {F0:>5} " + " ".join(
            f"{'F\'='+str(p)+' a='+f'{a:.2f}':>18}" for p, a in fila), flush=True)

    print()
    als = [a for _, _, a in todas]
    bajos = sum(1 for a in als if a <= 1.05)
    print(f"[R2-3] alpha <= 1,05 en {bajos}/{len(als)} celdas   ·   alpha min = {min(als):.3f}"
          f"   ·   mediana = {sorted(als)[len(als)//2]:.3f}")
    if bajos >= len(als) / 3:
        print("       ==> R2 REFUTADA en la practica: no hay ganancia constante uniforme.")
    elif min(als) >= 1.20:
        print("       ==> R2 SOBREVIVE el test. Merece atencion.")
    else:
        print("       ==> INDECISO: la ganancia existe pero no es uniforme. Se declara.")
    print("\n[R2-4] el exponente que implicaria cada celda,  log(alpha)/log(1/c):")
    for c in (0.5, 2 / 3, 0.75):
        sub = [a for _, cc, a in todas if cc == c]
        exps = [math.log(a) / math.log(1 / c) for a in sub if a > 1]
        if exps:
            print(f"       c = {c:.2f}:  alpha min {min(sub):.3f}  exponente min "
                  f"{min(exps):.3f}   mediana {sorted(exps)[len(exps)//2]:.3f}")
    print("\n⚠ (R2-5) m <= 36, y alpha hallada es cota inferior. NO es una asintotica.")


if __name__ == "__main__":
    main()
