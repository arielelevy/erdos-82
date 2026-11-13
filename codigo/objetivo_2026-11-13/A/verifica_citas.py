# -*- coding: utf-8 -*-
"""Camino A (ola 1, 13/11/2026): chequeo de que cada rango citado en
documentos/objetivo_2026-11-13/A/INFORME.md aparece en la pagina indicada del PDF.

No es computo matematico: extrae texto con pypdf y busca subcadenas (sin espacios).
Tambien revisa que cada enunciado numerado del INFORME tenga etiqueta.
Uso:  python -I codigo/objetivo_2026-11-13/A/verifica_citas.py   (desde la raiz del repo)
Sale con codigo 0 si todo coincide; 1 si falta algo.
"""
import os
import re
import sys

try:
    import pypdf
except ImportError:
    print("FALTA pypdf"); sys.exit(2)

RAIZ = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
PDF = os.path.join(RAIZ, "documentos", "objetivo_2026-11-13", "A", "pdf")
MCKAY = os.path.join(RAIZ, "paper", "publicados", "mckay2011_subgraphs_dense_1002.3018.pdf")
INFORME = os.path.join(RAIZ, "documentos", "objetivo_2026-11-13", "A", "INFORME.md")

# (archivo, pagina del PDF (1 = primera), etiqueta de la cita, subcadenas sin espacios)
CITAS = [
    (os.path.join(PDF, "CGM2008_math0606496.pdf"), 2, "CGM Thm 1: lados comparables",
     ["Theorem1.Lets=s(m,n)", "n=o(A2m1+ε),m=o(A2n1+ε)", "|sj−s|=O(n1/2+ε)"]),
    (os.path.join(PDF, "CGM2008_math0606496.pdf"), 2, "GMW 2006 citado por CGM (rango ralo)",
     ["max{sj}max{tk}=o((λmn)2/3)"]),
    (os.path.join(PDF, "CGM2008_math0606496.pdf"), 3, "CGM Thm 1: forma del error",
     ["+O(n−b)", "theintegralI(s,t)restrictedtotheexteriorofR′isnegligible"]),
    (os.path.join(PDF, "GreenhillMcKay2009_math0701600.pdf"), 4, "Greenhill-McKay Thm 2.1",
     ["Theorem2.1.Forsomeε>0", "n=o(m1+ε),m=o(n1+ε)", "X=O(n1+2ε)"]),
    (os.path.join(PDF, "IsaevMcKay2018_1604.08305.pdf"), 38, "Isaev-McKay Lema 5.1 (tame)",
     ["Lemma5.1([5]).Let0<α<β<1satisfy(α+β)2<4α"]),
    (os.path.join(PDF, "IsaevMcKay2018_1604.08305.pdf"), 39, "Isaev-McKay Thm 5.2",
     ["Theorem5.2.Letdbeδ-tame", "smax≤c1n1/6andS2≤c2n", "|K|≤ec(1+s3max)n−1/2+ε−1"]),
    (os.path.join(PDF, "IsaevMcKay2018_1604.08305.pdf"), 43, "Isaev-McKay bitame: lados lineales",
     ["δ≤˜λjk≤1−δforall{j,k}/∈˜Eandn1,n2≥δn"]),
    (os.path.join(PDF, "IsaevMcKay2018_1604.08305.pdf"), 44, "Isaev-McKay Thm 5.8",
     ["Theorem5.8.Letdbeδ-bitame"]),
    (os.path.join(PDF, "LiebenauWormald_grafos_1702.08373.pdf"), 5, "Liebenau-Wormald Thm 1.4 (mu <= mu0)",
     ["Theorem1.4.Letµ0ą0beasuﬃcientlysmallconstant", "satisﬁesµďµ0"]),
    (os.path.join(PDF, "LiebenauWormald_bipartitos_2006.15797.pdf"), 3, "Liebenau-Wormald bipartito Thm 1.1",
     ["Theorem1.1.Forasuﬃcientlysmallconstantµ0", "m{pnℓqăµ0"]),
    (os.path.join(PDF, "BarvinokHartigan2013_1003.0356.pdf"), 2, "Barvinok-Hartigan: definicion tame",
     ["δ-tameifthepolytope", "δ≤ζ{j,k}≤1−δforall"]),
    (os.path.join(PDF, "BarvinokHartigan2013_1003.0356.pdf"), 3, "Barvinok-Hartigan Thm 1.4",
     ["(1.4)Theorem.Letusﬁx0<δ<1/2", "withinrelativeerrorǫprovided"]),
    (MCKAY, 4, "McKay 2011 Thm 3 (MW1990 con X)",
     ["G(d)=√2ˆG(d,0)exp(14−R216A2n4+o(1))", "Theorem3.Leta,b>0beconstantssuchthata+b<1",
      "dj−d,xj=O(n1/2+ε)", "X=O(n1+2ε)", "min{d,n−d−1}≥n3alogn", "+λX2(1−λ)n2−D2An2+O(n−b)"]),
    (MCKAY, 2, "McKay 2011 notacion (lambda, A, delta_j)",
     ["λ=dn−1", "A=12λ(1−λ)", "δj=dj−d+λxj"]),
    (MCKAY, 7, "McKay 2011 Thm 7 (k = O(n^{1/2+eps}))",
     ["m=O(n1/2+ε)"]),
]


def texto(pdf, pagina, cache={}):
    clave = (pdf, pagina)
    if clave not in cache:
        r = pypdf.PdfReader(pdf)
        cache[clave] = re.sub(r"\s+", "", r.pages[pagina - 1].extract_text() or "")
    return cache[clave]


def main():
    try:
        sys.stdout.reconfigure(encoding="utf-8")  # -I ignora PYTHONIOENCODING; Windows usa cp1252
    except Exception:
        pass
    fallas = 0
    for pdf, pag, nombre, agujas in CITAS:
        if not os.path.exists(pdf):
            print("FALTA PDF:", pdf); fallas += 1; continue
        t = texto(pdf, pag)
        for a in agujas:
            ok = a in t
            print(("OK   " if ok else "FALLA"), f"{nombre} | p.{pag} | {a}")
            fallas += 0 if ok else 1
    # Enunciados numerados del INFORME: cada encabezado '### A<n>' o '### Teorema'/'### Corolario'
    # tiene que llevar una etiqueta entre corchetes en la misma linea.
    etiquetas = ("[Probado", "[Prueba candidata sin gate", "[Lectura", "[Abierto", "[Hueco", "[Medido", "[Condicional")
    with open(INFORME, encoding="utf-8") as f:
        for i, linea in enumerate(f, 1):
            if re.match(r"^### (A\d+|Teorema|Corolario|Lema|Observación)", linea):
                ok = any(e in linea for e in etiquetas)
                print(("OK   " if ok else "FALLA"), f"INFORME l.{i} etiqueta | {linea.strip()[:70]}")
                fallas += 0 if ok else 1
    print("TOTAL FALLAS:", fallas)
    sys.exit(1 if fallas else 0)


if __name__ == "__main__":
    main()
