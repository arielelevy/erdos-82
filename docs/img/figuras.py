"""Genera las figuras de los README, en español (x.svg) y en inglés (x.en.svg).

    python docs/img/figuras.py

Sólo biblioteca estándar. El ejemplo de `problema.svg` se verifica por fuerza bruta antes de
dibujarlo: si el pentágono no es el único inducido regular de orden máximo, no se escribe nada.
Los textos salen de README.md / README.es.md: si cambia una etiqueta allá, se cambia acá.
"""
from itertools import combinations
from math import cos, pi, sin
from pathlib import Path
from xml.sax.saxutils import escape

AQUI = Path(__file__).parent
ANCHO = 760  # angosto a propósito: a 400 px de pantalla la letra de 22 queda en 11,6 px

ESTILO = """
    text { font-family: "Segoe UI", Helvetica, Arial, sans-serif; fill: #0f172a; font-size: 22px; }
    .h1 { font-size: 29px; font-weight: 700; }
    .h2 { font-size: 25px; font-weight: 700; }
    .b { font-weight: 700; }
    .g { fill: #475569; }
    .c { text-anchor: middle; }
    .fondo { fill: #ffffff; stroke: #cbd5e1; stroke-width: 1.5; }
    .panel { fill: #f1f5f9; }
    .bloque { fill: #e0ecff; stroke: #2563eb; stroke-width: 2; }
    .riel { stroke: #94a3b8; stroke-width: 4; fill: none; }
    .guia { stroke: #cbd5e1; stroke-width: 1.5; stroke-dasharray: 3 6; }
    .flecha { stroke: #475569; stroke-width: 3; fill: none; }
    .punta { fill: #475569; }
    .ok { fill: #15803d; } .par { fill: #b45309; } .no { fill: #b91c1c; }
    .fin { fill: #64748b; } .aj { fill: #2563eb; }
    .hueco { fill: #ffffff; }
    .trazo { stroke: #ffffff; stroke-width: 3; fill: none; stroke-linecap: round; stroke-linejoin: round; }
    .arista { stroke: #94a3b8; stroke-width: 3; }
    .arista-si { stroke: #2563eb; stroke-width: 7; }
    .vert { fill: #ffffff; stroke: #475569; stroke-width: 3; }
    .vert-si { fill: #2563eb; stroke: #2563eb; stroke-width: 3; }
    .num-si { fill: #ffffff; font-weight: 700; }
    @media (prefers-color-scheme: dark) {
      text { fill: #e6edf3; }
      .g { fill: #a8b3c0; }
      .fondo { fill: #0d1117; stroke: #3d444d; }
      .panel { fill: #171d26; }
      .bloque { fill: #14233d; stroke: #58a6ff; }
      .riel { stroke: #6e7a88; }
      .guia { stroke: #303842; }
      .flecha { stroke: #a8b3c0; } .punta { fill: #a8b3c0; }
      .ok { fill: #3fb950; } .par { fill: #e3a03a; } .no { fill: #ff7b72; }
      .fin { fill: #8b98a7; } .aj { fill: #58a6ff; }
      .hueco { fill: #0d1117; }
      .trazo { stroke: #0d1117; }
      .arista { stroke: #6e7a88; }
      .arista-si { stroke: #58a6ff; }
      .vert { fill: #0d1117; stroke: #a8b3c0; }
      .vert-si { fill: #58a6ff; stroke: #58a6ff; }
      .num-si { fill: #0d1117; }
    }
"""


