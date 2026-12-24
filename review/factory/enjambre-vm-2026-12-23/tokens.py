"""Corre en la VM. Suma los tokens de cada frente desde una hora UTC, leyendo sólo los campos de uso de sus
transcripciones (~/.claude/projects). No lee credenciales.   python3 tokens.py [2026-12-24T11:35:00]"""
import glob, json, os, sys

desde = sys.argv[1] if len(sys.argv) > 1 else ""
base = os.path.expanduser("~/.claude/projects")
total = [0, 0, 0]
print(f"{'frente':<38}{'turnos':>7}{'salida':>10}{'entrada':>10}{'caché leída':>14}  último mensaje (UTC)")
for d in sorted(glob.glob(os.path.join(base, "-home-azureuser-enjambre82-frentes-*"))):
    uso, ultimo = {}, ""
    for f in glob.glob(os.path.join(d, "*.jsonl")):
        for linea in open(f, encoding="utf-8", errors="replace"):
            try:
                r = json.loads(linea)
            except ValueError:
                continue
            m = r.get("message")
            t = r.get("timestamp") or ""
            if r.get("type") != "assistant" or not isinstance(m, dict) or not isinstance(m.get("usage"), dict) or t < desde:
                continue
            uso[m.get("id") or t] = m["usage"]  # un mensaje se graba en varios trozos: vale el último
            ultimo = max(ultimo, t)
    if not uso:
        continue
    s = sum(u.get("output_tokens") or 0 for u in uso.values())
    e = sum((u.get("input_tokens") or 0) + (u.get("cache_creation_input_tokens") or 0) for u in uso.values())
    c = sum(u.get("cache_read_input_tokens") or 0 for u in uso.values())
    total = [total[0] + s, total[1] + e, total[2] + c]
    print(f"{os.path.basename(d).split('frentes-')[1]:<38}{len(uso):>7}{s:>10}{e:>10}{c:>14}  {ultimo[11:19]}")
print(f"{'TOTAL':<38}{'':>7}{total[0]:>10}{total[1]:>10}{total[2]:>14}")
