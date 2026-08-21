"""
¿Hasta qué `C` sirve el cap de densidad de la clase C-Ramsey? -- el barrido que falta.

POR QUÉ IMPORTA
---------------
#82 pide `F >= K log n` para TODO K. La dicotomía WLOG entrega la hipótesis con la constante
del blanco: hace falta «K-Ramsey ==> F >= (algo mayor)» para K -> infinito. Todo mecanismo de
R1 cuya fuerza venga del CAP DE DENSIDAD (un C-Ramsey no puede tener bloques lineales de
densidad lejos de 1/2) está por lo tanto capeado en C por construcción, porque el cap se
AFLOJA con C: p <= 2^{-2/C} -> 1.

Este script cuantifica ese aflojamiento sobre la familia de dos bloques (el quotient 2x2
exacto de la modularidad esperada, el mismo objeto que R1_deloc.py) y despeja el C0 donde
el mecanismo de deslocalización se vacía.

DIFERENCIAS CON codigo/R1_deloc.py (que quedó desactualizado)
------------------------------------------------------------
1. R1_deloc.py usa el cap DÉBIL `2^{-1/C}`, que su propia nota (§4, hallazgo (V-4)) declara
   equivocado por un factor 2: para bloques aleatorios `omega ~ 2 log2 s / log2(1/p)` da
   `p <= 2^{-2/C}`. Acá se usa el correcto.
2. R1_deloc.py compara contra un umbral de escape 0.17678 (= sqrt(0.5)/4, o sea eta=0.5);
   la nota usa 0.2372 (= sqrt(0.9)/4, eta=0.9). Acá se reportan los dos.
3. Acá se BARRE C en vez de evaluar tres puntos, que es lo que hace falta para el
   cuantificador.

USO
    python R1_cap_en_C.py                 # el barrido + el C0
    python R1_cap_en_C.py --npts 61       # grilla más fina (más lento)

Referencia: documentos/R1_deloc_cuantificada_2026-08-19.md §4 y §6,
            documentos/GATE_paperB_2026-08-21.md §1c (el cap potencial en C).
"""

import argparse
import math

import numpy as np


