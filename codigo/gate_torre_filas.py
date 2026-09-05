"""Gate adversarial de documentos/torre_filas_2026-09-04.md.

Instrumento INDEPENDIENTE: no importa torre_filas.py ni el DP de Julia.
Reconstruye desde cero (a) los arboles de la torre y de la cadena M,
(b) los coeficientes por fuerza bruta sobre mascaras, (c) el balance de
columnas / bajos / anclas / paridad de grados, (d) el predicado literal de
compatibilidad para los bordes P4 y Q3, y (e) lee los logs del DP para medir
el residuo respecto del termino principal reclamado.

Uso:  python gate_torre_filas.py
"""
from __future__ import annotations

from fractions import Fraction
from itertools import product
import json
import math
from pathlib import Path
import re
import sys

RAIZ = Path(__file__).resolve().parent
LOGS = RAIZ / "resultados_funsearch" / "iteracion_mw"

fallas: list[str] = []
notas: list[str] = []


def check(cond, msg):
    if not cond:
        fallas.append(msg)
        print("  FALLA: " + msg)
    return cond


# ---------------------------------------------------------------------------
# 1. Arboles: construccion explicita (padre por vertice), no reutiliza codigo ajeno
# ---------------------------------------------------------------------------

def arbol_torre(d):
    """Arbol de v_d: raiz + 2 subarboles de v_{d-1}.  2^d-1 vertices."""
    if d == 0:
        return [], []          # (padres, hojas)  arbol vacio
    padres = [-1]              # vertice 0 = raiz
    def crecer(raiz_idx, prof):
        if prof == 0:
            return [raiz_idx]
        hojas = []
        for _ in range(2):
            nuevo = len(padres)
            padres.append(raiz_idx)
            hojas.extend(crecer(nuevo, prof - 1))
        return hojas
    hojas = crecer(0, d - 1)
    return padres, hojas


def arbol_a_de_v(d):
    """Arbol de a_{v_d}: un vertice nuevo y encima el arbol de v_d.  2^d vertices."""
    padres = [-1]
    sub, hojas_sub = arbol_torre(d)
    desp = 1
    for i, p in enumerate(sub):
        padres.append(0 if p == -1 else p + desp)
    hojas = [h + desp for h in hojas_sub] if sub else [0]
    return padres, hojas


def arbol_cadena_b(d):
    """b_{M}: un vertice compartido y dos colas de d vertices.  2d+1 vertices."""
    padres = [-1]
    hojas = []
    for _ in range(2):
        ant = 0
        for _j in range(d):
            padres.append(ant)
            ant = len(padres) - 1
        hojas.append(ant)
    return padres, hojas


def arbol_cadena_a(d):
    """cola de d vertices (analogo de arbol_torre(d): camino de largo d)."""
    if d == 0:
        return [], []
    padres = [-1]
    for _j in range(d - 1):
        padres.append(len(padres) - 1)
    return padres, [len(padres) - 1]


def caminos(padres, hojas):
    out = []
    for h in hojas:
        c, v = [], h
        while v != -1:
            c.append(v)
            v = padres[v]
        out.append(tuple(reversed(c)))
    return out


def tipos_fila(padres, hojas):
    """Devuelve {j: [mascaras]} por fuerza bruta sobre TODAS las mascaras."""
    cams = caminos(padres, hojas)
    largo = len(cams[0])
    for c in cams:
        assert len(c) == largo, "caminos de largos distintos"
    nbits = len(padres)
    tabla: dict[int, list[int]] = {}
    for mask in range(1 << nbits):
        sumas = [sum((mask >> v) & 1 for v in c) for c in cams]
        # j valido sii toda suma esta en {j-1, j}
        lo, hi = min(sumas), max(sumas)
        if hi - lo > 1:
            continue
        for j in range(hi, lo + 2):     # j = hi (todas altas o mixtas) o j = lo+1
            if all(s in (j - 1, j) for s in sumas):
                tabla.setdefault(j, []).append(mask)
    return tabla, cams, nbits


