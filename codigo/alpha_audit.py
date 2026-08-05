"""alpha(n) = F_nr(n) / f(n) con su control, para la hipotesis (H_alpha) del bootstrap de AKS.

Contexto (MAPA.md §4). Alon-Krivelevich-Sudakov 2008 dan que todo grafo de orden n tiene un
inducido de orden n^{1-eps}, eps = O(1/c), con Delta <= c*delta. Como F(G) >= F(G[W]):

    f(n) >= f_c(n^{1-eps}),        f_c(m) = min{F(H) : |H|=m, Delta(H) <= c*delta(H)}

Si f_c(m) >= alpha*f(m) con alpha constante, eso ITERA sobre f y da f(n) >= (log n)^{log alpha/eps}.
Basta alpha > 1 + O(1/c): una ganancia multiplicativa fija y arbitrariamente chica.

EL CONFUNDIDO, y su control. El recocido restringido explora un espacio mas chico, asi que un
alpha_hat > 1 puede ser busqueda peor y no funcion extremal. alpha_hat NO es cota de alpha en
ninguna direccion: numerador y denominador son ambos cotas superiores. El unico control valido
que da una conclusion es:

    si el minimizador LIBRE cumple Delta <= c*delta, entonces vive en la clase, luego
    F_c(n) <= F_libre(n) y alpha(n) = 1 EN ESE n, y el F_nr medido es un fallo de busqueda.

Este script reporta las dos cosas juntas y marca cada n con el veredicto del control.
Uso: python alpha_audit.py [--c 2.5]
"""
import argparse
import glob
import json
import os


def cargar(patron, root):
    """{n: (F, secuencia_grados)} tomando el MINIMO de F sobre todas las corridas."""
    res = {}
    for f in glob.glob(os.path.join(root, patron)):
        d = json.load(open(f, encoding="utf-8"))
        m = d.get("mejor")
        if not m or m.get("F") is None:
            continue
        n = d["n"]
        if n not in res or m["F"] < res[n][0]:
            res[n] = (m["F"], m["secuencia_grados"], os.path.basename(f))
    return res


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--c", type=float, default=2.5)
    ap.add_argument("--root", default=None)
    args = ap.parse_args()
    root = args.root or os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                    "resultados_funsearch")
    c = args.c
    libre = cargar("*_libre.json", root)
    tag = f"c{str(c).replace('.', 'p')}"
    nr = cargar(f"alpha_n*_{tag}*.json", root)
    # f(n) exacto conocido (Dyson-McKay): unico lugar donde alpha tiene rigor
    f_exacto = {16: 4, 17: 5, 18: 5, 19: 5, 20: 5}

    print(f"clase: Delta <= {c}*delta\n")
    print(f"{'n':>3} {'f_hat':>6} {'F_nr':>5} {'alpha_hat':>9} {'D/d libre':>10} "
          f"{'control':>22} {'alpha rig.':>10}")
    for n in sorted(set(libre) | set(nr)):
        a = libre.get(n)
        b = nr.get(n)
        sa = a[0] if a else None
        sb = b[0] if b else None
        ah = f"{sb / sa:.2f}" if sa and sb else "-"
        if a:
            ds = a[1]
            ratio = max(ds) / min(ds)
            en_clase = max(ds) <= c * min(ds)
            ctrl = ("libre EN la clase: alpha=1" if en_clase
                    else "libre fuera: alpha_hat vale")
            sr = f"{ratio:.2f}"
        else:
            ctrl, sr = "sin lado libre", "-"
        rig = "-"
        if n in f_exacto and sb:
            # alpha <= F_nr_medido / f(n) exacto; cota superior rigurosa de alpha
            rig = f"<= {sb / f_exacto[n]:.2f}"
        print(f"{n:3} {str(sa):>6} {str(sb):>5} {ah:>9} {sr:>10} {ctrl:>22} {rig:>10}")

    print("\nLectura. El bootstrap necesita alpha >= 1 + k/c con k mayor que la constante K del")
    print("exponente 1 - K/c de AKS. alpha_hat no es cota de alpha; sirve para DESCARTAR la ruta")
    print("si tiende a 1, y para orientar. Cada n donde el minimizador libre cae en la clase")
    print("prueba alpha(n) = 1 en ese n y marca el F_nr medido como fallo de busqueda.")


if __name__ == "__main__":
    main()
