"""Lanza frentes del equipo 2026-10-07 por Lienzo (skill lienzo / coordinar.py), DE A UNO,
identificando la tarjeta nueva por PID (no por carpeta: con varias en la misma carpeta, la que
cambia de pid-N a UUID se confundía con una nueva). Titula, cablea on_stop a la coordinadora y
manda el encargo. Uso: python lienzo_lanzar.py C2 C3"""
import subprocess
import sys
import time

sys.path.insert(0, r"D:\Apps\lienzo\skills\lienzo")
import coordinar as c

c.YO = "9d74f611-dc08-4a19-8429-bbf537c12327"
REPO = r"D:\Apps\Teorema"
DIR = REPO + r"\documentos\equipo_2026-10-07"
AGENTE = {"C1": ("codex", "gpt-6.1-sol"), "C2": ("codex", "gpt-6.1-sol"), "C3": ("codex", "gpt-6.1-sol"),
          "O1": ("claude", "claude-opus-5-5"), "O2": ("claude", "claude-opus-5-5"),
          "F1": ("claude", "claude-fable-5-1"), "F2": ("claude", "claude-fable-5-1"), "F3": ("claude", "claude-fable-5-1"),
          "F4": ("claude", "claude-fable-5-1"), "F5": ("claude", "claude-fable-5-1")}
# Lienzo adivina la transcripción de codex por carpeta: un 2do codex en la misma carpeta se pega a
# la tarjeta del 1ro y no aparece. Cada codex extra va en su propia subcarpeta del repo.
CWD = {"C3": REPO + r"\codigo\equipo_2026-10-07"}
RAMA = {"C1": "ensamblaje bajo F chico", "C2": "renovacion de entierros", "C3": "paper A superlogaritmico",
        "O1": "literatura y rutas fuera de Ramsey", "O2": "extremales F exacto",
        "F1": "gate ancho modular", "F2": "PRIMO-RED completo", "F3": "primos con F chico",
        "F4": "selector por cociente primo", "F5": "computo tanda 2"}

RETOMAR = (
    "\n\nRETOMÁS: una instancia anterior tuya (headless, sin tablero) trabajó un rato y se cortó para "
    "pasar el equipo a Lienzo. Lo que hizo está en la PIZARRA (tus entradas con tu ID) y en "
    "codigo/equipo_2026-10-07/{id}_* (y documentos/equipo_2026-10-07/{id}_* si existe). Leelo y "
    "continuá desde ahí; no rehagas. Si había corridas Julia/Python lanzadas, mirá sus logs antes de "
    "relanzar. Coordinadora: la sesión «Teorema - coordinadora» del tablero Lienzo; los PIDO entre "
    "agentes siguen por la PIZARRA. Al cerrar cada tramo grande, dejá tu entrada en la PIZARRA."
)


def pids(nombre):
    out = subprocess.run(["tasklist", "/FI", f"IMAGENAME eq {nombre}.exe", "/FO", "CSV", "/NH"],
                         capture_output=True, text=True).stdout
    return {int(l.split('","')[1]) for l in out.splitlines() if l.count('","') >= 1}


for ident in sys.argv[1:]:
    agent, model = AGENTE[ident]
    titulo = f"Teorema - {ident} - {RAMA[ident]}"
    antes = pids(agent)
    code, res = c.lanzar(None, CWD.get(ident, REPO), titulo, agent, model)
    print(ident, "launch", code, res)
    nuevo, s = None, None
    fin = time.time() + 120
    while time.time() < fin and s is None:
        time.sleep(4)
        if nuevo is None:
            nuevos = pids(agent) - antes
            if nuevos:
                nuevo = max(nuevos)
        if nuevo is not None:
            c.pedir("POST", "/rescan")
            s = next((x for x in c.sesiones() if x.get("pid") == nuevo), None)
    if s is None:
        print(ident, "SIN TARJETA, pid", nuevo)
        continue
    c.titular(s, titulo)
    c.regla_informe(s, f"[regla automática] Terminó «{titulo}» (pid {nuevo}). Leé su last_reply y decidí el próximo paso.")
    texto = open(f"{DIR}\\prompt_{ident}.md", encoding="utf-8").read() + (RETOMAR.format(id=ident) if not ident.startswith("F") else "")
    r = c.enviar_seguro(s, texto)
    print(ident, s.get("session_id"), nuevo, "->", r)
    time.sleep(35)  # que el pid-N pase a UUID antes del siguiente
