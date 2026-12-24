"""QA final de c540774b. Triángulo de B₀/T: márgenes, grados por pareja, exclusión de v y máximo exacto.
Casos chicos y exactos, desde el enunciado de RAMA_T.md; no prueban la asintótica ni la cota de hom."""
import importlib.util, pathlib, random, re, unittest

RAIZ = pathlib.Path(__file__).resolve().parents[3]
CASOS = ((5, 3), (6, 3), (5, 4))  # (m, L)


def delta(m, L, rng):
    """Δ con signos σ al azar. Índice 2m·bloque + 2(rango−1) + (0 si es +, 1 si es −); v = 0."""
    D = [[0] * (2 * m * L) for _ in range(2 * m * L)]
    for j in range(L):
        for r in range(m):
            x = 2 * m * j + 2 * r
            D[x][x], D[x][x + 1], D[x + 1][x + 1] = 1, -1, 1
            for s in range(r + 1, m):
                sigma, y = rng.choice((1, -1)), 2 * m * j + 2 * s
                D[x][y], D[x][y + 1], D[x + 1][y], D[x + 1][y + 1] = sigma, -sigma, -sigma, sigma
            destino = r if j < L - 1 else (r + 1) % m
            D[x + 1][2 * m * ((j + 1) % L) + 2 * destino] = -1
    return D


def maximo_mod2(D, m, L, prohibido):
    """Mayor |I| con todas las sumas de fila y columna de D[I,I] de igual paridad. Exhaustivo por bloque."""
    n, t = 2 * m * L, 2 * m
    fila = [sum((D[x][y] & 1) << y for y in range(n)) for x in range(n)]
    col = [sum((D[y][x] & 1) << y for y in range(n)) for x in range(n)]
    veto = 0 if prohibido is None else 1 << prohibido
    mejor = 0
    for p in (0, 1):
        candidatos = []
        for j in range(L):
            bloque, lista = ((1 << t) - 1) << (t * j), []
            for bits in range(1 << t):
                I = bits << (t * j)
                si = no = 0                       # lo que I exige elegir, o no elegir, en otros bloques
                ok = not I & veto
                for x in range(t * j, t * j + t):
                    if ok and I >> x & 1:
                        for linea in (fila[x], col[x]):
                            fuera = linea & ~bloque
                            falta = ((linea & I).bit_count() + p) & 1
                            if fuera:             # a lo sumo una entrada externa por línea
                                si, no = (si | fuera, no) if falta else (si, no | fuera)
                            elif falta:
                                ok = False
                if ok and not si & (no | veto):
                    lista.append((I, si, no))
            candidatos.append(lista)

        def armar(j, I, si, no):
            nonlocal mejor
            if j == L:
                if si & ~I == 0 and no & I == 0:
                    mejor = max(mejor, I.bit_count())
                return
            hechos = (1 << (t * j)) - 1
            if si & hechos & ~I or no & I:
                return
            bloque = ((1 << t) - 1) << (t * j)
            for J, s, q in candidatos[j]:
                if si & bloque & ~J == 0 and no & J == 0 and s & hechos & ~I == 0 and q & I == 0:
                    armar(j + 1, I | J, si | s, no | q)

        armar(0, 0, 0, 0)
    return mejor


class Triangulo(unittest.TestCase):
    def test_modelo_de_dos_copias(self):
        rng = random.Random(82)
        for m, L in CASOS:
            D, n = delta(m, L, rng), 2 * m * L
            self.assertTrue(all(sum(f) == 0 for f in D) and all(sum(c) == 0 for c in zip(*D)), "márgenes")
            self.assertEqual(sum(e != 0 for f in D for e in f), 2 * L * m * (m + 1))
            A = [[0] * n for _ in range(n)]
            for i in range(n):
                for j in range(i):
                    self.assertFalse(D[i][j] and D[j][i], "dos sentidos con signo")
                    signo = D[i][j] or D[j][i]
                    A[i][j] = A[j][i] = int(signo > 0) if signo else rng.getrandbits(1)
            B = [[int(i != j) - A[i][j] + D[i][j] for j in range(n)] for i in range(n)]
            self.assertLessEqual({e for f in B for e in f}, {0, 1})
            R = [A[i] + B[i] for i in range(n)] + [[B[j][i] for j in range(n)] + A[i] for i in range(n)]
            self.assertEqual({sum(f) for f in R}, {n - 1})
            testigo = [2 * m * j + 2 for j in range(L)]                      # +2 de cada bloque
            for I in [testigo] + [rng.sample(range(1, n), k) for k in (2, 5, n // 2)]:
                pares = I + [n + i for i in I]
                grados = [sum(R[x][y] for y in pares) for x in pares]
                k = len(I)
                self.assertEqual(grados, [k - 1 + sum(D[i][j] for j in I) for i in I]
                                 + [k - 1 + sum(D[j][i] for j in I) for i in I])
                if I is testigo:
                    self.assertEqual(set(grados), {L})
            self.assertEqual({sum(A[x][y] for y in range(2 * m)) for x in range(2 * m)}, {m - 1})  # F(G) ≥ 2m

    def test_maximo_exacto(self):
        for m, L in CASOS:
            D = delta(m, L, random.Random(m))
            self.assertEqual(maximo_mod2(D, m, L, 0), L)
            self.assertEqual(maximo_mod2(D, m, L, None), 2 * m * L, "sin prohibir v sirve todo: control de poder")


class Nota(unittest.TestCase):
    def test_enlaces_de_la_nota_de_caminos(self):
        ruta = RAIZ / "review/factory/53b93a1e3d57-ola-2-enlaces.py"  # no recorre documentos/
        spec = importlib.util.spec_from_file_location("enlaces", ruta)
        enlaces = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(enlaces)
        en_git, nota = enlaces.versionados(RAIZ), RAIZ / "documentos/caminos_nuevos_2026-12-14.md"
        destinos = re.findall(r"\]\(([^)\s#]+)", nota.read_text(encoding="utf-8"))
        self.assertTrue(destinos)
        for d in destinos:
            self.assertIn((nota.parent / d).resolve().relative_to(RAIZ).as_posix(), en_git)


if __name__ == "__main__":
    unittest.main()
