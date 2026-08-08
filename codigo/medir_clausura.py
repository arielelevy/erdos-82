"""Perfil de riqueza/pobreza para la clausura del steering (RAM).

Contexto (TRAZA_v2 §3): la clausura falla por factor ~3 con conteo puro (Lema D).
La salida propuesta es una dicotomia por POBREZA: si a es pobre (pocos testigos
cercanos en umbral x*), entonces su conjunto lejano W vive en una bola de Hamming
de radio (1-x*)m alrededor de z_a = complemento de la fila de a, y para x* > 2/3
TODOS los pares dentro de W son cercanos (desigualdad triangular). La pregunta
empirica es si la pobreza OCURRE en minimizadores reales, y si ocurre, si los
desacuerdos se concentran dentro de W (modulo aproximado) o se reparten.

CRITERIO FIJADO ANTES DE MEDIR (2026-08-08):
  C1  para todo grafo y todo vertice: gamma(a) >= 1/2 en x* = 0.75
      => la obstruccion de clausura NO ocurre en minimizadores reales a escala
         computable: es un fenomeno adversarial/asintotico, y la dicotomia
         teorica es la que debe cubrirlo.
  C2  fraccion media de pares lejanos (x >= 0.75) < 0.05.
  Si aparece un vertice pobre (gamma < 1/2): diagnostico de conglomerado:
      kappa = concentracion de desacuerdos dentro de W (kappa ~ |W|/m => spread,
      la rama del steering restringido corre; kappa >> |W|/m => modulo aprox.).

Grafos: los certificados de resultados_funsearch/transicion_heterogeneidad.json
(regeneracion --seed 82, con grafo_hex: bit k = par k-esimo i<j row-major).
"""
import json
import sys

X_STAR = 0.75          # umbral de cercania: x_f para c = 1/2 (el caso (RAM))
GAMMA_POBRE = 0.5      # C1: vertice pobre si gamma(a) < 1/2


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


def perfil(adj, m):
    """Distancias D(a,c) = |N(a) delta N(c)| = popcount(xor de filas)."""
    D = [[0] * m for _ in range(m)]
    for a in range(m):
        for c in range(a + 1, m):
            d = (adj[a] ^ adj[c]).bit_count()
            D[a][c] = D[c][a] = d
    umbral = X_STAR * m
    gamma = [sum(1 for c in range(m) if c != a and D[a][c] < umbral) / (m - 1)
             for a in range(m)]
    pares = [(a, c) for a in range(m) for c in range(a + 1, m)]
    xs = [D[a][c] / m for a, c in pares]
    return D, gamma, xs


def diagnostico_conglomerado(adj, m, D, a):
    """Para un vertice pobre a: W = conjunto lejano, errores contra z_a."""
    umbral = X_STAR * m
    W = [c for c in range(m) if c != a and D[a][c] >= umbral]
    z = ~adj[a] & ((1 << m) - 1)          # complemento de la fila de a
    mascara_W = 0
    for c in W:
        mascara_W |= 1 << c
    tot_err, err_en_W = 0, 0
    x_res_max = 0.0
    for u in W:
        e = adj[u] ^ z
        tot_err += e.bit_count()
        err_en_W += (e & mascara_W).bit_count()
    for i, u in enumerate(W):
        for v in W[i + 1:]:
            dr = ((adj[u] ^ adj[v]) & mascara_W).bit_count()
            x_res_max = max(x_res_max, dr / len(W))
    kappa = (err_en_W / tot_err) if tot_err else 0.0
    return len(W), kappa, len(W) / m, x_res_max


def main():
    ruta = sys.argv[1] if len(sys.argv) > 1 else \
        "resultados_funsearch/transicion_heterogeneidad.json"
    datos = [r for r in json.load(open(ruta)) if r["certificado"]]
    print(f"{len(datos)} grafos certificados de {ruta}")
    print(f"x* = {X_STAR}, pobre si gamma < {GAMMA_POBRE}\n")
    print(f"{'m':>4} {'h':>5} {'s':>2} {'F':>3} {'x_med':>6} {'x_max':>6} "
          f"{'g_min':>6} {'pobres':>6} {'lejos%':>7}")
    peor_gmin, viol_c1, frac_lejos_acum = 1.0, 0, []
    pobres_detalle = []
    for r in datos:
        m = r["m"]
        adj = decodificar(r["grafo_hex"], m)
        D, gamma, xs = perfil(adj, m)
        g_min = min(gamma)
        pobres = [a for a in range(m) if gamma[a] < GAMMA_POBRE]
        frac_lejos = sum(1 for x in xs if x >= X_STAR) / len(xs)
        frac_lejos_acum.append(frac_lejos)
        peor_gmin = min(peor_gmin, g_min)
        if pobres:
            viol_c1 += 1
            for a in pobres:
                pobres_detalle.append((r, a, adj, D))
        print(f"{m:4} {r['h']:5.2f} {r['muestra']:2} {r['F']:3} "
              f"{sum(xs)/len(xs):6.3f} {max(xs):6.3f} {g_min:6.3f} "
              f"{len(pobres):6} {100*frac_lejos:6.2f}%")
    print(f"\nC1 (gamma >= {GAMMA_POBRE} siempre): "
          f"{'CUMPLE' if viol_c1 == 0 else f'FALLA en {viol_c1} grafos'}"
          f"   [gamma_min global = {peor_gmin:.3f}]")
    fl = sum(frac_lejos_acum) / len(frac_lejos_acum)
    print(f"C2 (pares lejanos < 5%): {'CUMPLE' if fl < 0.05 else 'FALLA'}"
          f"   [media = {100*fl:.2f}%]")
    if pobres_detalle:
        print("\ndiagnostico de conglomerados (vertices pobres):")
        print(f"{'m':>4} {'h':>5} {'a':>3} {'|W|':>4} {'|W|/m':>6} "
              f"{'kappa':>6} {'x_res_max':>9}")
        for r, a, adj, D in pobres_detalle:
            w, kappa, frac, xrm = diagnostico_conglomerado(adj, r["m"], D, a)
            print(f"{r['m']:4} {r['h']:5.2f} {a:3} {w:4} {frac:6.3f} "
                  f"{kappa:6.3f} {xrm:9.3f}")


if __name__ == "__main__":
    main()