def g_recurrencia(d):
    fila = [1, 1]
    for _ in range(d):
        sq = [0] + [v * v for v in fila] + [0]
        fila = [a + b for a, b in zip(sq, sq[1:])]
    return fila


print("=" * 78)
print("1. COEFICIENTES g_d  (fuerza bruta sobre mascaras, arbol construido aparte)")
print("=" * 78)
tabla_g = {}
for d in range(5):
    padres, hojas = arbol_torre(d)
    if d == 0:
        bruto = {0: [0], 1: [0]}
        cams, nbits = [()], 0
    else:
        bruto, cams, nbits = tipos_fila(padres, hojas)
    conteo = [len(bruto.get(j, [])) for j in range(d + 2)]
    rec = g_recurrencia(d)
    extra = {j: len(v) for j, v in bruto.items() if j >= d + 2 or j < 0}
    ok = check(conteo == rec and not extra,
               f"g_{d}: fuerza bruta {conteo} != recurrencia {rec} (extra {extra})")
    print(f"  d={d}  vertices={len(padres)}  hojas={len(hojas) if d else 1}  "
          f"largo_camino={len(cams[0]) if d else 0}  g={conteo}  {'OK' if ok else 'FALLA'}")
    tabla_g[d] = rec

print()
print("  B_d y X_d (Fraction exacto):")
for d in range(5):
    g = tabla_g[d]
    B = Fraction((d + 3) * sum(v * v for v in g), sum(g) ** 2)
    X = (1 + math.log2(B.numerator) - math.log2(B.denominator)) / 2
    print(f"    d={d}  B={B}  = {float(B):.6f}  X={X:.9f}  1/(2X)={1/(2*X):.9f}")
    tabla_g[('B', d)] = B

# ---------------------------------------------------------------------------
# 2. Cadena M
# ---------------------------------------------------------------------------
print()
print("=" * 78)
print("2. CADENA M: h_d(j) = C(d+1,j) por fuerza bruta, y B_d^M")
print("=" * 78)
for d in range(9):
    padres, hojas = arbol_cadena_a(d)
    if d == 0:
        bruto = {0: [0], 1: [0]}
        cams, nbits = [()], 0
    else:
        bruto, cams, nbits = tipos_fila(padres, hojas)
    conteo = [len(bruto.get(j, [])) for j in range(d + 2)]
    teo = [math.comb(d + 1, j) for j in range(d + 2)]
    ok = check(conteo == teo, f"h_{d}: {conteo} != {teo}")
    if d in (0, 3, 7, 8):
        print(f"  d={d}  cola de {len(padres)} vertices  h={conteo}  {'OK' if ok else 'FALLA'}")
for d in (7,):
    h = [math.comb(d + 1, j) for j in range(d + 2)]
    BM = Fraction((d + 3) * math.comb(2 * d + 2, d + 1), 4 ** (d + 1))
    BM2 = Fraction((d + 3) * sum(v * v for v in h), sum(h) ** 2)
    check(BM == BM2, "B^M_7 discrepa entre las dos formas")
    X = (1 + math.log2(BM.numerator) - math.log2(BM.denominator)) / 2
    print(f"  d={d}  B^M={BM} = {float(BM):.9f}  X_7={X:.9f}  1/(2X)={1/(2*X):.9f}")

# ---------------------------------------------------------------------------
# 3. Los tres conteos y el balance por involucion
# ---------------------------------------------------------------------------
print()
print("=" * 78)
print("3. BALANCE: involucion, columnas, bajos por hoja, paridad de sum(deg)")
print("=" * 78)


