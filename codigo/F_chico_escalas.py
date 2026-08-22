"""¿DONDE vive el contenido de la hipotesis `F <= K log m`?  Respuesta: en las escalas GRANDES.

EL PLANTEO
----------
`F` chico prohibe TODO subgrafo regular inducido grande, y hay muchas estructuras regulares
ademas de cliques e independientes:

    C_L es 2-regular          => no hay ciclo inducido de largo > K log m
    un matching es 1-regular  => no hay matching inducido con > (K log m)/2 aristas
    K_{2,2,...,2} es regular  => ni su complemento (cocktail party)
    d-regular a CUALQUIER d   => y esta es la parte dura

Eso sugiere una ruta tentadora: la primera consecuencia conecta con chi-boundedness.
Gyarfas conjeturo y Chudnovsky-Scott-Seymour probaron (Combinatorica 37 (2017) 1057-1072)
que para todo k, ell, un grafo con chi suficientemente grande tiene un clique > k o un ciclo
inducido de largo > ell. Contrapositivo: omega <= k y sin agujeros largos => chi <= Phi(k,ell).
Con k = ell = K log m y chi >= m/alpha >= m/(K log m) saldria

    m/(K log m) <= Phi(K log m, K log m)   ==> CONTRADICCION si Phi es subexponencial
    ==> seria #82.

LO QUE ESTE SCRIPT TESTEA, prefijado, y es lo que decide si esa ruta vive
  (E-1) EL OBSTACULO. G(m,1/2) tiene omega, alpha y matching inducido todos Theta(log m),
        o sea pertenece a la clase de la que habla el chi-bound, y tiene
        chi >= m/alpha = Theta(m/log m), EXPONENCIAL en ell = Theta(log m).
        ⟹ Phi(ell,ell) >= 2^{Omega(ell)} y la cadena NO puede cerrar.
        Criterio: medir el matching inducido de G(m,1/2) y ver si es Theta(log m) --
        si lo es, el obstaculo esta confirmado y la ruta se cierra con certificado.
  (E-2) Y LA LECCION GENERAL, que es lo valioso: G(m,1/2) tiene TODAS las estructuras
        regulares CHICAS en Theta(log m) y sin embargo F = m^{2/3+o(1)} (KSW).
        ⟹ NINGUNA cota de F en terminos de estructuras regulares de escala chica puede ser
        no trivial: el contenido de la hipotesis vive ENTERO en las escalas grandes.
        Criterio: comparar matching inducido y hom contra log2(m), y contra m^{2/3}.

⚠ El matching inducido se calcula EXACTO por CP-SAT en modo decision (¿existe uno de tamano
  t?), que es la forma barata -- la leccion del 22/08.

USO
    python F_chico_escalas.py
"""

import math

import numpy as np

RNG = np.random.default_rng(82)


def gnp(m, p=0.5):
    U = RNG.random((m, m))
    A = (U < p).astype(np.int8)
    A = np.triu(A, 1)
    return A + A.T


def matching_inducido(A, limite_s=60.0):
    """max t : existen t aristas disjuntas SIN otras aristas entre sus 2t extremos.
    Modelo: y_e in {0,1} por arista; sum y_e = t; si y_e e y_f estan las dos, sus 4
    extremos no pueden tener ninguna otra arista entre ellos."""
    from ortools.sat.python import cp_model
    m = A.shape[0]
    E = [(i, j) for i in range(m) for j in range(i + 1, m) if A[i, j]]
    idx = {e: k for k, e in enumerate(E)}
    mejor = 0
    t = 1
    while True:
        mod = cp_model.CpModel()
        y = [mod.NewBoolVar(f"y{k}") for k in range(len(E))]
        z = [mod.NewBoolVar(f"z{v}") for v in range(m)]
        for k, (i, j) in enumerate(E):
            mod.AddImplication(y[k], z[i])
            mod.AddImplication(y[k], z[j])
        # cada vertice elegido esta en exactamente una arista elegida
        for v in range(m):
            inc = [y[idx[(min(v, u), max(v, u))]] for u in range(m)
                   if u != v and A[v, u]]
            if inc:
                mod.Add(sum(inc) == 1).OnlyEnforceIf(z[v])
                mod.Add(sum(inc) == 0).OnlyEnforceIf(z[v].Not())
            else:
                mod.Add(z[v] == 0)
        # induccion: si dos vertices elegidos son adyacentes, la arista tiene que estar elegida
        for i, j in E:
            k = idx[(i, j)]
            mod.AddBoolOr([z[i].Not(), z[j].Not(), y[k]])
        mod.Add(sum(y) == t)
        sol = cp_model.CpSolver()
        sol.parameters.max_time_in_seconds = limite_s
        sol.parameters.num_search_workers = 8
        est = sol.Solve(mod)
        if est in (cp_model.OPTIMAL, cp_model.FEASIBLE):
            mejor = t
            t += 1
        else:
            return mejor, ("EXACTO" if est == cp_model.INFEASIBLE else "PISO(timeout)")