class Lienzo:
    def __init__(self):
        self.p = []

    def add(self, s):
        self.p.append("  " + s)

    def texto(self, x, y, s, clase=""):
        self.add(f'<text x="{x:g}" y="{y:g}"' + (f' class="{clase}"' if clase else "") + f">{escape(s)}</text>")

    def parrafo(self, x, y, s, ancho, clase="", alto=29, em=0.49):
        """Escribe s en líneas de hasta `ancho` unidades y devuelve la y que sigue."""
        tope, linea = int(ancho / (22 * em)), ""
        for w in s.replace("log n", "log\u00a0n").replace("log₂ n", "log₂\u00a0n").split(" "):
            if linea and len(linea) + 1 + len(w) > tope:
                self.texto(x, y, linea, clase)
                y, linea = y + alto, w
            else:
                linea = f"{linea} {w}".strip()
        self.texto(x, y, linea, clase)
        return y + alto

    def marca(self, tipo, x, y):
        """El estado se lee por la forma además del color."""
        if tipo == "ok":
            self.add(f'<circle class="ok" cx="{x}" cy="{y}" r="12"/><path class="trazo" d="M{x-6} {y} l4 5 l8 -9"/>')
        elif tipo == "par":
            self.add(f'<circle class="par" cx="{x}" cy="{y}" r="12"/>'
                     f'<path class="hueco" d="M{x} {y-8} a8 8 0 0 1 0 16 z"/>')
        elif tipo == "no":
            self.add(f'<circle class="no" cx="{x}" cy="{y}" r="12"/>'
                     f'<path class="trazo" d="M{x-5} {y-5} l10 10 M{x+5} {y-5} l-10 10"/>')
        elif tipo == "fin":
            self.add(f'<rect class="fin" x="{x-11}" y="{y-11}" width="22" height="22" rx="3"/>'
                     f'<path class="trazo" d="M{x-5} {y} h10"/>')
        else:
            self.add(f'<path class="aj" d="M{x} {y-14} l14 14 l-14 14 l-14 -14 z"/>')

    def guardar(self, nombre, alto, titulo, desc):
        cab = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {ANCHO} {alto:g}" width="{ANCHO}" '
               f'height="{alto:g}" role="img" aria-labelledby="t d">\n  <title id="t">{escape(titulo)}</title>\n'
               f'  <desc id="d">{escape(desc)}</desc>\n  <style>{ESTILO}  </style>\n'
               f'  <rect class="fondo" x="1" y="1" width="{ANCHO-2}" height="{alto-2:g}" rx="12"/>\n')
        (AQUI / nombre).write_text(cab + "\n".join(self.p) + "\n</svg>\n", encoding="utf-8", newline="\n")


# ---------------------------------------------------------------- el problema

ARISTAS = [(0, 1), (1, 2), (2, 3), (3, 4), (4, 0), (5, 0), (5, 1), (6, 2), (6, 3), (7, 3), (7, 4)]


def regulares_maximos(n, aristas):
    """Todos los inducidos regulares de orden máximo, por fuerza bruta: [(vértices, grado)]."""
    ady = {frozenset(e) for e in aristas}
    for k in range(n, 0, -1):
        halladas = []
        for U in combinations(range(n), k):
            grados = {sum(frozenset((u, v)) in ady for v in U if v != u) for u in U}
            if len(grados) == 1:
                halladas.append((U, grados.pop()))
        if halladas:
            return halladas


def problema(i, nombre):
    maximos = regulares_maximos(8, ARISTAS)
    if maximos != [((0, 1, 2, 3, 4), 2)]:
        raise SystemExit(f"el ejemplo no sirve: {maximos}")
    L = Lienzo()
    titulo = ("¿Qué es un subgrafo inducido regular?", "What is a regular induced subgraph?")[i]
    L.texto(30, 48, titulo, "h1")
    L.texto(200, 96, ("Un grafo G con 8 vértices", "A graph G on 8 vertices")[i], "c b")
    L.texto(560, 96, ("Su mayor inducido regular", "Its largest regular one")[i], "c b")
    radio, afuera = 82, 145
    ang = [-pi / 2 + 2 * pi * k / 5 for k in range(5)]
    medio = lambda a, b: -pi / 2 + 2 * pi * (a + b) / 10
    pos = [(radio * cos(a), radio * sin(a)) for a in ang]
    pos += [(afuera * cos(t), afuera * sin(t)) for t in (medio(0, 1), medio(2, 3), medio(3, 4))]
    grado = [sum(v in e for e in ARISTAS) for v in range(8)]
    for cx, marcado in ((200, False), (560, True)):
        P = [(cx + x, 250 + y) for x, y in pos]
        for a, b in ARISTAS:
            si = marcado and a < 5 and b < 5
            L.add('<line class="%s" x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f"/>'
                  % (("arista-si" if si else "arista"), *P[a], *P[b]))
        for v, (x, y) in enumerate(P):
            si = marcado and v < 5
            L.add(f'<circle class="{"vert-si" if si else "vert"}" cx="{x:.1f}" cy="{y:.1f}" r="20"/>')
            if not marcado or si:
                L.texto(round(x, 1), round(y + 8, 1), str(2 if si else grado[v]), "c num-si" if si else "c")
    L.parrafo(40, 444, ("El número es el grado: cuántas líneas llegan al vértice. No son todos iguales.",
                        "Each number is a degree: how many lines meet there. They are not all equal.")[i], 330, "g")
    L.parrafo(400, 444, ("Quedan 5 vértices y todas las líneas entre ellos. Cada uno tiene grado 2: F(G) = 5.",
                         "Keep 5 vertices and every line between them. Each has degree 2: F(G) = 5.")[i], 330, "g")
    L.add('<rect class="panel" x="20" y="562" width="720" height="150" rx="10"/>')
    L.texto(40, 598, ("La pregunta de Erdős, Fajtlowicz y Staton", "The question of Erdős, Fajtlowicz and Staton")[i], "b")
    L.parrafo(40, 630, ("F(n) es el valor más chico de F(G) entre todos los grafos de n vértices. ¿Crece más "
                        "rápido que log n? Sí: lo probaron en Lean Howe, Huffman, Kohlmeyer y Kruer.",
                        "F(n) is the smallest F(G) over all graphs on n vertices. Does it grow faster than "
                        "log n? Yes: Howe, Huffman, Kohlmeyer and Kruer proved it in Lean.")[i], 690)
    L.guardar(nombre, 732, titulo, (
        "Izquierda: un grafo de 8 vértices con el grado de cada uno. Derecha: el mismo grafo con un ciclo de 5 "
        "vértices marcado, que es su único subgrafo inducido regular de orden máximo.",
        "Left: a graph on 8 vertices with the degree of each. Right: the same graph with a 5-cycle marked, "
        "its only regular induced subgraph of maximum order.")[i])


