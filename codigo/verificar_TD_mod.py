# -*- coding: utf-8 -*-
"""Lema TD-MOD: el sesgo mod-q es combinacion exacta de los sesgos mod-2 (H_w).

IDENTIDAD. Sea c un conjunto de vertices, t: c -> Z_q \\ {0}, y
    g(u) = sum_{v in c} t_v A_{uv}  (mod q),     ghat1 = sum_u omega^{g(u)}.
Como A_{uv} en {0,1}:  omega^{t_v A_{uv}} = a_v + b_v chi_v(u)  con
    a_v = (1+omega^{t_v})/2,  b_v = (1-omega^{t_v})/2,  chi_v(u) = (-1)^{A_uv}
(se comprueba en A=0 y A=1). Multiplicando sobre v en c y sumando sobre u:

    ghat1 = sum_{J subset c} (prod_{v in J} b_v)(prod_{v not in J} a_v) * S_J,
    S_J = sum_u chi_J(u)   <-- el sesgo (H_w) de orden |J|, mod 2.

Y como |a_v| = |cos(pi t_v/q)| <= cos(pi/q)  y  |b_v| = |sin(pi t_v/q)| <= 1:

    |ghat1|/M  <=  cos(pi/q)^{|c|}  +  sum_{J != vacio} cos(pi/q)^{|c|-|J|} |S_J|/M

=> (H_w-q) [ghat1 en el piso] se DEDUCE del perfil mod-2 [todos los |S_J|/M chicos].
   Para q=3, cos(pi/3) = 1/2: el primer termino es 2^{-|c|} = m^{-c} y el factor de
   amplificacion es (1+1/2)^{|c|} = 1.5^y = m^{0.585c}: basta |S_J|/M <= m^{-rho} con
   rho > 0.585c (rho > 0.305 en c = 0.52).

CRITERIO FIJADO ANTES DE MEDIR (2026-08-10):
  M1  IDENTIDAD EXACTA: |ghat1 - suma de la formula| <= 1e-9 en todos los casos.
  M2  COTA: |ghat1|/M <= cos(pi/q)^{|c|} + suma_{J != 0} cos^{|c|-|J|} |S_J|/M, siempre.
  M3  NO VACUA: en hosts sanos el lado derecho debe ser << 1 (si diera >= 1 la cota no
      dice nada). Se reporta el valor.
  M4  CONTROL: en un host con estructura modular (blow-up) ghat1/M debe ser grande Y la
      cota debe seguir valiendo (M2) con el lado derecho tambien grande.

Uso:  python3.13 verificar_TD_mod.py
"""
import cmath
import itertools
import random
import sys

sys.path.insert(0, ".")
from verificar_TD_cierre import gnp, spread_host, twin_host, pc

NPL = 40


def prueba(nombre, adj, m, q, csize, seed):
    rng = random.Random(seed)
    w = cmath.exp(2j * cmath.pi / q)
    errI = 0.0
    viol = 0
    lados = []
    ghs = []
    for _ in range(NPL):
        c = rng.sample(range(m), csize)
        t = [rng.randrange(1, q) for _ in c]
        Om = [u for u in range(m) if u not in c]
        M = len(Om)
        # ghat1 directo
        gh = sum(w ** (sum(t[i] * ((adj[u] >> v) & 1) for i, v in enumerate(c)) % q)
                 for u in Om)
        ghs.append(abs(gh) / M)
        # formula: suma sobre J de (prod b)(prod a) S_J
        a = [(1 + w ** ti) / 2 for ti in t]
        b = [(1 - w ** ti) / 2 for ti in t]
        tot = 0j
        lado = 0.0
        cosq = abs(cmath.cos(cmath.pi / q))
        for r in range(csize + 1):
            for J in itertools.combinations(range(csize), r):
                Jm = 0
                for i in J:
                    Jm |= 1 << c[i]
                S_J = sum(1 if not (pc(adj[u] & Jm) & 1) else -1 for u in Om)
                coef = 1 + 0j
                for i in range(csize):
                    coef *= b[i] if i in J else a[i]
                tot += coef * S_J
                if r == 0:
                    lado += cosq ** csize
                else:
                    lado += cosq ** (csize - r) * abs(S_J) / M
        errI = max(errI, abs(tot - gh))
        lados.append(lado)
        if abs(gh) / M > lado + 1e-9:
            viol += 1
    lados.sort(); ghs.sort()
    print(f"{nombre:16s} m={m} q={q} |c|={csize}: err_identidad={errI:.2e} "
          f"{'M1 OK' if errI < 1e-9 else 'M1 FALLA':9s} | violaciones cota={viol} "
          f"{'M2 OK' if viol == 0 else 'M2 FALLA':9s} | "
          f"|g1|/M med={ghs[len(ghs)//2]:.4f}  lado_der med={lados[len(lados)//2]:.4f}")


if __name__ == "__main__":
    print("M1: identidad exacta.  M2: la cota.  M3: no vacua.  M4: control.\n")
    for q in (3, 4, 5):
        for cs in (3, 4, 5):
            prueba("G(64,1/2)", gnp(64, 7), 64, q, cs, 2000 + 10 * q + cs)
    print()
    for q in (3, 4):
        prueba("spread(64)", spread_host(64, 7), 64, q, 4, 2100 + q)
    print("\n--- M4 CONTROL (estructura) ---")
    for q in (3, 4):
        prueba("twin(64)", twin_host(64, 8), 64, q, 4, 2200 + q)
