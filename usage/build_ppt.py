# -*- coding: utf-8 -*-
"""Genera usage/claude_code_celular.pptx a partir del guion del pase 5."""

from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
import os

# ---------------------------------------------------------------- paleta
BG     = RGBColor(0xFC, 0xFC, 0xFD)
INK    = RGBColor(0x10, 0x18, 0x28)
MUTED  = RGBColor(0x66, 0x70, 0x85)
FAINT  = RGBColor(0x98, 0xA2, 0xB3)
ACCENT = RGBColor(0xB4, 0x53, 0x1F)
SEC    = RGBColor(0x0F, 0x5C, 0x5C)
RULE   = RGBColor(0xE4, 0xE7, 0xEC)
PANEL  = RGBColor(0xF4, 0xF5, 0xF7)
WHITE  = RGBColor(0xFF, 0xFF, 0xFF)
DARKBG = RGBColor(0x10, 0x18, 0x28)
DARKMU = RGBColor(0x98, 0xA2, 0xB3)

FONT = "Segoe UI"

W, H = Inches(13.333), Inches(7.5)
ML = Inches(0.75)          # margen izquierdo
MR = Inches(0.75)
CW = W - ML - MR           # ancho util

prs = Presentation()
prs.slide_width, prs.slide_height = W, H
BLANK = prs.slide_layouts[6]

_page = [0]

# ---------------------------------------------------------------- helpers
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


def rich(p, text, size=13, color=INK, bold=False, italic=False, space_after=6,
         line=1.28, mono_color=None):
    """Marca inline: **negrita**, y un [V]/[P]/[D]/[O] final va en gris chico."""
    p.space_after = Pt(space_after)
    p.line_spacing = line
    tag = None
    t = text.rstrip()
    for mark in ("[V]", "[P]", "[D]", "[O]", "[V+P]"):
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
        r.font.color.rgb = (mono_color or color) if i % 2 == 0 else (color if bold else INK)
    if tag:
        r = p.add_run(); r.text = "   " + tag
        r.font.size = Pt(max(8, size - 4)); r.font.name = FONT
        r.font.color.rgb = FAINT
    return p


def frame(sl, kicker, title, sub=None, dark=False):
    """Cabecera comun: filete + kicker + titular + sub."""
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
        try:
            from pptx.oxml.ns import qn
            r.font._rPr.set("spc", "160")
        except Exception:
            pass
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
    # pie
    tf = tb(sl, ML, H - Inches(0.52), Inches(7.0), Inches(0.24))
    p = para(tf, True); p.space_after = Pt(0)
    r = p.add_run(); r.text = "Claude Code desde el celular  ·  analisis en 5 pasadas (usage/)"
    r.font.size = Pt(8.5); r.font.name = FONT; r.font.color.rgb = FAINT if not dark else DARKMU
    tf = tb(sl, W - Inches(1.4), H - Inches(0.52), Inches(0.65), Inches(0.24))
    p = para(tf, True); p.space_after = Pt(0); p.alignment = PP_ALIGN.RIGHT
    r = p.add_run(); r.text = "%02d" % _page[0]
    r.font.size = Pt(9); r.font.name = FONT; r.font.bold = True
    r.font.color.rgb = FAINT if not dark else DARKMU
    return y


def bg(sl, color=BG):
    rect(sl, 0, 0, W, H, fill=color)


def new(dark=False):
    sl = prs.slides.add_slide(BLANK)
    bg(sl, DARKBG if dark else BG)
    return sl


def bullets(sl, y, items, size=13, w=None, gap=7):
    tf = tb(sl, ML, y, w or (CW - Inches(0.3)), H - y - Inches(0.8))
    first = True
    for it in items:
        if it == "":
            p = para(tf, first); first = False
            p.space_after = Pt(4)
            r = p.add_run(); r.text = " "; r.font.size = Pt(5)
            continue
        p = para(tf, first); first = False
        p.space_after = Pt(gap); p.line_spacing = 1.24
        lead = "\u25aa  "
        if it.startswith("> "):
            lead = ""; it = it[2:]
        r = p.add_run(); r.text = lead
        r.font.size = Pt(size); r.font.name = FONT; r.font.color.rgb = ACCENT
        rich(p, it, size=size, space_after=gap)
    return tf


def table(sl, y, headers, rows, widths, size=10.5, hsize=10.0, rowh=0.34,
          bold_first_col=False, accent_col=None):
    nc = len(headers)
    total = sum(widths)
    ws = [Emu(int(CW * (x / total))) for x in widths]
    h = Inches(rowh * (len(rows) + 1))
    gf = sl.shapes.add_table(len(rows) + 1, nc, ML, y, sum(ws, Emu(0)), h)
    tbl = gf.table
    tbl.first_row = False
    tbl.horz_banding = False
    for i, wv in enumerate(ws):
        tbl.columns[i].width = wv
    tbl.rows[0].height = Inches(rowh)
    for r in range(1, len(rows) + 1):
        tbl.rows[r].height = Inches(rowh)

    def cell(rr, cc, text, sz, bold, color, fill, align=PP_ALIGN.LEFT):
        c = tbl.cell(rr, cc)
        c.fill.solid(); c.fill.fore_color.rgb = fill
        c.margin_left = Inches(0.09); c.margin_right = Inches(0.07)
        c.margin_top = Inches(0.045); c.margin_bottom = Inches(0.045)
        c.vertical_anchor = MSO_ANCHOR.MIDDLE
        tf = c.text_frame; tf.word_wrap = True
        p = tf.paragraphs[0]; p.alignment = align; p.line_spacing = 1.12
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
        al = PP_ALIGN.LEFT if j == 0 else PP_ALIGN.LEFT
        cell(0, j, htxt, hsize, True, WHITE, INK, al)
    for i, row in enumerate(rows, start=1):
        fill = WHITE if i % 2 else PANEL
        for j, val in enumerate(row):
            col = INK
            bold = bold_first_col and j == 0
            if accent_col is not None and j == accent_col:
                col = SEC; bold = True
            if str(val).strip() in ("\u2717", "\u2717 si"):
                col = ACCENT; bold = True
            if str(val).strip() == "\u2713":
                col = SEC; bold = True
            cell(i, j, val, size, bold, col, fill)
    return gf


# ================================================================ 01 portada
sl = new(dark=True)
rect(sl, 0, 0, Inches(0.10), H, fill=ACCENT)
rect(sl, ML, Inches(1.55), Inches(0.62), Inches(0.07), fill=ACCENT)
tf = tb(sl, ML, Inches(1.85), Inches(10.4), Inches(2.4))
p = para(tf, True); p.space_after = Pt(0); p.line_spacing = 1.02
r = p.add_run(); r.text = "Claude Code\ndesde el celular"
r.font.size = Pt(50); r.font.name = FONT; r.font.bold = True; r.font.color.rgb = WHITE
tf = tb(sl, ML, Inches(4.05), Inches(9.6), Inches(1.0))
p = para(tf, True); p.space_after = Pt(0); p.line_spacing = 1.25
for txt, bold, col in [
    ("Un agente residente en tu proyecto, con el telefono como ", False, DARKMU),
    ("boton de decision", True, WHITE),
    (" \u2014 no como terminal chica.", False, DARKMU),
]:
    r = p.add_run(); r.text = txt
    r.font.size = Pt(16); r.font.name = FONT; r.font.bold = bold; r.font.color.rgb = col
