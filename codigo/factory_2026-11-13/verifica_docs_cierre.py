# Cierre documental 13/11 -- verifica que los enlaces Markdown y las rutas entre backticks de los MD
# tocados resuelvan a archivos o carpetas existentes (relativas al MD o a la raiz del repo).
# Tambien lista las menciones de «EST» sin sigma/asterisco en esos MD, para revisar a mano que no se
# presenten como vigentes. No escribe archivos. Sale con 1 si hay rutas rotas.
#   python codigo/factory_2026-11-13/verifica_docs_cierre.py
import os, re, sys

RAIZ = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
MDS = [
    "README.md",
    "documentos/factory_2026-11-11/CIERRE.md",
    "documentos/factory_2026-11-11/FACTORY.md",
    "documentos/factory_2026-11-11/CIERRE_documental_2026-11-13.md",
    "documentos/factory_2026-11-13/P/INFORME.md",
    "documentos/factory_2026-11-13/G/INFORME.md",
    "documentos/factory_2026-11-13/S/INFORME.md",
    "docs/factory/olas/erdos82-ab6c5cbfba82/ola-04-tc2-endgame-prueba-contra-gadget.md",
    "docs/factory/olas/erdos82-ab6c5cbfba82/ola-05-gate-cruzado.md",
]
EXT = (".md", ".jl", ".py", ".sh", ".csv", ".txt", ".log", ".pdf", ".tsv", ".tex")
link_re = re.compile(r"\]\(([^)#\s]+)")
tick_re = re.compile(r"`([^`\s]+)`")


def candidatos(texto):
    for m in link_re.finditer(texto):
        u = m.group(1)
        if not u.startswith(("http://", "https://", "mailto:")):
            yield u
    for m in tick_re.finditer(texto):
        t = m.group(1).rstrip(".,;:)")
        if "/" in t and (t.endswith(EXT) or t.endswith("/")) and not any(c in t for c in "*{}<>$~"):
            yield t


def existe(md, ruta):
    base = os.path.dirname(os.path.join(RAIZ, md))
    # bases de contexto: las rutas abreviadas del texto se leen relativas a estas carpetas
    ctx = ["documentos", "codigo", "documentos/factory_2026-11-11", "documentos/factory_2026-11-13",
           "codigo/factory_2026-11-13/G", "codigo/factory_2026-11-13/S"]
    for b in [base, RAIZ] + [os.path.join(RAIZ, c) for c in ctx]:
        if os.path.exists(os.path.normpath(os.path.join(b, ruta))):
            return True
    return False


rotas = 0; revisadas = 0
for md in MDS:
    p = os.path.join(RAIZ, md)
    if not os.path.exists(p):
        print("FALTA MD", md); rotas += 1; continue
    txt = open(p, encoding="utf-8").read()
    vistas = set()
    for r in candidatos(txt):
        if r in vistas:
            continue
        vistas.add(r); revisadas += 1
        if not existe(md, r):
            print("ROTA", md, "->", r); rotas += 1
    est = [i + 1 for i, l in enumerate(txt.splitlines()) if re.search(r"\bEST\b(?![_\\*σ*])", l)]
    print(f"{md}: {len(vistas)} rutas; lineas con EST sin sigma: {est[:40]}")
print(f"TOTAL rutas revisadas={revisadas} rotas={rotas}")
sys.exit(1 if rotas else 0)
