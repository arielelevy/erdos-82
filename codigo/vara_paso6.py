"""PASO 6 de la cadena de la vara: acotar E[(-1)^{|J0 ∩ S|}] con VENTANAS POR VERTICE.

EL OBJETO, fijado exacto. Condicionado a (a,b,q,pa,pb), la restriccion sum t_i + pa + pb =
q+1 FIJA |S| = s = k - q - 1 + pa + pb. Con c_i := q - a_i - b_i, el ensemble es: grados
d_i = c_i + 1_{i in S} sobre los s-subconjuntos S, con peso N(d) = #grafos con esos grados.

    E[(-1)^{|J0∩S|}] = sum_{|S|=s} (-1)^{|J0∩S|} N(c+1_S) / sum_{|S|=s} N(c+1_S)

Si N fuera CONSTANTE en S esto es EXACTAMENTE el Krawtchouk K_s(w)/C(k,s), que ya sabemos
que cumple la vara con tasa -> 1/2. Toda la dificultad esta en como varia N con S.

LA HIPOTESIS ESTRUCTURAL A TESTEAR (H6). De la expansion
    sum_i (d_i - dbar)^2 = sum c_i^2 + 2 sum_{i in S} c_i + s - const
la dependencia en S entra SOLO por sum_{i in S} c_i, que es LINEAL en el indicador de S.
Si la enumeracion de McKay-Wormald N(d) ~ A exp(-theta sum_i (d_i-dbar)^2 / 2 + ...) vale,
entonces
    N(c + 1_S)  ~  A' exp(-theta' * sum_{i in S} c_i)          <- MEDIDA PRODUCTO (tilt)
y S es un s-subconjunto con PESOS w_i = exp(-theta' c_i): una hipergeometrica no central.
Entonces, por funcion generatriz,
    E[(-1)^{|J0∩S|}] = [z^s] prod_{i in J0}(1 - w_i z) prod_{i notin J0}(1 + w_i z)
                       -------------------------------------------------------------
                                    [z^s] prod_i (1 + w_i z)
que da decaimiento  ~ prod_{i in J0} (1 - w_i r*)/(1 + w_i r*)  =  rho^w  con rho < 1.

CRITERIOS FIJADOS ANTES DE MIRAR
 (H6-1) VERDAD, exhaustivo: N(c + 1_S) calculado por enumeracion completa de grafos.
 (H6-2) EL DISCRIMINANTE, que es la hipotesis estructural: ¿N(c+1_S) depende de S SOLO a
        traves de sum_{i in S} c_i? Se agrupa por ese valor y se mide la dispersion relativa
        DENTRO de cada grupo.
          dispersion maxima <= 5 %   -> (H6) VALE: hay medida producto y el argumento cierra
          dispersion grande          -> (H6) FALLA: N depende de mas que la suma, y el
                                        argumento de tilt NO es valido tal cual
 (H6-3) CONTROL: con c_i TODOS IGUALES la dispersion tiene que ser 0 exacto (es el caso
        uniforme, donde N depende solo de |S| por simetria). Si no da 0, hay bug.
 (H6-4) y se compara el E exacto contra la prediccion de medida producto ajustando theta'
        por minimos cuadrados, para ver si la forma cerrada reproduce el numero.
"""

import itertools
from math import comb


def N_grados(k, d):
    """#grafos etiquetados en k vertices con secuencia de grados EXACTA d."""
    pares = list(itertools.combinations(range(k), 2))
    n = 0
    for E in range(1 << len(pares)):
        deg = [0] * k
        for b, (i, j) in enumerate(pares):
            if E >> b & 1:
                deg[i] += 1; deg[j] += 1
        if deg == list(d):
            n += 1
    return n


def analizar(k, c, s, w, verbose=True):
    """Devuelve (E exacto, dispersion max por grupo, #grupos)."""
    grupos = {}
    num = 0.0; den = 0.0
    for S in itertools.combinations(range(k), s):
        d = [c[i] + (1 if i in S else 0) for i in range(k)]
        if sum(d) % 2 or any(x < 0 or x > k - 1 for x in d):
            continue
        N = N_grados(k, d)
        if N == 0:
            continue
        sc = sum(c[i] for i in S)
        grupos.setdefault(sc, []).append(N)
        inter = len([i for i in S if i < w])
        num += ((-1.0) ** inter) * N
        den += N
    disp = 0.0
    for sc, L in grupos.items():
        if len(L) > 1 and max(L) > 0:
            disp = max(disp, (max(L) - min(L)) / max(L))
    E = num / den if den else float("nan")
    return E, disp, len(grupos), den


def main():
    print("PASO 6: ¿N(c + 1_S) depende de S SOLO por sum_{i in S} c_i?\n")
    print(f"{'k':>3} {'c':>16} {'s':>3} {'w':>3} {'#grupos':>8} {'disp max':>9} "
          f"{'E exacto':>10} {'Kraw unif':>10}")
    casos = [
        # (H6-3) CONTROL: c uniforme -> dispersion debe ser 0 EXACTO
        (6, (2, 2, 2, 2, 2, 2), 2, 2),
        (6, (3, 3, 3, 3, 3, 3), 2, 2),
        # c DESPAREJO: el caso que importa
        (6, (2, 2, 2, 3, 3, 3), 2, 2),
        (6, (1, 2, 2, 3, 3, 3), 2, 2),
        (6, (1, 1, 2, 2, 3, 3), 3, 2),
        (7, (2, 2, 3, 3, 3, 4, 4), 3, 2),
        (7, (1, 2, 2, 3, 3, 4, 4), 3, 2),
    ]
    ctrl_ok = True; peor = 0.0
    for (k, c, s, w) in casos:
        E, disp, ng, den = analizar(k, c, s, w)
        kr = sum((-1) ** j * comb(w, j) * comb(k - w, s - j)
                 for j in range(s + 1)) / comb(k, s)
        unif = len(set(c)) == 1
        if unif and disp > 1e-12:
            ctrl_ok = False
        if not unif:
            peor = max(peor, disp)
        print(f"{k:>3} {str(c):>16} {s:>3} {w:>3} {ng:>8} {disp:>9.4f} "
              f"{E:>10.6f} {kr:>10.6f}" + ("   <- CONTROL" if unif else ""))

    print()
    print(f"(H6-3) control con c uniforme, dispersion 0 exacta: {ctrl_ok}")
    print(f"(H6-2) dispersion MAXIMA dentro de grupo, c desparejo: {peor*100:.2f} %")
    if peor <= 0.05:
        print("       -> (H6) VALE a estos k: N depende de S esencialmente solo por")
        print("          sum_{i in S} c_i ⟹ hay MEDIDA PRODUCTO, y el argumento de tilt")
        print("          + funcion generatriz cierra el paso 6.")
    else:
        print("       -> ⚠ (H6) NO VALE tal cual: N depende de MAS que sum_{i in S} c_i.")
        print("          El argumento de tilt necesita el termino siguiente, o una cota")
        print("          que absorba la variacion dentro del grupo. NO se fuerza.")


if __name__ == "__main__":
    main()
