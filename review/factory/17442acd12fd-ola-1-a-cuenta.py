"""Las dos lecturas (informes 20 a 33) cubren las 249 filas de M_umbrales.md, cada una con altura.

Sale con código 1 si falta una fila o una altura. Con la copia local del Lean (.temp/, sin rastrear)
además coteja M_umbrales.md contra las líneas con «∀ᶠ».
"""
import glob
import os
import re
import sys

R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
E = os.path.join(R, 'review', 'enjambre')
H = os.path.join(R, '.temp', 'A', 'p82', 'P82')
RANGOS = {'000_007': range(0, 8), '008_009': (8, 9), '010_013': range(10, 14),
          '014_017_032_033': (14, 15, 16, 17, 32, 33), '028_029': (28, 29),
          '030_031': (30, 31), '034_036': (34, 35, 36)}


def lineas(ruta):
    with open(ruta, encoding='utf-8') as f:
        return f.read().split('\n')


def celdas(l):
    return [c.strip() for c in re.split(r'(?<!\\)\|', l)[1:-1]]


filas = [celdas(l) for l in lineas(os.path.join(E, 'M_umbrales.md')) if re.match(r'\| \d+ \|', l)]
tabla = {(int(c[1][4:]), int(c[2])) for c in filas}
fallas = []
if len(filas) != 249 or len(tabla) != 249 or not all(c[4] for c in filas):
    fallas.append('M_umbrales.md: %d filas, %d distintas' % (len(filas), len(tabla)))

if os.path.isdir(H):
    lean = {(p, i) for p in range(37)
            for i, l in enumerate(lineas(os.path.join(H, 'Part%03d.lean' % p)), 1) if '∀ᶠ' in l}
    print('cotejo con el Lean:', 'igual' if lean == tabla else 'DISTINTO')
    if lean != tabla:
        fallas.append('M_umbrales.md no coincide con el Lean')

total = {'a': set(), 'b': set()}
for ruta in sorted(glob.glob(os.path.join(E, '[23][0-9]_umbrales_*.md'))):
    nom = os.path.basename(ruta)[:-3]
    num, rango, lector = int(nom[:2]), nom[12:-2], nom[-1]
    if num > 33:
        continue
    esperadas = {k for k in tabla if k[0] in RANGOS[rango]}
    halladas, parte, cab = set(), None, None
    ls = lineas(ruta)
    for i, l in enumerate(ls):
        if l.startswith('#'):
            partes = set(re.findall(r'(?:Part)?\b(0\d\d)\b', l))
            parte = int(partes.pop()) if len(partes) == 1 else None
        if not l.startswith('|'):
            cab = None
            continue
        c = celdas(l)
        if re.match(r'\|[-|: ]+$', l):
            continue
        if i + 1 < len(ls) and re.match(r'\|[-|: ]+$', ls[i + 1]):
            cab = c
            continue
        li = [j for j, h in enumerate(cab or []) if 'Línea' in h]
        al = [j for j, h in enumerate(cab or []) if 'Altura' in h]
        if not li or not al:
            continue
        m = re.match(r'(?:(?:Part)?(\d{3}):)?\s*(\d+)', c[li[0]].replace('*', '').replace('`', ''))
        if not m:
            continue
        ln = int(m.group(2))
        if m.group(1):
            p = int(m.group(1))
        elif (parte, ln) in esperadas:
            p = parte
        else:
            libres = [k for k in esperadas if k[1] == ln and k not in halladas]
            if not libres:
                continue
            p = min(libres)[0]
        # se toma desde el final: una celda con '|' sin escapar corre las columnas
        if (p, ln) in esperadas and c[al[-1] - len(cab)]:
            halladas.add((p, ln))
    total[lector] |= halladas
    print(nom, len(halladas), '/', len(esperadas))
    if halladas != esperadas:
        fallas.append('%s: faltan %s' % (nom, sorted(esperadas - halladas)))

for lector, vistas in total.items():
    print('lector', lector, len(vistas), 'de 249')
    if len(vistas) != 249:
        fallas.append('lector %s incompleto' % lector)

# gates de 04, 06, 07 y del resto de 05: existen y declaran veredicto
for num in (34, 35, 36, 37):
    gate = glob.glob(os.path.join(E, '%d_gate_*.md' % num))
    if len(gate) != 1 or not any(l.startswith('ESTADO:') for l in lineas(gate[0])):
        fallas.append('gate %d: falta el archivo o su ESTADO' % num)
    else:
        print('gate', num, 'presente')

# gate del veredicto de la línea 1, y sin las frases viejas en los documentos de entrada
ruta = os.path.join(E, '170_gate_veredicto_linea_1.md')
if not os.path.isfile(ruta) or not any(l.startswith('ESTADO: PASA') for l in lineas(ruta)):
    fallas.append('gate 170: falta el archivo o su ESTADO')
else:
    print('gate 170 presente')
for doc, vieja in (('MAPA.md', 'Pendientes del cierre de `2f665948`'),
                   ('AGENTS.md', 'Sin gate, valen como PARCIAL aunque')):
    if any(vieja in l for l in lineas(os.path.join(R, doc))):
        fallas.append('%s: sigue la frase vieja' % doc)

print('\n'.join(fallas) or 'OK')
sys.exit(1 if fallas else 0)
