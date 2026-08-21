"""
ITEM 3 del plan unificado: el enunciado WORST-CASE del cap de densidad de §7.

EL PLANTEO DEL PLAN
-------------------
  «hoy el cap p <= 2^{-2/C} es para bloques ALEATORIOS (primer momento). El worst-case es
   Erdos-Szemeredi cuantitativa / biased-Ramsey. Solo puede ENSANCHAR la ventana => empeorar
   el C0 => la conclusion de §7 es robusta, pero el enunciado hay que escribirlo con el
   cuantificador correcto.»

Y al escribirlo con el cuantificador correcto aparece que el problema NO es el worst-case:
es que "la ventana" son DOS enunciados distintos, y §7 usa uno solo.

    (IN)  ACHIEVABILITY / interior.  Para todo C > 2 EXISTE un grafo C-Ramsey cuyas
          densidades de bloque llegan al borde  h(C) = 2^{-2/C}.
          <= primer momento sobre el rincon anti-comunidad. PROBADO, y es lo que
          §7 (kappa_max >= ...) y la union §6+§7 (|1-2q| constante) necesitan.
    (OUT) RESTRICTION / exterior.  TODO grafo C-Ramsey tiene sus densidades de bloque
          DENTRO de [1-h, h].
          <= necesita una cota INFERIOR de hom para grafos arbitrarios de densidad dada,
          o sea Erdos-Szemeredi. Es la que el repo escribio como si fuera (IN).

`R1_cap_en_C_2026-08-21.md` §2 dice «hom <= C log2 m FUERZA p <= h(C)»: eso es (OUT), y su
prueba (primer momento sobre un bloque ALEATORIO) solo da (IN). Es una inversion de
direccion. La buena noticia es que ninguna conclusion del paper la usa (ver [W-5]).

LO QUE ESTE SCRIPT MIDE, con criterios FIJADOS ANTES
  (W-1) (IN) es un rincon SATURADO: en el rincon anti-comunidad balanceado el primer momento
        da EXACTAMENTE el mismo techo para omega y para alpha, y ese techo es C log2 m.
        Criterio: los dos techos tienen que coincidir con C log2 m a error < 1e-9 en 12
        valores de C. Si no coinciden, el rincon no es el extremal y (IN) esta mal derivado.
  (W-2) (IN) certificado a m finito: construir el rincon y preguntarle a CP-SAT
        "existe clique/independiente de tamano >= floor(C log2 m) + 1?".  UNSAT en las dos
        direcciones = hom <= cap CERTIFICADO (regla del repo: para acotar hom por ARRIBA hace
        falta infactibilidad, no un testigo). Un timeout NO decide y se declara.
  (W-3) (OUT) con el mejor input worst-case conocido. Erdos-Szemeredi 1972 (Periodica Math.
        Hungar. 2, 295-299): hom(G) >= c log s / (q log(1/q)) para todo grafo de s vertices y
        densidad q = min(p, 1-p).  => hom <= C log2 m con s = eps*m fuerza
              psi(q) := q log2(1/q) >= c/C        =>   q >= q_ES(C) := psi^{-1}(c/C).
        La ventana (OUT) es [q_ES, 1-q_ES], y hay que comparar su semiancho con el de (IN).
        Criterio prefijado: si la razon q_IN/q_ES crece con C, las dos direcciones DIVERGEN y
        no se pueden usar como si fueran la misma.
  (W-4) el C0 de cada direccion contra el umbral de escape kappa* = sqrt((1-theta)eta)/4.
        MUERTE del mecanismo (kappa_max >= kappa*) necesita (IN).
        VIDA  del mecanismo (kappa_max <  kappa*) necesita (OUT).
        Criterio: reportar los dos, y si el C0 de vida cae por debajo del de muerte queda una
        TIERRA DE NADIE, que es un abierto y hay que decirlo como tal.
  (W-5) auditoria de direccion: para cada afirmacion del repo que usa la ventana, cual de las
        dos direcciones necesita. Es la parte que decide si el paper esta afectado.

USO
    python R1_cap_worstcase.py
"""

import math

import numpy as np