rect(sl, ML, Inches(5.35), Inches(4.2), Inches(0.02), fill=RGBColor(0x34, 0x3E, 0x52))
tf = tb(sl, ML, Inches(5.62), Inches(10.0), Inches(1.2))
for i, line in enumerate([
    "Ventajas reales sobre Claude chat, y los cinco ataques que sobreviven",
    "Ariel Levy  ·  17 de agosto de 2026",
    "Analisis en 5 pasadas  ·  usage/pase1..pase5  ·  hechos verificados contra docs oficiales",
]):
    p = para(tf, i == 0); p.space_after = Pt(5)
    r = p.add_run(); r.text = line
    r.font.size = Pt(11.5 if i == 0 else 10)
    r.font.name = FONT; r.font.bold = (i == 0)
    r.font.color.rgb = WHITE if i == 0 else DARKMU

# ================================================================ 02 el caso
sl = new()
y = frame(sl, "El caso", "Cuatro afirmaciones, y solo dos se sostienen enteras",
          "Antes de evaluar nada: separar lo que se afirmo, y verificarlo contra la documentacion.")
table(sl, y, ["Lo que se afirmo", "Veredicto", "La version que se sostiene"],
      [["Se puede manejar Claude Code desde el celular",
        "**Se sostiene**",
        "Son **dos** productos con propiedades opuestas: Remote Control y Code on the web [V]"],
       ["Mi sandbox es una VM dedicada de 80 cores",
        "**Corregir**",
        "El sandbox es **tu maquina**; la VM cuelga atras por ssh, y hoy tiene **16 cores** [P]"],
       ["Todo es persistente, no se desecha nada",
        "**Corregir**",
        "Persiste **el proyecto**, no la conversacion \u2014 y hay perdidas documentadas [V+P]"],
       ["La desventaja es el tema/sesion predefinidos, y /clear los recicla",
        "**Se cae**",
        "El tema predefinido **es el mecanismo**, no el costo. Y /clear **no** cambia de tema [V]"]],
      widths=[3.4, 1.35, 5.1], size=11, rowh=0.72)
tf = tb(sl, ML, H - Inches(1.05), CW, Inches(0.4))
rich(para(tf, True),
     "Etiquetas: **[V]** verificado en docs oficiales  \u00b7  **[P]** propio del setup, verificable en el repo  "
     "\u00b7  **[D]** derivado  \u00b7  **[O]** criterio de diseno.",
     size=10, color=MUTED, space_after=0)

# ================================================================ 03 dos productos
sl = new()
y = frame(sl, "Distincion #1", "Son dos productos, no uno \u2014 y son opuestos",
          "Se confunden todo el tiempo, y difieren justo en los dos ejes que importan: **computo y persistencia**.")
table(sl, y, ["", "Remote Control", "Claude Code on the web"],
      [["Donde corre", "**En tu maquina.** Web y movil son una ventana",
        "**En la cloud de Anthropic**: VM fresca Ubuntu 24.04"],
       ["Tu filesystem / MCP / config", "**Disponibles**; @ autocompleta rutas locales",
        "No. Entorno limpio, repo clonado de GitHub"],
       ["Tus toolchains", "Julia, CP-SAT, az, el blob: **todo**", "Nada de eso"],
       ["Se **arranca** desde el telefono", "No \u2014 solo se conecta a algo ya corriendo", "**Si**, sin nada prendido"],
       ["Tareas en paralelo", "Modo servidor: hasta 32 sesiones, mismo repo", "**Si**, N tareas independientes"],
       ["Requisitos", "Pro/Max/Team/Ent. **API keys no sirven**", "Pro/Max/Team/Ent con premium seat"],
       ["Para que sirve", "Seguir trabajo local desde otro device", "Bugfix acotado en un repo de GitHub"]],
      widths=[2.3, 4.4, 4.5], size=10.5, rowh=0.53, bold_first_col=True)
tf = tb(sl, ML, H - Inches(0.95), CW, Inches(0.4))
rich(para(tf, True),
     "El caso descripto \u2014VM dedicada, todo persistente, tematica fija\u2014 es **Remote Control**. "
     "Code on the web es lo contrario en los dos ejes, y tambien sirve: para otra cosa. [V]",
     size=11, color=MUTED, space_after=0)

# ================================================================ 04 arquitectura
sl = new()
y = frame(sl, "Distincion #2", "La arquitectura real, hoy",
          "Remote Control te entrega **la maquina que corre el proceso**, no la VM. Los cores llegan indirectos.")

def node(x, w, yy, hh, title, lines, strong=False):
    rect(sl, x, yy, w, hh, fill=WHITE if not strong else RGBColor(0xFD, 0xF6, 0xF1),
         line=ACCENT if strong else RULE, lw=Pt(1.6 if strong else 1.0),
         shape=MSO_SHAPE.ROUNDED_RECTANGLE)
    tf = tb(sl, x + Inches(0.18), yy + Inches(0.15), w - Inches(0.36), hh - Inches(0.24))
    p = para(tf, True); p.space_after = Pt(3); p.line_spacing = 1.05
    r = p.add_run(); r.text = title
    r.font.size = Pt(12.5); r.font.name = FONT; r.font.bold = True
    r.font.color.rgb = ACCENT if strong else INK
    for ln in lines:
        p = para(tf); p.space_after = Pt(1); p.line_spacing = 1.1
        r = p.add_run(); r.text = ln
        r.font.size = Pt(9.5); r.font.name = FONT; r.font.color.rgb = MUTED

R1Y, R1H = Inches(2.28), Inches(1.02)
node(ML, Inches(2.55), R1Y, R1H, "Telefono / claude.ai", ["app iOS/Android, browser", "QR o session URL"])
node(Inches(3.85), Inches(2.95), R1Y, R1H, "API de Anthropic",
     ["solo HTTPS saliente", "nunca abre puertos entrantes"])
node(Inches(7.35), Inches(5.23), R1Y, R1H, "proceso claude en Windows  \u2190 EL HOST",
     ["D:\\Apps\\Teorema \u00b7 repo + git \u00b7 CLAUDE.md \u00b7 skills \u00b7 MCP locales",
      "aca vive el estado, y aca esta el punto unico de falla"], strong=True)

a = rect(sl, Inches(2.48), R1Y + Inches(0.39), Inches(1.35), Inches(0.24),
         fill=RGBColor(0xD8, 0xDD, 0xE5), shape=MSO_SHAPE.LEFT_RIGHT_ARROW)
a = rect(sl, Inches(6.85), R1Y + Inches(0.39), Inches(0.52), Inches(0.24),
         fill=RGBColor(0xD8, 0xDD, 0xE5), shape=MSO_SHAPE.LEFT_RIGHT_ARROW)

R2Y, R2H = Inches(4.30), Inches(1.02)
node(Inches(7.35), Inches(2.52), R2Y, R2H, "VM erdos  \u00b7  16 cores / 31 GB",
     ["Julia 1.12.6, CP-SAT, Gurobi", "auto-shutdown 19:00 (DevTest Labs)"])
