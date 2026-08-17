# -*- coding: utf-8 -*-
"""Genera usage/claude_code_vs_chat.pptx a partir del guion del pase 5.

Estructura: lineas 1-230 = MOTOR reusable (paleta + helpers). Desde ahi = contenido
de este deck. El motor es el activo; el contenido es descartable.
"""

from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
import os

# ============================================================ MOTOR: paleta
BG     = RGBColor(0xFC, 0xFC, 0xFD)
INK    = RGBColor(0x10, 0x18, 0x28)
MUTED  = RGBColor(0x66, 0x70, 0x85)
FAINT  = RGBColor(0x98, 0xA2, 0xB3)
ACCENT = RGBColor(0xB4, 0x53, 0x1F)
SEC    = RGBColor(0x0F, 0x5C, 0x5C)
RULE   = RGBColor(0xE4, 0xE7, 0xEC)
PANEL  = RGBColor(0xF4, 0xF5, 0xF7)
TINT   = RGBColor(0xFD, 0xF6, 0xF1)
TINT2  = RGBColor(0xF0, 0xF6, 0xF5)
WHITE  = RGBColor(0xFF, 0xFF, 0xFF)
DARKBG = RGBColor(0x10, 0x18, 0x28)
DARKPN = RGBColor(0x1A, 0x23, 0x35)
DARKLN = RGBColor(0x34, 0x3E, 0x52)
DARKMU = RGBColor(0x98, 0xA2, 0xB3)

FONT = "Segoe UI"
MONO = "Consolas"

W, H = Inches(13.333), Inches(7.5)
ML = Inches(0.75)
MR = Inches(0.75)
CW = W - ML - MR

prs = Presentation()
prs.slide_width, prs.slide_height = W, H
BLANK = prs.slide_layouts[6]
_page = [0]

# ============================================================ MOTOR: helpers
def rect(sl, x, y, w, h, fill=None, line=None, lw=Pt(1.0), shape=MSO_SHAPE.RECTANGLE):
    s = sl.shapes.add_shape(shape, x, y, w, h)
    if fill is None:
        s.fill.background()
    else:
        s.fill.solid(); s.fill.fore_color.rgb = fill
    if line is None:
        s.line.fill.background()
    else:
        s.line.color.rgb = line; s.line.width = lw
    s.shadow.inherit = False
    return s


def tb(sl, x, y, w, h):
    box = sl.shapes.add_textbox(x, y, w, h)
    tf = box.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    return tf


def para(tf, first=False):
    return tf.paragraphs[0] if first else tf.add_paragraph()


def rich(p, text, size=13, color=INK, bold=False, italic=False, space_after=6, line=1.28):
    """Marca inline: **negrita**. Un [V]/[M]/[D]/[O] final va en gris chico."""
    p.space_after = Pt(space_after)
    p.line_spacing = line
    tag = None
    t = text.rstrip()
    for mark in ("[V]", "[M]", "[D]", "[O]"):
        if t.endswith(mark):
            tag = mark
            t = t[: -len(mark)].rstrip()
            break
    for i, chunk in enumerate(t.split("**")):
        if not chunk:
            continue
        r = p.add_run(); r.text = chunk
        r.font.size = Pt(size); r.font.name = FONT
        r.font.bold = bold or (i % 2 == 1)
        r.font.italic = italic
        r.font.color.rgb = color if i % 2 == 0 else (color if bold else INK)
    if tag:
        r = p.add_run(); r.text = "   " + tag
        r.font.size = Pt(max(8, size - 4)); r.font.name = FONT
        r.font.color.rgb = FAINT
    return p


def mono(p, text, size=12, color=INK, space_after=4):
    p.space_after = Pt(space_after); p.line_spacing = 1.2
    r = p.add_run(); r.text = text
    r.font.size = Pt(size); r.font.name = MONO; r.font.color.rgb = color
    return p


def frame(sl, kicker, title, sub=None, dark=False):
    _page[0] += 1
    ink = WHITE if dark else INK
    mu = DARKMU if dark else MUTED
    rect(sl, ML, Inches(0.40), Inches(0.46), Inches(0.055), fill=ACCENT)
    if kicker:
        tf = tb(sl, ML, Inches(0.56), CW, Inches(0.26))
        p = para(tf, True); p.space_after = Pt(0)
        r = p.add_run(); r.text = kicker.upper()
        r.font.size = Pt(9.5); r.font.name = FONT; r.font.bold = True
        r.font.color.rgb = ACCENT
    twolines = len(title) > 60
    tsize = 25 if twolines else 27
    tf = tb(sl, ML, Inches(0.86), CW, Inches(1.0) if twolines else Inches(0.62))
    p = para(tf, True); p.space_after = Pt(0); p.line_spacing = 1.04
    r = p.add_run(); r.text = title
    r.font.size = Pt(tsize); r.font.name = FONT; r.font.bold = True
    r.font.color.rgb = ink
    y = Inches(1.88) if twolines else Inches(1.52)
    if sub:
        tf = tb(sl, ML, y, CW - Inches(0.4), Inches(0.4))
        p = para(tf, True); p.space_after = Pt(0); p.line_spacing = 1.2
        for i, chunk in enumerate(sub.split("**")):
            if not chunk:
                continue
            r = p.add_run(); r.text = chunk
            r.font.size = Pt(12.5); r.font.name = FONT
            r.font.bold = (i % 2 == 1)
            r.font.color.rgb = mu if i % 2 == 0 else (ACCENT if not dark else WHITE)
        y = Inches(2.42) if twolines else Inches(2.05)
    tf = tb(sl, ML, H - Inches(0.52), Inches(7.4), Inches(0.24))
    p = para(tf, True); p.space_after = Pt(0)
    r = p.add_run(); r.text = "Claude Code remoto vs Claude chat  ·  analisis en 5 pasadas (usage/)"
    r.font.size = Pt(8.5); r.font.name = FONT; r.font.color.rgb = FAINT if not dark else DARKMU
    tf = tb(sl, W - Inches(1.4), H - Inches(0.52), Inches(0.65), Inches(0.24))
    p = para(tf, True); p.space_after = Pt(0); p.alignment = PP_ALIGN.RIGHT
    r = p.add_run(); r.text = "%02d" % _page[0]
    r.font.size = Pt(9); r.font.name = FONT; r.font.bold = True
    r.font.color.rgb = FAINT if not dark else DARKMU
    return y


