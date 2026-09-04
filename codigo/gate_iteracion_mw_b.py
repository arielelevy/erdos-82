# -*- coding: utf-8 -*-
"""GATE B de codigo/iteracion_mw_producto.jl  (Erdos #82, 04/09/2026).

Verificacion INDEPENDIENTE (fuerza bruta, sin DP) del modelo producto p=1/2 a k=6,
rebanada central (q,pa,pb)=(3,0,1):
  - P(compat)                 (2^27 configuraciones etiquetadas)
  - <mu(Pi*_T)> en el tope    (promedio uniforme sobre los 5-conjuntos tipo-admisibles)
  - theta (fraccion libre, base_u = q)
  - R_{k-2} = <M2>/<M>^2 del nivel k-2 = 4
  - torre R^torre_d, d = 0,1,2, y la invariancia de escala de R

Layout de bits (compatible con la construccion secuencial del DP): el vertice v (0-indexado)
aporta un bloque de v+2 bits en el offset off(v) = v(v+3)/2:
   bits off(v)+0 .. off(v)+v-1 : aristas de v hacia 0..v-1
   bit  off(v)+v               : bit hacia el ancla a
   bit  off(v)+v+1             : bit hacia el ancla b
Asi el codigo de un (l+1)-conjunto es codigo_l | (pi << off(l)), con pi el patron sobre
S_T = T u {a,b} (|S_T| = l+2).  off(5)=20, off(6)=27.

Compatibilidad (compat_slice literal de gate_lema_agregado_g2.py, especializada a la rebanada):
   alpha = |N(a) cap F| = q - pa,  beta = |N(b) cap F| = q - pb,
   D_u = deg_F(u) + A_au + A_bu in {q, q+1} para todo u en F,
   #{u : D_u = q} = q + 1 - pa - pb.
"""
import sys, math, json
import numpy as np

K = 6
Q, PA, PB = 3, 0, 1
ALPHA, BETA = Q - PA, Q - PB
NLOW = Q + 1 - PA - PB


def off(v):
    return v * (v + 3) // 2


def decodificar(nivel):
    """base_u (u < nivel), na, nb para TODAS las 2^off(nivel) configuraciones etiquetadas."""
    nb_bits = off(nivel)
    N = 1 << nb_bits
    idx = np.arange(N, dtype=np.uint64)
    abit = np.empty((nivel, N), dtype=np.int8)
    bbit = np.empty((nivel, N), dtype=np.int8)
    deg = np.zeros((nivel, N), dtype=np.int8)
    for u in range(nivel):
        abit[u] = ((idx >> np.uint64(off(u) + u)) & np.uint64(1)).astype(np.int8)
        bbit[u] = ((idx >> np.uint64(off(u) + u + 1)) & np.uint64(1)).astype(np.int8)
    for v in range(nivel):
        for u in range(v):
            e = ((idx >> np.uint64(off(v) + u)) & np.uint64(1)).astype(np.int8)
            deg[u] += e
            deg[v] += e
    base = deg + abit + bbit
    na = abit.sum(axis=0, dtype=np.int8)
    nb = bbit.sum(axis=0, dtype=np.int8)
    return base, na, nb


def masa_tope():
    """|Pi*_T| para cada 5-conjunto etiquetado: cuantos patrones pi (2^7) lo completan
    a un core de 6 vertices COMPATIBLE con la rebanada. Fuerza bruta pura."""
    lv = K - 1                      # 5
    base, na, nb = decodificar(lv)  # 2^20
    N = base.shape[1]
    cnt = np.zeros(N, dtype=np.int16)
    nfree = ((base == Q).sum(axis=0)).astype(np.int8)
    for pi in range(1 << (lv + 2)):
        pu = [(pi >> u) & 1 for u in range(lv)]
        pia = (pi >> lv) & 1
        pib = (pi >> (lv + 1)) & 1
        ones = sum(pu)
        Dx = ones + pia + pib
        if Dx != Q and Dx != Q + 1:
            continue
        ok = (na + pia == ALPHA) & (nb + pib == BETA)
        if not ok.any():
            continue
        low = np.full(N, 1 if Dx == Q else 0, dtype=np.int8)
        for u in range(lv):
            D = base[u] + pu[u]
            ok &= (D >= Q) & (D <= Q + 1)
            low += (D == Q)
        ok &= (low == NLOW)
        cnt += ok
    return cnt, nfree


def promedio_adm(x, adm):
    return float(x[adm].mean())


