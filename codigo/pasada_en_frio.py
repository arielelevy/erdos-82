import io, re, glob, os

# lo que cambio hoy -> patron de la version VIEJA que no deberia quedar viva
VIEJAS = [
    ("T2 incondicional en host",        r"incondicional en host"),
    ("6 lemas maestros",                r"6 lemas maestros"),
    ("3 pruebas largas",                r"3 pruebas largas|tres pruebas largas"),
    ("una sola hipotesis de host",      r"única hipótesis de host|unica hipotesis de host"),
    ("margen 2,8 % de la vara",         r"margen (certificado )?\*{0,2}2,8 ?%"),
    ("margen 3,6 % de la vara",         r"margen.{0,20}3,6 ?%"),
    ("vara 1,947 sin decir de que d",   r"vara de 1,947|vara 1,94739\b(?!.*δ)"),
    ("n0 = 2^45",                       r"2\^45|2\^\{45\}"),
    ("3,7992 atribuido a GNNW",         r"3,7992\^\{k\+o\(k\)\}.{0,40}Gupta"),
    ("siete pisos de fluctuacion",      r"siete veces|siete pisos"),
    ("celdas noresu 3 de 9",            r"3 de 9|3 celdas noresu"),
    ("twin supera sin rango de k",      r"twin.{0,30}SUPERA la vara(?!.{0,40}k *= *4)"),
    ("umbral 0,0273",                   r"0,0273"),
    ("piso GNNW 0,5192 viejo",          r"0,5192\b"),
    ("delta' 0,021 viejo",              r"δ′ ≈ 0,021|delta' ~ 0,021"),
    ("T2 = 0,521 (sin el 4)",           r"0,521·log₂n|f\(n\) ≥ 0,521\b"),
]

VIVOS = ['CLAUDE.md', 'MAPA.md', 'README.md']
VIVOS += [f for f in glob.glob('documentos/*.md')]
VIVOS += [f for f in glob.glob('paper/*.md')]

print("PASADA EN FRIO — afirmaciones superadas que siguen vivas")
print("=" * 78)
total = 0
for etiqueta, pat in VIEJAS:
    hits = []
    for f in VIVOS:
        if 'historia' in f or 'ESTATUS_teoremas' in f:
            continue
        try:
            for k, ln in enumerate(io.open(f, encoding='utf-8'), 1):
                if re.search(pat, ln):
                    # ignorar lineas que YA marcan la correccion
                    if re.search(r'⚠|superad|SUPERAD|corregi|CORREGI|no el|NO es|era erróneo|estado del', ln):
                        continue
                    hits.append(f"{f}:{k}")
        except Exception:
            pass
    if hits:
        total += len(hits)
        print(f"\n  [{etiqueta}]  {len(hits)} sin marcar")
        for h in hits[:6]:
            print(f"      {h}")
        if len(hits) > 6:
            print(f"      ... y {len(hits)-6} mas")
print(f"\n{'='*78}\nTOTAL sin marcar: {total}")
print("(los que estan en notas FECHADAS son registro y basta con marcarlos;")
print(" los que estan en CLAUDE/MAPA/README hay que CORREGIRLOS)")
