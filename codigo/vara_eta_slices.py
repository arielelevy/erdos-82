"""Lema eta+/- (candidato): |feas(F)| <= 1, eta_F in {0,+1,-1}, y el signo es constante
por sub-rebanada (Delta, pa).

DERIVACION (a testear, no a creer). En el objeto de exacto_w2.jl (= TD-F' especializado,
validado digito a digito contra p1_puro):
  - candidatos: pb = pa + Delta con Delta = alpha - beta  =>  |Delta| >= 2 no deja candidato;
    Delta = +1 deja solo (0,1); Delta = -1 deja solo (1,0); Delta = 0 deja (0,0) y (1,1).
  - ambos admisibles con Delta = 0 es IMPOSIBLE: las dos ventanas juntas fuerzan
    t^(pa=0)_i = 0 para todo i, y la condicion de suma del candidato (0,0) pide
    Sum t = alpha + 1 >= 1. Contradiccion.
  => a lo sumo UN (pa,pb) admisible por F  =>  eta_F in {0, +-1}  (el +-2 NUNCA ocurre)
  => sobre la familia compatible, eta_F(tau) = (-1)^{(w+tau1)pa + tau2*pb} con (pa,pb)
     funcion SOLO de la sub-rebanada (Delta, pa)  =>  T = Sum_{4 rebanadas} sigma * S.

QUE CAMBIA SI PASA: el "controlar eta_F" de (1r) (PARA_CERRAR_RAM_2026-08-23 S3(B)) se
disuelve: no hay correlacion eta-sigma que acotar; el precio x3 medido en TD_eslabon_eta
E2 es TODO de la ventana (la familia), no de los valores de eta.

CRITERIOS, FIJADOS ANTES DE CORRER
 (L1) VERDAD: #admisibles in {0,1} en TODAS las configuraciones (k<=5 exhaustivo,
      k=6 muestreado). UNA configuracion con 2 admisibles y el lema es FALSO: se reporta
      la configuracion y se aborta.
 (L2) el admisible observado es el predicho por (Delta, ventana):
      Delta=+1 -> (0,1) ; Delta=-1 -> (1,0) ; Delta=0 -> (0,0) o (1,1) ; |Delta|>=2 -> nada.
 (L3) CONTROL (verdad de referencia): NUM[tau]/DEN reconstruidos por rebanadas
      (T = Sum sigma_rebanada * S_rebanada, DEN = #compat) deben coincidir EXACTO (enteros)
      con el computo directo estilo exacto_w2, y las anclas publicadas deben reproducirse:
      w=1 tau=0: k=3 -> 0.116279, k=4 -> 0.064378, k=5 -> 0.111111
      w=2 tau=0: k=4 -> 0.021459, k=5 -> 0.000348   (exacto_w2_2026-08-16 / vara_krawtchouk S7)
"""

import itertools
import random

random.seed(82)


def enum_configs(k, exhaustive=True, samples=0):
    """Genera (deg, am, bm) del ensemble de exacto_w2."""
    pares = [(i, j) for i in range(k) for j in range(i + 1, k)]
    npar = len(pares)
    if exhaustive:
        Es = range(1 << npar)
    else:
        Es = (random.getrandbits(npar) for _ in range(samples))
    for E in Es:
        deg = [0] * k
        for idx, (i, j) in enumerate(pares):
            if (E >> idx) & 1:
                deg[i] += 1
                deg[j] += 1
        if exhaustive:
            ams = range(1 << k)
            bms_all = True
        else:
            ams = [random.getrandbits(k)]
            bms_all = False
        for am in ams:
            bms = range(1 << k) if (exhaustive or bms_all) else [random.getrandbits(k)]
            if not exhaustive:
                bms = [random.getrandbits(k)]
            for bm in bms:
                yield deg, am, bm


def admisibles(k, deg, am, bm):
    """Lista de (pa, pb, t) admisibles, estilo exacto_w2."""
    alpha = bin(am).count("1")
    beta = bin(bm).count("1")
    out = []
    for pa in (0, 1):
        for pb in (0, 1):
            q = alpha + pa
            if beta + pb != q:
                continue
            s = 0
            ok = True
            for i in range(k):
                ti = q + 1 - (deg[i] + ((am >> i) & 1) + ((bm >> i) & 1))
                if ti not in (0, 1):
                    ok = False
                    break
                s += ti
            if not ok or s + pa + pb != q + 1:
                continue
            out.append((pa, pb))
    return out


