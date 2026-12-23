"""Control de M_umbrales.md: cada aparicion de una eleccion de umbral tiene que figurar en la tabla del informe.

  python review/2026-12-23/m_inventario.py            control
  python review/2026-12-23/m_inventario.py --listado  rehace m_listado.txt (exige los 38 fuentes con su sha256)

Los fuentes (.temp/a/p82/) no estan versionados. Si faltan, lo dice y compara el informe solo contra m_listado.txt.
Controla que la tabla este completa; NO controla que los tamanos sean correctos. Biblioteca estandar, segundos.
"""
import hashlib
import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
FUENTES = AQUI.parents[1] / ".temp" / "a" / "p82"
INFORME = AQUI / "M_umbrales.md"
LISTADO = AQUI / "m_listado.txt"
HUELLAS = AQUI / "fuentes_sha256.txt"

# Formas visibles, en los 38 archivos.
VISIBLES = re.compile(
    r"∀ᶠ|∃ᶠ|\.exists\b|exists_nat_g|Nat\.find\b|∃ N\b|[Ee]ventually|[Tt]endsto|𝓝|nhds|atTop|filter_upwards"
    r"|IsCompact|exists_isM|limsup|liminf|=o\[|=O\[|isLittleO|isBigO|choose_spec|Classical\.choose\b|epsilon")
# Predicados que esconden un ∀ᶠ en su definicion. Fuera de estos archivos el mismo nombre es otra cosa.
OCULTAS = {
    r"\b(?:Tiny|Small)\b": {28, 29, 30, 32, 34, 35},
    r"\b(?:FixedTest|FixedOK|BinaryOK|SingleLists)\b": {35, 36},
    r"\b(?:Exclusion|SplitLemma|PoolLemma|SampleConstruction|Extraction|Reassembly)\b": {0, 1, 14, 15, 17, 27},
    r"\bTrials\b": {17, 27, 35, 36},
}
DECL = re.compile(
    r"^\s*(?:@\[[^\]]*\]\s*)?(?:(?:private|protected|noncomputable|local)\s+)*"
    r"(?:theorem|lemma|def|abbrev|structure|instance|example)\s+(\S+)")
# Fila: | `Part008:1032` nombre | 1033, 1036 | ...
FILA = re.compile(r"^\| `(Part\d{3}|P82):(\d+)` (\S+) \| ([\d, ]+) \|")


def leer_huellas():
    pares = (l.split() for l in HUELLAS.read_text(encoding="utf-8").splitlines() if l.strip())
    return {nombre.lstrip("*"): suma for suma, nombre in pares}


def extraer(huellas):
    """{(archivo, linea)} de todas las apariciones, con su declaracion."""
    salida = {}
    for nombre in sorted(huellas):
        corto = Path(nombre).stem
        parte = int(corto[4:]) if corto.startswith("Part") else -1
        ocultas = [re.compile(p) for p, partes in OCULTAS.items() if parte in partes]
        decl = (0, "-")
        for i, linea in enumerate((FUENTES / nombre).read_text(encoding="utf-8").split("\n"), 1):
            m = DECL.match(linea)
            if m:
                decl = (i, m.group(1))
            if VISIBLES.search(linea) or any(p.search(linea) for p in ocultas):
                salida[corto, i] = decl
    return salida


def leer_listado():
    salida = {}
    for linea in LISTADO.read_text(encoding="utf-8").splitlines():
        if linea and not linea.startswith("#"):
            corto, i, desde, nombre = linea.split("\t")
            salida[corto, int(i)] = (int(desde), nombre)
    return salida


def leer_tabla(texto):
    salida, repetidas = {}, []
    for linea in texto.splitlines():
        m = FILA.match(linea)
        if m:
            for i in m.group(4).split(","):
                clave = m.group(1), int(i)
                if clave in salida:
                    repetidas.append(clave)
                salida[clave] = (int(m.group(2)), m.group(3))
    return salida, repetidas


def comparar(esperado, tabla, repetidas=()):
    fallas = [f"falta en la tabla: {c}:{i} ({esperado[c, i][1]})" for c, i in sorted(esperado.keys() - tabla.keys())]
    fallas += [f"sobra en la tabla: {c}:{i}" for c, i in sorted(tabla.keys() - esperado.keys())]
    fallas += [f"declaracion distinta en {c}:{i}: {tabla[c, i]} / {esperado[c, i]}"
               for c, i in sorted(esperado.keys() & tabla.keys()) if esperado[c, i] != tabla[c, i]]
    return fallas + [f"repetida en la tabla: {c}:{i}" for c, i in repetidas]


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    huellas = leer_huellas()
    if len(huellas) != 38:
        print(f"FALLA: fuentes_sha256.txt trae {len(huellas)} huellas y se esperaban 38")
        return 1
    faltan = [n for n in huellas if not (FUENTES / n).is_file()]
    if faltan:
        if "--listado" in sys.argv:
            print(f"FALLA: faltan {len(faltan)} fuentes; no se rehace el listado")
            return 1
        print(f"AVISO: faltan {len(faltan)} de 38 fuentes en {FUENTES}. NO se leyeron los fuentes:")
        print("       se compara el informe solo contra m_listado.txt.")
        esperado = leer_listado()
    else:
        distintas = [n for n, s in huellas.items() if hashlib.sha256((FUENTES / n).read_bytes()).hexdigest() != s]
        if distintas:
            print("FALLA: sha256 distinto en", ", ".join(distintas))
            return 1
        print("fuentes: 38 de 38 con el sha256 esperado")
        esperado = extraer(huellas)
        if "--listado" in sys.argv:
            filas = [f"{c}\t{i}\t{d}\t{n}\n" for (c, i), (d, n) in sorted(esperado.items())]
            LISTADO.write_text("# archivo, linea, linea de la declaracion, declaracion\n" + "".join(filas),
                               encoding="utf-8", newline="\n")
            print(f"listado rehecho: {len(filas)} lineas")
            return 0
        if leer_listado() != esperado:
            print("FALLA: m_listado.txt no coincide con los fuentes")
            return 1
    tabla, repetidas = leer_tabla(INFORME.read_text(encoding="utf-8"))
    fallas = comparar(esperado, tabla, repetidas)
    for f in fallas[:40]:
        print("FALLA:", f)
    print(f"{len(esperado)} lineas esperadas, {len(tabla)} en la tabla, {len(set((c, *d) for (c, _), d in tabla.items()))}"
          f" declaraciones, {len(fallas)} fallas")
    return 1 if fallas or not esperado else 0


if __name__ == "__main__":
    sys.exit(main())