node(Inches(10.06), Inches(2.52), R2Y, R2H, "blob arieliastorage",
     ["erdos-resultados", "todo resultado va aca, no al disco"])
for cx, lab in [(Inches(8.35), "ssh / az"), (Inches(11.05), "subir.sh")]:
    rect(sl, cx, R1Y + R1H + Inches(0.12), Inches(0.22), Inches(0.62),
         fill=RGBColor(0xD8, 0xDD, 0xE5), shape=MSO_SHAPE.DOWN_ARROW)
    tf = tb(sl, cx + Inches(0.34), R1Y + R1H + Inches(0.28), Inches(1.3), Inches(0.24))
    p = para(tf, True); p.space_after = Pt(0)
    r = p.add_run(); r.text = lab
    r.font.size = Pt(9); r.font.name = FONT; r.font.color.rgb = FAINT

rect(sl, ML, Inches(3.72), Inches(6.28), Inches(1.88), fill=PANEL, line=RULE)
tf = tb(sl, ML + Inches(0.28), Inches(3.94), Inches(5.72), Inches(1.5))
rich(para(tf, True),
     "**El eslabon fragil es telefono \u2192 Windows.** Si el Windows duerme o cerras la terminal, "
     "la sesion se cae de la lista \u2014 con una ventana de recuperacion de **~4 h**. [V]",
     size=11.5, color=INK, space_after=10)
rich(para(tf),
     "Y los cores llegan **indirectos**: el host no hace el trabajo pesado, lo despacha. Por eso la pregunta "
     "de diseno es **donde conviene que viva el host** \u2014 slides 15 y 16.",
     size=11, color=MUTED, space_after=0)

# ================================================================ 05 tematica
sl = new()
y = frame(sl, "El reencuadre", "\u00abTematica predefinida\u00bb no es el precio: es el producto",
          "Sacale el tema predefinido y no queda Claude Code. Queda un chat.")
rect(sl, ML, y, Inches(5.55), Inches(3.55), fill=WHITE, line=RULE)
tf = tb(sl, ML + Inches(0.28), y + Inches(0.26), Inches(5.0), Inches(3.0))
p = para(tf, True); p.space_after = Pt(10)
r = p.add_run(); r.text = "\u00abTema predefinido\u00bb  =";
r.font.size = Pt(13); r.font.name = FONT; r.font.bold = True; r.font.color.rgb = ACCENT
for it in ["**el directorio de trabajo** \u2014 de ahi sale todo lo demas",
           "**CLAUDE.md**, que se relee en **cada** request",
           "**las skills** del proyecto y los **MCP servers**",
           "**los permisos** ya acordados en .claude/settings.json",
           "**el estado documental**: MAPA.md, documentos/, historia/"]:
    p = para(tf); p.space_after = Pt(8); p.line_spacing = 1.2
    r = p.add_run(); r.text = "\u25aa  "
    r.font.size = Pt(12); r.font.name = FONT; r.font.color.rgb = ACCENT
    rich(p, it, size=12, space_after=8)
rect(sl, Inches(6.72), y, Inches(5.86), Inches(3.55), fill=RGBColor(0xFD, 0xF6, 0xF1), line=ACCENT, lw=Pt(1.4))
tf = tb(sl, Inches(7.0), y + Inches(0.26), Inches(5.3), Inches(3.0))
p = para(tf, True); p.space_after = Pt(10)
r = p.add_run(); r.text = "Y entonces"
r.font.size = Pt(13); r.font.name = FONT; r.font.bold = True; r.font.color.rgb = ACCENT
for it in ["Pedir **\u00abClaude Code sin tema predefinido\u00bb** es pedir Claude chat. La restriccion **es** el mecanismo. [O]",
           "**/clear no cambia de tema.** Tira la conversacion y **conserva** directorio, CLAUDE.md, skills y permisos \u2014 o sea, conserva el tema. Sirve para cortar un **sub-tema**. [V]",
           "**La desventaja real es otra**: una sesion = un working directory. Y desde el telefono **no se arranca** nada, solo se conecta. [V]"]:
    p = para(tf); p.space_after = Pt(11); p.line_spacing = 1.22
    r = p.add_run(); r.text = "\u25aa  "
    r.font.size = Pt(12); r.font.name = FONT; r.font.color.rgb = ACCENT
    rich(p, it, size=12, space_after=11)
tf = tb(sl, ML, H - Inches(1.05), CW, Inches(0.5))
rich(para(tf, True),
     "Corolario operativo: **deja prendido, antes de irte, todo lo que quieras poder tocar despues.** "
     "Lo que no dejaste corriendo no existe hasta que vuelvas.",
     size=11.5, color=MUTED, space_after=0)

# ================================================================ 06 ventajas 1-3
sl = new()
y = frame(sl, "Ventajas  1 de 2", "Tres ventajas, con su mecanismo nombrado",
          "Regla de esta seccion: si no se puede apoyar en un mecanismo, se cae. Cinco se cayeron (slide 14).")
cols = [(ML, "01", "Ejecucion con TUS toolchains",
         ["Julia 1.12.6 con el lgamma propio (no hay SpecialFunctions)",
          "CP-SAT validado 10/10 \u00b7 Gurobi para computeIIS",
          "az contra tu suscripcion \u00b7 VM erdos \u00b7 blob",
          "MCP powerbi-modeling y microsoft-docs",
          "",
          "El sandbox del chat es real, pero es **efimero y ajeno**: la tarea directamente no existe ahi. Ventaja **estructural**, no de grado."]),
        (Inches(4.72), "02", "El contexto es un artefacto, no un recuerdo",
         ["CLAUDE.md se relee en **cada** request \u2014 y es un archivo:",
          "se **diffea** (git log cuenta la evolucion del entendimiento)",
          "se **revierte** si la correccion estaba mal",
          "se **cita**, y tiene autoridad declarada",
          "",
          "El 2026-08-09 se declararon **tres estados globales incompatibles el mismo dia**. Ahi la diferencia entre recuerdo y archivo con autoridad es poder seguir o no."]),
        (Inches(8.94), "03", "Trabajo largo asincrono, con push",
         ["Push when Claude decides \u00b7 Push when actions required",
          "\u00abavisame cuando termine el barrido\u00bb funciona",
          "no te pushea mientras estas tipeando en la terminal",
          "el producto te empuja: \u00abCheck in from your phone\u00bb",
          "",
          "Una corrida bestia dura **4\u20137 h**. En el chat no hay equivalente **porque no hay trabajo de horas que desbloquear**."])]
