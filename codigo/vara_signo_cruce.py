"""¿El signo de la vara es la PARIDAD DE LAS ARISTAS QUE CRUZAN? Y si lo es, ¿alcanza?

LA IDEA. En exacto_w2.jl el signo de TD-F' especializado es, para w PAR,
(-1)^{sum_{i in J0} deg(i)}. Pero
    sum_{i in J0} deg(i) = 2*e(J0) + e(J0, complemento) == e(J0, complemento)  (mod 2)
⟹ el signo es la PARIDAD DEL CORTE (J0, resto). Eso reencuadra el objeto: la vara mide
cuanta cancelacion produce una paridad de corte sobre un ensemble con ventana de grados.

Y PREDICE LA FORMA DEL PERFIL:
  w = 0 o w = k   ->  0 aristas cruzando  ->  sin cancelacion  ->  Lambda = 1
  w = k/2         ->  w(k-w) = k^2/4 cruzando, el MAXIMO      ->  maxima cancelacion
que es exactamente el valle medido. Si ademas las aristas del corte fueran independientes
de la restriccion, la paridad cancelaria PERFECTO (ratio 0); el ratio no nulo mide
exactamente cuanto la ventana de grados rompe esa independencia.

CRITERIOS FIJADOS ANTES
 (X-1) VERDAD, exhaustivo: verificar  sum_{i in J0} deg(i) == e(J0, comp)  (mod 2)  sobre
       TODOS los grafos etiquetados de k <= 6 y TODOS los J0. Es elemental; si falla, el
       reencuadre esta mal y no se sigue.
 (X-2) EL DISCRIMINANTE, prefijado. Si la cancelacion viniera de |corte| aristas casi
       independientes, el ratio deberia ir como c^{w(k-w)} con c CONSTANTE, o sea
           log(ratio) / (w(k-w))  = log c   CONSTANTE en (k,w).
       Se testea contra los ratios EXACTOS ya calculados (exacto_w2, k=3..6, w=1,2).
         constante a +-15 %  -> el desacople ingenuo VALE y hay ruta de prueba directa
         no constante        -> el desacople NO es ingenuo: la ventana acopla, y ahi esta
                                la dificultad real. Se declara y NO se fuerza.
 (X-3) control: se reporta tambien log(ratio)/(k-w) (= log rho_eff), que es la
       normalizacion que usa el repo, para ver cual de las dos es la que se estabiliza.
"""

import itertools

# ratios EXACTOS de exacto_w2.jl (tau = 0), transcritos de documentos/exacto_w2_2026-08-16.md
EXACTO = {(3, 1): 0.116279, (3, 2): 0.116279,
          (4, 1): 0.064378, (4, 2): 0.021459,
          (5, 1): 0.111111, (5, 2): 0.000348,
          (6, 1): 0.127038, (6, 2): 0.003189}


def x1_verdad(kmax=6):
    """(X-1) sum_{i in J0} deg(i) == e(J0, complemento) mod 2, exhaustivo."""
    casos = 0
    for k in range(2, kmax + 1):
        pares = list(itertools.combinations(range(k), 2))
        for masc in range(1 << len(pares)):
            E = {p for b, p in enumerate(pares) if masc >> b & 1}
            deg = [sum(1 for (i, j) in E if i == v or j == v) for v in range(k)]
            for w in range(1, k):
                J0 = set(range(w))
                sdeg = sum(deg[i] for i in J0)
                cruce = sum(1 for (i, j) in E if (i in J0) != (j in J0))
                assert (sdeg - cruce) % 2 == 0, f"(X-1) FALLA k={k} w={w} E={E}"
                casos += 1
    return casos


def main():
    import math
    print("(X-1) VERDAD: sum_{i in J0} deg(i) == e(J0, complemento)  (mod 2)")
    n = x1_verdad(6)
    print(f"      verificado EXHAUSTIVO sobre {n} casos (todos los grafos k <= 6, todos los w)")
    print("      ⟹ el signo de la vara ES una PARIDAD DE CORTE. Reencuadre valido.\n")

    print("(X-2) ¿la cancelacion va como c^{w(k-w)} con c constante?  (desacople ingenuo)")
    print(f"{'k':>3} {'w':>3} {'corte=w(k-w)':>13} {'ratio exacto':>13} "
          f"{'log r/(w(k-w))':>15} {'log r/(k-w)':>13}")
    a, b = [], []
    for (k, w), r in sorted(EXACTO.items()):
        corte = w * (k - w)
        u = math.log(r) / corte
        v = math.log(r) / (k - w)
        a.append(u); b.append(v)
        print(f"{k:>3} {w:>3} {corte:>13} {r:>13.6f} {u:>15.4f} {v:>13.4f}")

    def disp(x):
        return (max(x) - min(x)) / abs(sum(x) / len(x))
    print(f"\n      dispersion de log r/(w(k-w)) : {disp(a)*100:>6.1f} %   <- el desacople")
    print(f"      dispersion de log r/(k-w)    : {disp(b)*100:>6.1f} %   <- la del repo")
    if disp(a) <= 0.15:
        print("\n      -> EL DESACOPLE INGENUO VALE: hay ruta de prueba directa por")
        print("         suma de caracteres sobre las aristas del corte.")
    else:
        print("\n      -> EL DESACOPLE NO ES INGENUO. La ventana de grados ACOPLA las")
        print("         aristas del corte, y ahi esta la dificultad real. No se fuerza:")
        print("         una prueba tiene que tratar el acople, no ignorarlo.")
        print("      ⚠ Y notese que la normalizacion del repo tampoco se estabiliza:")
        print("        ninguna de las dos es la ley correcta a estos k.")


if __name__ == "__main__":
    main()
