"""F3 (Claude Fable 5.1, tanda 2, 2026-10-07) — SIN GATE.

Instrumento propio (no importa C1_*/O2_*):
  * primalidad por clausura modular de pares (minimal module containing {x,y}),
  * descomposicion modular recursiva: ancho s = maximo orden de cociente primo,
  * vertices criticos (x con G-x no primo),
  * EXTENSION PRIMA: gadget W de k vertices independientes con codigos de peso constante t,
    w_i ~ v_j  sii  bit_i(code_j) = 1.  Lema: G' = G + W es primo para TODO G (ver nota).
  * validacion: primalidad por clausura vs fuerza bruta de modulos (todos los subconjuntos) n<=8;
    G' primo para TODOS los grafos etiquetados n<=6 (exhaustivo) y muestreo a n=7..60.
Uso:
  python F3_primos.py validar
  python F3_primos.py extremales   (escribe G' de los 9 extremales de O2 en F3_resultados/)
  python F3_primos.py aditivo      (primalidad y s del modelo aditivo / gnp, n=20..60)
"""
import sys, os, json, random, itertools, math
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "F3_resultados")
os.makedirs(OUT, exist_ok=True)

# ---------------------------------------------------------------- modulos

def cierre_par(A, x, y):
    """Minimo modulo que contiene {x,y}: agregar todo z fuera que separe dos vertices de M."""
    n = A.shape[0]
    M = np.zeros(n, dtype=bool); M[x] = True; M[y] = True
    while True:
        sub = A[:, M]                      # n x |M|
        sep = (sub.min(axis=1) != sub.max(axis=1)) & ~M
        if not sep.any():
            return M
        M |= sep

def es_primo(A):
    n = A.shape[0]
    if n <= 3:
        return False  # convencion: primo = orden >= 4 y sin modulos no triviales
    for x in range(n):
        for y in range(x + 1, n):
            if not cierre_par(A, x, y).all():
                return False
    return True

def modulo_no_trivial(A):
    """Devuelve un modulo no trivial (2 <= |M| <= n-1) o None."""
    n = A.shape[0]
    for x in range(n):
        for y in range(x + 1, n):
            M = cierre_par(A, x, y)
            if not M.all():
                return M
    return None

def es_modulo_bruto(A, M):
    n = A.shape[0]
    fuera = [z for z in range(n) if z not in M]
    for z in fuera:
        vals = {A[z, u] for u in M}
        if len(vals) > 1:
            return False
    return True

def es_primo_bruto(A):
    n = A.shape[0]
    if n < 4:
        return False
    for r in range(2, n):
        for M in itertools.combinations(range(n), r):
            if es_modulo_bruto(A, M):
                return False
    return True

def componentes(A):
    n = A.shape[0]
    vis = -np.ones(n, dtype=int); c = 0
    for s in range(n):
        if vis[s] >= 0: continue
        pila = [s]; vis[s] = c
        while pila:
            u = pila.pop()
            for v in np.nonzero(A[u])[0]:
                if vis[v] < 0:
                    vis[v] = c; pila.append(v)
        c += 1
    return [np.nonzero(vis == i)[0] for i in range(c)]

def maximal_modulos_primo(A):
    """Para G y co-G conexos: los modulos propios maximales (particion de V)."""
    n = A.shape[0]
    partes = []; asignado = np.zeros(n, dtype=bool)
    for x in range(n):
        if asignado[x]: continue
        U = np.zeros(n, dtype=bool); U[x] = True
        for y in range(n):
            if y == x: continue
            M = cierre_par(A, x, y)
            if not M.all():
                U |= M
        partes.append(np.nonzero(U)[0]); asignado |= U
    return partes

def descomponer(A):
    """Devuelve lista de (tipo, k, cociente_adj) por nodo interno del arbol modular (recursivo)."""
    n = A.shape[0]
    nodos = []
    if n <= 1:
        return nodos
    comps = componentes(A)
    if len(comps) > 1:
        nodos.append(("par", len(comps), None))
        for C in comps:
            nodos += descomponer(A[np.ix_(C, C)])
        return nodos
    cocomps = componentes(1 - A - np.eye(n, dtype=A.dtype))
    if len(cocomps) > 1:
        nodos.append(("ser", len(cocomps), None))
        for C in cocomps:
            nodos += descomponer(A[np.ix_(C, C)])
        return nodos
    partes = maximal_modulos_primo(A)
    reps = [int(P[0]) for P in partes]
    Q = A[np.ix_(reps, reps)]
    nodos.append(("prime", len(partes), Q))
    for P in partes:
        if len(P) > 1:
            nodos += descomponer(A[np.ix_(P, P)])
    return nodos

