"""
audit_combinatorial.py — AUDITORIA: revisar cada afirmacion del ataque buscando huecos.

No repite test_all_claims.py (que verifica que los lemas SEAN ciertos). Esto audita cosas
distintas: si las cotas son AJUSTADAS o flojas, si las atribuciones son correctas, y si las
implicaciones que declaramos se sostienen numericamente.

AUDITORIA 1 — ¿es ajustado el corolario del cruce, o pierde?
  El corolario dice F(G) >= M_{q*} con q* = min{q : M_q <= q}. Nunca chequeamos si la
  desigualdad es floja. Si pierde mucho, el marco entero esta perdiendo informacion.

AUDITORIA 2 — ¿de donde viene REALMENTE la base en q=2?
  CLAUDE.md dice "el caso q=2 de MD es exactamente Ferber-Krivelevich". Eso hay que revisarlo:
  MD en q=2 pide un subgrafo inducido lineal con todos los grados ≡ MISMO valor mod 2. Todo-par
  sirve, y eso es GALLAI (n/2, elemental, algebra lineal F_2). FK prueba todo-IMPAR, que es mas
  dificil y da n/10000. Para MD, Gallai es 5000 veces mejor Y mas elemental.

AUDITORIA 3 — calibracion del diccionario del exponente.
  f(n) >= n^{1/(1+log_2 C)}. Se chequea que C=2 reproduzca el n^{1/2} de AKS y C=sqrt(2) el
  n^{2/3} de KSW, y que MD (que fuerza C=2) de exactamente Omega(sqrt n).

AUDITORIA 4 — ¿existe siempre q*? ¿y la escalera es monotona en potencias de 2?

AUDITORIA 5 — margen real sobre Gallai: cuanto mas que n/2 da M_2 en los extremales.
"""
import json
import io
import glob
import math
import numpy as np

from modular_ladder import compute_Mq, is_q_modular
from solver_ilp import f_ilp_for_degree_witness

findings = []


def hole(sev, txt):
    findings.append((sev, txt))
    print("  [%s] %s" % (sev, txt), flush=True)


def load_graphs():
    out = []
    for p in sorted(glob.glob("resultados_funsearch/*.json")):
        try:
            d = json.load(io.open(p, encoding="utf-8"))
        except Exception:
            continue
        if not isinstance(d, dict) or "best_graph_upper" not in d:
            continue
        up = np.array(d["best_graph_upper"], dtype=int)
        if up.ndim != 2 or up.shape[0] != up.shape[1] or up.shape[0] < 8:
            continue
        G = up + up.T
        F = d.get("best_F", d.get("best_F_upper", d.get("verified_F")))
        out.append((p.split("/")[-1], G, F))
    return out


def exact_F(G, tlim=90.0):
    md = int(G.sum(1).max())
    best = 1
    for deg in range(md + 1):
        sz, _ = f_ilp_for_degree_witness(G, deg, time_limit=tlim, lower_bound=0)
        best = max(best, sz)
    return best


