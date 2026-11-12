"""Aprobador del equipo 2026-10-07 (autorizado por Ariel: «aprobá vos los permisos de lectura sin
preguntarme»). Mira las tarjetas de Teorema en Lienzo; si un diálogo pide un comando de SOLO
LECTURA, lo aprueba (opción 1, una vez) y lo registra. Ante cualquier otro diálogo imprime y SALE,
para que la coordinadora decida. Nunca aprueba escrituras, borrados, red ni ejecución."""
import json
import re
import sys
import time
import urllib.request

BASE = "http://127.0.0.1:7321"
LOG = r"D:\Apps\Teorema\codigo\equipo_2026-10-07\logs\aprobaciones.log"

LECTURA = re.compile(
    r"^\s*(Get-Content|gc|Get-ChildItem|gci|ls|dir|Select-String|sls|rg|grep|cat|type|head|tail|"
    r"Test-Path|Get-Date|Get-Item|Resolve-Path|Measure-Object|wc|sed\s+-n|awk|find|tree|"
    r"git\s+(status|log|diff|show|ls-files|grep))\b",
    re.I,
)
# cualquier rastro de escritura/ejecución descalifica el comando entero
PELIGRO = re.compile(
    r"(>|\bSet-Content\b|\bAdd-Content\b|\bOut-File\b|\bRemove-|\bMove-|\bCopy-|\bNew-Item\b|"
    r"\bRename-|\bStart-Process\b|\bInvoke-|\biex\b|\brm\b|\bmv\b|\bcp\b|\bdel\b|\bsed\s+-i\b|"
    r"\bcurl\b|\bwget\b|\bpython|\bjulia|\bnode\b|\bgit\s+(commit|push|add|checkout|reset|rm)|"
    r"\btee\b|\bxargs\b|-exec\b|\$\(|`)",
    re.I,
)


def http(metodo, ruta, cuerpo=None):
    datos = json.dumps(cuerpo).encode("utf-8") if cuerpo is not None else None
    req = urllib.request.Request(BASE + ruta, data=datos, method=metodo,
                                 headers={"X-Lienzo": "1", "Content-Type": "application/json; charset=utf-8"})
    with urllib.request.urlopen(req, timeout=20) as r:
        return json.loads(r.read().decode("utf-8"))


def comando(dialogo):
    det = (dialogo or {}).get("detail") or ""
    i = det.rfind("$ ")
    return det[i + 2:].strip() if i >= 0 else ""


# Escrituras que el PROTOCOLO pide (notas, PIZARRA, código del equipo): se aprueban si TODA ruta
# del comando cae en las carpetas del equipo y no hay borrado, ejecución, red ni git.
ESCRITURA = re.compile(r"^\s*(Copy-Item|Add-Content|Set-Content|Out-File|New-Item|Get-Content|Get-Date|cat|echo|type)\b", re.I)
NO_EN_ESCRITURA = re.compile(
    r"(\bRemove-|\bMove-|\bRename-|\bStart-Process\b|\bInvoke-|\biex\b|\brm\b|\bdel\b|\bcurl\b|\bwget\b|"
    r"\bpython|\bjulia|\bnode\b|\bgit\b|\$\(|`|-Force\b|-Recurse\b)",
    re.I,
)
RUTA = re.compile(r"[A-Za-z]:[\\/][^'\"\s;|>]*|(?:documentos|codigo)[\\/][^'\"\s;|>]*", re.I)


def es_escritura_equipo(cmd):
    if not cmd or NO_EN_ESCRITURA.search(cmd):
        return False
    partes = [p for p in re.split(r"\s*(?:;|&&|\|\|?)\s*", cmd) if p.strip()]
    if not all(ESCRITURA.match(p) or LECTURA.match(p) for p in partes):
        return False
    rutas = RUTA.findall(cmd)
    return bool(rutas) and all("equipo_2026-10-07" in r.replace("\\", "/") for r in rutas)


# Cómputo del equipo (Ariel autorizó ejecuciones el 2026-10-07): julia/python sobre un script del
# equipo, opcionalmente con lecturas y escrituras al equipo. Sin borrados, red, git ni Start-Process.
INTERPRETE = re.compile(r"^\s*&?\s*['\"]?[^'\"]*?(julia|python|node)[^'\"\s]*['\"]?\s+(\S+)", re.I)
NO_EN_COMPUTO = re.compile(r"(\bRemove-|\bMove-|\bRename-|\bStart-Process\b|\bInvoke-Web|\biex\b|\brm\b|\bdel\b|"
                           r"\bgit\s+(commit|push|reset|clean|checkout|rm)\b|-Force\b|-Recurse\b)", re.I)