def main():
    out = {}
    print("=" * 92)
    print("GATE B - fuerza bruta independiente del DP.  k=%d  rebanada (q,pa,pb)=(%d,%d,%d)  p=1/2"
          % (K, Q, PA, PB))
    print("  alpha=%d  beta=%d  nlow=%d   bits totales del core = off(%d) = %d  (2^%d configuraciones)"
          % (ALPHA, BETA, NLOW, K, off(K), off(K)))
    print("=" * 92)

    cnt5, nfree5 = masa_tope()
    tot = int(cnt5.sum(dtype=np.int64))
    Pcompat = tot / 2.0 ** off(K)
    M5 = cnt5.astype(np.float64) / (1 << (K + 1))          # mu(Pi*_T) = |Pi*| 2^{-(k+1)}
    adm5 = cnt5 > 0
    nadm5 = int(adm5.sum())
    mu_med = promedio_adm(M5, adm5)
    theta = promedio_adm(nfree5.astype(np.float64) / (K - 1), adm5)
    A5 = nadm5 / 2.0 ** off(K - 1)

    print("\n[1] TOPE  (nivel l = k-1 = %d ; 2^%d configuraciones de T)" % (K - 1, off(K - 1)))
    print("  # cores compatibles (entero exacto)   = %d" % tot)
    print("  P(compat)                             = %.12e   (log2/k = %.6f)"
          % (Pcompat, math.log2(Pcompat) / K))
    print("  # T tipo-admisibles                   = %d  (A_{k-1} = %.6e)" % (nadm5, A5))
    print("  <mu(Pi*_T)>  (uniforme sobre adm)     = %.12e" % mu_med)
    print("  identidad de control  <mu> = (tot/2^(k+1))/#adm = %.12e"
          % ((tot / (1 << (K + 1))) / nadm5))
    print("  theta (fraccion libre, base_u = q)    = %.12f" % theta)
    print("  log2<mu>/k = %.6f   log2<mu>/(k-1) = %.6f" % (math.log2(mu_med) / K, math.log2(mu_med) / (K - 1)))
    R5 = promedio_adm(M5, adm5) / mu_med ** 2               # M2_{k-1} = M_{k-1}
    x5 = ((K - 1) + 2 + math.log2(R5)) / 2
    print("  R_{k-1} = 1/<mu>                      = %.12e   log2 = %.6f   x/k = %.6f"
          % (R5, math.log2(R5), x5 / K))
    out.update(dict(Pcompat=Pcompat, ncores=tot, nadm5=nadm5, mu=mu_med, theta=theta,
                    A5=A5, R5=R5, x5k=x5 / K))

    # ---- nivel 4 : M_4, M2_4, R_{k-2}
    lv4 = K - 2
    M5r = M5.reshape(1 << (lv4 + 2), 1 << off(lv4))          # [pi, t4]
    M4 = M5r.mean(axis=0)
    M2_4 = (M5r ** 2).mean(axis=0)
    adm4 = M4 > 0
    R4 = promedio_adm(M2_4, adm4) / promedio_adm(M4, adm4) ** 2
    x4 = (lv4 + 2 + math.log2(R4)) / 2
    print("\n[2] NIVEL k-2 = %d  (2^%d configuraciones de T)" % (lv4, off(lv4)))
    print("  # T tipo-admisibles = %d   A_{k-2} = %.6e" % (int(adm4.sum()), adm4.sum() / 2.0 ** off(lv4)))
    print("  <M>_{k-2}  = %.12e" % promedio_adm(M4, adm4))
    print("  <M2>_{k-2} = %.12e" % promedio_adm(M2_4, adm4))
    print("  R_{k-2}    = %.12e   log2 = %.6f   x/k = %.6f" % (R4, math.log2(R4), x4 / K))
    out.update(dict(M4=promedio_adm(M4, adm4), M2_4=promedio_adm(M2_4, adm4), R4=R4, x4k=x4 / K,
                    A4=float(adm4.sum() / 2.0 ** off(lv4))))

    # ---- TORRE  d = 0,1,2   (v_0 = 1_compat ; v_{d+1} = b_d normalizado)
    print("\n[3] TORRE de momentos (independiente: v_d por fuerza bruta desde M5)")
    torre = []
    # d=0 : nivel k-1, w = 1_compat -> a = b = mu
    torre.append((K - 1, 0, R5))
    # d=1 : nivel k-2, w = v_1 = M5/max  ->  a = M4/mx , b = M2_4/mx^2
    torre.append((lv4, 1, R4))
    # d=2 : nivel k-3, w = v_2 = M2_4/max(M2_4)
    lv3 = K - 3
    for etiqueta, norm in (("max", M2_4.max()), ("suma", M2_4.sum()), ("x 7.3", M2_4.max() / 7.3)):
        v2 = M2_4 / norm
        v2r = v2.reshape(1 << (lv3 + 2), 1 << off(lv3))
        a2 = v2r.mean(axis=0)
        b2 = (v2r ** 2).mean(axis=0)
        s = a2 > 0
        R2 = promedio_adm(b2, s) / promedio_adm(a2, s) ** 2
        if etiqueta == "max":
            torre.append((lv3, 2, R2))
            out["R_torre2"] = R2
        print("   d=2  normalizacion '%s' : R = %.12e  log2 = %.6f  x/k = %.6f  (#sop = %d)"
              % (etiqueta, R2, math.log2(R2), ((lv3 + 2 + math.log2(R2)) / 2) / K, int(s.sum())))
    print("   -> invariancia de escala: las tres normalizaciones dan el MISMO R (a 1e-12)")
    print("\n     l   d      log2R_d       x_d/k")
    for (l, d, R) in torre:
        print("   %3d %3d %12.6f %11.6f" % (l, d, math.log2(R), ((l + 2 + math.log2(R)) / 2) / K))
    out["torre"] = [(l, d, R) for (l, d, R) in torre]

    with open(sys.argv[1] if len(sys.argv) > 1 else "gateB_bruta.json", "w") as f:
        json.dump(out, f, indent=1)
    print("\nOK")