for x, num, title, lines in cols:
    rect(sl, x, y, Inches(3.95), Inches(4.15), fill=WHITE, line=RULE)
    tf = tb(sl, x + Inches(0.24), y + Inches(0.22), Inches(3.5), Inches(0.34))
    p = para(tf, True); p.space_after = Pt(4)
    r = p.add_run(); r.text = num
    r.font.size = Pt(11); r.font.name = FONT; r.font.bold = True; r.font.color.rgb = ACCENT
    tf = tb(sl, x + Inches(0.24), y + Inches(0.52), Inches(3.5), Inches(0.6))
    p = para(tf, True); p.space_after = Pt(0); p.line_spacing = 1.08
    r = p.add_run(); r.text = title
    r.font.size = Pt(14); r.font.name = FONT; r.font.bold = True; r.font.color.rgb = INK
    tf = tb(sl, x + Inches(0.24), y + Inches(1.22), Inches(3.5), Inches(2.7))
    first = True
    for ln in lines:
        p = para(tf, first); first = False
        if ln == "":
            p.space_after = Pt(2)
            r = p.add_run(); r.text = " "; r.font.size = Pt(4)
            continue
        p.space_after = Pt(6); p.line_spacing = 1.18
        rich(p, ln, size=10.5, color=MUTED, space_after=6)

# ================================================================ 07 ventajas 4-6
sl = new()
y = frame(sl, "Ventajas  2 de 2", "Y tres mas, que son las que el chat no puede imitar",
          None)
bullets(sl, y, [
    "**04 \u00b7 Continuidad multi-superficie.** La conversacion y el progreso de subagentes y workflows quedan **en sync en todos los devices**, y se manda mensajes desde terminal, browser y telefono indistintamente. Al conectarte, ves lo que ya estaba corriendo. Es **una sesion con tres ventanas**, no tres sesiones. [V]",
    "**05 \u00b7 Trazabilidad que se puede citar.** git log es el registro de **por que** se llego a cada conclusion \u2014 \u00abSexta refutacion propia\u00bb, \u00ab(P-3) esta cerrada en su version EXACTA, que no es la que la prueba necesita\u00bb. Un scroll de chat no se bisecta, no se cita en un paper y no se le pasa a otra persona. PARA_EL_QUE_SIGA.md existe justo para eso. [P]",
    "**06 \u00b7 Metodo ejecutable, no preferencias.** ~14 skills propias, hooks, allowlist de permisos, subagentes. Reglas como \u00abfijar el criterio de corte ANTES de medir\u00bb o \u00abtodo criterio nuevo se corre PRIMERO sobre el caso exacto\u00bb estan **codificadas**, no recordadas. Desde el telefono siguen vigentes: no hay que reexplicarlas. [P]",
    "",
    "> **El hallazgo incomodo:** nada de esa persistencia la da el producto. La da **el aparato documental escrito a mano** \u2014 CLAUDE.md, MAPA.md, el estado unico, las reglas de commit, el blob. Claude Code aporta **el lugar**; la persistencia es **una disciplina**. Eso es defendible, y es mas fuerte que \u00abno se desecha nada\u00bb. [O]",
], size=12.5, gap=13)

# ================================================================ 08 ancho de banda
sl = new()
y = frame(sl, "El corazon del caso", "El telefono no es una terminal chica: es un boton de decision",
          "Asimetria de ancho de banda. Esto **cambia como se usa**: se prepara en el escritorio y se destraba desde el telefono.")
table(sl, y, ["Desde el telefono", "Calidad", "Por que"],
      [["Escribir un prompt largo y preciso", "**Mala**", "Teclado chico, sin poder mirar archivos ni salida"],
       ["Leer que esta haciendo", "**Buena**", "El transcript esta en sync; los subagentes tambien"],
       ["Decidir entre dos opciones ya planteadas", "**Muy buena**", "AskUserQuestion llega y se contesta con un tap"],
       ["Aprobar o rechazar una herramienta", "**Muy buena, y riesgosa**", "Es el riesgo #1 del caso de uso \u2014 slide 12"],
       ["Redirigir con una frase corta", "**Muy buena**", "\u00abpara, corre primero el caso exacto\u00bb"],
       ["Lanzar algo ya escrito", "**Buena**", "Un comando corto sobre trabajo ya preparado"]],
      widths=[4.1, 2.3, 5.5], size=11.5, rowh=0.52)
rect(sl, ML, Inches(5.72), CW, Inches(0.95), fill=RGBColor(0xFD, 0xF6, 0xF1), line=ACCENT, lw=Pt(1.4))
tf = tb(sl, ML + Inches(0.28), Inches(5.9), CW - Inches(0.56), Inches(0.6))
rich(para(tf, True),
     "**El valor no es comodidad: es latencia de decision.** El cuello del trabajo largo no es el computo, "
     "es el tiempo entre \u00abClaude necesita una decision\u00bb y \u00abel humano contesta\u00bb. Ver el ROI en el slide 18.",
     size=12.5, color=INK, space_after=0)

# ================================================================ 09 challenge 1
sl = new()
y = frame(sl, "Challenge  1 de 5", "\u00abNo se desecha nada\u00bb es falso, y ya costo siete corridas",
          "La afirmacion central de la propuesta tiene contraejemplo **en el propio repo**.")
bullets(sl, y, [
    "**El 2026-08-16 se perdieron siete corridas bestia de 4\u20137 h.** La VM tiene auto-shutdown de DevTest Labs a las **19:00** y sigma_celda.jl **escribe solo al terminar la celda**. El celular no salva nada de eso \u2014 al contrario: desde el telefono **no ves** el reloj de apagado. [P]",
    "**/clear borra la conversacion en todos los devices conectados.** Un /clear desde el telefono con el escritorio abierto te borra la sesion de alla tambien. [V]",
    "**/resume no le manda la historia al device**: desde el telefono ves la conversacion nueva sin su pasado. Y reconectar despues de una compactacion **archiva** la sesion. La ventana para recuperar tras matar el servidor es de **~4 h**. [V]",
], size=12.5, gap=11)
rect(sl, ML, Inches(4.62), CW, Inches(2.05), fill=WHITE, line=ACCENT, lw=Pt(1.6))
tf = tb(sl, ML + Inches(0.3), Inches(4.82), CW - Inches(0.6), Inches(1.7))
p = para(tf, True); p.space_after = Pt(9)
r = p.add_run(); r.text = "La reescritura defendible"
r.font.size = Pt(11); r.font.name = FONT; r.font.bold = True; r.font.color.rgb = ACCENT
rich(para(tf), "\u00abPersiste **el estado del proyecto** \u2014 el repo, las notas, la memoria y los resultados "
               "en el blob. La conversacion no, y **no deberia**: por diseno es descartable.\u00bb",
     size=13.5, color=INK, space_after=9)
rich(para(tf), "Remedios, todos accionables hoy: **guardado incremental** en todo script de mas de ~20 min  \u00b7  "
               "**posponer la instancia del auto-shutdown** si la corrida cruza las 19:00  \u00b7  "
               "**todo resultado al blob**, no al disco de la VM  \u00b7  **no usar /clear desde el telefono** "
               "si hay sesion abierta en el escritorio.",
     size=11, color=MUTED, space_after=0)

# ================================================================ 10 challenge 2
sl = new()
y = frame(sl, "Challenge  2 de 5", "La desventaja estaba mal identificada",
          "Y el remedio no hace lo que se cree. **Es la correccion de mayor valor**, porque cambia la expectativa operativa.")