def verificar_balance(nombre, padres, hojas, jmax_deficit):
    """jmax_deficit = largo del camino + 1 (los j posibles son 0..jmax_deficit)."""
    bruto, cams, nbits = tipos_fila(padres, hojas)
    tipos = [(j, m) for j, ms in bruto.items() for m in ms]
    total = len(tipos)
    conj = set(tipos)
    largo = len(cams[0])
    # (i) involucion j -> largo+1-j, mascara -> complemento
    full = (1 << nbits) - 1
    inv_ok = all(((largo + 1 - j), full ^ m) in conj for j, m in tipos)
    check(inv_ok, f"{nombre}: la involucion no preserva el conjunto de tipos")
    check(all((largo + 1 - j, full ^ m) != (j, m) for j, m in tipos),
          f"{nombre}: la involucion tiene puntos fijos")
    # (ii) columnas
    cols = [sum((m >> b) & 1 for _j, m in tipos) for b in range(nbits)]
    check(all(2 * c == total for c in cols),
          f"{nombre}: columnas desbalanceadas {set(cols)} vs {total/2}")
    # (iii) bajos por hoja: bajo sii suma del camino == j-1
    bajos = []
    for c in cams:
        nb = sum(1 for j, m in tipos if sum((m >> v) & 1 for v in c) == j - 1)
        bajos.append(nb)
    check(all(2 * b == total for b in bajos),
          f"{nombre}: bajos por hoja desbalanceados {set(bajos)} vs {total/2}")
    # (iv) deficit medio
    sj = sum(j for j, _m in tipos)
    check(2 * sj == (largo + 1) * total,
          f"{nombre}: deficit medio {sj/total} != {(largo+1)/2}")
    print(f"  {nombre}: {nbits} bits, {len(cams)} hojas, {total} tipos "
          f"({4*total} con anclas), j medio={sj/total}, columnas={set(cols)}, "
          f"bajos/hoja={set(bajos)}  -> {'OK' if not fallas else 'ver fallas'}")
    return total, nbits, largo


print("  TORRE (d=3):")
tot_a, nb_a, lg_a = verificar_balance("a_v3", *arbol_a_de_v(3), 5)
tot_b, nb_b, lg_b = verificar_balance("b_v3", *arbol_torre(4), 5)
check(tot_a == 208 and nb_a == 8, f"a_v3: {tot_a} tipos / {nb_a} bits (esperado 208/8)")
check(tot_b == 7708 and nb_b == 15, f"b_v3: {tot_b} tipos / {nb_b} bits (esperado 7708/15)")

print("  CADENA M (d=7):")
tot_am, nb_am, lg_am = verificar_balance("a_M7", *arbol_cadena_a(8), 9)
tot_bm, nb_bm, lg_bm = verificar_balance("b_M7", *arbol_cadena_b(7), 9)
check(tot_am == 512 and nb_am == 8, f"a_M7: {tot_am} tipos / {nb_am} bits (esperado 512/8)")
check(tot_bm == 25740 and nb_bm == 15, f"b_M7: {tot_bm} tipos / {nb_bm} bits (esperado 25740/15)")

# A_n: los tipos son solo (j, anclas); las mascaras de completacion se exhiben.
print("  A_n (completacion exhibida):")
for nombre, largo, masks in (
        ("A torre (4 vertices)", 4, {0: 0b0000, 1: 0b0001, 2: 0b0011,
                                     3: 0b1100, 4: 0b1110, 5: 0b1111}),
        ("A cadena (8 vertices)", 8, {j: (1 << j) - 1 for j in range(5)} |
         {9 - j: ((1 << 8) - 1) ^ ((1 << j) - 1) for j in range(5)})):
    js = sorted(masks)
    check(js == list(range(largo + 2)), f"{nombre}: deficits {js}")
    for j in js:
        s = bin(masks[j]).count("1")
        check(s in (j - 1, j), f"{nombre}: j={j} mascara suma {s} fuera de {{j-1,j}}")
    cols = [sum((masks[j] >> b) & 1 for j in js) for b in range(largo)]
    check(all(2 * c == len(js) for c in cols), f"{nombre}: columnas {cols}")
    bajos = sum(1 for j in js if bin(masks[j]).count("1") == j - 1)
    check(2 * bajos == len(js), f"{nombre}: bajos {bajos} de {len(js)}")
    sj = sum(js)
    check(2 * sj == (largo + 1) * len(js), f"{nombre}: deficit medio {sj/len(js)}")
    print(f"    {nombre}: {len(js)} deficits ({4*len(js)} con anclas), "
          f"j medio={sj/len(js)}, columnas={set(cols)}, bajos={bajos}")

