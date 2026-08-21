"""El hueco de cobertura de los anti-gemelos, y el lema ESPEJO que lo cierra.

DIC-B4 (both-sides): par casi-GEMELO (acuerdo >= (1-2e0)m), grados en ventana.
  acuerdo = both-red + both-blue,  both-cbar <= m - max(deg_c(u),deg_c(v)) <= (1-q-)m
  => both-c >= (q- - 2e0)m - 2  en los DOS colores
  => el par se banca EN EL MISMO COLOR sobre both-c.

Anti-gemelos: acuerdo ~ 0 => both-red ~ both-blue ~ 0 => DIC-B4 no aplica.
PERO el DESACUERDO es maximo, y el desacuerdo tambien se parte exacto:
  desacuerdo = |N(u) cap Nbar(v)| + |Nbar(u) cap N(v)| =: cross_uv + cross_vu
y sobre S := N(u) cap Nbar(v):  u es ROJO-completo hacia S  y  v es AZUL-completo hacia S.
=> el par se banca BICOLOR sobre el mismo S. Y el banco bicolor ya lo consume DIC-B3.1.
"""
import math

G = 1 / math.log2(3.799202739615937)
QM, QP, E0 = 0.43, 0.57, 0.0440


def cota_dicb4(q_menos, e0):
    """both-c >= (q- - 2e0)  (normalizado)"""
    return q_menos - 2 * e0


def cota_espejo(q_menos, e0):
    """|N(u) cap Nbar(v)| = deg(u) - both-red >= q- - acuerdo, y acuerdo <= 2e0"""
    return q_menos - 2 * e0


print("LA DICOTOMIA COMPLETA — y el espejo da la MISMA cota")
print("=" * 76)
print(f"{'caso':>22} {'acuerdo':>9} {'lema':>12} {'conjunto S':>26} {'|S|/m >=':>10}")
filas = [
    ("casi-GEMELO",      f">= {1-2*E0:.3f}", "DIC-B4",  "both-c = N(u) cap N(v)",     cota_dicb4(QM, E0)),
    ("generico",         "~ 0,5",            "ninguno", "no viola (H1): no hay que bancar", None),
    ("casi-ANTI-GEMELO", f"<= {2*E0:.3f}",   "ESPEJO",  "N(u) cap Nbar(v)",           cota_espejo(QM, E0)),
]
for nombre, ac, lema, S, c in filas:
    cs = "—" if c is None else f"{c:.4f}"
    print(f"{nombre:>22} {ac:>9} {lema:>12} {S:>26} {cs:>10}")

print()
print("EL COSTO, Y ES EL MISMO")
print("=" * 76)
c4 = cota_dicb4(QM, E0)
bits_par = math.log2(1 / c4)
bits_vert = bits_par / 2
tasa = 0.5 - G * bits_vert
print(f"  DIC-B4 : |S|/m >= {c4:.4f}  ->  {bits_par:.3f} bits/par  =  {bits_vert:.3f} bits/vertice")
print(f"  ESPEJO : |S|/m >= {cota_espejo(QM,E0):.4f}  ->  identico, por el mismo conteo")
print(f"  tasa   = 1/2 - g*c_v = {tasa:+.4f}   (positiva ⟹ el banco gana)")

print()
print("POR QUE EL ESPEJO ES LEGITIMO")
print("=" * 76)
print("  (1) el DESACUERDO se parte exacto igual que el acuerdo:")
print("      dis = |N(u) cap Nbar(v)| + |Nbar(u) cap N(v)|")
print("  (2) sobre S := N(u) cap Nbar(v):  u es ROJO-completo y v es AZUL-completo")
print("  (3) => es un banco BICOLOR (B_R, B_B) sobre el MISMO S")
print("  (4) y el banco bicolor ya lo consume DIC-B3.1, que esta PROBADO para bicolor:")
print("      'Banco bicolor (B_R,B_B), cada vertice completo-EN-SU-COLOR hacia el host'")
print()
print("  => no hace falta mecanismo nuevo: hace falta el lema espejo de DIC-B4,")
print("     que es el MISMO conteo con 'acuerdo' cambiado por 'desacuerdo'.")

print()
print("Y LA DICOTOMIA QUEDA COMPLETA (era eso lo que faltaba)")
print("=" * 76)
print(f"  acuerdo >= {1-2*E0:.3f}   -> DIC-B4, mismo color")
print(f"  acuerdo <= {2*E0:.3f}     -> ESPEJO, colores opuestos")
print(f"  en el medio            -> el par NO viola (H1): no hay nada que bancar")
print()
print("  ⚠ Y hay que chequear que los tres casos CUBREN todo: (H1) es")
print(f"     <z_u,z_u'>/n <= {1-2*E0:.4f}, o sea que la viola exactamente el primer caso.")
print("     El tercer caso pasa (H1) por definicion. El segundo la pasa TAMBIEN")
print("     (es el que descubrimos hoy) — y por eso necesita el espejo, no (H1).")
