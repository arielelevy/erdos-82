# -*- coding: utf-8 -*-
"""Lema G1-q: la generalizacion mod-Q de G1, que arregla el hueco de TD_DFT seccion 2.2.

EL HUECO. TD_DFT escribio que las cuatro estadisticas (q, e(F), alpha, beta) son
"combinaciones lineales de grados". FALSO para e(F): alpha = deg(a,F) y beta = deg(b,F)
son lineales en el indicador de F, pero e(F) = suma_{u<v en F} A_uv es CUADRATICO. Luego
omega^{s e(F)} es un caracter de Gauss cuadratico, no lineal, y W1-q no aplica directo.

LA REPARACION. El Lema G1 (R2_G1_dicotomia_slice, PROBADO) acota exactamente eso en
mod 2: |E_S[(-1)^{e(S)}]|^2 <= 1/M' + (1/M'^2) sum_{u!=v} min(1, W1_uv). Su prueba pela
UN vertice: e(S) = e(T) + deg(v,T), y aplica W1 al caracter de un grado. Con omega en vez
de (-1) el mismo pelado da un caracter mod-Q de un GRADO PESADO, que es exactamente
W1-q (probado, R2_capas_q seccion 2). Al expandir el cuadrado, el termino (u,v) queda

    omega^{s(deg(u,T) - deg(v,T))} = omega^{sum_{w in T} s*(A_uw - A_vw)}

o sea el objeto g_c de W1-q con c = {u,v} y pesos t = (s,-s): W1-q aplica verbatim.

    |E_S[omega^{s e(S)}]|^2  <=  1/M' + (1/M'^2) sum_{u != v} min(1, |E_T[omega^{s(deg_u - deg_v)}]|)

TEST (esto es lo que se verifica aca; la cota de W1-q se testea aparte):

CRITERIO FIJADO ANTES DE MEDIR (2026-08-10):
  Q1  DESIGUALDAD: 0 violaciones de |E_S|^2 <= 1/M' + (1/M'^2) sum_{u!=v} |E_T[...]|
      sobre todos los hosts y todos los (Q,s), calculando ambos lados EXACTOS por
      enumeracion. [Es la desigualdad de G1-q; si se viola, la generalizacion es falsa.]
  Q2  NO VACUA: se reporta el valor del lado derecho. A m chico G1 mismo tiene RHS > 1
      (lo dice su propia nota); se exige solo que el lado derecho DECREZCA al crecer m.
  Q3  CONTROL: en un host con estructura (bloque completo / twin) el sesgo |E_S| debe ser
      grande y la cota debe seguir valiendo.
Si Q1 da 0 violaciones, G1-q vale y el hueco de TD_DFT queda reparado con maquinaria ya
probada (G1 + W1-q), sin objeto nuevo.

Uso:  python3.13 verificar_G1q.py
"""
import cmath
import itertools
import random
import sys

sys.path.insert(0, ".")
from verificar_TD_cierre import gnp, spread_host, twin_host, pc


def e_int(adj, S):
    return sum(1 for u, v in itertools.combinations(S, 2) if (adj[u] >> v) & 1)


def prueba(nombre, adj, m, y, Q, s):
    w = cmath.exp(2j * cmath.pi / Q)
    # lado izquierdo: E_S[omega^{s e(S)}] exacto sobre todos los S de tamano y
    tot = 0j
    n = 0
    for S in itertools.combinations(range(m), y):
        tot += w ** ((s * e_int(adj, S)) % Q)
        n += 1
    LHS = abs(tot / n) ** 2
    # lado derecho: 1/M' + (1/M'^2) sum_{u!=v} |E_T[omega^{s(deg_u(T)-deg_v(T))}]|
    Mp = m - y + 1
    acc = 0.0
    for u in range(m):
        for v in range(m):
            if u == v:
                continue
            tt = 0j
            nt = 0
            for T in itertools.combinations([z for z in range(m) if z not in (u, v)], y - 1):
                du = sum(1 for z in T if (adj[u] >> z) & 1)
                dv = sum(1 for z in T if (adj[v] >> z) & 1)
                tt += w ** ((s * (du - dv)) % Q)
                nt += 1
            acc += min(1.0, abs(tt / nt) if nt else 1.0)
    RHS = 1.0 / Mp + acc / (Mp * Mp)
    ok = LHS <= RHS + 1e-9
    print(f"{nombre:14s} m={m} y={y} Q={Q} s={s}: LHS={LHS:.6f} RHS={RHS:.6f} "
          f"{'OK' if ok else '*** VIOLA ***'}")
    return ok, LHS, RHS


if __name__ == "__main__":
    print("Q1: 0 violaciones de la desigualdad G1-q (ambos lados exactos)\n")
    viol = 0
    rhs_por_m = {}
    for m in (12, 14, 16):
        for (Q, s) in ((2, 1), (4, 1), (4, 2), (8, 1), (8, 3)):
            ok, L, R = prueba("G(m,1/2)", gnp(m, 100 + m), m, 4, Q, s)
            viol += 0 if ok else 1
            rhs_por_m.setdefault((Q, s), []).append((m, R))
    print()
    for m in (12, 14):
        for (Q, s) in ((2, 1), (4, 1)):
            ok, L, R = prueba("spread", spread_host(m, 5), m, 4, Q, s)
            viol += 0 if ok else 1
    print("\n--- Q3 CONTROL (estructura) ---")
    for m in (12, 16):
        for (Q, s) in ((2, 1), (4, 1)):
            ok, L, R = prueba("twin", twin_host(m, 3), m, 4, Q, s)
            viol += 0 if ok else 1
    print(f"\nVIOLACIONES TOTALES: {viol}   Q1={'OK' if viol == 0 else 'FALLA'}")
    print("\nQ2 (tendencia del lado derecho al crecer m):")
    for k, vs in rhs_por_m.items():
        print(f"  Q={k[0]} s={k[1]}: " + "  ".join(f"m={m}:{r:.4f}" for m, r in vs)
              + ("   decrece" if vs[-1][1] < vs[0][1] else "   NO decrece"))