def ancho(A):
    nodos = descomponer(A)
    s = 2
    Qmax = None
    for tipo, k, Q in nodos:
        if tipo == "prime" and k > s:
            s = k; Qmax = Q
    return s, Qmax, nodos

def criticos(A):
    n = A.shape[0]
    idx = np.arange(n)
    return [x for x in range(n) if not es_primo(A[np.ix_(idx != x, idx != x)])]

# ---------------------------------------------------------------- extension prima

def codigos(n):
    """k minimo con C(k, k//2) >= n; codigos de peso t=k//2: ventanas deslizantes primero, luego el resto."""
    k = 2
    while True:
        k += 1
        t = k // 2
        if math.comb(k, t) < n or k - t + 1 > n:
            continue
        cods = []
        for a in range(k - t + 1):
            cods.append(frozenset(range(a, a + t)))
        for c in itertools.combinations(range(k), t):
            if len(cods) >= n: break
            c = frozenset(c)
            if c not in cods:
                cods.append(c)
        cods = cods[:n]
        assert len(cods) == n and len(set(cods)) == n
        break
    # condiciones del lema: (c2) pares de coordenadas separados, (c3) toda coordenada usada,
    # (c4) hipergrafo de soportes conexo
    usados = set().union(*cods)
    c3 = usados == set(range(k))
    c2 = all(any((i in c) != (j in c) for c in cods) for i in range(k) for j in range(i + 1, k))
    # conexidad
    comp = set(cods[0]); cambio = True
    while cambio:
        cambio = False
        for c in cods:
            if c & comp and not c <= comp:
                comp |= c; cambio = True
    c4 = comp == set(range(k))
    return k, t, cods, (c2, c3, c4)

def extension_prima(A):
    n = A.shape[0]
    k, t, cods, cond = codigos(n)
    N = n + k
    B = np.zeros((N, N), dtype=np.int8)
    B[:n, :n] = A
    for j, c in enumerate(cods):
        for i in c:
            B[j, n + i] = B[n + i, j] = 1
    return B, k, cond

# ---------------------------------------------------------------- io

def leer_edgelist(path):
    aristas = []; n = None
    with open(path) as f:
        for line in f:
            line = line.strip()
            if not line: continue
            if line.startswith("#"):
                if "n=" in line and n is None:
                    n = int(line.split("n=")[1].split()[0])
                continue
            a, b = map(int, line.split()[:2]); aristas.append((a, b))
    if n is None:
        n = 1 + max(max(a, b) for a, b in aristas)
    A = np.zeros((n, n), dtype=np.int8)
    for a, b in aristas:
        A[a, b] = A[b, a] = 1
    return A

def escribir_edgelist(path, A, cabecera=""):
    n = A.shape[0]
    with open(path, "w") as f:
        if cabecera: f.write("# " + cabecera + "\n")
        f.write(f"# n={n}  (vertices 0..n-1)\n")
        for i in range(n):
            for j in range(i + 1, n):
                if A[i, j]: f.write(f"{i} {j}\n")

def gnp(n, p, rng):
    A = np.zeros((n, n), dtype=np.int8)
    for i in range(n):
        for j in range(i + 1, n):
            if rng.random() < p: A[i, j] = A[j, i] = 1
    return A

def aditivo(n, rng):
    """p_ij = 1/4 + (i+j+1)/(4n), i,j en 0..n-1 (consigna F3)."""
    A = np.zeros((n, n), dtype=np.int8)
    for i in range(n):
        for j in range(i + 1, n):
            if rng.random() < 0.25 + (i + j + 1) / (4 * n): A[i, j] = A[j, i] = 1
    return A

# ---------------------------------------------------------------- modos