# ---------------------------------------------------------------- los caminos

COLUMNAS = [("ago", "Aug"), ("sep–oct", "Sep–Oct"), ("nov", "Nov"), ("14–23 dic", "14–23 Dec"), ("24–25 dic", "24–25 Dec")]
LEYENDA = [
    ("ok", "probado o compilado; lo revisó un agente de IA", "proved or compiled; reviewed by one AI agent"),
    ("par", "parcial, condicional o lectura", "partial, conditional, or a reading"),
    ("no", "refutado", "refuted"),
    ("fin", "cerrado o sin avance", "closed, or no progress"),
    ("aj", "resultado de otros", "result by others"),
]
# (título es, en, [(estado, columna, es, en)])
CAMINOS = [
    ("1. Modelo aleatorio y techo √n", "1. Random model and the √n ceiling", [
        ("no", 0, "v1: la prueba del techo √n no valía. Lo probaron Dyson y McKay.",
         "v1: our proof of the √n ceiling was not valid. Dyson and McKay proved it."),
        ("par", 0, "v2: F ≥ n^(1/2−ε) en el modelo, condicional a dos hipótesis.",
         "v2: F ≥ n^(1/2−ε) in the model, conditional on two hypotheses."),
        ("ok", 3, "Borrador: las dos hipótesis y F ≥ c√n en el modelo. La prioridad del orden √n es de Charroin.",
         "Draft: both hypotheses, and F ≥ c√n in the model. Priority for the order √n is Charroin's."),
    ]),
    ("2. Ramsey como piso", "2. Ramsey as a floor", [
        ("par", 0, "Dos constantes mejores para log n, condicionales a un lema sin probar.",
         "Two better constants for log n, conditional on an unproved lemma."),
        ("fin", 1, "Congelado. Los homogéneos no pasan de 2·log₂ n: por acá no se llega a #82.",
         "Frozen. Homogeneous sets stop at 2·log₂ n, so this road cannot reach #82."),
    ]),
    ("3. Ramsey como hipótesis", "3. Ramsey as a hypothesis", [
        ("par", 0, "Lemas para grafos cuyos homogéneos no pasan de C·log n.",
         "Lemmas on graphs whose homogeneous sets stay below C·log n."),
        ("fin", 0, "Frenado en un teorema de límite local para un grafo fijo.",
         "Stopped at a local limit theorem for one fixed graph."),
    ]),
    ("4. Reducciones deterministas", "4. Deterministic reductions", [
        ("ok", 1, "Estructura forzada si F es chico: filtro del injerto, cocientes primos.",
         "Structure forced by a small F: graft filter, prime quotients."),
        ("ok", 2, "Partir en mitades con pareja fija equivale a #82.",
         "Halving with a fixed pair is equivalent to #82."),
        ("ok", 3, "Lemas cuantitativos B₂, E₁ y (P).", "Quantitative lemmas B₂, E₁ and (P)."),
        ("no", 3, "Lemas A₀, B₀ y C₀.", "Lemmas A₀, B₀ and C₀."),
        ("no", 4, "El paso uniforme del paper A: un grafo de 8 vértices ya impide el de mitades.",
         "The uniform step of paper A: an 8-vertex graph already breaks its halving case."),
        ("fin", 4, "17 rutas hacia F(n) ≥ n^c: dos refutadas, tres cortadas y doce parciales. Ninguna avanzó.",
         "17 routes to F(n) ≥ n^c: two refuted, three cut, twelve partial. None moved forward."),
    ]),
    ("5. La prueba de #82 y su tasa", "5. The proof of #82 and its rate", [
        ("aj", 3, "Prueba formal de Howe, Huffman, Kohlmeyer y Kruer. Acá se recompiló.",
         "Formal proof by Howe, Huffman, Kohlmeyer and Kruer. Recompiled here."),
        ("ok", 4, "Cuatro recortes de esa prueba compilan hasta el teorema final.",
         "Four trims of that proof compile up to the final theorem."),
        ("par", 4, "La lectura de sus umbrales sugiere una tasa explícita. No es teorema.",
         "Reading its thresholds suggests an explicit rate. Not a theorem."),
    ]),
]