def new(dark=False):
    sl = prs.slides.add_slide(BLANK)
    rect(sl, 0, 0, W, H, fill=DARKBG if dark else BG)
    return sl


def bullets(sl, y, items, size=13, w=None, gap=7, color=INK, mark="▪  ", mcol=ACCENT):
    tf = tb(sl, ML, y, w or (CW - Inches(0.3)), H - y - Inches(0.8))
    first = True
    for it in items:
        p = para(tf, first); first = False
        if it == "":
            p.space_after = Pt(4)
            r = p.add_run(); r.text = " "; r.font.size = Pt(5)
            continue
        p.space_after = Pt(gap); p.line_spacing = 1.24
        lead = mark
        if it.startswith("> "):
            lead = ""; it = it[2:]
        if lead:
            r = p.add_run(); r.text = lead
            r.font.size = Pt(size); r.font.name = FONT; r.font.color.rgb = mcol
        rich(p, it, size=size, color=color, space_after=gap)
    return tf


def panel(sl, x, y, w, h, head, items, fill=WHITE, line=RULE, lw=Pt(1.0), hcol=ACCENT,
          size=11.5, gap=9, lead_para=None, numbered=False, mark="▪  "):
    rect(sl, x, y, w, h, fill=fill, line=line, lw=lw)
    tf = tb(sl, x + Inches(0.28), y + Inches(0.24), w - Inches(0.56), h - Inches(0.42))
    p = para(tf, True); p.space_after = Pt(10)
    r = p.add_run(); r.text = head
    r.font.size = Pt(11); r.font.name = FONT; r.font.bold = True; r.font.color.rgb = hcol
    if lead_para:
        rich(para(tf), lead_para, size=size + 1.5, color=INK, space_after=11)
    for i, it in enumerate(items, start=1):
        p = para(tf); p.space_after = Pt(gap); p.line_spacing = 1.2
        r = p.add_run(); r.text = ("%d  " % i) if numbered else mark
        r.font.size = Pt(size); r.font.name = FONT; r.font.bold = numbered
        r.font.color.rgb = hcol
        rich(p, it, size=size, space_after=gap)
    return tf


def note(sl, y, text, size=11.5, color=MUTED, fill=None, line=None, h=Inches(0.85), w=None):
    ww = w or CW
    if fill is not None:
        rect(sl, ML, y, ww, h, fill=fill, line=line, lw=Pt(1.4))
        tf = tb(sl, ML + Inches(0.28), y + Inches(0.17), ww - Inches(0.56), h - Inches(0.3))
        rich(para(tf, True), text, size=size, color=INK, space_after=0)
    else:
        tf = tb(sl, ML, y, ww, Inches(0.7))
        rich(para(tf, True), text, size=size, color=color, space_after=0)
    return tf


def table(sl, y, headers, rows, widths, size=10.5, hsize=10.0, rowh=0.34,
          bold_first_col=False, accent_col=None):
    nc = len(headers)
    total = sum(widths)
    ws = [Emu(int(CW * (x / total))) for x in widths]
    gf = sl.shapes.add_table(len(rows) + 1, nc, ML, y, sum(ws, Emu(0)),
                             Inches(rowh * (len(rows) + 1)))
    tbl = gf.table
    tbl.first_row = False
    tbl.horz_banding = False
    for i, wv in enumerate(ws):
        tbl.columns[i].width = wv
    for r in range(len(rows) + 1):
        tbl.rows[r].height = Inches(rowh)

    def cell(rr, cc, text, sz, bold, color, fill):
        c = tbl.cell(rr, cc)
        c.fill.solid(); c.fill.fore_color.rgb = fill
        c.margin_left = Inches(0.09); c.margin_right = Inches(0.07)
        c.margin_top = Inches(0.045); c.margin_bottom = Inches(0.045)
        c.vertical_anchor = MSO_ANCHOR.MIDDLE
        tf = c.text_frame; tf.word_wrap = True
        p = tf.paragraphs[0]; p.alignment = PP_ALIGN.LEFT; p.line_spacing = 1.12
        p.space_after = Pt(0)
        for i, chunk in enumerate(str(text).split("**")):
            if not chunk:
                continue
            run = p.add_run(); run.text = chunk
            run.font.size = Pt(sz); run.font.name = FONT
            run.font.bold = bold or (i % 2 == 1)
            run.font.color.rgb = color
        return c

    for j, htxt in enumerate(headers):
        cell(0, j, htxt, hsize, True, WHITE, INK)
    for i, row in enumerate(rows, start=1):
        fill = WHITE if i % 2 else PANEL
        for j, val in enumerate(row):
            col = INK
            bold = bold_first_col and j == 0
            if accent_col is not None and j == accent_col:
                col = SEC; bold = True
            s = str(val).strip()
            if s.startswith("✗"):
                col = ACCENT; bold = True
            if s.startswith("✓"):
                col = SEC; bold = True
            cell(i, j, val, size, bold, col, fill)
    return gf


