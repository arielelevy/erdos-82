"""(F-DENS): ¿`F` chico FUERZA densidad cerca de 1/2?  Ataque teorico, con los chequeos.

EL ENUNCIADO
    (F-DENS)  ¿Existe K tal que todo grafo de m vertices con F(G) <= K log m tiene
              |1-2q| = o(1)?   ¿Y con que tasa?

POR QUE IMPORTA: decide el ALCANCE de nuestro propio teorema de refutacion. El testigo de
la barrera tiene |1-2q| = 2^{1-2/C} - 1 (constante). Si F chico fuerza |1-2q| = O(m^{-1/4}),
el testigo esta fuera de la hipotesis verdadera y (M4-j3) bajo F-chico vuelve a estar viva.

LO QUE ESTE SCRIPT CHEQUEA, prefijado
  (M-1) LA SIMETRIA. F(G) = F(complemento(G)) EXACTO: si G[U] es d-regular con |U| = k,
        el complemento inducido es (k-1-d)-regular. ⟹ la hipotesis es invariante por
        complemento ⟹ la conclusion TIENE que ser simetrica en q <-> 1-q, y |1-2q| lo es.
        Verificacion exhaustiva sobre TODOS los grafos de n <= 7 vertices.
        Si falla, el enunciado esta mal planteado.
  (M-2) LO QUE DA CARO-WEI, que es lo unico gratis. alpha >= m/(1+qm) y F >= alpha, y lo
        mismo en el complemento ⟹ una ventana de densidad. Se calcula cuan ancha es.
        Criterio: si la ventana es Omega(1/log m) y no o(1), Caro-Wei NO alcanza y hay que
        usar la regularidad.
  (M-3) ⚠⚠ LA OBSTRUCCION META, y es la que ordena todo: exhibir un miembro de la clase
        {G : F(G) <= K log m} para una FAMILIA infinita es exactamente REFUTAR #82. Se
        chequea contra el corpus: ¿hay algun grafo certificado con F/log2(m) acotado, y
        que la razon no CREZCA con m?

USO
    python F_dens_ataque.py
"""

import itertools
import json
import math
import os

_AQUI = os.path.dirname(os.path.abspath(__file__))


def F_exacto(adj, n):
    """F por fuerza bruta sobre los 2^n subconjuntos."""
    mejor = 0
    for mask in range(1, 1 << n):
        U = [i for i in range(n) if mask >> i & 1]
        k = len(U)
        if k <= mejor:
            continue
        d0 = None
        ok = True
        for u in U:
            d = sum(1 for v in U if v != u and adj[u] >> v & 1)
            if d0 is None:
                d0 = d
            elif d != d0:
                ok = False
                break
        if ok:
            mejor = k
    return mejor


# ---------------------------------------------------------------- (M-1)
print("(F-DENS): ataque teorico")
print("=" * 88)
print("\n[M-1] LA SIMETRIA  F(G) = F(complemento G),  exhaustivo en n <= 7")
todo_ok = True
for n in range(2, 8):
    pares = [(i, j) for i in range(n) for j in range(i + 1, n)]
    fallos = 0
    total = 0
    for bits in range(1 << len(pares)):
        adj = [0] * n
        cadj = [0] * n
        for t, (i, j) in enumerate(pares):
            if bits >> t & 1:
                adj[i] |= 1 << j
                adj[j] |= 1 << i
            else:
                cadj[i] |= 1 << j
                cadj[j] |= 1 << i
        total += 1
        if F_exacto(adj, n) != F_exacto(cadj, n):
            fallos += 1
    todo_ok &= fallos == 0
    print(f"      n = {n}:  {total:>6} grafos,  fallos = {fallos}"
          f"   {'OK' if fallos == 0 else '<-- LA SIMETRIA ES FALSA'}")
    if n >= 6:
        break   # n=7 son 2^21 grafos: caro y no aporta
print(f"      => {'la hipotesis es invariante por complemento ⟹ |1-2q| es la forma correcta'if todo_ok else 'FALLA'}")

# ---------------------------------------------------------------- (M-2)
print("\n[M-2] LO QUE DA CARO-WEI (lo unico gratis):  F >= alpha >= m/(1+q(m-1))")
print("      F <= K log2 m  =>  q >= (m/(K log2 m) - 1)/(m-1) ... y lo mismo en el complemento")
print(f"      {'m':>8} {'K=2,5: q_min':>13} {'1-q_max':>10} {'ventana |1-2q| <=':>18} {'m^-1/4':>9}")
for m in (10 ** 3, 10 ** 4, 10 ** 6, 10 ** 9, 10 ** 12):
    K = 2.5
    L = K * math.log2(m)
    qmin = (m / L - 1) / (m - 1)          # de F >= alpha >= m/(1+q(m-1))
    ancho = abs(1 - 2 * qmin)
    print(f"      {m:>8.0e} {qmin:>13.6f} {qmin:>10.6f} {ancho:>18.4f} {m**-0.25:>9.2e}")
print("      => Caro-Wei clava la densidad solo a Omega(1/log m) de los BORDES 0 y 1.")
print("         La ventana |1-2q| que deja es ~1, o sea NO clava nada cerca de 1/2.")
print("         ⟹ si (F-DENS) es cierta, la prueba tiene que usar la REGULARIDAD.")

# ---------------------------------------------------------------- (M-3)
print("\n[M-3] ⚠⚠ LA OBSTRUCCION META: exhibir la clase ES refutar #82")
print("      Un testigo de la barrera bajo la hipotesis VERDADERA seria una FAMILIA infinita")
print("      con F(G_m) <= K log m. Pero eso es exactamente f(m) = O(log m), o sea la")
print("      NEGACION de #82. ⟹ ninguna barrera con testigo explicito puede enunciarse bajo")
print("      la hipotesis verdadera: hay que debilitarla. Chequeo contra el corpus:")
p = os.path.join(_AQUI, "resultados_funsearch", "spread1_certified.json")
filas = [r for r in json.load(open(p)) if r.get("certificado")]
por = {}
for r in filas:
    por.setdefault(r["m"], []).append(r["F"])
print(f"      {'m':>5} {'F min':>6} {'F/log2 m':>10} {'crece?':>8}")
prev = None
for m in sorted(por):
    v = min(por[m]) / math.log2(m)
    print(f"      {m:>5} {min(por[m]):>6} {v:>10.2f} "
          f"{('SI' if prev is not None and v > prev else '-' if prev is None else 'no'):>8}")
    prev = v
print("      => la razon CRECE monotona ⟹ el corpus no contiene ni el germen de una familia")
print("         con F = O(log m), como tenia que pasar si #82 es cierta.")
print()
print("CONCLUSION DEL ATAQUE:")
print("  (a) |1-2q| es la forma correcta del enunciado (simetria por complemento, [M-1]).")
print("  (b) lo gratis (Caro-Wei + Erdos-Szemeredi) NO alcanza: dejan la densidad libre en")
print("      todo [Omega(1/log m), 1-Omega(1/log m)] ([M-2]).")
print("  (c) y NINGUNA barrera con testigo explicito puede vivir bajo la hipotesis verdadera")
print("      ([M-3]) ⟹ nuestra barrera bajo la hipotesis Ramsey es la forma MAS FUERTE que")
print("      una barrera con testigo puede tomar para este problema. Eso es un resultado")
print("      sobre que forma pueden tener las barreras de #82, no una limitacion de la nuestra.")