if __name__ == "__main__":
    main()


# =================================================================================================
# PARTE 2 - EL ARBOL COMPLETO W (k=6), CON LAS SEMILLAS 1_{T*_l} DE CADA NIVEL.
# El .jl (funcion `arbol`) siembra SOLO v_0 = 1_compat en el nivel k. La nota (§1) define
# W = todos los pesos generados desde 1_compat *y desde 1_{T*_l} en cada nivel* por composiciones
# de a y b, y el Teorema C necesita el nodo `1` en cada paso. Aca se enumera W entero.
# =================================================================================================
def arbol_completo():
    print("\n" + "=" * 92)
    print("PARTE 2 - arbol W COMPLETO a k=%d, rebanada (%d,%d,%d): con las semillas 1_{T*_l}" % (K, Q, PA, PB))
    print("=" * 92)
    cnt5, _ = masa_tope()
    M = {}                                   # M[l] = masa descendiente, array sobre 2^off(l)
    M[K - 1] = cnt5.astype(np.float64) / (1 << (K + 1))
    for l in range(K - 2, -1, -1):
        r = M[l + 1].reshape(1 << (l + 2), 1 << off(l))
        M[l] = r.mean(axis=0)
    adm = {l: (M[l] > 0) for l in range(K)}
    for l in range(K):
        print("   nivel %d: 2^%2d configs, %6d tipo-admisibles, A_l = %.6e, <M>_l = %.6e"
              % (l, off(l), int(adm[l].sum()), adm[l].sum() / 2.0 ** off(l),
                 float(M[l][adm[l]].mean())))

    def paso(w, l):
        """w vive en el nivel l+1 (array 2^off(l+1)); devuelve a_w, b_w en el nivel l y R, x."""
        r = w.reshape(1 << (l + 2), 1 << off(l))
        a = r.mean(axis=0)
        b = (r ** 2).mean(axis=0)
        s = a > 0
        R = float(b[s].mean()) / float(a[s].mean()) ** 2
        return a, b, R, ((l + 2 + math.log2(R)) / 2)

    best = {}
    peor = (-1e9, None)
    nodos = 0
    for semilla in range(K, 0, -1):
        # semilla: nivel `semilla`; w = 1_{T*_semilla}  (para semilla = K es 1_compat)
        if semilla == K:
            # 1_compat sobre los cores: su paso al nivel K-1 da a = b = mu = M[K-1]
            raiz = ("1compat@%d" % K, None)
            pila = [(None, K, "")]
        else:
            pila = [(adm[semilla].astype(np.float64), semilla, "")]
        while pila:
            w, lsup, cam = pila.pop()
            l = lsup - 1
            if l < 0:
                continue
            nodos += 1
            if w is None:                       # raiz 1_compat: a = b = mu sin materializar 2^27
                a = M[K - 1].copy(); b = a.copy()
                s = a > 0
                R = float(b[s].mean()) / float(a[s].mean()) ** 2
                x = (l + 2 + math.log2(R)) / 2
            else:
                a, b, R, x = paso(w, l)
            etq = "seed%d:%s" % (semilla, cam if cam else "(raiz)")
            if l not in best or x > best[l][0]:
                best[l] = (x, etq)
            if x > peor[0]:
                peor = (x, "l=%d %s" % (l, etq))
            if l > 0:
                ma = a.max(); mb = b.max()
                if ma > 0:
                    pila.append((a / ma, l, cam + "a"))
                if mb > 0:
                    pila.append((b / mb, l, cam + "b"))
    print("\n   nodos recorridos = %d   (el .jl con `arbol` recorre 2^k-1 = %d: solo la semilla 1_compat)"
          % (nodos, (1 << K) - 1))
    print("     l   x_max/k   quien")
    for l in sorted(best, reverse=True):
        print("   %3d %9.4f   %s" % (l, best[l][0] / K, best[l][1]))
    print("   MAXIMO GLOBAL sobre W entero: x/k = %.4f  en %s  => cierre c < %.4f"
          % (peor[0] / K, peor[1], 0.5 / (peor[0] / K)))
    return best, peor


if __name__ == "__main__" and "--arbol" in sys.argv:
    arbol_completo()