# ============================================================ 01 · portada
sl = new(dark=True)
rect(sl, 0, 0, Inches(0.10), H, fill=ACCENT)
rect(sl, ML, Inches(1.50), Inches(0.62), Inches(0.07), fill=ACCENT)
tf = tb(sl, ML, Inches(1.80), Inches(11.0), Inches(2.4))
p = para(tf, True); p.space_after = Pt(0); p.line_spacing = 1.02
r = p.add_run(); r.text = "Claude Code remoto\nvs Claude chat"
r.font.size = Pt(48); r.font.name = FONT; r.font.bold = True; r.font.color.rgb = WHITE
tf = tb(sl, ML, Inches(3.98), Inches(10.2), Inches(1.0))
p = para(tf, True); p.space_after = Pt(0); p.line_spacing = 1.25
for txt, bold, col in [
    ("Para producir un entregable, ", False, DARKMU),
    ("¿reusar recursos compensa tener un entorno propio?", True, WHITE),
]:
    r = p.add_run(); r.text = txt
    r.font.size = Pt(16); r.font.name = FONT; r.font.bold = bold; r.font.color.rgb = col
rect(sl, ML, Inches(5.30), Inches(4.2), Inches(0.02), fill=DARKLN)
tf = tb(sl, ML, Inches(5.58), Inches(10.6), Inches(1.2))
for i, line in enumerate([
    "El caso de test: armar una presentacion. Las dos herramientas pueden hacerlo.",
    "Analisis en 5 pasadas  ·  usage/pase1..pase5",
    "Hechos verificados contra documentacion oficial  ·  el caso concreto es esta misma presentacion",
]):
    p = para(tf, i == 0); p.space_after = Pt(5)
    r = p.add_run(); r.text = line
    r.font.size = Pt(11.5 if i == 0 else 10)
    r.font.name = FONT; r.font.bold = (i == 0)
    r.font.color.rgb = WHITE if i == 0 else DARKMU

# ============================================================ 02 · la pregunta
sl = new()
y = frame(sl, "Encuadre", "La pregunta no es «cual es mejor»",
          "Es: **que recurso se reusa**, y **si va a haber un N+1**. Tres afirmaciones separables, cada una con su forma de fallar.")
table(sl, y, ["", "Afirmacion", "Mecanismo", "Como falla"],
      [["**A1**", "Reusar recursos baja el costo del entregable N+1",
        "**Amortizacion** — chat puede hacerlo, pero lo paga entero cada vez",
        "si nunca hay un N+1"],
       ["**A2**", "Hay cosas que chat no puede hacer a ningun N",
        "**Capacidad** — la operacion no existe del otro lado",
        "si el entregable no las necesita"],
       ["**A3**", "El telefono agrega valor sobre la terminal",
        "**Latencia y superficie** — revisar y decidir sin estar en el escritorio",
        "si la tarea no tiene esperas ni decisiones"]],
      widths=[0.75, 3.3, 4.6, 3.2], size=11, rowh=0.78)
note(sl, Inches(5.35),
     "**No mezclar A1 con A2.** Confundir «me sale mas barato» con «no se puede hacer del otro lado» "
     "es lo que produce argumentos malos en las dos direcciones — y es el error mas comun al comparar estas dos herramientas.",
     fill=TINT, line=ACCENT, h=Inches(0.95), size=12)
note(sl, Inches(6.55),
     "Etiquetas: **[V]** verificado en docs oficiales  ·  **[M]** medido en esta sesion  ·  "
     "**[D]** derivado  ·  **[O]** criterio de diseno.", size=10)

# ============================================================ 03 · potente vs persistente
sl = new()
y = frame(sl, "El error de encuadre", "Potente ≠ persistente",
          "La intuicion natural es «mi entorno es una VM grande, entonces mi entorno es mejor». Para un entregable, eso es falso.")
panel(sl, ML, y, Inches(5.75), Inches(3.3), "Lo que la intuicion dice", [
    "«Tengo un sandbox de N cores»",
    "«Tengo cloud detras»",
    "«Puedo correr cosas pesadas»",
], size=11.5, gap=10)
tf = tb(sl, ML + Inches(0.28), y + Inches(1.85), Inches(5.2), Inches(1.2))
rich(para(tf, True), "Y para una presentacion, **nada de eso compra nada**:",
     size=12.5, color=INK, space_after=9)
rich(para(tf), "Generar el archivo tarda **menos de un segundo** en un core. "
               "Y ningun core mejora un slide. [M]", size=11.5, color=MUTED, space_after=0)
panel(sl, Inches(6.92), y, Inches(5.66), Inches(3.3), "Lo que si paga", [
    "**Dependencias** ya instaladas",
    "**Codigo** propio, en disco",
    "**Aplicaciones** instaladas en la maquina",
    "**Credenciales** ya autenticadas",
    "**Convenciones** que se releen solas",
], lead_para="Son dos propiedades distintas, y aca gana **persistente**:",
   fill=TINT, line=ACCENT, lw=Pt(1.4), size=11.5, gap=8)
note(sl, Inches(5.75),
     "**Consecuencia incomoda:** para esta clase de tarea, el computo es **el recurso menos relevante de todos** "
     "— y es el primero que viene a la cabeza. Si el argumento a favor se apoya en los cores, el argumento es debil. [O]",
     fill=PANEL, line=RULE, h=Inches(0.9), size=12)

# ============================================================ 04 · los siete recursos
sl = new()
y = frame(sl, "La taxonomia", "Los siete recursos reusables",
          "Para cada uno, la pregunta es una sola: **¿sobrevive de una tarea a la siguiente?**")
table(sl, y, ["", "Recurso", "Claude chat", "Entorno propio", "¿Pesa en un deck?"],
      [["**R1**", "**Dependencias instaladas** (librerias, fuentes, renderers)", "sandbox fresco cada vez", "se instalan **una vez**", "**si**"],
       ["**R2**", "**Codigo propio** (generadores, helpers, plantillas)", "vive dentro de una conversacion", "archivo en disco, versionado", "**si**"],
       ["**R3**", "**Aplicaciones locales** (suite de oficina, editores, renderers)", "no existen", "disponibles, y automatizables", "**si, decisivo**"],
       ["**R4**", "**Tu identidad** (CLI cloud ya logueado, bases, conectores)", "conectores del producto, no tu CLI", "tus credenciales, tal cual", "si hay datos"],
       ["**R5**", "**Convenciones** (marca, tono, estructura, reglas)", "se reexplican cada vez", "archivo que se relee siempre", "**si**"],
       ["**R6**", "**Destino de la salida**", "descarga que caduca", "ruta real, en git o en un share", "si hay equipo"],
       ["**R7**", "**Computo** (cores, GPU, horas)", "sandbox acotado", "lo que tengas", "**casi nunca**"]],
      widths=[0.7, 3.9, 2.85, 2.85, 1.6], size=10, hsize=10, rowh=0.44, accent_col=None)