def caminos(i, nombre):
    L = Lienzo()
    titulo = ("Los caminos recorridos y cómo terminaron", "The roads taken, and how each one ended")[i]
    L.texto(30, 48, titulo, "h1")
    L.texto(30, 80, ("Erdős #82, de agosto a diciembre de 2026", "Erdős #82, August to December 2026")[i], "g")
    y = 118
    for tipo, *txt in LEYENDA:
        L.marca(tipo, 44, y - 7)
        L.texto(68, y, txt[i])
        y += 33
    X = [80 + 150 * c for c in range(5)]
    for es, en, items in [(a, b, c) for a, b, c in CAMINOS]:
        y += 8
        arriba = len(L.p)
        y0 = y
        L.texto(36, y + 36, (es, en)[i], "h2")
        for c, x in enumerate(X):
            L.texto(x, y + 72, COLUMNAS[c][i], "c g")
        yr = y + 100
        porcol = {}
        for tipo, c, *_ in items:
            porcol.setdefault(c, []).append(tipo)
        puntos = [(t, X[c] + 34 * (k - (len(ts) - 1) / 2)) for c, ts in sorted(porcol.items()) for k, t in enumerate(ts)]
        L.add(f'<line class="guia" x1="{X[0]-40}" y1="{yr}" x2="{X[-1]+40}" y2="{yr}"/>')
        L.add(f'<line class="riel" x1="{puntos[0][1]}" y1="{yr}" x2="{puntos[-1][1]}" y2="{yr}"/>')
        for t, x in puntos:
            L.marca(t, x, yr)
        y = yr + 50
        for tipo, c, *txt in items:
            L.marca(tipo, 50, y - 7)
            y = L.parrafo(76, y, txt[i], 645) + 7
        L.p.insert(arriba, f'  <rect class="panel" x="16" y="{y0}" width="728" height="{y - y0 - 12}" rx="10"/>')
        y += 2
    y += 26
    L.texto(30, y, ("Sigue abierto", "Still open")[i], "b")
    y = L.parrafo(30, y + 30, ("Una tasa explícita para F(n)/log n que sea teorema, y la cota F(n) ≥ n^c.",
                               "An explicit rate for F(n)/log n that is a theorem, and the bound F(n) ≥ n^c.")[i], 700)
    L.guardar(nombre, y + 4, titulo, (
        "Cinco líneas de trabajo sobre un eje de cinco etapas. Cada marca dice cómo terminó un resultado: probado "
        "y revisado por un agente, parcial, refutado, cerrado o de otros.",
        "Five lines of work on a five-stage time axis. Each mark says how a result ended: proved and reviewed by "
        "one agent, partial, refuted, closed, or by others.")[i])


# ---------------------------------------------------------------- las rutas hacia n^c