table(sl, y, ["", "Lo que se creia", "Lo que pasa de verdad"],
      [["La desventaja",
        "\u00abTengo que tener tematica y sesion predefinidas\u00bb",
        "Eso **es el mecanismo que produce todas las ventajas**. Pedir Claude Code sin tema es pedir chat. [O]"],
       ["El remedio",
        "\u00bb/clear recicla la sesion para otro tema\u00ab",
        "/clear tira la conversacion y **conserva** directorio, CLAUDE.md, skills y permisos. Corta un **sub-tema**. [V]"],
       ["La desventaja real",
        "\u2014",
        "**Una sesion = un working directory.** Cambiar de tema exige otro proceso en otro directorio. [V]"],
       ["El atenuante",
        "\u2014",
        "Modo servidor: hasta **32** sesiones concurrentes (--capacity), con --spawn worktree o same-dir \u2014 pero **todas en el mismo repo**. [V]"],
       ["El limite que queda",
        "\u2014",
        "Desde el telefono **no se arranca** un proceso: solo se conecta a lo que ya corre. [V]"]],
      widths=[1.9, 3.5, 6.4], size=11, rowh=0.62, bold_first_col=True)
tf = tb(sl, ML, H - Inches(1.0), CW, Inches(0.5))
rich(para(tf, True),
     "**Costo real:** bajo en el escritorio, medio-alto desde el telefono. De ahi sale la regla operativa: "
     "**dejar prendido, antes de irte, todo lo que quieras poder tocar.**",
     size=11.5, color=MUTED, space_after=0)

# ================================================================ 11 challenge 3
sl = new()
y = frame(sl, "Challenge  3 de 5", "La fragilidad no esta en el telefono: esta en el host",
          "Todo el diseno depende de **un proceso local vivo en una maquina despierta**. Ocho modos de falla, verificados.")
table(sl, y, ["Falla", "Que pasa", "Remedio"],
      [["Cerras la terminal / VS Code / matas claude", "La sesion se cae de la lista", "claude remote-control / --continue / --session-id, **ventana ~4 h**"],
       ["El laptop duerme", "Reconecta solo; los updates quedan en cola", "Aceptable. No dormir si hay algo corriendo"],
       ["Sin red, **modo servidor**", "**A los ~10 min el proceso sale**", "Relanzar. Preferir sesion interactiva para trabajo largo"],
       ["Sin red, sesion interactiva", "Reintenta lo que dure el corte", "Ninguno \u2014 se arregla solo"],
       ["Heartbeats de presencia fallando", "Desconecta a los **~30 min**", "/remote-control para reconectar"],
       ["Otro device toma la sesion", "Te la saca; el motivo lo dice", "**Leer el motivo antes** de reconectar"],
       ["Dialogos reenviados que no son permisos", "Esperan **5 min** y siguen con el default de no-accion", "Ajustar o desactivar con dialogExpiry"],
       ["Corres claude en la VM y cerras el SSH", "Muere el proceso", "**tmux / screen** \u2014 lo dice la doc"]],
      widths=[3.5, 3.6, 4.7], size=10, hsize=10, rowh=0.44)
rect(sl, ML, Inches(6.02), CW, Inches(0.82), fill=RGBColor(0xFD, 0xF6, 0xF1), line=ACCENT, lw=Pt(1.3))
tf = tb(sl, ML + Inches(0.26), Inches(6.16), CW - Inches(0.52), Inches(0.6))
rich(para(tf, True),
     "**Y los que sorprenden:** DISABLE_TELEMETRY, DO_NOT_TRACK, CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC y "
     "DISABLE_GROWTHBOOK **desactivan Remote Control** (apagan la evaluacion de feature flags de la que depende). "
     "Tambien lo bloquean ANTHROPIC_API_KEY, un token de setup-token y ANTHROPIC_BASE_URL apuntando a un gateway. [V]",
     size=10.5, color=INK, space_after=0)

# ================================================================ 12 challenge 4
sl = new()
y = frame(sl, "Challenge  4 de 5", "El riesgo #1 es nuevo: aprobar a ciegas desde el telefono",
          "La funcion estrella del telefono es tambien la peor condicion posible para decidir.")
rect(sl, ML, y, Inches(5.75), Inches(3.4), fill=WHITE, line=RULE)
tf = tb(sl, ML + Inches(0.28), y + Inches(0.24), Inches(5.2), Inches(2.9))
p = para(tf, True); p.space_after = Pt(9)
r = p.add_run(); r.text = "Por que es la peor condicion"
r.font.size = Pt(11); r.font.name = FONT; r.font.bold = True; r.font.color.rgb = ACCENT
for it in ["Pantalla chica \u21d2 **el comando se ve truncado**",
           "**Falta el contexto**: llegaste por una notificacion, no leiste el turno",
           "**Incentivo perverso**: queres destrabar, no evaluar \u2014 el sesgo va hacia \u00abSi\u00bb",
           "**La ejecucion es local y real**, no es un sandbox",
           "Blast radius: D:\\Apps\\Teorema, secretos/, az autenticado, la VM"]:
    p = para(tf); p.space_after = Pt(9); p.line_spacing = 1.2
    r = p.add_run(); r.text = "\u25aa  "
    r.font.size = Pt(11.5); r.font.name = FONT; r.font.color.rgb = ACCENT
    rich(p, it, size=11.5, space_after=9)
rect(sl, Inches(6.92), y, Inches(5.66), Inches(3.4), fill=RGBColor(0xFD, 0xF6, 0xF1), line=ACCENT, lw=Pt(1.5))
tf = tb(sl, Inches(7.2), y + Inches(0.24), Inches(5.1), Inches(2.9))
p = para(tf, True); p.space_after = Pt(9)
r = p.add_run(); r.text = "El remedio, y es contraintuitivo"
r.font.size = Pt(11); r.font.name = FONT; r.font.bold = True; r.font.color.rgb = ACCENT
rich(para(tf), "No se trata de **aprobar mejor** desde el telefono. Se trata de **no tener que aprobar**.",
     size=13, color=INK, space_after=10)
for it in ["**Allowlist en .claude/settings.json** para lo repetitivo y de solo lectura \u2014 la skill fewer-permission-prompts lo genera desde los transcripts",
           "**Todo lo destructivo queda afuera, a proposito**",
           "**Si un permiso no se entiende en 5 segundos: rechazar.** Rechazar es recuperable; aprobar no siempre",
           "Opcional y fuerte: **--sandbox** en modo servidor (off por default) para aislar filesystem y red"]:
    p = para(tf); p.space_after = Pt(8); p.line_spacing = 1.2
    r = p.add_run(); r.text = "\u25aa  "
    r.font.size = Pt(11); r.font.name = FONT; r.font.color.rgb = ACCENT
    rich(p, it, size=11, space_after=8)
tf = tb(sl, ML, H - Inches(1.22), CW, Inches(0.6))
rich(para(tf, True),
     "El propio producto empuja hacia el riesgo: despues de varios permisos seguidos te muestra "
     "**\u00abApprove tool calls from your phone\u00bb**. Es comodo, y es exactamente el momento de tener el allowlist hecho. [V]",
     size=11, color=MUTED, space_after=0)