note(sl, Inches(5.85),
     "**Los que mueven la aguja en un entregable son R1, R2, R3 y R5.** R4 aparece cuando los numeros salen de un sistema tuyo; "
     "R6 cuando el archivo lo tiene que encontrar alguien mas. **R7 — el que suena mejor — casi nunca.** [O]",
     size=11.5)

# ============================================================ 05 · dos productos remotos
sl = new()
y = frame(sl, "Distincion clave", "Dos productos remotos, y solo uno reusa lo tuyo",
          "Esta distincion decide **si el reuso existe siquiera**. Se confunden todo el tiempo.")
table(sl, y, ["", "Remote Control", "Sandbox del proveedor (Code on the web)"],
      [["Donde corre", "**En tu maquina.** Web y movil son una ventana", "En infraestructura cloud del proveedor"],
       ["Entorno", "Tu filesystem, tus dependencias, tus apps, tus conectores", "**VM fresca**, repo clonado de un git remoto"],
       ["¿Reusa R1–R6?", "**Si, todo**", "**No** — arranca limpio cada vez"],
       ["¿Se **arranca** desde el telefono?", "No — solo se conecta a algo ya corriendo", "**Si**, sin nada prendido"],
       ["Requisitos", "Suscripcion. **Las API keys y los tokens de larga duracion no sirven**", "Suscripcion con asiento habilitado"],
       ["Bueno para", "Seguir tu propio trabajo desde otro dispositivo", "Tareas acotadas y bien definidas, en paralelo"]],
      widths=[2.7, 4.6, 4.7], size=10.5, rowh=0.55, bold_first_col=True)
note(sl, Inches(5.55),
     "**Si la hipotesis es «reuso de recursos», el producto es Remote Control.** En este eje, el sandbox del proveedor "
     "se parece **mas a Claude chat que a Claude Code**: entorno efimero, sin tus cosas. Sirve, pero para otra pregunta. [V]",
     fill=TINT, line=ACCENT, h=Inches(0.95), size=12)

# ============================================================ 06 · modelo de costo
sl = new()
y = frame(sl, "El modelo", "Cuando conviene, en una formula",
          "Y la formula tiene una lectura que va **en contra** del caso, no a favor.")
rect(sl, ML, y, Inches(5.55), Inches(2.35), fill=DARKBG)
tf = tb(sl, ML + Inches(0.32), y + Inches(0.28), Inches(4.9), Inches(1.9))
p = para(tf, True); p.space_after = Pt(9)
r = p.add_run(); r.text = "COSTO DE UN ENTREGABLE"
r.font.size = Pt(9.5); r.font.name = FONT; r.font.bold = True; r.font.color.rgb = ACCENT
mono(para(tf), "Claude chat     C_chat", 13, WHITE, 6)
mono(para(tf), "Claude Code     S + c      la primera vez", 13, WHITE, 6)
mono(para(tf), "                c′         de ahi en adelante", 13, WHITE, 12)
p = para(tf); p.space_after = Pt(0)
r = p.add_run(); r.text = "punto de cruce      N* = S / (C_chat − c′)"
r.font.size = Pt(13); r.font.name = MONO; r.font.bold = True; r.font.color.rgb = ACCENT
panel(sl, Inches(6.72), y, Inches(5.86), Inches(2.35), "Tres lecturas, y las tres importan", [
    "**Si N = 1, Claude Code pierde.** Pagas S y no lo amortizas nunca. No es empate: es derrota. [D]",
    "**Si el reuso es chico, N* explota** y tampoco conviene, aunque haya repeticion.",
    "**Conviene con repeticion Y reuso grande** — o cuando entra A2, donde el costo ni es la variable.",
], size=11.5, gap=10)
note(sl, Inches(4.95),
     "**S = montar el entorno** (instalar dependencias, escribir el generador, cablear la verificacion).  "
     "**c′ = el costo marginal**, y es chico porque el motor, la libreria, la paleta y el bucle de verificacion "
     "se reusan enteros — lo unico que se escribe de nuevo es el contenido.",
     fill=PANEL, line=RULE, h=Inches(1.0), size=12)
note(sl, Inches(6.2),
     "⇒ La pregunta operativa no es «¿cual es mejor?» sino **«¿cuanto vale c′, y va a haber un N+1?»**", size=12)

# ============================================================ 07 · caso medido
sl = new()
y = frame(sl, "Evidencia", "Caso medido: esta misma presentacion",
          "Reproducible por quien lea, y sin depender de ningun proyecto en particular.")
table(sl, y, ["Que", "Valor", "Recurso"],
      [["Libreria de generacion de presentaciones", "**No estaba instalada** → se instalo **una vez**", "**R1**"],
       ["Script generador", "**777 lineas** = **221 de motor reusable** + **556 de contenido**", "**R2**"],
       ["Ciclos de build", "**3** · generar → renderizar → **mirar** → corregir", "—"],
       ["Verificacion visual", "**19 slides exportadas a PNG 1600×900** automatizando la app instalada", "**R3**"],
       ["Defectos encontrados **mirando**", "**4** — invisibles leyendo el codigo", "**R3**"],
       ["Tipografia", "Del sistema. Nada que embeber ni sustituir", "**R1**"],
       ["Salida", "Ruta real, junto al generador y al analisis", "**R6**"]],
      widths=[3.7, 6.5, 1.1], size=10.5, rowh=0.46)
