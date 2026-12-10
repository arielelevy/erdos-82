"""Gate M4 (ola 4, objetivo 13/11) — instrumento propio del frente G.

Procedencia: frente G (Claude Code, Sonnet 5.5), 10/12/2026. Escrito desde los
ENUNCIADOS de los informes A, B y C, sin importar ni leer código de sus autores.
Sólo biblioteca estándar.

ESTADO: el frente G no lo ejecutó. El QA qa-2 de la ola 4 (10/12) corrió a mano
la parte liviana en local (36 OK, 0 fallas; review/factory/0708e800e074-ola-4-qa-2.md),
como excepción a la regla de cómputo que Ariel no ratificó: no cambia etiquetas.
PENDIENTE-VM: correrlo entero en erdos3, con y sin --pesado (q(17), q(19)).
test_gate_g.py prueba las funciones auxiliares con entradas de juguete. Los
valores ESPERADOS son los que afirman los informes, y el script falla (código 1)
si no se reproducen.

Uso (en la VM):  python3 gate_g.py            # todo menos lo pesado
                 python3 gate_g.py --pesado   # agrega q(17) y q(19) completos

Criterio de corte, fijado antes de medir: cada chequeo es exacto (igualdad de
enteros). Una sola diferencia es un hallazgo del gate contra el informe.
"""
import itertools
import math
import sys

FALLAS = []


def chequear(nombre, obtenido, esperado):
    ok = obtenido == esperado
    print(f"{'OK   ' if ok else 'FALLA'} {nombre}: obtenido={obtenido} esperado={esperado}", flush=True)
    if not ok:
        FALLAS.append(nombre)


# ---------------------------------------------------------------- grafos
def es_regular(adj, verts, mask):
    g = None
    for i in verts:
        d = (adj[i] & mask).bit_count()
        if g is None:
            g = d
        elif d != g:
            return False
    return True


def F(adj, verts):
    """Orden máximo de un inducido regular en G[verts] (F del vacío = 0).
    Barrido descendente por tamaño; cada tamaño, exhaustivo."""
    verts = list(verts)
    for k in range(len(verts), 0, -1):
        for U in itertools.combinations(verts, k):
            mask = 0
            for i in U:
                mask |= 1 << i
            if es_regular(adj, U, mask):
                return k
    return 0


def circulante(p, saltos):
    adj = [0] * p
    for x in range(p):
        for s in saltos:
            adj[x] |= 1 << ((x + s) % p)
            adj[x] |= 1 << ((x - s) % p)
    return adj


def graph6(cadena):
    datos = [ord(c) - 63 for c in cadena]
    n = datos[0]
    bits = []
    for b in datos[1:]:
        bits.extend((b >> (5 - j)) & 1 for j in range(6))
    adj = [0] * n
    pos = 0
    for j in range(1, n):
        for i in range(j):
            if bits[pos]:
                adj[i] |= 1 << j
                adj[j] |= 1 << i
            pos += 1
    return n, adj


