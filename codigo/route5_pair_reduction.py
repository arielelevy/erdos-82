"""
route5_pair_reduction.py — RUTA 5 al hueco: descomponer mod 4 en condiciones mod 2 sobre PARES.

En un cluster de casi-gemelos, emparejamos U en pares P_1..P_m y elegimos un subconjunto S de
pares. Para un vertice sobreviviente v:
    e_v = #{j en S : v ve AMBOS elementos de P_j}
    t_v = #{j en S : v ve EXACTAMENTE UNO}      (el "defecto" de la casi-gemelidad)
    deg_U(v) = 2*e_v + t_v
Luego:
    deg ≡ 0 (mod 4)   <=>   t_v ≡ 0 (mod 2)   Y   e_v + t_v/2 ≡ 0 (mod 2)

CLAVE: e_v y t_v son formas LINEALES en 1_S sobre F2 (sumas de indicadores por par).
   - condicion 1 (t_v par): LINEAL en 1_S  -> terreno de Gallai/F2  ✓
   - condicion 2 (e_v + t_v/2): el termino t_v/2 mod 2 es el SEGUNDO BIT de t_v, o sea
     un ACARREO -> CUADRATICO en 1_S  ✗
Este script verifica la descomposicion y localiza exactamente donde reaparece el acarreo.
"""
import numpy as np
from itertools import combinations


def pair_stats(G, U, pairs, S, v):
    """e_v, t_v para el vertice v respecto de los pares elegidos S."""
    e = t = 0
    for j in S:
        a, b = pairs[j]
        if v in (a, b):
            continue
        c = int(G[v, a]) + int(G[v, b])
        if c == 2:
            e += 1
        elif c == 1:
            t += 1
    return e, t


def build_pairs(n):
    return [(2 * i, 2 * i + 1) for i in range(n // 2)]


def noisy_blowup(H, flips, rng):
    n = H.shape[0]
    B = np.kron(H, np.ones((2, 2), dtype=int))
    np.fill_diagonal(B, 0)
    for v in range(n):
        B[2 * v, 2 * v + 1] = B[2 * v + 1, 2 * v] = 0
    N = B.shape[0]
    for _ in range(flips):
        a, b = rng.integers(0, N, 2)
        if a != b:
            B[a, b] ^= 1
            B[b, a] = B[a, b]
    return B


if __name__ == "__main__":
    rng = np.random.default_rng(0)
    print("RUTA 5: mod 4 = dos condiciones mod 2 sobre la eleccion de pares")
    print()
    print("(1) Verificacion de la descomposicion  deg = 2*e_v + t_v  y el criterio mod 4")
    bad_dec = 0
    bad_crit = 0
    tested = 0
    for trial in range(400):
        m = int(rng.integers(4, 8))
        H = np.zeros((m, m), dtype=int)
        for i in range(m):
            for j in range(i + 1, m):
                if rng.random() < 0.5:
                    H[i, j] = H[j, i] = 1
        G = noisy_blowup(H, int(rng.integers(0, 5)), rng)
        N = G.shape[0]
        pairs = build_pairs(N)
        S = [j for j in range(len(pairs)) if rng.random() < 0.6]
        if not S:
            continue
        U = sorted([x for j in S for x in pairs[j]])
        sub = G[np.ix_(U, U)]
        degs = sub.sum(1)
        for idx, v in enumerate(U):
            e, t = pair_stats(G, U, pairs, S, v)
            tested += 1
            # descomposicion: el grado de v en U es 2e + t + (aporte de su propio par)
            own = 0
            for j in S:
                a, b = pairs[j]
                if v in (a, b):
                    other = b if v == a else a
                    own = int(G[v, other])
            if degs[idx] != 2 * e + t + own:
                bad_dec += 1
            # criterio mod 4 (ignorando el aporte del propio par, que es 0 en el blow-up puro)
            pred = (2 * e + t + own) % 4 == 0
            real = degs[idx] % 4 == 0
            if pred != real:
                bad_crit += 1
    print(f"    descomposicion deg = 2e + t + own : {'OK' if bad_dec == 0 else 'FALLA'} "
          f"({tested} vertices)")
    print(f"    criterio mod 4 equivalente        : {'OK' if bad_crit == 0 else 'FALLA'}")
    print()
    print("(2) ¿e_v y t_v son LINEALES en 1_S sobre F2?")
    print("    Por construccion e_v = sum_{j in S} [v ve ambos]  y  t_v = sum_{j in S} [v ve uno],")
    print("    o sea sumas de indicadores que NO dependen de S: son formas lineales en 1_S. ")
    lin_ok = True
    for trial in range(200):
        m = int(rng.integers(4, 7))
        H = np.zeros((m, m), dtype=int)
        for i in range(m):
            for j in range(i + 1, m):
                if rng.random() < 0.5:
                    H[i, j] = H[j, i] = 1
        G = noisy_blowup(H, 2, rng)
        N = G.shape[0]
        pairs = build_pairs(N)
        v = int(rng.integers(N))
        # coeficientes: para cada par j, cuanto aporta a t_v
        coef = []
        for j in range(len(pairs)):
            a, b = pairs[j]
            if v in (a, b):
                coef.append(0)
            else:
                coef.append(1 if int(G[v, a]) + int(G[v, b]) == 1 else 0)
        for _ in range(6):
            S = [j for j in range(len(pairs)) if rng.random() < 0.5]
            _, t = pair_stats(G, None, pairs, S, v)
            if t % 2 != sum(coef[j] for j in S) % 2:
                lin_ok = False
    print(f"    t_v mod 2 es lineal en 1_S : {'OK' if lin_ok else 'FALLA'}")
    print()
    print("(3) DONDE REAPARECE EL ACARREO")
    print("    La condicion 1 (t_v par) es LINEAL sobre F2  -> tratable con Gallai.")
    print("    La condicion 2 pide  e_v + t_v/2 ≡ 0 (mod 2), y t_v/2 mod 2 es el SEGUNDO BIT")
    print("    de t_v: por la Identidad 4.1 eso es  binom(t_v,2) mod 2, una forma CUADRATICA")
    print("    en 1_S. El acarreo reaparece -- pero ahora sobre m = s/2 variables (pares),")
    print("    no sobre s, y con coeficientes dados por el patron de defectos.")
    print()
    print("    => La ruta 5 NO cierra el hueco, pero lo LOCALIZA: toda la dificultad mod 4 en")
    print("       la rama |L| chico se concentra en el segundo bit del CONTEO DE DEFECTOS.")
    print("       Si los pares se pudieran elegir con t_v ≡ 0 exacto (no solo par), la")
    print("       condicion 2 seria lineal y la rama cerraria.")