note(sl, Inches(5.65),
     "**El deck N+2 reusa**: la libreria ya instalada, las **221 lineas de motor**, la paleta ya validada en claro y oscuro, "
     "la fuente, y el bucle de verificacion ya cableado. **Lo unico que se escribe de nuevo es el contenido.** "
     "Eso es el reuso, nombrado y contado. [M]",
     fill=TINT, line=ACCENT, h=Inches(1.0), size=12)

# ============================================================ 08 · verificar
sl = new()
y = frame(sl, "El hallazgo", "Lo que decide no es generar: es verificar",
          "Chat tambien genera archivos. La diferencia esta un paso despues.")
panel(sl, ML, y, Inches(6.05), Inches(3.15), "Los 4 defectos que encontro el render", [
    "Dos **titulos que envolvian a dos lineas** y pisaban el subtitulo",
    "Dos **tablas que se solapaban con su nota al pie**",
], lead_para="Ninguno era detectable leyendo el codigo. El codigo estaba **bien**; el resultado, **mal**.",
   size=11.5, gap=10)
tf = tb(sl, ML + Inches(0.28), y + Inches(2.05), Inches(5.5), Inches(1.0))
rich(para(tf, True),
     "Son solapamientos que aparecen **solo al renderizar**, porque dependen de como el motor de texto "
     "decide envolver una linea — algo que no se puede predecir desde el script. [M]",
     size=11, color=MUTED, space_after=0)
panel(sl, Inches(7.15), y, Inches(5.43), Inches(3.15), "Por que esto es capacidad, no costo", [
    "**la aplicacion instalada** en la maquina, para renderizar como lo vera el destinatario",
    "**un agente que pueda ejecutarla** y despues **mirar la imagen**",
], lead_para="Para ver esos defectos hacen falta dos cosas que un sandbox efimero no tiene:",
   fill=TINT, line=ACCENT, lw=Pt(1.4), size=11.5, gap=10)
tf = tb(sl, Inches(7.43), y + Inches(2.25), Inches(4.9), Inches(0.8))
rich(para(tf, True),
     "No es que salga mas barato. Es que **del otro lado la operacion no existe**.",
     size=12, color=INK, space_after=0)
note(sl, Inches(5.6),
     "⇒ **Un entregable generado a ciegas se ve bien en el codigo y mal en la pantalla.** "
     "El bucle **generar → renderizar → mirar → corregir** es el paso que casi todos se saltean, y es el que mas cambia el resultado. [O]",
     fill=PANEL, line=RULE, h=Inches(0.95), size=12)

# ============================================================ 09 · lo que chat no puede
sl = new()
y = frame(sl, "Capacidad (A2)", "Cinco cosas que el chat no puede a ningun N",
          "Esto no es amortizacion. Es que **la operacion no existe** del otro lado.")
bullets(sl, y, [
    "**01 · Automatizar aplicaciones instaladas.** Renderizar con el programa real que va a abrir el archivo — y asi ver exactamente lo que vera el destinatario —, convertir a PDF, abrir la plantilla corporativa, usar fuentes con licencia instaladas en la maquina.",
    "**02 · Usar tu identidad ya autenticada.** Si los numeros salen de un sistema propio (un modelo semantico, un warehouse, una API interna, una suscripcion cloud), el entorno propio ya esta logueado. Chat tiene conectores, pero **no tu CLI con tus permisos**.",
    "**03 · Escribir en un destino real.** Una ruta versionada, un share del equipo. No una descarga que caduca y que nadie encuentra dentro de tres semanas.",
    "**04 · Durar.** Procesos largos, con aviso al terminar. Una presentacion no lo necesita; un render, un batch de 200 documentos o una extraccion, si.",
    "**05 · Convenciones que se aplican solas.** Un archivo de instrucciones que se relee en **cada** request: marca, tono, estructura, «esto no se hace asi». No hay que reexplicarlo, y se versiona y se revisa como cualquier otro codigo. [V]",
], size=12.5, gap=13)

# ============================================================ 10 · donde gana el chat
sl = new()
y = frame(sl, "Calibracion", "Donde gana el chat, a cualquier N",
          "Decirlo no es una concesion: es lo que vuelve utilizable la recomendacion.")
panel(sl, ML, y, Inches(5.9), Inches(3.5), "El chat gana en", [
    "**Arranque cero.** Nada que instalar, ningun proceso que mantener vivo, ninguna maquina despierta",
    "**El entregable de una sola vez.** Sin marca, sin datos propios, sin segunda version",
    "**Riesgo nulo sobre tus archivos.** Nada de lo que pase ahi puede tocar tu disco",
    "**Compliance.** Con Zero Data Retention, Remote Control **no se puede habilitar** [V]",
    "**Amplitud.** Para lo que no vive en ningun proyecto tuyo, no hay debate",
], fill=TINT2, line=SEC, lw=Pt(1.3), hcol=SEC, size=11.5, gap=10, mark="▪  ")
panel(sl, Inches(7.05), y, Inches(5.53), Inches(3.5), "Prohibido decir — y por que", [
    "«Tengo un sandbox de N cores» → **irrelevante**: el archivo se genera en <1 s",
    "«Es mas barato» → **no**: pide suscripcion, y el chat ya viene incluido",
    "«Es mas privado» → **al reves**: el transcript va a servidores del proveedor",
    "«No hay que mantener nada» → **hay un proceso vivo y una maquina despierta**",
    "«Es mas comodo» → **escribir en el telefono es peor.** La comodidad no es el argumento",
], size=11.5, gap=10, mark="✕  ")
note(sl, Inches(5.85),
     "**Regla de decision, en una linea:** si el entregable **es unico, no tiene marca y no toca ningun sistema tuyo**, "
     "usa el chat — sin culpa. Todo lo demas es territorio de Claude Code.",
     fill=PANEL, line=RULE, h=Inches(0.85), size=12)