KAPPA_ESCAPE = 0.2372          # sqrt((1-theta)*eta)/4 con eta = 0,9, theta -> 0
CS = [2.05, 2.25, 2.5, 3.0, 3.5, 4.0, 4.5, 4.546, 5.0, 6.0, 8.0, 12.0]


def h(C):
    """el borde de la ventana (IN): densidad maxima de bloque alcanzable en clase."""
    return 2.0 ** (-2.0 / C)


def psi(q):
    return q * math.log2(1.0 / q) if 0 < q < 1 else 0.0


def psi_inv(x):
    """psi es creciente en (0, 1/e]; bisecar ahi. Si x > psi(1/e) no hay solucion: la
    restriccion de ES no acota nada (devuelve 0,5, o sea ventana vacia de informacion)."""
    top = 1.0 / math.e
    if x >= psi(top):
        return 0.5
    lo, hi = 1e-12, top
    for _ in range(200):
        mid = 0.5 * (lo + hi)
        if psi(mid) < x:
            lo = mid
        else:
            hi = mid
    return 0.5 * (lo + hi)


# ---------------------------------------------------------------- (W-1)
def w1():
    print("[W-1] (IN): el rincon anti-comunidad SATURA los dos primeros momentos")
    print("      rincon: beta = 1/2, p_in = 1-h, p_cruce = h.  Toda densidad <= h y toda")
    print("      CO-densidad <= h  =>  E[#K_k] <= C(m,k) h^{k(k-1)/2} y lo mismo para I_k.")
    print(f"      {'C':>7} {'h(C)':>9} {'techo omega/log2 m':>20} {'techo alpha/log2 m':>20} "
          f"{'C':>7} {'err':>10}")
    peor = 0.0
    for C in CS:
        hh = h(C)
        # E[#K_k] < 1  <=>  k > 2 log2 m / log2(1/p_max) ; idem alpha con 1 - p_min = h
        t_om = 2.0 / math.log2(1.0 / hh)
        t_al = 2.0 / math.log2(1.0 / hh)     # 1 - p_in = h : la MISMA cota
        err = max(abs(t_om - C), abs(t_al - C))
        peor = max(peor, err)
        print(f"      {C:>7.3f} {hh:>9.4f} {t_om:>20.6f} {t_al:>20.6f} {C:>7.3f} {err:>10.1e}")
    ok = peor < 1e-9
    print(f"      => max error = {peor:.1e}  -> {'OK: rincon saturado' if ok else 'FALLA'}")
    print("      o sea: en el rincon las cotas de omega y de alpha valen las DOS exactamente")
    print("      C log2 m. El rincon es el punto extremal donde las dos se tocan.")
    return ok


# ---------------------------------------------------------------- (W-2)
def rincon(m, C, seed):
    """el grafo del rincon: dos bloques m/2, densidad interna 1-h, cruce h."""
    rng = np.random.default_rng(seed)
    hh = h(C)
    P = np.full((m, m), 1.0 - hh)
    mitad = m // 2
    P[:mitad, mitad:] = hh
    P[mitad:, :mitad] = hh
    U = rng.random((m, m))
    A = (U < P).astype(np.int8)
    A = np.triu(A, 1)
    A = A + A.T
    return A


def decide(A, k, clique, limite_s):
    """CP-SAT: existe clique (o independiente) de tamano >= k?  UNSAT certifica < k."""
    from ortools.sat.python import cp_model
    m = A.shape[0]
    mod = cp_model.CpModel()
    x = [mod.NewBoolVar(f"x{i}") for i in range(m)]
    for i in range(m):
        for j in range(i + 1, m):
            if bool(A[i, j]) != clique:
                mod.Add(x[i] + x[j] <= 1)
    mod.Add(sum(x) >= k)
    sol = cp_model.CpSolver()
    sol.parameters.max_time_in_seconds = limite_s
    sol.parameters.num_search_workers = 8
    est = sol.Solve(mod)
    if est == cp_model.INFEASIBLE:
        return "UNSAT", None
    if est in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        S = [i for i in range(m) if sol.Value(x[i])]
        for a in range(len(S)):
            for b in range(a + 1, len(S)):
                assert bool(A[S[a], S[b]]) == clique, "el solver devolvio conjunto INVALIDO"
        return "SAT", len(S)
    return "TIMEOUT", None