# Estados y motivos: review/enjambre/174_cierre_lineas_3_y_4.md, tabla de la línea 4.
# (estado, título es, en, [(nombre es, en, informes, motivo es, en)])
RUTAS = [
    ("no", "Refutadas", "Refuted", [
        ("Simetría y órbitas", "Symmetry and orbits", "42, 44",
         "En un G(n,½) típico, todo inducido vértice-transitivo tiene menos de 4·log₂ n + 6 vértices.",
         "In a typical G(n,½), every vertex-transitive induced subgraph has fewer than 4·log₂ n + 6 vertices."),
        ("Dos fases con Howe al final", "Two phases, ending with Howe", "72, 86",
         "Su paso uniforme es falso, y no mejora a Howe directo.",
         "Its uniform step is false, and it does not improve on Howe directly."),
    ]),
    ("fin", "Cortadas: repiten algo ya descartado", "Cut: they repeat a discarded idea", [
        ("Congruencia más casi regular", "Congruence plus almost regular", "73, 87",
         "Pide grados congruentes módulo q, descartado en agosto.",
         "Needs degrees congruent mod q, discarded in August."),
        ("Método polinomial", "Polynomial method", "76, 90",
         "El paso de Chevalley–Warning ya se había descartado en agosto.",
         "Its Chevalley–Warning step had been discarded in August."),
        ("Uniformidad local o estructura", "Local uniformity or structure", "78, 92",
         "Termina en la ruta por simetría, que cae.", "It ends in the symmetry route, which fails."),
    ]),
    ("par", "Parciales: ninguna avanzó", "Partial: none moved forward", [
        ("Adentro de la prueba de Howe", "Inside Howe's proof", "41, 43",
         "Su lema equivale a F(n) ≥ (log n)^(1+c): no achica el problema.",
         "Its lemma is equivalent to F(n) ≥ (log n)^(1+c): the problem gets no smaller."),
        ("Techo de la interfaz HasSample", "Ceiling of the HasSample interface", "70",
         "No se decidió el exponente 4/3. Es la única ruta sin refutador.",
         "The exponent 4/3 was not decided. The only route without a refuter."),
        ("Primos lejos de módulos", "Prime graphs far from modules", "71, 85",
         "El enunciado literal es vacuo; la versión de distancia relativa sigue abierta.",
         "The literal statement is vacuous; the relative-distance version is open."),
        ("Banco por elección aleatoria", "Bank by dependent random choice", "74, 88",
         "No alcanza para corregir los grados. Refutación sin revisión cruzada.",
         "Not enough to correct the degrees. Refutation not cross-checked."),
        ("Grados distintos o regular grande", "Distinct degrees or a large regular", "75, 89",
         "El sublema que falta equivale a la meta, salvo el exponente.",
         "The missing sublemma is equivalent to the goal, up to the exponent."),
        ("Desigualdad funcional", "Functional inequality", "77, 91",
         "Cae su primer lema; la desigualdad sigue abierta.",
         "Its first lemma fails; the inequality is open."),
        ("De regular menos un vértice a todos", "From regular minus a vertex to all", "79, 93",
         "Falta el paso que lo transfiere a cualquier grafo.",
         "The step that transfers it to every graph is missing."),
        ("Contar grafos con F chico", "Counting graphs with small F", "80, 94",
         "Falsa para c grande, sin revisión cruzada; para c ≤ ½ equivale a la meta.",
         "False for large c, not cross-checked; for c ≤ ½ it is equivalent to the goal."),
        ("Potencial para el pelado", "A potential for degree peeling", "81, 95",
         "Su lema equivale a la meta; caen los potenciales monótonos.",
         "Its lemma is equivalent to the goal; monotone potentials fail."),
        ("Escalera de spread", "Spread ladder", "82, 96",
         "Cae el peldaño de spread √n, sin revisión cruzada; el de spread 1 sigue abierto.",
         "The spread √n rung fails, not cross-checked; the spread 1 rung is open."),
        ("Absorbentes por casi gemelos", "Absorbers from near-twins", "83, 97",
         "Cae para c > ½, sin revisión cruzada; c ≤ ½ sigue abierto.",
         "Fails for c > ½, not cross-checked; c ≤ ½ is open."),
        ("Grafos F-críticos", "F-critical graphs", "84, 98",
         "La familia intersecante no sirve para c < ½. Sin revisión cruzada.",
         "The intersecting family does not work for c < ½. Not cross-checked."),
    ]),
]