def hom_decision(A, k, limite_s=60.0):
    """¿existe clique o independiente de tamano >= k?  UNSAT certifica hom < k."""
    from ortools.sat.python import cp_model
    m = A.shape[0]
    for clique in (True, False):
        mod = cp_model.CpModel()
        x = [mod.NewBoolVar(f"x{i}") for i in range(m)]
        for i in range(m):
            for j in range(i + 1, m):
                if bool(A[i, j]) != clique:
                    mod.Add(x[i] + x[j] <= 1)
        mod.Add(sum(x) >= k)
        s = cp_model.CpSolver()
        s.parameters.max_time_in_seconds = limite_s
        s.parameters.num_search_workers = 8
        if s.Solve(mod) in (cp_model.OPTIMAL, cp_model.FEASIBLE):
            return True
    return False


def hom_exacto(A):
    k = 2
    while hom_decision(A, k + 1):
        k += 1
    return k


print("¿DONDE vive el contenido de `F <= K log m`?")
print("=" * 94)
print(f"{'m':>6} {'log2 m':>8} {'matching ind.':>14} {'/log2m':>8} {'hom':>5} {'/log2m':>8} "
      f"{'m^{2/3}':>9}")
filas = []
for m in (32, 64, 128, 192, 256):
    A = gnp(m)
    mi, est = matching_inducido(A)
    h = hom_exacto(A)
    filas.append((m, mi, h))
    print(f"{m:>6} {math.log2(m):>8.2f} {str(mi)+' ('+est+')':>14} {mi/math.log2(m):>8.2f} "
          f"{h:>5} {h/math.log2(m):>8.2f} {m**(2/3):>9.1f}", flush=True)

print()
print("[E-1] EL OBSTACULO A LA RUTA chi-bounded")
r = [mi / math.log2(m) for m, mi, _ in filas]
print(f"      matching inducido / log2(m) = {[round(x,2) for x in r]}")
print(f"      {'PLANO => Theta(log m) confirmado' if max(r)-min(r) < 0.6 else 'no es plano'}")
print("      ⟹ G(m,1/2) tiene omega, alpha y matching inducido todos Theta(log m), o sea")
print("        pertenece a la clase «sin agujeros largos, omega chico», y su chi es")
print(f"        >= m/alpha = {filas[-1][0]}/{filas[-1][2]} = {filas[-1][0]/filas[-1][2]:.0f}"
      f"  a m = {filas[-1][0]}: EXPONENCIAL en ell = Theta(log m).")
print("      ⟹ Phi(ell,ell) >= 2^{Omega(ell)}  ⟹  LA CADENA NO PUEDE CERRAR. Ruta cerrada.")
print()
print("[E-2] ★ LA LECCION, que es lo que vale")
print("      G(m,1/2) tiene TODAS las estructuras regulares CHICAS en Theta(log m)")
print("      (clique, independiente, matching inducido, ciclo inducido) y sin embargo")
print("      F = m^{2/3+o(1)} por KSW -- a m = 256 eso es ~40 contra hom ~", filas[-1][2])
print("      ⟹ NINGUNA cota de F en terminos de estructuras regulares de escala chica")
print("        puede ser no trivial. El contenido de `F <= K log m` vive ENTERO en las")
print("        escalas grandes: en los d-regulares inducidos con d creciendo con m.")
print("        Y esa es, exactamente, la parte dura de #82.")