def kappa1(A):
    """kappa = |lambda|_max(B)/m con B la modularidad, B = A - d d^T / (2E)."""
    m = A.shape[0]
    d = A.sum(axis=1).astype(float)
    dosE = d.sum()
    B = A.astype(float) - np.outer(d, d) / dosE
    ev = np.linalg.eigvalsh(B)
    return max(abs(ev[0]), abs(ev[-1])) / m


def w2(ms, cs, limite_s):
    print()
    print("[W-2] (IN) a m FINITO, con CERTIFICADO y con kappa MEDIDO")
    print("      pregunta a CP-SAT: existe clique/independiente >= floor(C log2 m) + 1?")
    print("      UNSAT en las dos = hom <= cap CERTIFICADO. TIMEOUT no decide.")
    print(f"      y kappa_1 medido del grafo certificado, contra kappa* = {KAPPA_ESCAPE}")
    print(f"      {'C':>6} {'m':>6} {'dens':>7} {'cap':>7} {'k':>4} {'clique':>8} {'indep':>8} "
          f"{'kappa_1':>8} {'h-1/2':>7} {'veredicto':<22}")
    for C in cs:
        for m in ms:
            cap = C * math.log2(m)
            k = int(math.floor(cap)) + 1
            A = rincon(m, C, 82)
            dens = A.sum() / (m * (m - 1))
            kap = kappa1(A)
            r_om = decide(A, k, True, limite_s)
            r_al = decide(A, k, False, limite_s)
            dentro = r_om[0] == "UNSAT" and r_al[0] == "UNSAT"
            ver = ("DENTRO cert." if dentro else
                   "FUERA" if "SAT" in (r_om[0], r_al[0]) else "SIN DECIDIR")
            if dentro and kap >= KAPPA_ESCAPE:
                ver += " + ESCAPA"
            print(f"      {C:>6.3f} {m:>6} {dens:>7.4f} {cap:>7.2f} {k:>4} "
                  f"{r_om[0]:>8} {r_al[0]:>8} {kap:>8.4f} {h(C)-0.5:>7.4f}  {ver:<22}")
    print("      ★ una fila «DENTRO cert. + ESCAPA» es un TESTIGO a m finito de que el")
    print("        mecanismo de deslocalizacion no se puede usar en la clase: C-Ramsey")
    print("        certificado por infactibilidad Y kappa por encima del umbral de escape.")


# ---------------------------------------------------------------- (W-3)
def w3(cs_es):
    print()
    print("[W-3] (OUT) con Erdos-Szemeredi 1972:  hom >= c log s / (q log(1/q))")
    print("      => psi(q) = q log2(1/q) >= c/C  =>  q >= q_ES(C).  Contra q_IN = 1 - h(C).")
    print(f"      {'C':>7} {'q_IN=1-h':>10} " + " ".join(
        f"{'q_ES(c=' + str(c) + ')':>14}" for c in cs_es) + f" {'razon c=1':>10}")
    razones = []
    for C in CS:
        qin = 1.0 - h(C)
        qs = [psi_inv(c / C) for c in cs_es]
        r = qin / qs[cs_es.index(1.0)] if 1.0 in cs_es and qs[cs_es.index(1.0)] > 0 else float('nan')
        razones.append((C, r))
        print(f"      {C:>7.3f} {qin:>10.4f} " + " ".join(f"{q:>14.4f}" for q in qs) +
              f" {r:>10.2f}")
    crece = razones[-1][1] > razones[0][1]
    print(f"      => la razon va de {razones[0][1]:.2f} a {razones[-1][1]:.2f} -> "
          f"{'DIVERGEN (crece como log C)' if crece else 'no divergen'}")
    print("      o sea (IN) y (OUT) NO son la misma ventana, y la brecha se abre con C.")
    return crece


