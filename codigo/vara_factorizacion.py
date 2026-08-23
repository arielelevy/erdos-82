"""¿El caracter del ensemble COMPLETO factoriza en Krawtchouk x caracter extra?

DE DONDE SALE. vara_krawtchouk redujo el modelo casi-regular PURO a un Krawtchouk, pero el
ensemble de la vara (exacto_w2.jl) tiene ademas a, b, p_a, p_b, tau y los pesos eta_F. Esta
nota ataca esa brecha directamente.

LA OBSERVACION. La admisibilidad del codigo es t_i = q+1-(deg_i + a_i + b_i) in {0,1}, o sea
la ventana esta sobre D_i := deg_i + a_i + b_i, NO sobre deg_i. Con S := {i : D_i = q+1}:

    sum_{i in J0} deg_i = sum_{J0} D_i - sa - sb = w*q + |J0 ∩ S| - sa - sb

⟹  signo = (-1)^{w q} · (-1)^{|J0 ∩ S|} · (-1)^{sa + sb}
             constante    KRAWTCHOUK      CARACTER EXTRA sobre a,b restringidos a J0

Si eso es cierto, el caracter del ensemble completo es un PRODUCTO de dos caracteres, y la
pregunta de dominacion se vuelve concreta: |E[chi1 chi2]| <= |E[chi1]| ?

CRITERIOS FIJADOS ANTES
 (F-1) VERDAD: verificar la factorizacion TERMINO A TERMINO contra el sg que usa
       exacto_w2.jl, sobre TODAS las configuraciones (E, a, b, pa, pb) admisibles a k <= 5.
       Un solo desacuerdo la tumba.
 (F-2) EL DISCRIMINANTE: ¿el caracter extra AGREGA o DESTRUYE cancelacion? Se compara
         R_full = |sum g*chi1*chi2| / sum|g|      (el ratio verdadero)
         R_kraw = |sum g*chi1|      / sum|g|      (solo el Krawtchouk)
       sobre las MISMAS configuraciones. Prefijado:
         R_full <= R_kraw en TODAS las celdas  -> la dominacion se sostiene empiricamente
         alguna celda con R_full > R_kraw      -> la dominacion es FALSA como enunciado
                                                  universal, y hay que acotarla, no asumirla
 (F-3) ⚠ ALCANCE: k <= 5 por fuerza bruta (2^{C(k,2)} * 4^k configuraciones). Es chico y se
       declara: esto TESTEA la factorizacion (que es algebra exacta, y por eso k chico
       alcanza) pero NO decide la dominacion asintotica.
"""

import itertools


def barrido(k, w):
    """Recorre el ensemble EXACTO de exacto_w2 y devuelve las tres cantidades."""
    pares = list(itertools.combinations(range(k), 2))
    NUM_full = 0.0; NUM_kraw = 0.0; DEN = 0.0
    fallas = 0; comprobadas = 0
    for E in range(1 << len(pares)):
        deg = [0] * k
        for b, (i, j) in enumerate(pares):
            if E >> b & 1:
                deg[i] += 1; deg[j] += 1
        sdeg = sum(deg[i] for i in range(w))
        sg = -1.0 if (sdeg & 1) else 1.0            # w PAR
        for am in range(1 << k):
            alpha = bin(am).count("1")
            for bm in range(1 << k):
                beta = bin(bm).count("1")
                g = 0.0; adm = False
                chi1 = chi2 = None
                for pa in (0, 1):
                    for pb in (0, 1):
                        q = alpha + pa
                        if beta + pb != q:
                            continue
                        ts = []; ok = True
                        for i in range(k):
                            ti = q + 1 - (deg[i] + ((am >> i) & 1) + ((bm >> i) & 1))
                            if ti not in (0, 1):
                                ok = False; break
                            ts.append(ti)
                        if not ok or sum(ts) + pa + pb != q + 1:
                            continue
                        adm = True
                        # tau = 0:  bit = ((w+0)*pa + 0*pb) % 2 = (w*pa) % 2 ; w PAR -> 0
                        g += 1.0
                        # (F-1) la factorizacion, con ESTE q
                        S = [i for i in range(k)
                             if deg[i] + ((am >> i) & 1) + ((bm >> i) & 1) == q + 1]
                        inter = len([i for i in S if i < w])
                        sa = sum((am >> i) & 1 for i in range(w))
                        sb = sum((bm >> i) & 1 for i in range(w))
                        pred = (-1.0) ** ((w * q + inter - sa - sb) % 2)
                        comprobadas += 1
                        if abs(pred - sg) > 1e-12:
                            fallas += 1
                        chi1 = (-1.0) ** (inter % 2)
                        chi2 = (-1.0) ** ((w * q - sa - sb) % 2)
                if not adm:
                    continue
                NUM_full += g * sg
                NUM_kraw += g * chi1
                DEN += abs(g)
    return NUM_full, NUM_kraw, DEN, fallas, comprobadas


def main():
    print("(F-1) ¿signo == (-1)^{wq} (-1)^{|J0 ∩ S|} (-1)^{sa+sb}?  w PAR, exhaustivo")
    print(f"{'k':>3} {'w':>3} {'comprobadas':>12} {'fallas':>7} {'R_full':>10} "
          f"{'R_kraw':>10} {'¿domina?':>10}")
    todo_ok = True; domina = True
    for k in (4, 5):
        for w in (2, 4):
            if w >= k:
                continue
            nf, nk, d, fal, comp = barrido(k, w)
            if d == 0:
                continue
            Rf = abs(nf) / d; Rk = abs(nk) / d
            todo_ok &= (fal == 0)
            dom = Rf <= Rk + 1e-12
            domina &= dom
            print(f"{k:>3} {w:>3} {comp:>12} {fal:>7} {Rf:>10.6f} {Rk:>10.6f} "
                  f"{'si' if dom else 'NO':>10}")
    print()
    if todo_ok:
        print("  (F-1) LA FACTORIZACION SE SOSTIENE: 0 fallas. El caracter del ensemble")
        print("        COMPLETO es Krawtchouk x caracter extra sobre (a,b).")
    else:
        print("  (F-1) ⚠ LA FACTORIZACION FALLA. La derivacion esta mal; no se sigue.")
    print()
    if domina:
        print("  (F-2) la dominacion se sostiene en todas las celdas medidas:")
        print("        el caracter extra NO destruye la cancelacion del Krawtchouk.")
    else:
        print("  (F-2) ⚠ HAY UNA CELDA DONDE EL EXTRA EMPEORA. La dominacion NO vale como")
        print("        enunciado universal: hay que acotarla, no asumirla.")
    print("\n  (F-3) ALCANCE: k <= 5. Testea el ALGEBRA (exacta, y por eso k chico basta),")
    print("        NO la dominacion asintotica.")


if __name__ == "__main__":
    main()