if __name__ == "__main__":
    from joblock import single_instance
    single_instance(__file__)

    print("=" * 78)
    print("AUDITORIA 1: ¿es AJUSTADO el corolario del cruce F(G) >= M_{q*}?")
    print("  (nunca se chequeo si la desigualdad pierde)")
    print()
    graphs = load_graphs()
    print("  %-28s %4s | %4s %4s %4s %4s | %3s %4s | %s" %
          ("grafo", "n", "M2", "M4", "M8", "M16", "q*", "F", "F - M_{q*}"))
    print("  " + "-" * 82)
    tight = 0
    total = 0
    rows = []
    for name, G, Fdecl in graphs:
        n = G.shape[0]
        if n > 30:
            continue
        M = {q: compute_Mq(G, q, time_limit=60.0) for q in [2, 4, 8, 16, 32]}
        qstar = None
        for q in [2, 4, 8, 16, 32]:
            if M[q] <= q:
                qstar = q
                break
        F = exact_F(G)
        if qstar is None:
            hole("HUECO", "%s: no se hallo q* con q <= 32 (M_32=%d)" % (name, M[32]))
            continue
        gap = F - M[qstar]
        total += 1
        if gap == 0:
            tight += 1
        print("  %-28s %4d | %4d %4d %4d %4d | %3d %4d | %+d %s" %
              (name[:28], n, M[2], M[4], M[8], M[16], qstar, F, gap,
               "<-- AJUSTADO" if gap == 0 else ""))
        rows.append({"grafo": name, "n": n, "M2": M[2], "M4": M[4], "M8": M[8], "M16": M[16],
                     "qstar": qstar, "M_qstar": M[qstar], "F": F, "gap": int(gap)})
        # chequeo de sanidad: el testigo del cruce DEBE ser regular
        if M[qstar] > qstar:
            hole("HUECO", "%s: M_{q*}=%d > q*=%d, el criterio terminal no aplica" %
                 (name, M[qstar], qstar))
    print()
    if total and tight == total:
        print("  RESULTADO: el corolario es EXACTAMENTE AJUSTADO en %d/%d grafos (F = M_{q*})."
              % (tight, total))
        print("  El marco del cruce no pierde nada en los extremales que tenemos: no es solo una")
        print("  cota inferior, da el valor exacto. Fuerte validacion del enfoque.")
    elif total:
        print("  RESULTADO: ajustado en %d/%d. Perdida media %.2f." %
              (tight, total, sum(r["gap"] for r in rows) / max(len(rows), 1)))

    print()
    print("=" * 78)
    print("AUDITORIA 2: ¿de donde viene la base en q=2, Gallai o Ferber-Krivelevich?")
    print()
    print("  MD en q=2 pide: subgrafo inducido lineal con todos los grados ≡ MISMO valor mod 2.")
    print("  - Gallai (todo-PAR):  M_2 >= n/2      = 0.5 n     elemental, algebra lineal F_2")
    print("  - FK     (todo-IMPAR): >= n/10000     = 0.0001 n  dificil, 20 paginas")
    print()
    print("  Todo-par YA satisface 'mismo valor mod 2'. Para MD, Gallai es 5000x mejor.")
    hole("ATRIBUCION",
         "CLAUDE.md dice 'el caso q=2 de MD es exactamente FK'. Es incorrecto: el caso q=2 "
         "sale de GALLAI (n/2, elemental), no de FK (n/10000, dificil). FK aporta el METODO "
         "(la arquitectura de dicotomia que intentamos levantar), no el enunciado.")
    print()
    print("  Consecuencia doble:")
    print("   (+) la base de MD es MAS solida y mas elemental de lo que decia el writeup")
    print("   (-) 'MD generaliza un teorema probado difícil' se debilita: en q=2 el teorema que")
    print("       generaliza es elemental. El salto real sigue siendo q>=3.")
    # verificacion numerica del margen
    print()
    slack = []
    for name, G, F in graphs:
        n = G.shape[0]
        if n > 30:
            continue
        m2 = compute_Mq(G, 2, time_limit=60.0)
        slack.append((name, n, m2, m2 / n))
        if m2 < math.ceil(n / 2):
            hole("HUECO", "%s: M_2=%d < ceil(n/2)=%d, contradice Gallai" %
                 (name, m2, math.ceil(n / 2)))
    if slack:
        print("  Margen medido sobre la garantia de Gallai (0.500):")
        for name, n, m2, r in slack:
            print("    %-28s n=%2d  M_2=%2d  M_2/n=%.3f  (margen +%.0f%%)" %
                  (name[:28], n, m2, r, 100 * (r - 0.5)))
        print("  media M_2/n = %.3f" % (sum(r for _, _, _, r in slack) / len(slack)))

    print()
    print("=" * 78)
    print("AUDITORIA 3: calibracion del diccionario f(n) >= n^{1/(1+log2 C)}")
    print()
    for C, esperado, quien in [(2.0, 0.5, "AKS n^(1/2), cota SUPERIOR probada"),
                               (math.sqrt(2), 2 / 3, "KSW n^(2/3) en aleatorios"),
                               (4.0, 1 / 3, "-")]:
        e = 1 / (1 + math.log2(C))
        ok = abs(e - esperado) < 1e-9
        print("  C=%.4f -> exponente %.4f  (esperado %.4f) %s   %s" %
              (C, e, esperado, "OK" if ok else "DISCREPA", quien))
        if not ok:
            hole("HUECO", "el diccionario no calibra en C=%.3f: da %.4f, esperado %.4f" %
                 (C, e, esperado))
    print()
    print("  MD implica C=2 exacto (M_q >= cn/q => M_2q >= (cn/q)/2), luego:")
    print("    cruce en cn/q* ~ q*  =>  q* ~ sqrt(cn)  =>  F >= M_{q*} >= cn/q* ~ sqrt(cn)")
    print("  o sea MD => f(n) = Omega(sqrt n), que con AKS da n^{1/2 +- o(1)}. Consistente.")
    print("  Y sqrt(n)/log n -> infinito, asi que MD resolveria #82. Consistente.")
    print()
    print("  Umbral: C = polylog => exponente Theta(1/loglog n); C = n^eps => exponente -> 0.")
    for a in [1, 4, 12]:
        for nn in [10 ** 6, 10 ** 12]:
            C = math.log(nn) ** a
            print("    C=log^%d n con n=1e%d: C=%.1f -> exponente %.4f -> f >= n^%.4f = %.1f" %
                  (a, int(math.log10(nn)), C, 1 / (1 + math.log2(C)),
                   1 / (1 + math.log2(C)), nn ** (1 / (1 + math.log2(C)))))

    print()
    print("=" * 78)
    print("AUDITORIA 4: ¿existe siempre q*? ¿monotonia en potencias de 2?")
    print()
    print("  q* existe: M_q <= n siempre, y para q > n se tiene M_q = F <= n < q. Luego el")
    print("  conjunto {q : M_q <= q} no es vacio y q* <= n+1. PROBADO, no hace falta medir.")
    bad_mono = 0
    for name, G, F in graphs:
        n = G.shape[0]
        if n > 26:
            continue
        M = [compute_Mq(G, q, time_limit=45.0) for q in [2, 4, 8, 16]]
        for i in range(len(M) - 1):
            if M[i] < M[i + 1]:
                bad_mono += 1
                hole("HUECO", "%s: escalera no monotona, M_%d=%d < M_%d=%d" %
                     (name, 2 ** (i + 1), M[i], 2 ** (i + 2), M[i + 1]))
    if bad_mono == 0:
        print("  monotonia M_2 >= M_4 >= M_8 >= M_16 verificada en todos los grafos auditados.")
        print("  (es teorema: todo 2q-modular es q-modular; la medicion solo confirma el solver)")

    print()
    print("=" * 78)
    print("RESUMEN DE LA AUDITORIA")
    print()
    if not findings:
        print("  sin hallazgos")
    else:
        for sev, txt in findings:
            print("  [%s] %s" % (sev, txt))
    json.dump({"cruce": rows, "hallazgos": [{"sev": s, "txt": t} for s, t in findings]},
              open("resultados_funsearch/audit_combinatorial.json", "w"), indent=2)
    print()
    print("  huecos reales: %d | atribuciones a corregir: %d" %
          (sum(1 for s, _ in findings if s == "HUECO"),
           sum(1 for s, _ in findings if s == "ATRIBUCION")))