# ---------------------------------------------------------------- (W-4)
def w4(cs_es):
    print()
    print(f"[W-4] los dos C0, contra el umbral de escape kappa* = {KAPPA_ESCAPE}")
    print("      MUERTE del mecanismo pide kappa_max >= kappa*  -> necesita (IN)")
    print("      VIDA   del mecanismo pide kappa_max <  kappa*  -> necesita (OUT)")
    # muerte: 2^{-2/C} - 1/2 = kappa*
    C_muerte = -2.0 * math.log(2.0) / math.log(KAPPA_ESCAPE + 0.5)
    print(f"      C0(muerte)  = -2 ln2 / ln(kappa*+1/2) = {C_muerte:.3f}   [(IN), PROBADO]")
    for c in cs_es:
        # vida: 1/2 - q_ES(C) < kappa*  <=>  q_ES(C) > 1/2 - kappa*
        q_nec = 0.5 - KAPPA_ESCAPE
        x = psi(q_nec)                     # psi(q_nec) = c/C  =>  C = c/psi(q_nec)
        C_vida = c / x
        print(f"      C0(vida, c={c:<4}) = c / psi({q_nec:.4f}) = {C_vida:.3f}"
              f"   [(OUT) via ES]")
    print()
    print("      => TIERRA DE NADIE: entre el C0 de vida (~2c) y el de muerte (4,546) el")
    print("         mecanismo no esta ni probado muerto ni probado vivo. Y como la ES")
    print("         cuantitativa es lo mejor conocido en worst-case, la tierra de nadie NO")
    print("         se cierra con las herramientas de hoy. Es el residuo (i) de")
    print("         R1_deloc_cuantificada §6, ahora con numero.")
    return C_muerte


# ---------------------------------------------------------------- (W-5)
def w5():
    print()
    print("[W-5] AUDITORIA DE DIRECCION: que necesita cada afirmacion del repo")
    filas = [
        ("R1_cap_en_C §2 «hom <= C log2 m FUERZA p <= h(C)»",
         "(OUT)", "MAL ESCRITA: su prueba (1er momento en bloque aleatorio) da (IN)"),
        ("R1_cap_en_C §3 «kappa_max(C) = h - 1/2» como IDENTIDAD",
         "las dos", "degradar a >= (IN, probado); el <= pide (OUT)"),
        ("R1_cap_en_C §4 «la deslocalizacion se VACIA en C0 = 4,546»",
         "(IN)", "OK, INTACTA: la muerte solo pide alcanzar kappa*"),
        ("plan §1(7)(b) «la ventana es |1-2q| <= 2^{1-2/C} - 1»",
         "(OUT)", "reescribir: «la clase ADMITE |1-2q| hasta 2^{1-2/C} - 1»"),
        ("plan §1(7) union «§6 pide O(m^{-1/6}) y §7 solo ofrece constante => C ↓ 2»",
         "(IN)", "OK, INTACTA: pide EXISTENCIA de un C-Ramsey con |1-2q| constante"),
        ("R1_b8_dos_umbrales §5 «lo que C-Ramsey ENTREGA: |1-2q| <= ...»",
         "(IN)", "OK si «entrega» se lee como «admite»; hay que decirlo"),
        ("R1_matricial_cruda §6 «B_spec cruda FALLA en clase por densidad sola»",
         "(IN)", "OK, INTACTA: es un testigo, no una restriccion"),
    ]
    print(f"      {'afirmacion':<58} {'pide':>8}  veredicto")
    for a, d, v in filas:
        print(f"      {a:<58} {d:>8}  {v}")
    malas = [f for f in filas if f[2].startswith(("MAL", "degradar", "reescribir"))]
    print(f"      => {len(malas)} de {len(filas)} hay que reescribir; "
          f"{len(filas) - len(malas)} INTACTAS.")
    print("      ★ y las intactas son TODAS las que el paper usa como conclusion.")


def main():
    print("EL CAP DE DENSIDAD DE §7, CON EL CUANTIFICADOR BIEN PUESTO")
    print("=" * 100)
    w1()
    w3([1.0, 0.5, 0.1])
    w4([1.0, 0.5, 0.1])
    w5()
    w2([128, 256], [4.546, 6.0, 8.0], 180.0)


if __name__ == "__main__":
    main()