# ============================================================ 11 · el telefono
sl = new()
y = frame(sl, "El telefono (A3)", "El escritorio produce, el telefono juzga",
          "En una tarea de entregable el rol del telefono es mas chico y mas nitido que en trabajo de computo.")
table(sl, y, ["Desde el telefono", "Calidad", "Por que"],
      [["Escribir el contenido del entregable", "**Mala**", "Teclado chico — y el contenido es justo lo que **no** se reusa"],
       ["**Mirar los slides renderizados**", "**Muy buena**", "Son imagenes: el telefono es buena pantalla para juzgar densidad y jerarquia"],
       ["«El slide 7 esta cargado, partilo»", "**Muy buena**", "Correccion de una frase sobre un artefacto visible"],
       ["Aprobar o rechazar una accion", "**Buena, y riesgosa**", "Es el riesgo propio de este modo — slide 14"],
       ["Lanzar un rebuild ya escrito", "**Buena**", "Un comando corto sobre trabajo ya preparado"]],
      widths=[4.2, 2.3, 5.4], size=11, rowh=0.55)
note(sl, Inches(5.35),
     "**El patron util:** se prepara y se genera en el escritorio, **se revisa desde el telefono**. "
     "Es parecido a como se revisa un documento en papel: no lo escribis en el colectivo, lo lees. [O]",
     fill=TINT, line=ACCENT, h=Inches(0.9), size=12)
note(sl, Inches(6.5),
     "**Y el limite duro:** desde el telefono **no se arranca** una sesion, solo se conecta a una que ya corre. "
     "Lo que no dejaste prendido, no existe hasta que vuelvas. [V]", size=11.5)

# ============================================================ 12 · challenge 1 y 2
sl = new()
y = frame(sl, "Challenge  1 y 2", "Los dos ataques que le cambian el fundamento al caso",
          "El primero no lo refuta: le cambia la base. El segundo es su **condicion de aplicabilidad**.")
panel(sl, ML, y, Inches(5.9), Inches(3.4), "1 · El «sandbox potente» no es el argumento", [
    "Generar el archivo tarda **menos de un segundo**",
    "Ninguna cantidad de cores mejora un slide",
    "Y habilita la mejor respuesta contraria: **«usa el sandbox del chat, que tambien corre codigo»** — y tiene razon",
], lead_para="Si el caso se apoya en el computo, se cae solo:", size=11.5, gap=9)
tf = tb(sl, ML + Inches(0.28), y + Inches(2.5), Inches(5.34), Inches(0.8))
rich(para(tf, True),
     "**Veredicto: entra.** Lo que se reusa son dependencias, codigo, apps, credenciales y convenciones. [O]",
     size=11, color=MUTED, space_after=0)
panel(sl, Inches(7.05), y, Inches(5.53), Inches(3.4), "2 · Si es una sola vez, gana el chat", [
    "El **primer** entregable en un entorno propio es **mas lento**: instalar, escribir el generador, cablear la verificacion, iterar",
    "Y la repeticion se sobreestima: mucha gente cree que va a hacer «una serie» y hace **uno**",
], lead_para="El modelo de amortizacion se da vuelta:", fill=TINT, line=ACCENT, lw=Pt(1.4),
   size=11.5, gap=9)
tf = tb(sl, Inches(7.33), y + Inches(2.5), Inches(4.97), Inches(0.8))
rich(para(tf, True),
     "**Veredicto: entra, sin atenuantes.** El caso se justifica **en el segundo entregable, no en el primero**. [D]",
     size=11, color=MUTED, space_after=0)
note(sl, Inches(5.85),
     "**Remedio del ataque 2, y no es tecnico:** preguntarse antes «¿va a haber un segundo?». "
     "Si la respuesta no es un si claro, usar chat y **no montar nada**.",
     fill=PANEL, line=RULE, h=Inches(0.85), size=12)

# ============================================================ 13 · challenge 3
sl = new()
y = frame(sl, "Challenge  3", "El generador es un activo — y tambien un pasivo",
          "«Codigo propio reusable» suena a puro beneficio. No lo es, y casi nadie hace este ataque.")
panel(sl, ML, y, Inches(5.9), Inches(3.15), "El costo escondido", [
    "**Hay que mantenerlo**: 777 lineas que se rompen cuando cambia una dependencia",
    "**Acopla el diseno al codigo**: cambiar la paleta es editar Python, no mover una caja",
    "**La alternativa existe**: una plantilla nativa deja que cualquiera del equipo edite sin tocar codigo",
    "**El generador no sabe de estetica**: sabe de posiciones. La estetica la aporto el render, no el script",
], size=11.5, gap=9)
panel(sl, Inches(7.05), y, Inches(5.53), Inches(3.15), "Donde el generador si gana", [
    "Hay **volumen**: N entregables, o uno con 40 slides derivados de datos",
    "La salida tiene que ser **reproducible**: regenerar con numeros nuevos",
    "El contenido **viene de un sistema**",
], lead_para="**Veredicto: entra parcialmente.** No mata el caso — lo acota.",
   fill=TINT, line=ACCENT, lw=Pt(1.4), size=11.5, gap=10)
note(sl, Inches(5.6),
     "**La regla que sale: generar cuando el contenido es sistematico, plantilla cuando el contenido es humano.** "
     "Y se combinan — generar **sobre** una plantilla propia. Un entregable unico que alguien va a seguir editando a mano "
     "no necesita un script. [O]",
     fill=PANEL, line=RULE, h=Inches(1.0), size=12)

# ============================================================ 14 · challenges 4-6
sl = new()
y = frame(sl, "Challenge  4, 5 y 6", "Fragilidad, riesgo y superficie de datos",
          "Ninguno refuta el caso. Los tres cambian **como** hay que montarlo.")