def rutas(i, nombre):
    L = Lienzo()
    total = sum(len(r[3]) for r in RUTAS)
    titulo = (f"Las {total} rutas probadas hacia F(n) ≥ n^c", f"The {total} routes tried towards F(n) ≥ n^c")[i]
    L.texto(30, 48, titulo, "h1")
    y = L.parrafo(30, 82, ("Ninguna llegó. Los números son los informes de review/enjambre: autor y refutador. "
                           "Estados según el 174, resumen de un agente de IA.",
                           "None got there. Numbers are the reports in review/enjambre: author and refuter. "
                           "States follow report 174, a summary by one AI agent.")[i], 700, "g")
    for tipo, es, en, items in RUTAS:
        y0, arriba = y, len(L.p)
        L.texto(36, y + 36, f"{(es, en)[i]} ({len(items)})", "h2")
        y += 78
        for r in items:
            L.marca(tipo, 50, y - 7)
            L.texto(76, y, f"{r[i]} · {r[2]}", "b")
            y = L.parrafo(76, y + 29, r[3 + i], 645, "g") + 12
        L.p.insert(arriba, f'  <rect class="panel" x="16" y="{y0}" width="728" height="{y - y0 - 18}" rx="10"/>')
        y += 2
    L.guardar(nombre, y, titulo, "; ".join(
        f"{(es, en)[i]}: " + ", ".join(r[i] for r in items) for _, es, en, items in RUTAS) + ".")


# ---------------------------------------------------------------- la prueba de Howe y otros

BLOQUES = [
    ("Teorema inverso", "Inverse theorem", "Part018–026",
     "Marton (PFR) con entropía. Una suma de filas concentrada da un subgrupo.",
     "Entropic Marton (PFR). A concentrated sum of rows yields a subgroup.",
     [("par", "Constante 64·m³ → 32·m³ o 30·m³+1. Compila, sin revisión.",
       "Constant 64·m³ → 32·m³ or 30·m³+1. Compiles, not reviewed.")]),
    ("Rama directa", "Direct branch", "Part027–036",
     "Escalas, grados módulo q y cierre exacto. Prueba el enunciado «Trials».",
     "Scales, degrees mod q and an exact finish. Proves the statement “Trials”.",
     [("par", "Mejor constante del potencial (1/α baja 625 veces). Compila, sin revisión.",
       "Better potential constant (1/α drops 625-fold). Compiles, not reviewed.")]),
    ("Construcción principal", "Main construction", "Part000–017",
     "Vecindarios ricos, banco de reserva, cambio de medida y pegamento. Acá están los tres cuellos.",
     "Rich neighbourhoods, a reserve bank, a change of measure, and gluing. The three bottlenecks sit here.",
     [("ok", "Recorte 02 (Part009): testigo logarítmico.", "Trim 02 (Part009): a logarithmic witness."),
      ("ok", "Recorte 03 (Part014): cuatro bloques a la vez.", "Trim 03 (Part014): four blocks at once."),
      ("ok", "Recorte 40 (Part013): prior_density.", "Trim 40 (Part013): prior_density.")]),
    ("F(n)/log n → ∞", "F(n)/log n → ∞", "Part036:261",
     "Cualitativo: no da una tasa.", "Qualitative: it gives no rate.",
     [("ok", "Recompilado: sólo los tres axiomas habituales de Lean.",
       "Recompiled: only Lean's three standard axioms."),
      ("ok", "Q₀ sale como corolario.", "Q₀ follows as a corollary.")]),
]