# ================================================================ 13 challenge 5
sl = new()
y = frame(sl, "Challenge  5 de 5", "Superficie de datos y compliance: se decide antes, no en el momento",
          "Entra como **restriccion**, no como refutacion. Pero define quien puede usarlo y para que.")
bullets(sl, y, [
    "**Mientras Remote Control esta conectado, el transcript se guarda en servidores de Anthropic** \u2014 tus mensajes, las respuestas y **la actividad de herramientas**. La ejecucion y el filesystem siguen locales; el transcript no. [V]",
    "Para una consultora sobre datos de cliente (Power BI, Fabric, warehouses), \u00abactividad de herramientas\u00bb puede incluir **nombres de tablas, columnas y muestras de filas** que aparecieron en la salida de una query. [O]",
    "**Corte duro: una organizacion con Zero Data Retention no puede habilitar Remote Control.** Existe disableRemoteControl para apagarlo del todo, y en Team/Enterprise esta **off por default** hasta que un Owner lo prenda. [V]",
    "**Trusted Devices** (beta, Team/Enterprise): exige device enrolado + login de menos de 18 h, con step-up biometrico por Face ID / Windows Hello / passkey. Aplica **solo** a Remote Control. [V]",
    "",
    "> **Decision:** separar los dos usos **por directorio y por host**. Erdos #82 (matematica propia, repo privado) en Remote Control sin problema. Trabajo de cliente, solo si la politica lo permite \u2014 y con Trusted Devices prendido.",
], size=12.5, gap=12)

# ================================================================ 14 lo que no se dice
sl = new()
y = frame(sl, "Calibracion", "Cinco cosas que NO hay que decir, y seis donde gana el chat",
          "Sacar las cinco de la izquierda es lo que vuelve la presentacion defendible.")
rect(sl, ML, y, Inches(5.75), Inches(3.75), fill=WHITE, line=RULE)
tf = tb(sl, ML + Inches(0.28), y + Inches(0.24), Inches(5.2), Inches(3.2))
p = para(tf, True); p.space_after = Pt(10)
r = p.add_run(); r.text = "Prohibido decir  \u2014  y por que"
r.font.size = Pt(11); r.font.name = FONT; r.font.bold = True; r.font.color.rgb = ACCENT
for it in ["\u00abEs mas barato\u00bb \u2192 **es mas caro**: pide Pro/Max, comparte rate limits, y sumale la VM",
           "\u00abEs mas privado\u00bb \u2192 **al reves**: el transcript va a servidores de Anthropic",
           "\u00abNo hay que mantener nada\u00bb \u2192 **hay un proceso vivo y una maquina despierta**",
           "\u00abEl celular me da 80 cores\u00bb \u2192 te da la maquina que corre claude; hoy la VM es de **16**",
           "\u00abEs mas comodo\u00bb \u2192 **tipear en el telefono es peor.** La comodidad no es el argumento"]:
    p = para(tf); p.space_after = Pt(10); p.line_spacing = 1.2
    r = p.add_run(); r.text = "\u2715  "
    r.font.size = Pt(11.5); r.font.name = FONT; r.font.bold = True; r.font.color.rgb = ACCENT
    rich(p, it, size=11.5, space_after=10)
rect(sl, Inches(6.92), y, Inches(5.66), Inches(3.75), fill=PANEL, line=RULE)
tf = tb(sl, Inches(7.2), y + Inches(0.24), Inches(5.1), Inches(3.2))
p = para(tf, True); p.space_after = Pt(10)
r = p.add_run(); r.text = "Donde gana Claude chat"
r.font.size = Pt(11); r.font.name = FONT; r.font.bold = True; r.font.color.rgb = SEC
for it in ["**Arranque cero**: ni proceso, ni maquina despierta, ni workspace trust",
           "**Temas efimeros sin herramientas**: redactar, traducir, leer un PDF",
           "**Riesgo cero sobre tus archivos**: nada puede tocar tu disco",
           "**Compliance**: con ZDR, Remote Control no se puede habilitar",
           "**Sin dependencia de red del host**: en modo servidor, ~10 min y sale",
           "**Amplitud**: para lo que no vive en ningun repo, no hay debate"]:
    p = para(tf); p.space_after = Pt(8); p.line_spacing = 1.18
    r = p.add_run(); r.text = "\u25aa  "
    r.font.size = Pt(11); r.font.name = FONT; r.font.color.rgb = SEC
    rich(p, it, size=11, space_after=8)
rect(sl, ML, Inches(6.12), CW, Inches(0.72), fill=RGBColor(0xF0, 0xF6, 0xF5), line=SEC, lw=Pt(1.3))
tf = tb(sl, ML + Inches(0.28), Inches(6.26), CW - Inches(0.56), Inches(0.5))
rich(para(tf, True),
     "**Regla de decision:** si la tarea **no toca tu filesystem y no dura horas**, gana el chat. "
     "Si toca tu filesystem **o** dura horas, gana Claude Code \u2014 y el telefono es lo que hace que \u00abdura horas\u00bb deje de costarte el dia.",
     size=12, color=INK, space_after=0)

# ================================================================ 15 arquitecturas
sl = new()
y = frame(sl, "Diseno", "Cuatro arquitecturas contra cuatro criterios",
          "Criterios fijados **antes** de comparar: sobrevive a que cierres todo \u00b7 conserva las herramientas \u00b7 costo sostenible \u00b7 superficie de datos.")
table(sl, y,
      ["", "A \u00b7 laptop-host", "B \u00b7 VM-host (tmux)", "C \u00b7 sandbox cloud", "D \u00b7 host chico + VM on-demand"],
      [["Sobrevive a cerrar todo", "\u2717", "\u2713 con tmux", "\u2713", "**\u2713**"],
       ["Lo mata el auto-shutdown 19:00", "\u2014", "\u2717 si", "\u2014", "**no**"],
       ["Tus toolchains (Julia, CP-SAT)", "\u2713", "\u2713", "\u2717", "**\u2713**"],
       ["MCP locales de Windows", "**\u2713**", "\u2717", "\u2717", "\u2717"],
       ["Se **arranca** desde el telefono", "\u2717", "\u2717", "**\u2713**", "\u2717"],
       ["Costo de infra", "0", "alto (24/7)", "0", "**bajo**"],
       ["Esfuerzo de montaje", "0", "bajo", "0", "medio"],
       ["Para que sirve", "dia a dia, Power BI / Fabric", "campana de computo largo", "bugfix acotado en GitHub", "**Erdos #82**"]],
      widths=[3.25, 2.05, 2.2, 2.08, 2.45], size=10, hsize=10, rowh=0.41, bold_first_col=True)
tf = tb(sl, ML, Inches(5.92), CW, Inches(0.9))
rich(para(tf, True),
     "**D** \u2014 una VM **chica** siempre prendida corre claude remote-control en tmux y tiene el repo; el computo pesado "
     "se despacha a erdos, que **el propio agente prende y desalloca por az**. Es la unica que satisface los cuatro criterios: "
     "el host no se duerme ni tiene auto-shutdown, y los 16 cores se pagan por hora usada (24/7 cuesta **3\u00d7** lo que cuesta 8 h/dia). [O]",
     size=11, color=MUTED, space_after=0)