def validar():
    rng = random.Random(82)
    # 1) clausura vs fuerza bruta de modulos
    fallas = 0; tot = 0
    for rep in range(300):
        n = rng.randint(4, 8); p = rng.choice([0.2, 0.35, 0.5, 0.65, 0.8])
        A = gnp(n, p, rng)
        if es_primo(A) != es_primo_bruto(A): fallas += 1
        tot += 1
    print(f"[val1] primalidad clausura vs bruta: {fallas} fallas / {tot}", flush=True)
    # 2) G' primo para TODOS los grafos etiquetados n<=6
    for n in range(3, 7):
        malos = 0; total = 0; cond = None
        pares = [(i, j) for i in range(n) for j in range(i + 1, n)]
        for mask in range(1 << len(pares)):
            A = np.zeros((n, n), dtype=np.int8)
            for b, (i, j) in enumerate(pares):
                if (mask >> b) & 1: A[i, j] = A[j, i] = 1
            B, k, cond = extension_prima(A)
            total += 1
            if not es_primo(B):
                malos += 1
                if malos <= 3: print("   contraejemplo n=", n, "mask=", mask)
        print(f"[val2] n={n}: k={k} cond(c2,c3,c4)={cond}  G' no primo en {malos}/{total}", flush=True)
    # 3) muestreo n=7..60 (gnp y aditivo), chequeo con bruta de modulos para n'<=10
    malos = 0; total = 0
    for n in list(range(7, 13)) + [16, 20, 24, 32, 40, 48, 60]:
        reps = 60 if n <= 12 else 10
        for rep in range(reps):
            A = aditivo(n, rng) if rep % 2 else gnp(n, rng.choice([0.1, 0.3, 0.5, 0.9]), rng)
            # tambien grafos con muchos gemelos: cografos aleatorios / vacios / completos
            if rep % 5 == 0: A = np.zeros((n, n), dtype=np.int8)
            if rep % 5 == 1: A = 1 - np.eye(n, dtype=np.int8)
            B, k, cond = extension_prima(A)
            total += 1
            ok = es_primo(B)
            if B.shape[0] <= 10: ok &= es_primo_bruto(B)
            if not ok:
                malos += 1; print("   contraejemplo n=", n, "rep=", rep)
        print(f"[val3] n={n} k={codigos(n)[0]} acumulado: {malos} fallas / {total}", flush=True)

def extremales():
    import glob
    cert = os.path.join(HERE, "O2_extremales", "certificados.jsonl")
    filas = []
    for line in open(cert):
        d = json.loads(line)
        path = os.path.join(HERE, "O2_extremales", d["archivo"])
        A = leer_edgelist(path)
        n = A.shape[0]
        prim = es_primo(A)
        s, Qmax, nodos = ancho(A)
        crit = criticos(A) if prim else None
        B, k, cond = extension_prima(A)
        primB = es_primo(B)
        salida = os.path.join(OUT, d["archivo"].replace(".edgelist", f"_ext_k{k}.edgelist"))
        escribir_edgelist(salida, B, cabecera=f"F3 extension prima de {d['archivo']} (n={n}, k={k}, F(G)={d['F_decl']})")
        fila = dict(archivo=d["archivo"], n=n, F=d["F_decl"], primo=bool(prim), s=int(s),
                    n_criticos=(len(crit) if crit is not None else None), k=k, n_ext=n + k, ext_primo=bool(primB),
                    ext_archivo=os.path.basename(salida))
        filas.append(fila)
        print(json.dumps(fila), flush=True)
    with open(os.path.join(OUT, "extremales_primalidad.jsonl"), "w") as f:
        for fila in filas: f.write(json.dumps(fila) + "\n")

def aditivo_modo():
    rng = random.Random(2026)
    res = []
    for n in [20, 24, 28, 32, 40, 48, 60]:
        for modelo in ("aditivo", "gnp"):
            np_ = 0; ss = []; ncrit = []
            for rep in range(20):
                A = aditivo(n, rng) if modelo == "aditivo" else gnp(n, 0.5, rng)
                prim = es_primo(A)
                s, _, _ = ancho(A)
                np_ += prim; ss.append(int(s))
                if prim and n <= 32: ncrit.append(len(criticos(A)))
            fila = dict(n=n, modelo=modelo, primos=np_, de=20, s_min=min(ss), s_max=max(ss),
                        criticos=(ncrit if ncrit else None))
            res.append(fila); print(json.dumps(fila), flush=True)
    with open(os.path.join(OUT, "aditivo_primalidad.jsonl"), "w") as f:
        for fila in res: f.write(json.dumps(fila) + "\n")

if __name__ == "__main__":
    modo = sys.argv[1] if len(sys.argv) > 1 else "validar"
    {"validar": validar, "extremales": extremales, "aditivo": aditivo_modo}[modo]()