# ---------------------------------------------------------------------------
# 4. Borde: predicado literal de compatibilidad
# ---------------------------------------------------------------------------
print()
print("=" * 78)
print("4. BORDE: compat_slice literal sobre el sufijo")
print("=" * 78)


def compat(aristas, abit, bbit, q, pa, pb):
    n = len(abit)
    deg = [sum(1 for e in aristas if u in e) for u in range(n)]
    D = [deg[u] + abit[u] + bbit[u] for u in range(n)]
    return (sum(abit) == q - pa and sum(bbit) == q - pb
            and all(v in (q, q + 1) for v in D)
            and D.count(q) == q + 1 - pa - pb), D


P4 = {(0, 1), (1, 2), (2, 3)}
ok4, D4 = compat(P4, [1, 0, 0, 0], [0] * 4, 1, 0, 1)
check(ok4, "borde P4 no cumple compat con (q,pa,pb)=(1,0,1)")
print(f"  P4 (0-1-2-3, a~0, b aislado): D={D4}  compat(1,0,1)={ok4}")

Q3 = {(u, v) for u in range(8) for v in range(u + 1, 8) if bin(u ^ v).count("1") == 1}
abit = [1, 1, 1, 0, 0, 0, 0, 0]
bbit = [0, 0, 0, 1, 1, 0, 0, 0]
ok8, D8 = compat(Q3, abit, bbit, 3, 0, 1)
check(ok8, "borde Q3 no cumple compat con (q,pa,pb)=(3,0,1)")
print(f"  Q3 (cubo, |N(a)|=3, |N(b)|=2 disjuntos): D={D8}  compat(3,0,1)={ok8}")

# el borde del arbol se asigna por PROFUNDIDAD: ancestro-descendiente adyacentes
# sii difieren en 1 nivel.  Verificar que cada camino induzca el borde.
for nombre, (padres, hojas), estruct in (
        ("torre a_v3", arbol_a_de_v(3), P4),
        ("torre b_v3", arbol_torre(4), P4)):
    prof = []
    for v in range(len(padres)):
        d, u = 0, v
        while padres[u] != -1:
            u = padres[u]
            d += 1
        prof.append(d)
    bien = True
    for c in caminos(padres, hojas):
        ar = {(min(prof[x], prof[y]), max(prof[x], prof[y]))
              for i, x in enumerate(c) for y in c[i + 1:]
              if abs(prof[x] - prof[y]) == 1}
        if ar != estruct:
            bien = False
    check(bien, f"{nombre}: el borde por profundidad no induce P4 en algun camino")
    print(f"  {nombre}: borde por profundidad induce P4 en las {len(hojas)} hojas: {bien}")

# ---------------------------------------------------------------------------
# 5. Divisibilidad y paridad de sum(deg)
# ---------------------------------------------------------------------------
print()
print("=" * 78)
print("5. DIVISIBILIDAD / PARIDAD")
print("=" * 78)
per_torre = math.lcm(24, 4 * 7708)
per_torre_2lados = math.lcm(24, 4 * 7708, 4 * 208)
per_cadena = math.lcm(40, 4 * 25740)
print(f"  torre : lcm(24, 30832) = {per_torre}   (nota: 92496)  "
      f"{'OK' if per_torre == 92496 else 'FALLA'}")
print(f"  torre 2 lados: lcm(24,30832,832) = {per_torre_2lados}  (nota: 4809792)  "
      f"{'OK' if per_torre_2lados == 4809792 else 'FALLA'}")
print(f"  cadena: lcm(40, 102960) = {per_cadena}   (nota: 102960)  "
      f"{'OK' if per_cadena == 102960 else 'FALLA'}")