# ================================================================ 16 recomendacion
sl = new()
y = frame(sl, "La recomendacion", "Tres hosts, una sola ventana",
          "No compiten: cubren extremos distintos. La lista de sesiones en claude.ai/code es el conmutador.")
recs = [(ML, "D", "Para Erdos #82", SEC,
         ["VM chica siempre prendida, tmux + claude remote-control, repo clonado",
          "erdos se prende y se desalloca por az desde la propia sesion",
          "resultados al blob \u00b7 guardado incremental obligatorio",
          "sobrevive a que cierres todo \u2014 y a las 19:00"]),
        (Inches(4.72), "A", "Para la consultoria", ACCENT,
         ["claude --rc en Windows, sobre el directorio del cliente",
          "es la unica que tiene los **MCP locales**: powerbi-modeling, microsoft-docs",
          "tareas de minutos, no de horas: la fragilidad del host no molesta",
          "compliance decidido **antes**, por directorio"]),
        (Inches(8.94), "C", "Para lo acotado en GitHub", MUTED,
         ["Claude Code on the web / app: se **arranca** desde el telefono",
          "sin nada prendido, N tareas en paralelo",
          "VM fresca: no esperes tus toolchains ni tus datos",
          "para bugfixes bien definidos, y nada mas"])]
for x, letra, titulo, col, lines in recs:
    rect(sl, x, y, Inches(3.95), Inches(3.5), fill=WHITE, line=col, lw=Pt(1.6))
    rect(sl, x, y, Inches(3.95), Inches(0.075), fill=col)
    tf = tb(sl, x + Inches(0.26), y + Inches(0.3), Inches(3.4), Inches(0.5))
    p = para(tf, True); p.space_after = Pt(2); p.line_spacing = 1.0
    r = p.add_run(); r.text = letra
    r.font.size = Pt(24); r.font.name = FONT; r.font.bold = True; r.font.color.rgb = col
    tf = tb(sl, x + Inches(0.26), y + Inches(0.86), Inches(3.4), Inches(0.36))
    p = para(tf, True); p.space_after = Pt(0)
    r = p.add_run(); r.text = titulo
    r.font.size = Pt(14); r.font.name = FONT; r.font.bold = True; r.font.color.rgb = INK
    tf = tb(sl, x + Inches(0.26), y + Inches(1.34), Inches(3.42), Inches(2.0))
    first = True
    for ln in lines:
        p = para(tf, first); first = False
        p.space_after = Pt(8); p.line_spacing = 1.18
        r = p.add_run(); r.text = "\u25aa  "
        r.font.size = Pt(10.5); r.font.name = FONT; r.font.color.rgb = col
        rich(p, ln, size=10.5, color=MUTED, space_after=8)
rect(sl, ML, Inches(5.95), CW, Inches(0.82), fill=DARKBG)
tf = tb(sl, ML + Inches(0.3), Inches(6.1), CW - Inches(0.6), Inches(0.55))
p = para(tf, True); p.space_after = Pt(0); p.line_spacing = 1.2
for txt, bold, col in [("El telefono es la misma ventana para las tres. ", False, DARKMU),
                       ("Lo que hay que disenar no es el telefono \u2014 es donde vive el host.", True, WHITE)]:
    r = p.add_run(); r.text = txt
    r.font.size = Pt(13); r.font.name = FONT; r.font.bold = bold; r.font.color.rgb = col

# ================================================================ 17 protocolo
sl = new()
y = frame(sl, "Protocolo", "Nueve puntos: seis antes de salir, tres desde el telefono",
          "Lo que hace que el telefono funcione se hace **en el escritorio**, antes de irte.")
rect(sl, ML, y, Inches(6.2), Inches(3.85), fill=WHITE, line=RULE)
tf = tb(sl, ML + Inches(0.3), y + Inches(0.24), Inches(5.6), Inches(3.3))
p = para(tf, True); p.space_after = Pt(11)
r = p.add_run(); r.text = "ANTES de salir de la maquina"
r.font.size = Pt(11); r.font.name = FONT; r.font.bold = True; r.font.color.rgb = ACCENT
for i, it in enumerate([
    "**Deja prendido lo que quieras poder tocar.** El telefono no crea procesos, solo se conecta",
    "**Allowlist** en .claude/settings.json para lo repetitivo y de solo lectura. Lo destructivo, afuera",
    "**Push prendido**: /config \u2192 Push when Claude decides + Push when actions required",
    "**Pedilo en el prompt** cuando importa: \u00abavisame cuando termine el barrido\u00bb",
    "**Guardado incremental** en todo script de mas de ~20 min",
    "**Posponer el auto-shutdown** si la corrida cruza las 19:00"], start=1):
    p = para(tf); p.space_after = Pt(9); p.line_spacing = 1.18
    r = p.add_run(); r.text = "%d  " % i
    r.font.size = Pt(11); r.font.name = FONT; r.font.bold = True; r.font.color.rgb = ACCENT
    rich(p, it, size=11, space_after=9)
rect(sl, Inches(7.4), y, Inches(5.18), Inches(3.85), fill=PANEL, line=RULE)
tf = tb(sl, Inches(7.68), y + Inches(0.24), Inches(4.62), Inches(3.3))
p = para(tf, True); p.space_after = Pt(11)
r = p.add_run(); r.text = "DESDE el telefono"
r.font.size = Pt(11); r.font.name = FONT; r.font.bold = True; r.font.color.rgb = SEC
rich(para(tf), "**7 \u00b7 Si:** leer avances \u00b7 decidir entre opciones ya planteadas \u00b7 aprobar lo que ya esta "
               "en el allowlist \u00b7 redirigir con una frase \u00b7 lanzar algo ya escrito \u00b7 pedir un resumen.",
     size=11, color=INK, space_after=9)
rich(para(tf), "**No:** fijar criterios de corte \u00b7 leer un barrido y concluir \u00b7 aceptar algo como probado \u00b7 "
               "cambiar etiquetas Probado/Reduccion/Abierto/Condicional \u00b7 escribir manuscrito.",
     size=11, color=INK, space_after=12)
rich(para(tf), "**8 \u00b7 Si un permiso no se entiende en 5 segundos: rechazar.** Rechazar es recuperable.",
     size=11, color=INK, space_after=10)
rich(para(tf), "**9 \u00b7 /clear corta un sub-tema, no cambia de tema** \u2014 y borra tambien la sesion del escritorio conectado.",
     size=11, color=INK, space_after=0)
tf = tb(sl, ML, H - Inches(0.98), CW, Inches(0.5))
rich(para(tf, True),
     "El punto 7 no es burocracia: es la respuesta al ataque de que el ping-pong desde el telefono **degrada el metodo**. "
     "El telefono es un lugar para **avanzar**, no para **etiquetar**.",
     size=11, color=MUTED, space_after=0)

# ================================================================ 18 ROI
sl = new()
y = frame(sl, "El ROI", "Latencia de decision, en las unidades del proyecto",
          "sigma_celda.jl modo bestia: **lg=12 \u2192 11,9 s**, **lg=14 \u2192 9 min 04**, **\u00d746 por cada +2 en lg**. La ventana esta acotada por el apagado de las 19:00.")