def prueba(i, nombre):
    L = Lienzo()
    titulo = ("La prueba de #82 por dentro", "Inside the proof of #82")[i]
    L.texto(30, 48, titulo, "h1")
    y = L.parrafo(30, 82, ("Prueba formal de Howe, Huffman, Kohlmeyer y Kruer: 37 archivos Lean. El agrupamiento "
                           "es nuestra lectura.",
                           "Formal proof by Howe, Huffman, Kohlmeyer and Kruer: 37 Lean files. The grouping is "
                           "our reading.")[i], 700, "g")
    y += 18
    L.texto(64, y, ("La prueba, de ellos", "The proof, theirs")[i], "b")
    L.texto(424, y, ("Lo que hicimos acá", "What we did here")[i], "b")
    y += 18
    cajas = []
    for b in BLOQUES:
        y0, arriba = y, len(L.p)
        L.texto(80, y + 36, b[i], "h2")
        L.texto(80, y + 64, b[2], "g")
        yi = L.parrafo(80, y + 96, b[3 + i], 305)
        yd = y + 36
        for tipo, *txt in b[5]:
            L.marca(tipo, 436, yd - 7)
            yd = L.parrafo(460, yd, txt[i], 275) + 6
        y = max(yi - 8, yd - 8)
        L.p.insert(arriba, f'  <rect class="bloque" x="64" y="{y0}" width="332" height="{y - y0}" rx="10"/>')
        cajas.append((y0, y))
        y += 44
    # rama → construcción → teorema, y el inverso a la rama
    for (_, a), (b, _) in zip(cajas, cajas[1:]):
        L.add(f'<path class="flecha" d="M230 {a} V{b-12}"/><path class="punta" d="M230 {b-1} l-9 -14 h18 z"/>')
    # el inverso también alimenta la construcción principal, por el costado
    a, b = sum(cajas[0]) / 2, sum(cajas[2]) / 2
    L.add(f'<path class="flecha" d="M64 {a} H34 V{b} H52"/><path class="punta" d="M63 {b} l-14 -9 v18 z"/>')

    y += 4
    y0, arriba = y, len(L.p)
    L.texto(36, y + 36, ("¿Desde qué n vale? Lectura, no teorema", "From which n does it hold? A reading, not a theorem")[i], "b")
    y += 62
    for n, es, en in ((7, "original", "original"), (4, "con 02 y 03", "with 02 and 03")):
        L.texto(36, y + 23, (es, en)[i])
        for k in range(n):
            L.add(f'<rect class="{"par" if n == 4 else "fin"}" x="{204 + 42 * k}" y="{y}" width="36" height="30" rx="4"/>')
        L.texto(204 + 42 * n + 8, y + 23, (f"{n} exponenciales", f"{n} exponentials")[i])
        y += 42
    y = L.parrafo(36, y + 24, ("Cada cuadro es una exponencial iterada en el umbral. El recorte 40 quizás baje a 3: "
                               "es lectura, sin decidir.",
                               "Each box is one iterated exponential in the threshold. Trim 40 may bring it to 3: "
                               "a reading, still undecided.")[i], 690, "g")
    L.p.insert(arriba, f'  <rect class="panel" x="16" y="{y0}" width="728" height="{y - y0 - 10}" rx="10"/>')
    y += 26
    for tipo, *txt in LEYENDA[:1] + [("par", "compila sin revisión, o es lectura", "compiles without review, or is a reading")]:
        L.marca(tipo, 44, y - 7)
        L.texto(68, y, txt[i])
        y += 33
    L.guardar(nombre, y - 6, titulo, (
        "Cuatro bloques: el teorema inverso alimenta la rama directa y la construcción principal; la rama directa "
        "prueba Trials, que usa la construcción principal para llegar al teorema. Al lado de cada bloque, lo hecho "
        "en este repo. Abajo, la altura de los umbrales según la lectura: siete exponenciales, o cuatro con dos recortes.",
        "Four blocks: the inverse theorem feeds the direct branch and the main construction; the direct branch proves "
        "Trials, which the main construction uses to reach the theorem. Next to each block, the work done in this "
        "repository. Below, the height of the thresholds as read: seven exponentials, or four with two trims.")[i])


# ---------------------------------------------------------------- qué tan cerca quedamos

# Fuentes, afirmación por afirmación: review/2026-12-25/INFORME_cercania.md.
# (marca, trazo del borde, fórmula es, en, estado es, en, [(obstáculo es, en)])
METAS = [
    ("aj", "", "F(n)/log n → ∞  (problema #82)", "F(n)/log n → ∞  (problem #82)",
     "Probada por Howe, Huffman, Kohlmeyer y Kruer. Acá se recompiló un port público.",
     "Proved by Howe, Huffman, Kohlmeyer and Kruer. We recompiled a public port.",
     [("Ramsey como piso: los homogéneos pueden quedarse en 2·log₂ n.",
       "Ramsey as a floor: homogeneous sets can stop at 2·log₂ n."),
      ("Ramsey como hipótesis: faltó un límite local para un grafo fijo.",
       "Ramsey as a hypothesis: a local limit theorem for one fixed graph was missing."),
      ("Reducciones: varias resultaron equivalentes a #82 y no acercaban.",
       "Reductions: several turned out equivalent to #82, so no closer."),
      ("Frente a su prueba: no teníamos el teorema inverso y contábamos en vez de construir.",
       "Next to their proof: we lacked the inverse theorem, and counted instead of building.")]),
    ("par", "14 8", "Una tasa explícita", "An explicit rate",
     "Candidata, con log₄. Es una lectura, no un teorema.",
     "Candidate, with log₄. A reading, not a theorem.",
     [("El Lean no dice desde qué n vale.", "The Lean code does not say from which n it holds."),
      ("pattern_uniform: cambiar sólo los emisores no alcanza.",
       "pattern_uniform: changing only the senders is not enough."),
      ("prior_density: el recorte compila; cuánto baja el umbral es lectura.",
       "prior_density: the trim compiles; how much it lowers the threshold is a reading."),
      ("tilt_window: el recorte 02 achica lo que recibe; el lema sigue igual.",
       "tilt_window: trim 02 shrinks what it receives; the lemma is unchanged.")]),
    ("abierta", "3 7", "F(n) ≥ n^c  (más fuerte que #82)", "F(n) ≥ n^c  (stronger than #82)",
     "Abierta.", "Open.",
     [("17 rutas, ninguna avanzó: 0 probadas, 2 refutadas, 3 cortadas, 12 parciales. Resumen de un agente, sin "
       "revisión.",
       "17 routes, none moved forward: 0 proved, 2 refuted, 3 cut, 12 partial. Summary by one agent, not "
       "reviewed.")]),
]