def corrida(k, w, exhaustive=True, samples=0):
    NUM_dir = [0] * 4
    NUM_slc = [0] * 4
    DEN = 0
    fallas_L1 = []
    fallas_L2 = []
    compat = 0
    vistos_eta = set()
    for deg, am, bm in enum_configs(k, exhaustive, samples):
        adm = admisibles(k, deg, am, bm)
        alpha = bin(am).count("1")
        beta = bin(bm).count("1")
        delta = alpha - beta
        # (L1)
        if len(adm) > 1:
            fallas_L1.append((tuple(deg), am, bm, adm))
            if len(fallas_L1) > 3:
                return None, fallas_L1, fallas_L2, None
            continue
        # (L2)
        if adm:
            pa, pb = adm[0]
            pred = {1: [(0, 1)], -1: [(1, 0)], 0: [(0, 0), (1, 1)]}.get(delta, [])
            if (pa, pb) not in pred:
                fallas_L2.append((tuple(deg), am, bm, delta, adm))
        elif abs(delta) >= 2:
            pass  # predicho: nada. OK.
        if not adm:
            continue
        compat += 1
        # signo del caracter (identico a exacto_w2)
        sdeg = sum(deg[:w])
        sa = sum((am >> i) & 1 for i in range(w))
        expo = (sdeg + alpha - sa) if (w % 2 == 1) else sdeg
        sg = -1 if (expo & 1) else 1
        pa, pb = adm[0]
        for tau in range(4):
            t1, t2 = tau & 1, (tau >> 1) & 1
            bit = ((w + t1) * pa + t2 * pb) & 1
            eta = -1 if bit else 1
            vistos_eta.add(eta)
            NUM_dir[tau] += eta * sg
            # via rebanada: sigma depende SOLO de (delta, pa) -- mismo eta por construccion
            # del lema; se recomputa desde (delta, pa) para que el test tenga dientes
            pa_r, pb_r = {1: (0, 1), -1: (1, 0)}.get(delta, (pa, pa))
            bit_r = ((w + t1) * pa_r + t2 * pb_r) & 1
            NUM_slc[tau] += (-1 if bit_r else 1) * sg
        DEN += 1
    return (NUM_dir, NUM_slc, DEN, compat, vistos_eta), fallas_L1, fallas_L2, delta


ANCLAS = {(3, 1): 0.116279, (4, 1): 0.064378, (5, 1): 0.111111,
          (4, 2): 0.021459, (5, 2): 0.000348}


def main():
    print("== Lema eta+/-: |feas| <= 1 y eta in {0,+-1} constante por sub-rebanada ==\n")
    total_L1 = total_L2 = 0
    for k in (3, 4, 5):
        for w in (1, 2):
            res, f1, f2, _ = corrida(k, w, exhaustive=True)
            if res is None:
                print(f"k={k} w={w}  !! (L1) FALLA: 2 admisibles en {f1[:2]}  -> LEMA FALSO")
                total_L1 += len(f1)
                continue
            NUM_dir, NUM_slc, DEN, compat, etas = res
            total_L1 += len(f1)
            total_L2 += len(f2)
            iguales = NUM_dir == NUM_slc
            r0 = abs(NUM_dir[0]) / DEN if DEN else float("nan")
            ancla = ANCLAS.get((k, w))
            ok_ancla = (ancla is None) or abs(r0 - ancla) < 5e-6
            print(f"k={k} w={w}  compat={compat:>8}  etas_vistos={sorted(etas)}  "
                  f"L1_fallas={len(f1)}  L2_fallas={len(f2)}  "
                  f"NUM_dir==NUM_slc: {iguales}  ratio(tau=0)={r0:.6f}"
                  + (f"  ancla={ancla}  {'OK' if ok_ancla else '!! DISCREPA'}" if ancla else ""))
    # k = 6 muestreado
    for w in (1, 2):
        res, f1, f2, _ = corrida(6, w, exhaustive=False, samples=300000)
        if res is None:
            print(f"k=6 w={w}  !! (L1) FALLA en muestreo: {f1[:2]}")
            total_L1 += len(f1)
        else:
            NUM_dir, NUM_slc, DEN, compat, etas = res
            total_L1 += len(f1)
            total_L2 += len(f2)
            print(f"k=6 w={w}  (muestreo 300k grafos)  compat={compat:>8}  "
                  f"etas_vistos={sorted(etas)}  L1_fallas={len(f1)}  L2_fallas={len(f2)}  "
                  f"NUM_dir==NUM_slc: {NUM_dir == NUM_slc}")
    print(f"\n(L1) configuraciones con 2 admisibles: {total_L1}"
          + ("  -> LEMA FALSO" if total_L1 else "   ==> |feas| <= 1 EN TODAS: eta in {0,+-1}"))
    print(f"(L2) admisible distinto del predicho:  {total_L2}"
          + ("  -> prediccion mal derivada" if total_L2 else
             "   ==> (pa,pb) = f(Delta, ventana), 4 sub-rebanadas"))


if __name__ == "__main__":
    main()