def kappa_max_dos_bloques(cap_lo, cap_hi, npts=41, nbetas=10):
    """kappa = |lambda|_max / m del quotient 2x2 de la modularidad ESPERADA, dos bloques.

    Idéntico al grid_dos_bloques de R1_deloc.py (mismo quotient, misma normalización),
    pero con el cap pasado por parámetro.
    """
    best = (0.0, None)
    betas = np.linspace(0.05, 0.5, nbetas)
    ps = np.linspace(cap_lo, cap_hi, npts)
    for beta in betas:
        for p1 in ps:
            for p2 in ps:
                for pc in ps:
                    d1 = beta * p1 + (1 - beta) * pc
                    d2 = beta * pc + (1 - beta) * p2
                    S = beta * d1 + (1 - beta) * d2
                    if S <= 0:
                        continue
                    b11 = p1 - d1 * d1 / S
                    b12 = pc - d1 * d2 / S
                    b22 = p2 - d2 * d2 / S
                    Q = np.array([[beta * b11, math.sqrt(beta * (1 - beta)) * b12],
                                  [math.sqrt(beta * (1 - beta)) * b12, (1 - beta) * b22]])
                    k = float(np.abs(np.linalg.eigvalsh(Q)).max())
                    if k > best[0]:
                        best = (k, (round(beta, 3), round(p1, 3), round(p2, 3), round(pc, 3)))
    return best


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--npts", type=int, default=41)
    ap.add_argument("--nbetas", type=int, default=10)
    a = ap.parse_args()

    ESCAPE_09 = math.sqrt(0.9) / 4      # 0.2372 -- el de la nota (eta = 0.9)
    ESCAPE_05 = math.sqrt(0.5) / 4      # 0.1768 -- el del código viejo (eta = 0.5)

    print("CAP DE DENSIDAD DE LA CLASE C-RAMSEY vs C  (cap fuerte p <= 2^{-2/C})")
    print(f"grilla: {a.npts} densidades x {a.nbetas} betas, quotient 2x2 exacto")
    print(f"umbral de escape: {ESCAPE_09:.4f} (eta=0.9, la nota) / "
          f"{ESCAPE_05:.4f} (eta=0.5, el codigo viejo)")
    print()
    print(f"{'C':>5} {'ventana de densidad':>22} {'semiancho':>10} {'kappa_max':>10} "
          f"{'argmax (beta,p1,p2,pc)':>26} {'k/semianch':>11} {'vs .2372':>9} {'vs .1768':>9}")
    print("-" * 118)

    Cs = [2.0, 2.25, 2.5, 3.0, 3.5, 4.0, 4.5, 4.55, 5.0, 6.0, 8.0, 12.0]
    filas = []
    for C in Cs:
        hi = 2.0 ** (-2.0 / C)
        lo = 1.0 - hi
        semi = hi - 0.5
        k, arg = kappa_max_dos_bloques(lo, hi, a.npts, a.nbetas)
        filas.append((C, semi, k))
        r09 = "VACIO" if k >= ESCAPE_09 else f"{ESCAPE_09 / k:.2f}x" if k else "inf"
        r05 = "VACIO" if k >= ESCAPE_05 else f"{ESCAPE_05 / k:.2f}x" if k else "inf"
        ratio = f"{k / semi:.4f}" if semi > 1e-12 else "--"
        print(f"{C:>5.2f} [{lo:>8.4f},{hi:>8.4f}] {semi:>10.4f} {k:>10.4f} "
              f"{str(arg):>26} {ratio:>11} {r09:>9} {r05:>9}")

    print()
    # ¿kappa_max == semiancho del cap?  (la ley que la tabla de la nota insinuaba)
    prueba = [(C, s, k) for C, s, k in filas if s > 1e-9]
    err = max(abs(k - s) / s for _, s, k in prueba)
    # ⚠ 22/08: el grid maximiza kappa sobre la region ADMISIBLE POR ACHIEVABILITY, asi que su
    #    maximo es una COTA INFERIOR de kappa_max, no una identidad. El «<=» pediria la
    #    direccion de restriccion (Erdos-Szemeredi). Ver R1_cap_worstcase_2026-08-22.md.
    print(f"[L1] kappa_max >= semiancho (2^-2/C - 1/2)?  error relativo max = {100*err:.2f}%"
          f"  -> {'ALCANZADO (en esta grilla)' if err < 0.02 else 'NO se alcanza'}")

    # [L2] y la identidad tiene PRUEBA de dos lineas -- la esquina que el grid siempre elige.
    #      beta = 1/2, p1 = p2 = lo =: p,  pc = hi =: q.  Entonces
    #        d1 = d2 = (p+q)/2 =: d,   S = d,
    #        b11 = b22 = p - d = (p-q)/2,   b12 = q - d = (q-p)/2,
    #        Q = (1/2) * [[(p-q)/2, (q-p)/2], [(q-p)/2, (p-q)/2]]
    #      cuyos autovalores son 0 y (p-q)/2. Con p = 1-h, q = h:  |lambda|max = h - 1/2. QED
    print("[L2] la forma cerrada, verificada contra el grid en la esquina (beta=1/2, p,p,q):")
    peor = 0.0
    for C in Cs:
        h = 2.0 ** (-2.0 / C)
        p, q = 1.0 - h, h
        d = (p + q) / 2.0
        Q = np.array([[0.5 * (p - d), 0.5 * (q - d)], [0.5 * (q - d), 0.5 * (p - d)]])
        num = float(np.abs(np.linalg.eigvalsh(Q)).max())
        cerrada = h - 0.5
        peor = max(peor, abs(num - cerrada))
    print(f"     |numerico - (2^{{-2/C}} - 1/2)| max sobre {len(Cs)} valores de C = {peor:.2e}"
          f"  -> {'IDENTIDAD PROBADA' if peor < 1e-12 else 'revisar'}")

    # el C0 donde el mecanismo se vacia, por biseccion sobre el semiancho si vale L1
    for nombre, umbral in (("eta=0.9", ESCAPE_09), ("eta=0.5", ESCAPE_05)):
        # semiancho(C) = 2^{-2/C} - 1/2 = umbral  =>  C = -2 ln2 / ln(umbral + 1/2)
        C0 = -2.0 * math.log(2.0) / math.log(umbral + 0.5)
        print(f"[C0] {nombre}: el cap deja de acotar a  C0 = {C0:.3f}"
              f"   (semiancho({C0:.3f}) = {2.0**(-2.0/C0) - 0.5:.4f} = umbral {umbral:.4f})")

    print()
    print("LECTURA: #82 necesita C -> infinito. Todo mecanismo de R1 que se apoye en el cap")
    print("de densidad se VACIA a C finito, y el C0 esta calculado arriba. No es un defecto")
    print("de las constantes: el cap 2^{-2/C} -> 1 monotonamente, asi que la hipotesis")
    print("C-Ramsey deja de restringir la densidad de bloques lineales cuando C crece.")


if __name__ == "__main__":
    main()