def q_circulante(p):
    """min sobre circulantes de Z/p de F(R−0) (transitividad: vale para todo v)."""
    mitad = range(1, (p - 1) // 2 + 1)
    mejor = None
    for r in range(len(mitad) + 1):
        for S in itertools.combinations(mitad, r):
            adj = circulante(p, S)
            v = F(adj, range(1, p))
            mejor = v if mejor is None else min(mejor, v)
    return mejor


def bloque_B(pesado):
    # B, INFORME §3 y TABLAS: Cay(Z/19, ±{2,4,5}), F(R−0) = 8, testigo 3-regular.
    adj = circulante(19, (2, 4, 5))
    testigo = [1, 3, 5, 6, 8, 9, 11, 13]
    mask = sum(1 << i for i in testigo)
    grados = sorted({(adj[i] & mask).bit_count() for i in testigo})
    chequear("B p=19 ±{2,4,5}: grados del testigo", grados, [3])
    chequear("B p=19 ±{2,4,5}: máscara decimal del testigo", mask, 11114)
    chequear("B p=19 ±{2,4,5}: F(R−0)", F(adj, range(1, 19)), 8)

    # B, INFORME §3: testigo (14,6), vector F(R−i).
    n, adj = graph6("M?`FFDwFo}~_|GnG?")
    chequear("B (14,6): orden", n, 14)
    chequear("B (14,6): grados", sorted({a.bit_count() for a in adj}), [6])
    S = [i for i in range(14) if (0x153 >> i) & 1]
    chequear("B (14,6): S=0x153 regular y evita 11",
             (11 not in S) and es_regular(adj, S, 0x153), True)
    vector = [F(adj, [j for j in range(14) if j != i]) for i in range(14)]
    chequear("B (14,6): F(R−i), i=0..13", vector, [6, 6, 8, 8, 6, 6, 8, 8, 6, 8, 8, 5, 6, 6])

    # B, TABLAS: q en circulantes primos chicos.
    esperado = {5: 2, 7: 4, 11: 6, 13: 6}
    if pesado:
        esperado.update({17: 8, 19: 8})
    for p, qq in esperado.items():
        chequear(f"B q(circulantes, p={p})", q_circulante(p), qq)

    # B, §3: 33.867 grafos etiquetados de órdenes 1..6.
    chequear("B etiquetados órdenes 1..6", sum(2 ** math.comb(n, 2) for n in range(1, 7)), 33867)


# ---------------------------------------------------------------- C
def rango_f2(vectores):
    base = []
    for v in vectores:
        for b in base:
            v = min(v, v ^ b)
        if v:
            base.append(v)
    return len(base)


def analiza_familia(nombre, W, D):
    todos = (1 << D) - 1
    chequear(f"C {nombre}: tamaño", len(W), 2 ** (D - 1))
    chequear(f"C {nombre}: sin repetidos", len(set(W)), len(W))
    balance = sorted({sum((w >> i) & 1 for w in W) for i in range(D)})
    chequear(f"C {nombre}: unos por coordenada", balance, [len(W) // 2])
    parejas = sum(1 for a, b in itertools.combinations(W, 2) if a ^ b == todos)
    chequear(f"C {nombre}: parejas con suma 1 (Z_2)", parejas, 0)
    w0 = W[0]
    chequear(f"C {nombre}: dimensión de la envolvente afín", rango_f2([w ^ w0 for w in W]), D)
    constantes = sum(1 for Q in range(1, 1 << D)
                     if len({(Q & w).bit_count() & 1 for w in W}) == 1)
    chequear(f"C {nombre}: caracteres no triviales constantes", constantes, 0)


def bloque_C():
    D = 5
    E = [x for x in range(1 << D) if x.bit_count() % 2 == 0]
    # Cadenas de C/INFORME §3.1; el bit i es la coordenada i (el orden no afecta).
    A = [int(s[::-1], 2) for s in ("00000", "00011", "11101", "11110")]
    chequear("C A ⊆ E", all(a in E for a in A), True)
    W5 = sorted([x for x in E if x not in A] + [a ^ 0b11111 for a in A])
    analiza_familia("W5", W5, 5)
    W6 = sorted([x | (b << 5) for x in W5 for b in (0, 1)])
    analiza_familia("W6", W6, 6)

    # Host 12-regular de 26 vértices, reconstruido desde el texto de §3.2.
    P = [(i, a) for i in range(5) for a in (0, 1)]
    idx = {p: k for k, p in enumerate(P)}
    nU = len(W5)
    N = len(P) + nU
    adj = [0] * N

    def arista(u, v):
        adj[u] |= 1 << v
        adj[v] |= 1 << u

    for (i, a), (j, b) in itertools.combinations(P, 2):
        if i != j and a == b:
            arista(idx[(i, a)], idx[(j, b)])
    for x in range(nU):
        for s in (1, 2, 3, 8):  # x+8 y x−8 coinciden: arista() es idempotente
            arista(10 + x, 10 + (x + s) % nU)
    for x, w in enumerate(W5):
        for i in range(5):
            arista(10 + x, idx[(i, 1 - ((w >> i) & 1))])  # (i,0) si x_i=1; (i,1) si x_i=0
    chequear("C host: grados", sorted({a.bit_count() for a in adj}), [12])
    chequear("C host: aristas", sum(a.bit_count() for a in adj) // 2, 156)
    mP = (1 << 10) - 1
    chequear("C host: P induce 4-regular", sorted({(adj[k] & mP).bit_count() for k in range(10)}), [4])
    elegibles = all(((adj[10 + x] >> idx[(i, 0)]) & 1) + ((adj[10 + x] >> idx[(i, 1)]) & 1) == 1
                    for x in range(nU) for i in range(5))
    chequear("C host: todo u tiene un vecino en cada S_i", elegibles, True)
    extiende = sum(1 for u, v in itertools.combinations(range(10, N), 2)
                   if all(((adj[p] >> u) & 1) + ((adj[p] >> v) & 1) == 1 for p in range(10)))
    chequear("C host: parejas de U que extienden P con c=1", extiende, 0)
    trazas = [adj[10 + x] & mP for x in range(nU)]
    Qs = [Q for Q in range(1, 1 << 10) if len({(Q & t).bit_count() & 1 for t in trazas}) == 1]
    chequear("C host: caracteres constantes sobre las trazas", len(Qs), 31)
    chequear("C host: todos de cardinal par", all(Q.bit_count() % 2 == 0 for Q in Qs), True)


# ---------------------------------------------------------------- A
def bloque_A():
    # Constantes de A4 (Berry–Esseen con C_BE = 0,56), recalculadas.
    Phi1 = 0.5 * (1 + math.erf(1 / math.sqrt(2)))
    chequear("A4: Φ(1)−½ − 2C_BE/√400 ≥ 0,28", Phi1 - 0.5 - 1.12 / 20 >= 0.28, True)
    phi1 = math.exp(-0.5) / math.sqrt(2 * math.pi)
    chequear("A4: φ(1) ≥ 0,24", phi1 >= 0.24, True)
    chequear("A4: 0,24 − 1,12/√88 ≥ 0,12", 0.24 - 1.12 / math.sqrt(88) >= 0.12, True)
    # k₀ que exige el paso de Chebyshev (1 − 400/√k ≥ ½) y el invariante en ese k.
    k0 = 800 ** 2
    inv = 2 * math.sqrt(k0) + 3 + (k0 ** 0.25 + 3) * (1 + math.log(k0))
    chequear("A4: invariante ≤ 3√k en k₀ = 640.000", inv <= 3 * math.sqrt(k0), True)


if __name__ == "__main__":
    bloque_A()
    bloque_C()
    bloque_B("--pesado" in sys.argv)
    print(f"FALLAS: {len(FALLAS)}", flush=True)
    sys.exit(1 if FALLAS else 0)