col_w = Inches(3.95)
panel(sl, ML, y, col_w, Inches(3.5), "4 · La fragilidad esta en el host", [
    "Cerras la terminal o matas el proceso ⇒ la sesion se cae (hay ventana de recuperacion)",
    "La maquina duerme ⇒ reconecta sola; los avisos quedan en cola",
    "Se corta la red ⇒ en modo servidor el proceso termina; en sesion interactiva reintenta",
    "SSH cerrado ⇒ muere. Remedio: **tmux / screen**",
    "Variables de privacidad o telemetria **desactivan Remote Control sin decir por que** [V]",
], size=10.5, gap=8)
panel(sl, Inches(4.72), y, col_w, Inches(3.5), "5 · Aprobar a ciegas", [
    "Pantalla chica ⇒ el comando se ve truncado",
    "Falta contexto: llegaste por una notificacion, no leiste el turno",
    "Incentivo perverso: queres destrabar, no evaluar",
    "**Y la ejecucion es local y real**: toca tu disco y tus credenciales. En chat eso no puede pasar",
], fill=TINT, line=ACCENT, lw=Pt(1.4), size=10.5, gap=8)
tf = tb(sl, Inches(5.0), y + Inches(2.72), col_w - Inches(0.56), Inches(0.7))
rich(para(tf, True),
     "**Remedio contraintuitivo:** no aprobar mejor — **no tener que aprobar**.",
     size=10.5, color=INK, space_after=0)
panel(sl, Inches(8.63), y, Inches(3.95), Inches(3.5), "6 · Datos y compliance", [
    "Con la sesion conectada, el **transcript se guarda en servidores del proveedor**: mensajes, respuestas y **actividad de herramientas** [V]",
    "Si el entregable se arma sobre datos de un cliente, eso puede incluir nombres de tablas y muestras de filas",
    "**Zero Data Retention ⇒ no se puede habilitar** [V]",
], size=10.5, gap=8)
note(sl, Inches(5.85),
     "**Lo accionable:** acordar de antemano una lista de permisos para lo repetitivo y de solo lectura, dejar lo destructivo afuera "
     "a proposito, y una regla simple — **si no se entiende en cinco segundos, rechazar** (rechazar es recuperable). "
     "El compliance se decide **antes**, por proyecto, no en el momento.",
     fill=PANEL, line=RULE, h=Inches(1.0), size=12)

# ============================================================ 15 · el test
sl = new()
y = frame(sl, "La decision", "El test de cuatro preguntas",
          "Se contesta **antes** de empezar, en menos de un minuto.")
qs = [("P1", "¿Va a haber un\nsegundo parecido?", "Amortizacion: c′ se cobra", ACCENT),
      ("P2", "¿Tiene marca,\nplantilla o convenciones?", "R5 + R3", ACCENT),
      ("P3", "¿Los datos salen de\nun sistema tuyo?", "R4 — chat no puede", SEC),
      ("P4", "¿Alguien lo tiene que\nencontrar en un mes?", "R6 — destino real", ACCENT)]
for i, (code, q, why, col) in enumerate(qs):
    x = ML + Inches(3.02) * i
    bw = Inches(2.82)
    rect(sl, x, y, bw, Inches(2.05), fill=WHITE, line=col, lw=Pt(1.5))
    rect(sl, x, y, bw, Inches(0.07), fill=col)
    tf = tb(sl, x + Inches(0.22), y + Inches(0.26), bw - Inches(0.44), Inches(0.34))
    p = para(tf, True); p.space_after = Pt(4)
    r = p.add_run(); r.text = code
    r.font.size = Pt(15); r.font.name = FONT; r.font.bold = True; r.font.color.rgb = col
    tf = tb(sl, x + Inches(0.22), y + Inches(0.68), bw - Inches(0.44), Inches(0.85))
    p = para(tf, True); p.space_after = Pt(0); p.line_spacing = 1.15
    r = p.add_run(); r.text = q
    r.font.size = Pt(12.5); r.font.name = FONT; r.font.bold = True; r.font.color.rgb = INK
    tf = tb(sl, x + Inches(0.22), y + Inches(1.6), bw - Inches(0.44), Inches(0.3))
    p = para(tf, True); p.space_after = Pt(0)
    r = p.add_run(); r.text = why
    r.font.size = Pt(10); r.font.name = FONT; r.font.color.rgb = MUTED
table(sl, Inches(4.35), ["Resultado", "Decision"],
      [["**Ningun si**", "**Claude chat.** Sin discusion y sin culpa: mas rapido, no deja infraestructura y no puede tocar tus archivos"],
       ["**Un si, y es P1**", "Frontera. Conviene si el reuso es grande (motor + verificacion); si el entregable es unico y editable a mano, chat"],
       ["**P3 en si**", "**Claude Code**, por capacidad y no por costo. La decision ya esta tomada"],
       ["**Dos o mas sies**", "**Claude Code**, y vale montar el entorno bien"]],
      widths=[2.0, 10.0], size=11, rowh=0.48, bold_first_col=True)

# ============================================================ 16 · host y montaje
sl = new()
y = frame(sl, "Montaje", "Donde vive el host, y los cinco pasos",
          "Criterios fijados antes de comparar: sobrevive a cerrar todo · conserva apps y credenciales · costo · esfuerzo.")
table(sl, y, ["", "A · tu maquina", "B · servidor chico siempre prendido", "C · sandbox del proveedor"],
      [["Sobrevive a cerrar todo", "✗", "✓ con tmux", "✓"],
       ["**Apps de escritorio** (render, plantillas, fuentes)", "**✓**", "✗", "✗"],
       ["Tus credenciales y conectores", "**✓**", "✓ si los replicas", "✗"],
       ["Se **arranca** desde el telefono", "✗", "✗", "**✓**"],
       ["Costo / esfuerzo de montaje", "0 / 0", "bajo / medio", "0 / 0"],
       ["Cuando", "**documentos y presentaciones**", "trabajo de horas, notebook cerrada", "tareas acotadas sobre un repo"]],
      widths=[3.9, 2.4, 3.1, 2.9], size=10, hsize=10, rowh=0.43, bold_first_col=True)