check(per_torre == 92496, "periodo de la torre != 92496")
check(per_torre_2lados == 4809792, "periodo de dos lados != 4809792")
check(per_cadena == 102960, "periodo de la cadena != 102960")
for nombre, per in (("torre", per_torre), ("cadena", per_cadena)):
    n = per
    check(n % 4 == 0, f"{nombre}: 4 no divide {n}")
    check((n * (n - 3) // 2) % 2 == 0, f"{nombre}: sum(deg)=n(n-3)/2 impar en n={n}")
    print(f"  {nombre}: n={n}, 4|n={n%4==0}, sum(deg)=n(n-3)/2 par="
          f"{(n*(n-3)//2)%2==0}")
# el multinomial: C = (M-1)/2
for nombre, M in (("torre S_b", 30832), ("torre A", 24), ("torre S_a", 832),
                  ("cadena S_b", 102960), ("cadena A", 40)):
    print(f"  multinomial {nombre}: M={M}  =>  n^-C con C=(M-1)/2={(M-1)/2}")
notas.append("C del prefactor n^{-C} = (M-1)/2 >= 15415 (torre) y >= 51479 (cadena M).")

# ---------------------------------------------------------------------------
# 6. Residuos contra el DP existente
# ---------------------------------------------------------------------------
print()
print("=" * 78)
print("6. RESIDUOS CONTRA EL DP  (leyendo los logs, sin correr nada)")
print("=" * 78)

cab = re.compile(r"=== k=(\d+)\s+rebanada \(q,pa,pb\)=\((\d+),(\d+),(\d+)\)\s+ab=(\w+)")
lin_torre = re.compile(r"\[torre\]\s+l=\s*(\d+)\s+d=\s*(\d+)\s+log2R=\s*(-?[\d.]+)")
# tabla "TORRE de momentos":   l  d  log2R_d  x_d/k
tab_torre = re.compile(r"^\s+(\d+)\s+(\d+)\s+(-?\d+\.\d+)\s+(-?\d+\.\d+)\s*(<--.*)?$")
# tabla de niveles: l estados adm A_l <M> <M2> log2R_l x_l ...
lin_nivel = re.compile(r"^\s+(\d+)\s+(\d+)\s+(\d+)\s+([\d.eE+-]+)\s+([\d.eE+-]+)\s+"
                       r"([\d.eE+-]+)\s+(-?[\d.]+)\s+(-?[\d.]+)")

datos_torre = {}
datos_cadena = {}
for path in sorted(LOGS.glob("*.log")):
    if path.name.startswith("gateTF"):
        continue
    raw = path.read_text(encoding="utf-8", errors="replace")
    for bloque in re.split(r"\n(?==== k=)", raw):
        h = cab.search(bloque)
        if not h:
            continue
        k, q, pa, pb = map(int, h.groups()[:4])
        ab = h.group(5) == "true"
        if not ab:
            continue                      # las series --noab estan RETIRADAS (gate B)
        for m in lin_torre.finditer(bloque):
            ell, d, lr = int(m.group(1)), int(m.group(2)), float(m.group(3))
            datos_torre.setdefault((k, q, pa, pb, d), (ell, lr, path.name))
        mt = re.search(r"TORRE de momentos.*?\n(.*?)(?:\n\s*torre: peor|\Z)", bloque, re.S)
        if mt:
            for linea in mt.group(1).splitlines():
                mm = tab_torre.match(linea)
                if not mm:
                    continue
                ell, d, lr = int(mm.group(1)), int(mm.group(2)), float(mm.group(3))
                if ell + d != k - 1:
                    continue
                datos_torre.setdefault((k, q, pa, pb, d), (ell, lr, path.name))
        mn = re.search(r"^\s+l\s+estados\s+adm.*?$(.*?)(?:\n\s*tope l=|\Z)",
                       bloque, re.S | re.M)
        if mn:
            for linea in mn.group(1).splitlines():
                mm = lin_nivel.match(linea)
                if mm:
                    ell, lr = int(mm.group(1)), float(mm.group(7))
                    datos_cadena.setdefault((k, q, pa, pb, ell), (lr, path.name))

log2B = {d: math.log2(float(Fraction((d + 3) * sum(v * v for v in g_recurrencia(d)),
                                     sum(g_recurrencia(d)) ** 2))) for d in range(9)}
log2BM = {d: math.log2(float(Fraction((d + 3) * math.comb(2 * d + 2, d + 1), 4 ** (d + 1))))
          for d in range(20)}

print("  TORRE, rebanada central (q ~ k/2), ab=true.  res = log2R - (k-1-d)*log2 B_d")
print("   d    k     l   log2R    (l)*log2B_d     res    res/log2k    res/k")
serie = {}
for (k, q, pa, pb, d), (ell, lr, src) in sorted(datos_torre.items()):
    if abs(q - k / 2) > 1 or (pa, pb) != (0, 1) or d > 4:
        continue
    principal = ell * log2B[d]
    res = lr - principal
    serie.setdefault(d, []).append((k, res))
    if d in (0, 2, 3):
        print(f"  {d:2d} {k:4d} {ell:5d} {lr:8.3f} {principal:12.3f} {res:8.3f} "
              f"{res/math.log2(k):10.4f} {res/k:8.4f}")

print()
print("  Ajustes del residuo (minimos cuadrados) por profundidad d:")
for d in sorted(serie):
    pts = sorted(set(serie[d]))
    if len(pts) < 3:
        continue
    ks = [p[0] for p in pts]
    rs = [p[1] for p in pts]
    n = len(pts)
    def fit(xs):
        sx = sum(xs); sy = sum(rs); sxx = sum(x * x for x in xs)
        sxy = sum(x * y for x, y in zip(xs, rs))
        den = n * sxx - sx * sx
        a = (n * sxy - sx * sy) / den
        b = (sy - a * sx) / n
        rms = math.sqrt(sum((a * x + b - y) ** 2 for x, y in zip(xs, rs)) / n)
        return a, b, rms
    a1, b1, r1 = fit(ks)                       # res ~ a*k + b   (deriva LINEAL)
    a2, b2, r2 = fit([math.log2(x) for x in ks])   # res ~ a*log2k + b
    print(f"   d={d}  k={ks}")
    print(f"        lineal   res = {a1:+.5f}*k {b1:+.4f}   rms={r1:.4f}  "
          f"=> pendiente efectiva log2B_d{a1:+.5f} = {log2B[d]+a1:.5f}, X={(1+log2B[d]+a1)/2:.5f}")
    print(f"        log      res = {a2:+.5f}*log2k {b2:+.4f}   rms={r2:.4f}")

print()
print("  CADENA M por nivel: res = log2R_l - l*log2 B^M_{k-1-l}")
print("   k     l    d   log2R    l*log2B^M_d     res     res/k")
serieM = {}
for (k, q, pa, pb, ell), (lr, src) in sorted(datos_cadena.items()):
    if abs(q - k / 2) > 1 or (pa, pb) != (0, 1):
        continue
    d = k - 1 - ell
    if d < 0 or d > 10 or ell < 4:
        continue
    principal = ell * log2BM[d]
    res = lr - principal
    serieM.setdefault(d, []).append((k, res))
    if d in (0, 7) and k >= 12:
        print(f"  {k:3d} {ell:5d} {d:4d} {lr:8.3f} {principal:12.3f} {res:8.3f} {res/k:8.4f}")

print()
print("  Ajuste del residuo de la cadena M a d fijo:")
for d in (0, 3, 7):
    pts = sorted(set(serieM.get(d, [])))
    if len(pts) < 3:
        continue
    ks = [p[0] for p in pts]; rs = [p[1] for p in pts]; n = len(pts)
    sx = sum(ks); sy = sum(rs); sxx = sum(x * x for x in ks); sxy = sum(x * y for x, y in zip(ks, rs))
    a = (n * sxy - sx * sy) / (n * sxx - sx * sx); b = (sy - a * sx) / n
    print(f"   d={d}  k={ks}  res = {a:+.5f}*k {b:+.4f}  "
          f"=> pendiente efectiva {log2BM[d]+a:.5f} (reclamado {log2BM[d]:.5f})")

# ---------------------------------------------------------------------------
# 7. Trampa del k chico: donde estaria el cruce
# ---------------------------------------------------------------------------
print()
print("=" * 78)
print("7. TRAMPA DEL k CHICO: donde cruza cada umbral (usando el termino principal)")
print("=" * 78)
UMBRALES = {"tope asintotico 0,792481": 0.7924812503605781,
            "Teorema C eta=0 (1/(2c), c=0,5224)": 1 / (2 * 0.5224),
            "vara (=(1/2)/c - 0,0871)": 0.5 / 0.5224 - 0.0871}
print("  x/k(k) = X*(1 - (d+1)/k) + 1/k   [termino principal, sin el n^-C]")
for etiqueta, d, X in (("torre d=3", 3, (1 + log2B[3]) / 2),
                       ("torre d=2", 2, (1 + log2B[2]) / 2),
                       ("cadena M d=7", 7, (1 + log2BM[7]) / 2)):
    print(f"  {etiqueta}: X={X:.6f}")
    for nom, U in UMBRALES.items():
        # X*(1-(d+1)/k) + 1/k > U  <=>  k > (X*(d+1) - 1)/(X - U)
        if X <= U:
            print(f"      {nom}: NUNCA cruza (X <= {U:.6f})")
        else:
            kc = (X * (d + 1) - 1) / (X - U)
            print(f"      {nom} ({U:.6f}): cruza en k > {kc:.1f}"
                  + ("   <-- fuera de todo k medido (k<=22)" if kc > 22 else ""))

print()
print("=" * 78)
print(f"RESUMEN: {len(fallas)} fallas")
for f in fallas:
    print("  - " + f)
for nn in notas:
    print("  nota: " + nn)
print("=" * 78)

# ---------------------------------------------------------------------------
# 8. Consistencia con la version por RAICES (iteracion_raices §5)
# ---------------------------------------------------------------------------
print()
print("=" * 78)
print("8. CONSISTENCIA CON LA VERSION POR RAICES (R_sharp <= R por Cauchy-Schwarz)")
print("=" * 78)


def B_sharp(g):
    ge = [0] + list(g) + [0]
    num = sum(math.sqrt(ge[i] ** 2 + ge[i - 1] ** 2) for i in range(1, len(ge)))
    return num ** 2 / (2 * sum(g) ** 2)


cota = (3 + 2 * math.sqrt(2)) / 4
print(f"  cota del lema (RF): B_sharp <= (3+2sqrt2)/4 = {cota:.9f}  "
      f"=> X_sharp <= {(1+math.log2(cota))/2:.9f}")
for etiqueta, g, Bdoble in (
        ("torre d=0", g_recurrencia(0), 1.5),
        ("torre d=2", g_recurrencia(2), 65 / 36),
        ("torre d=3", g_recurrencia(3), 5781 / 2704),
        ("torre d=4", g_recurrencia(4), 36908571 / 14853316),
        ("cadena d=7", [math.comb(8, j) for j in range(9)], 32175 / 16384)):
    bs = B_sharp(g)
    Xs = (1 + math.log2(bs)) / 2
    Xd = (1 + math.log2(Bdoble)) / 2
    check(bs <= cota + 1e-12, f"{etiqueta}: B_sharp={bs} supera la cota (RF) {cota}")
    check(Xs <= Xd + 1e-12, f"{etiqueta}: X_sharp={Xs} > X_doble={Xd} (violaria CS)")
    print(f"  {etiqueta}: B_sharp={bs:.6f}  X_sharp={Xs:.6f}   |  "
          f"B_doble={Bdoble:.6f}  X_doble={Xd:.6f}")
print(f"\n  fallas acumuladas: {len(fallas)}")