def cercania(i, nombre):
    L = Lienzo()
    titulo = ("Qué tan cerca quedamos", "How close we got")[i]
    L.texto(30, 48, titulo, "h1")
    y = L.parrafo(30, 82, ("Tres metas, cada una más fuerte que la anterior. Cada barra es un obstáculo con el que "
                           "chocamos.",
                           "Three goals, each stronger than the one before. Each bar is an obstacle we ran "
                           "into.")[i], 700, "g")
    y += 4
    for n, (tipo, trazo, es, en, ees, een, cortes) in enumerate(METAS):
        x = 16 + 30 * n
        y0, arriba = y, len(L.p)
        if tipo == "abierta":
            L.add(f'<circle class="flecha" cx="{x+28}" cy="{y+30}" r="12" stroke-dasharray="3 4"/>')
            L.texto(x + 28, y + 37, "?", "c b")
        else:
            L.marca(tipo, x + 28, y + 30)
        L.texto(x + 52, y + 38, (es, en)[i], "h2")
        y = L.parrafo(x + 20, y + 72, (ees, een)[i], 710 - x, "b") + 6
        for corte in cortes:
            L.add(f'<path class="riel" d="M{x+20} {y-7} h22"/><path class="flecha" d="M{x+45} {y-20} v26"/>')
            y = L.parrafo(x + 60, y, corte[i], 670 - x) + 8
        borde = f' stroke-dasharray="{trazo}"' if trazo else ""
        L.p.insert(arriba, f'  <rect class="bloque" x="{x}" y="{y0}" width="{744-x}" height="{y - y0 - 14}" rx="10"{borde}/>')
    y += 16
    L.texto(30, y, ("Qué haría falta", "What it would take")[i], "b")
    y = L.parrafo(30, y + 30, ("Tasa: escribir en Lean el umbral como función explícita.",
                               "Rate: write the threshold in Lean as an explicit function.")[i], 700)
    y = L.parrafo(30, y, ("n^c: para empezar, una ruta cuyo primer lema no equivalga a la meta.",
                          "n^c: to begin with, a route whose first lemma is not equivalent to the goal.")[i], 700)
    y = L.parrafo(30, y + 8, ("Borde lleno: probado. A trazos: candidato. Punteado: abierto. Las posiciones y los "
                              "tamaños no están a escala.",
                              "Solid border: proved. Dashed: candidate. Dotted: open. Positions and sizes are not "
                              "to scale.")[i], 700, "g")
    L.guardar(nombre, y - 6, titulo, (
        "Tres metas. F(n)/log n → ∞ la probaron otros; la tasa explícita es una candidata leída, no un teorema; "
        "F(n) ≥ n^c está abierta. Debajo de cada una, el obstáculo donde se cortó cada camino de este repositorio.",
        "Three goals. F(n)/log n → ∞ was proved by others; the explicit rate is a candidate from a reading, not a "
        "theorem; F(n) ≥ n^c is open. Under each, the obstacle where each road of this repository stopped.")[i])


if __name__ == "__main__":
    for i, sufijo in enumerate((".svg", ".en.svg")):
        cercania(i, "cercania" + sufijo)
        problema(i, "problema" + sufijo)
        caminos(i, "caminos" + sufijo)
        rutas(i, "rutas" + sufijo)
        prueba(i, "prueba_howe" + sufijo)
    print("10 figuras escritas; ejemplo verificado: F(G) = 5, único máximo")
