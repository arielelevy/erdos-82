# CERTIFICACION EXACTA de hom(G) = max(omega, alpha) por CP-SAT.
#
# El greedy es COTA INFERIOR y ya fallo dos veces hoy (dio 9 donde habia un independiente
# de 16; y el adversario lo explotaba para violar la restriccion C-Ramsey sin que se note).
# Todo grafo que salga del recocido tiene que pasar por aca antes de que su Q se lea.
#
# ⚠ Direccion del solver (regla del repo): para MAXIMIZAR omega/alpha un testigo alcanza,
#   asi que un timeout entrega una COTA INFERIOR valida — que es justo la direccion que
#   necesitamos para REFUTAR "hom <= umbral". Si el solver no prueba optimalidad, el hom
#   reportado sigue siendo un piso legitimo, y se marca como tal.
#
# ⚠ Y se verifica A MANO que el conjunto devuelto es clique / independiente.

import sys, json
from ortools.sat.python import cp_model


def leer(path):
    with open(path) as f:
        lineas = [l.strip() for l in f if l.strip()]
    m = int(lineas[0])
    A = [[c == "1" for c in lineas[1 + i]] for i in range(m)]
    assert all(len(r) == m for r in A), "matriz no cuadrada"
    for i in range(m):
        assert not A[i][i], f"diagonal no nula en {i}"
        for j in range(m):
            assert A[i][j] == A[j][i], f"no simetrica en {i},{j}"
    return m, A


def maximo(A, m, clique, limite_s):
    mod = cp_model.CpModel()
    x = [mod.NewBoolVar(f"x{i}") for i in range(m)]
    for i in range(m):
        for j in range(i + 1, m):
            if A[i][j] != clique:          # par prohibido
                mod.Add(x[i] + x[j] <= 1)
    mod.Maximize(sum(x))
    sol = cp_model.CpSolver()
    sol.parameters.max_time_in_seconds = limite_s
    sol.parameters.num_search_workers = 8
    est = sol.Solve(mod)
    if est not in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        return 0, [], "SIN_SOLUCION"
    S = [i for i in range(m) if sol.Value(x[i])]
    # ★ verificacion A MANO de la propiedad del conjunto
    for a in range(len(S)):
        for b in range(a + 1, len(S)):
            assert A[S[a]][S[b]] == clique, "el solver devolvio un conjunto INVALIDO"
    return len(S), S, ("OPTIMO" if est == cp_model.OPTIMAL else "PISO(timeout)")


def main():
    limite = float(sys.argv[1]) if len(sys.argv) > 1 else 120.0
    salida = {}
    for path in sys.argv[2:]:
        m, A = leer(path)
        w, Sw, ew = maximo(A, m, True, limite)
        a, Sa, ea = maximo(A, m, False, limite)
        umbral = 2.5 * (m.bit_length() - 1)      # 2,5 log2 m aprox
        import math
        umbral = 2.5 * math.log2(m)
        hom = max(w, a)
        exacto = ew == "OPTIMO" and ea == "OPTIMO"
        salida[path] = dict(m=m, omega=w, alpha=a, hom=hom, umbral=round(umbral, 2),
                            exacto=exacto, estado_w=ew, estado_a=ea,
                            dentro_de_la_clase=bool(hom <= umbral))
        print(f"{path}: m={m} omega={w}({ew}) alpha={a}({ea}) hom={hom} "
              f"umbral={umbral:.1f} -> "
              f"{'DENTRO de la clase' if hom <= umbral else 'VIOLA C-Ramsey'}"
              f"{'' if exacto else '  [no probo optimalidad: hom es un PISO]'}", flush=True)
    with open("certificacion_hom.json", "w") as f:
        json.dump(salida, f, indent=1)
    print("\nescrito certificacion_hom.json")


if __name__ == "__main__":
    main()