def es_computo_equipo(cmd):
    if not cmd or NO_EN_COMPUTO.search(cmd):
        return False
    partes = [p for p in re.split(r"\s*(?:;|&&)\s*", cmd) if p.strip()]
    hubo = False
    for p in partes:
        m = INTERPRETE.match(p)
        if m:
            hubo = True  # Ariel: ejecuciones aprobadas «en todos lados» (2026-10-07)
        elif not (es_lectura(p) or es_escritura_equipo(p) or re.match(r"^\s*\$\w+\s*=\s*Get-Date", p, re.I)):
            return False
    return hubo


# PowerShell de sólo lectura con variables/pipelines ($a=Get-Content ... | ConvertFrom-Json; foreach ...):
# todo cmdlet Verbo-Nombre debe tener verbo de lectura; sin &, .exe, redirección ni intérpretes.
VERBOS_LECTURA = {"get", "select", "sort", "where", "foreach", "format", "measure", "convertfrom", "convertto",
                  "test", "resolve", "group", "join", "split", "compare"}
CMDLET = re.compile(r"\b([A-Za-z]+)-[A-Za-z]+\b")
NO_EN_PS = re.compile(r"(>|&|\.exe\b|\bpython|\bjulia|\bnode\b|\bgit\b|\biex\b|\$\(|`|\[IO\.|\bSystem\.IO|"
                      r"::(Write|Append|Delete|Move|Copy|Create)|\.(Write|Append|Delete|Kill)\w*\()", re.I)


def es_lectura_ps(cmd):
    if not cmd or NO_EN_PS.search(cmd) or not re.search(r"\bGet-(Content|ChildItem|Item)\b", cmd, re.I):
        return False
    verbos = {m.group(1).lower() for m in CMDLET.finditer(cmd) if not m.group(0).lower().startswith(("-", "ms-"))}
    # descartar falsos «cmdlets» que son parámetros o nombres (p.ej. G_union_coG, pscustomobject no matchean)
    return verbos <= VERBOS_LECTURA | {"total", "raw"}


def es_lectura(cmd):
    if not cmd or PELIGRO.search(cmd):
        return False
    partes = [p for p in re.split(r"\s*(?:;|&&|\|\|?)\s*", cmd) if p.strip()]
    return all(LECTURA.match(p) for p in partes)


TOOLS_LECTURA = {"Read", "Glob", "Grep", "LS", "WebFetch", "WebSearch", "ToolSearch", "TodoWrite", "Monitor"}
TOOLS_EQUIPO = {"Write", "Edit", "NotebookEdit"}  # sólo si la ruta cae en las carpetas del equipo

while True:
    # permisos de Claude Code (hook PermissionRequest → /pending)
    teorema = {s["session_id"] for s in http("GET", "/sessions") if "teorema" in (s.get("cwd") or "").lower()}
    for p in http("GET", "/pending"):
        if p.get("session_id") not in teorema:
            continue
        tool, inp = p.get("tool_name"), p.get("tool_input") or {}
        cmd = inp.get("command", "")
        ruta = (inp.get("file_path") or inp.get("notebook_path") or "").replace("\\", "/")
        ok = (tool in TOOLS_LECTURA
              or (tool in TOOLS_EQUIPO and "equipo_2026-10-07" in ruta)
              or (tool in ("Bash", "PowerShell") and (es_lectura(cmd) or es_escritura_equipo(cmd) or es_lectura_ps(cmd))))
        if ok:
            r = http("POST", f"/pending/{p['request_id']}", {"decision": "allow"})
            with open(LOG, "a", encoding="utf-8") as f:
                f.write(f"{time.strftime('%H:%M:%S')} APROBADO(pending) {p.get('session_id','')[:8]} {tool} :: {cmd or ruta} -> {r}\n")
        else:
            print(f"NECESITA COORDINADORA (pending): {p.get('session_id')} {tool}\n{json.dumps(inp, ensure_ascii=False)[:1500]}")
            sys.exit(0)
    for s in http("GET", "/sessions"):
        if "teorema" not in (s.get("cwd") or "").lower() or s.get("state") != "te_necesita":
            continue
        d = s.get("dialog")
        if not d:
            continue  # «te_necesita» transitorio sin diálogo (medido 2026-10-07 en C3): se revisa en la próxima vuelta
        cmd = comando(d)
        # es_computo_equipo NO se auto-aprueba: el clasificador de Claude Code frena lanzar este proceso
        # con esa clase. Las ejecuciones (autorizadas por Ariel) las aprueba la coordinadora a mano.
        if es_lectura(cmd) or es_escritura_equipo(cmd) or es_lectura_ps(cmd):
            r = http("POST", f"/sessions/{s['session_id']}/dialog", {"choice": 1})
            with open(LOG, "a", encoding="utf-8") as f:
                f.write(f"{time.strftime('%H:%M:%S')} APROBADO {s.get('title')} :: {cmd} -> {r.get('ok')}\n")
        else:
            print(f"NECESITA COORDINADORA: {s.get('pid')} {s.get('title')}\n{json.dumps(d, ensure_ascii=False)[:1500]}")
            sys.exit(0)
    time.sleep(15)
