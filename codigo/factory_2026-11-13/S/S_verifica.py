# Frente S -- prueba focal: recertifica por CP-SAT (modo decision) los testigos de h1s2 a n = 24 y 28 y
# compara con los certificados guardados en datos/cert_h1s2_{24,28}.csv. No escribe archivos. Segundos.
#   python S_verifica.py
import csv, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from T_certifica import parse, certify

base = os.path.dirname(os.path.abspath(__file__))
fallas = 0
for n in (24, 28):
    cert = {r["id"]: r for r in csv.DictReader(open(os.path.join(base, "datos", f"cert_h1s2_{n}.csv"), encoding="utf-8"))}
    for line in open(os.path.join(base, "datos", f"inst_h1s2_{n}.txt"), encoding="utf-8"):
        if not line.strip():
            continue
        ident, nn, hj, Fj, adj = parse(line)
        degs = [len(a) for a in adj]
        s = max(degs) - min(degs)
        assert s == 2, f"{ident}: spread {s} != 2"
        h, he = certify(adj, nn, 1, hj, 60, 2)
        F, Fe = certify(adj, nn, 0, Fj, 60, 2)
        r = cert[ident]
        ok = (str(h) == r["h_cert"]) and (str(F) == r["F_cert"])
        print(ident, "h1", h, he, "| F", F, Fe, "| guardado", r["h_cert"], r["F_cert"], "OK" if ok else "FALLA")
        fallas += 0 if ok else 1
sys.exit(1 if fallas else 0)