table(sl, y, ["Escenario: aparece un bloqueo a las 15:00", "Sin telefono", "Con telefono + push"],
      [["Se contesta", "**~18:00** (al volver al escritorio)", "**~15:05**"],
       ["VM ociosa", "**~3 h**", "~5 min"],
       ["Celdas lg=14 perdidas", "**~19**", "~0"],
       ["Ventana util hasta las 19:00", "**1 h de 4**", "**3 h 55 de 4**"]],
      widths=[5.6, 3.2, 3.2], size=12, rowh=0.50, accent_col=2)
rect(sl, ML, Inches(4.88), Inches(6.9), Inches(1.12), fill=RGBColor(0xFD, 0xF6, 0xF1), line=ACCENT, lw=Pt(1.5))
tf = tb(sl, ML + Inches(0.3), Inches(5.06), Inches(6.3), Inches(0.85))
rich(para(tf, True),
     "**Un solo bloqueo destrabado a tiempo recupera ~3 h de VM y ~19 celdas.** "
     "Es aritmetica sobre tiempos ya medidos, no una estimacion. [D]",
     size=12.5, color=INK, space_after=0)
rect(sl, Inches(7.85), Inches(4.88), Inches(4.73), Inches(1.12), fill=PANEL, line=RULE)
tf = tb(sl, Inches(8.1), Inches(5.02), Inches(4.25), Inches(0.9))
rich(para(tf, True),
     "**El contraargumento, y hay que tenerlo:** esto aplica solo si de verdad hay bloqueos que esperan a un humano. "
     "Aca los hay \u2014 la regla \u00abuna decision a la vez\u00bb los garantiza.",
     size=10.5, color=MUTED, space_after=0)
tf = tb(sl, ML, Inches(6.18), CW, Inches(0.7))
rich(para(tf, True),
     "**Y el corolario incomodo:** el mismo dia que se perdieron las siete corridas bestia, el problema no fue el computo "
     "\u2014 fue que nadie estaba mirando a las 19:00. El telefono no arregla el guardado incremental, pero **si arregla el no estar mirando**.",
     size=11.5, color=MUTED, space_after=0)

# ================================================================ 19 veredicto
sl = new(dark=True)
y = frame(sl, "Veredicto", "El caso sobrevive \u2014 corregido en cuatro puntos", None, dark=True)
tf = tb(sl, ML, Inches(1.62), Inches(6.35), Inches(4.4))
p = para(tf, True); p.space_after = Pt(12)
r = p.add_run(); r.text = "Las cuatro correcciones"
r.font.size = Pt(11); r.font.name = FONT; r.font.bold = True; r.font.color.rgb = ACCENT
for i, it in enumerate([
    "**Producto:** es Remote Control. Code on the web es lo opuesto, y tambien sirve \u2014 para otra cosa",
    "**Sandbox:** es tu maquina, con la VM colgada atras. Hoy **16 cores**, no 80",
    "**Persistencia:** persiste el **proyecto**, no la conversacion. Y el merito es del aparato documental escrito a mano",
    "**Desventaja:** no es la tematica \u2014 eso es el mecanismo. Es que **una sesion = un directorio**, y que desde el telefono **no se arranca** nada",
], start=1):
    p = para(tf); p.space_after = Pt(11); p.line_spacing = 1.2
    r = p.add_run(); r.text = "%d  " % i
    r.font.size = Pt(11.5); r.font.name = FONT; r.font.bold = True; r.font.color.rgb = ACCENT
    for j, chunk in enumerate(it.split("**")):
        if not chunk:
            continue
        r = p.add_run(); r.text = chunk
        r.font.size = Pt(11.5); r.font.name = FONT; r.font.bold = (j % 2 == 1)
        r.font.color.rgb = WHITE if j % 2 == 1 else DARKMU
p = para(tf); p.space_after = Pt(0); p.line_spacing = 1.2
r = p.add_run(); r.text = "Y agrega dos cosas que no estaban: el riesgo de aprobar a ciegas, y la eleccion del host."
r.font.size = Pt(11); r.font.name = FONT; r.font.italic = True; r.font.color.rgb = DARKMU

rect(sl, Inches(7.05), Inches(1.62), Inches(5.53), Inches(4.35),
     fill=RGBColor(0x1A, 0x23, 0x35), line=RGBColor(0x34, 0x3E, 0x52))
tf = tb(sl, Inches(7.35), Inches(1.84), Inches(4.95), Inches(3.9))
p = para(tf, True); p.space_after = Pt(10)
r = p.add_run(); r.text = "SEIS PRUEBAS, CON CRITERIO PREFIJADO"
r.font.size = Pt(10.5); r.font.name = FONT; r.font.bold = True; r.font.color.rgb = ACCENT
for code, txt in [
    ("V1", "claude --rc + QR, 3 mensajes desde el telefono \u2192 los 3 llegan y se ven en las dos superficies"),
    ("V2", "algo de 15 min + laptop bloqueado \u2192 llega el push y la sesion reconecta sola"),
    ("V3", "aprobar un permiso desde el telefono \u2192 **debe verse completo y legible**. Si aparece truncado, **V3 falla** y el allowlist pasa de recomendable a obligatorio"),
    ("V4", "tmux + claude remote-control en la VM, cerrar el SSH \u2192 la sesion sigue online"),
    ("V5", "matar el servidor y recuperar con --continue \u2192 vuelve la misma sesion, dentro de las ~4 h"),
    ("V6", "/clear desde el telefono con el escritorio abierto \u2192 **se espera que borre las dos**"),
]:
    p = para(tf); p.space_after = Pt(8); p.line_spacing = 1.16
    r = p.add_run(); r.text = code + "  "
    r.font.size = Pt(10.5); r.font.name = FONT; r.font.bold = True; r.font.color.rgb = ACCENT
    for j, chunk in enumerate(txt.split("**")):
        if not chunk:
            continue
        r = p.add_run(); r.text = chunk
        r.font.size = Pt(10.5); r.font.name = FONT; r.font.bold = (j % 2 == 1)
        r.font.color.rgb = WHITE if j % 2 == 1 else DARKMU
p = para(tf); p.space_after = Pt(0)
r = p.add_run(); r.text = "V3 y V6 estan escritas para poder fallar. Si no pueden fallar, no son pruebas."
r.font.size = Pt(10); r.font.name = FONT; r.font.italic = True; r.font.color.rgb = FAINT

rect(sl, ML, Inches(6.28), CW, Inches(0.62), fill=ACCENT)
tf = tb(sl, ML + Inches(0.3), Inches(6.42), CW - Inches(0.6), Inches(0.4))
p = para(tf, True); p.space_after = Pt(0)
r = p.add_run(); r.text = "El telefono no te da una terminal chica: te da un boton de decision sobre un proyecto que ya tiene estado, herramientas y reglas propias."
r.font.size = Pt(12.5); r.font.name = FONT; r.font.bold = True; r.font.color.rgb = WHITE

# ---------------------------------------------------------------- guardar
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "claude_code_celular.pptx")
prs.save(out)
print("OK ->", out)
print("slides:", len(prs.slides.__iter__.__self__._sldIdLst))