note(sl, Inches(5.2),
     "**Para documentos gana A — tu propia maquina.** El recurso decisivo es **R3, las apps instaladas**, y solo A las tiene. "
     "La fragilidad se tolera porque estas tareas duran minutos. **La arquitectura correcta es la mas simple de las tres: no hay que montar nada nuevo.** [O]",
     fill=TINT, line=ACCENT, h=Inches(1.0), size=11.5)
tf = tb(sl, ML, Inches(6.35), CW, Inches(0.6))
p = para(tf, True); p.space_after = Pt(4)
r = p.add_run(); r.text = "MONTAJE MINIMO   "
r.font.size = Pt(9.5); r.font.name = FONT; r.font.bold = True; r.font.color.rgb = ACCENT
for i, s in enumerate(["una carpeta por tipo de entregable, con su archivo de convenciones",
                       "instalar las dependencias una vez",
                       "separar motor de contenido",
                       "cablear generar→renderizar→mirar",
                       "lista de permisos acordada, lo destructivo afuera"], start=1):
    r = p.add_run(); r.text = "  %d " % i
    r.font.size = Pt(10.5); r.font.name = FONT; r.font.bold = True; r.font.color.rgb = ACCENT
    r = p.add_run(); r.text = s + ("  ·" if i < 5 else "")
    r.font.size = Pt(10.5); r.font.name = FONT; r.font.color.rgb = MUTED

# ============================================================ 17 · veredicto
sl = new(dark=True)
y = frame(sl, "Veredicto", "Sobrevive, con una condicion explicita", None, dark=True)
tf = tb(sl, ML, Inches(1.60), Inches(6.35), Inches(4.5))
p = para(tf, True); p.space_after = Pt(11)
r = p.add_run(); r.text = "Lo que queda dicho"
r.font.size = Pt(11); r.font.name = FONT; r.font.bold = True; r.font.color.rgb = ACCENT
for i, it in enumerate([
    "**Lo que se reusa no es potencia**: son dependencias, codigo, apps instaladas, credenciales y convenciones. El computo es el recurso menos relevante",
    "**Gana en el segundo entregable, no en el primero.** Si N = 1, el chat gana — sin matices",
    "**Y gana por poder verificar, no por poder producir.** Chat tambien genera el archivo; lo que no puede es renderizarlo con la app real y mirarlo",
    "**El telefono es superficie de juicio, no de redaccion**: se produce en el escritorio, se revisa desde el telefono",
], start=1):
    p = para(tf); p.space_after = Pt(12); p.line_spacing = 1.2
    r = p.add_run(); r.text = "%d  " % i
    r.font.size = Pt(11.5); r.font.name = FONT; r.font.bold = True; r.font.color.rgb = ACCENT
    for j, chunk in enumerate(it.split("**")):
        if not chunk:
            continue
        r = p.add_run(); r.text = chunk
        r.font.size = Pt(11.5); r.font.name = FONT; r.font.bold = (j % 2 == 1)
        r.font.color.rgb = WHITE if j % 2 == 1 else DARKMU
rect(sl, Inches(7.05), Inches(1.60), Inches(5.53), Inches(4.05), fill=DARKPN, line=DARKLN)
tf = tb(sl, Inches(7.35), Inches(1.82), Inches(4.95), Inches(3.6))
p = para(tf, True); p.space_after = Pt(10)
r = p.add_run(); r.text = "QUE MEDIR EN EL SEGUNDO ENTREGABLE"
r.font.size = Pt(10.5); r.font.name = FONT; r.font.bold = True; r.font.color.rgb = ACCENT
for code, txt in [
    ("M1", "tiempo del #2 contra el #1 → si no baja de forma clara, **el reuso no era real**"),
    ("M2", "defectos que encuentra el render → si encuentra **cero**, el bucle dejo de aportar y se puede aflojar"),
    ("M3", "lineas del motor que hubo que tocar → si son muchas, **el motor esta acoplado al contenido**"),
    ("M4", "permisos que llegaron al telefono → si son muchos, **la lista acordada esta incompleta**"),
    ("M5", "¿hubo un #2? → **si no lo hubo, el caso no aplicaba y el chat era la respuesta correcta**"),
]:
    p = para(tf); p.space_after = Pt(11); p.line_spacing = 1.16
    r = p.add_run(); r.text = code + "  "
    r.font.size = Pt(10.5); r.font.name = FONT; r.font.bold = True; r.font.color.rgb = ACCENT
    for j, chunk in enumerate(txt.split("**")):
        if not chunk:
            continue
        r = p.add_run(); r.text = chunk
        r.font.size = Pt(10.5); r.font.name = FONT; r.font.bold = (j % 2 == 1)
        r.font.color.rgb = WHITE if j % 2 == 1 else DARKMU
p = para(tf); p.space_after = Pt(0)
r = p.add_run(); r.text = "M2 y M5 estan escritas para poder fallar. M5 puede declarar equivocado todo el enfoque, y por eso esta en la lista."
r.font.size = Pt(10); r.font.name = FONT; r.font.italic = True; r.font.color.rgb = FAINT
rect(sl, ML, Inches(6.32), CW, Inches(0.62), fill=ACCENT)
tf = tb(sl, ML + Inches(0.3), Inches(6.46), CW - Inches(0.6), Inches(0.4))
p = para(tf, True); p.space_after = Pt(0)
r = p.add_run(); r.text = "No es «cual herramienta es mejor»: es ¿que recurso se reusa, y va a haber un N+1?"
r.font.size = Pt(13); r.font.name = FONT; r.font.bold = True; r.font.color.rgb = WHITE

# ============================================================ guardar
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "claude_code_vs_chat.pptx")
prs.save(out)
print("OK ->", out)
