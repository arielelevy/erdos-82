"""Figura y tabla de la transicion de heterogeneidad, para el paper.

Panel izquierdo: F medido contra h, para varios m, con la prediccion
min(m^{2/3}, sqrt(m/h)) superpuesta — se ve el QUIEBRE entre las dos ramas.
Panel derecho: F contra la prediccion, todos los puntos juntos; deberia ser una recta
por el origen de pendiente ~1.27 si la formula captura la escala.

Genera figura_transicion.pdf (para \\includegraphics) y la tabla LaTeX.
"""
import json
import math
import os
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

RUTA = sys.argv[1] if len(sys.argv) > 1 else "datos.json"
d = json.load(open(RUTA, encoding="utf-8"))
cert = [r for r in d if r["certificado"]]


def pred(m, h):
    return min(m ** (2 / 3), math.sqrt(m / h)) if h > 0 else m ** (2 / 3)


fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(9.6, 3.9))

# ---- panel 1: F vs h por m, con la prediccion
for m, col in zip((28, 36, 44, 48), ("#1f77b4", "#d62728", "#2ca02c", "#9467bd")):
    pts = sorted([(r["h"], r["F"]) for r in cert if r["m"] == m])
    if not pts:
        continue
    # promedio por h
    agg = {}
    for h, F in pts:
        agg.setdefault(h, []).append(F)
    hs = sorted(agg)
    Fs = [sum(agg[h]) / len(agg[h]) for h in hs]
    ax1.plot(hs, Fs, "o", color=col, ms=4.5, label=f"$m={m}$")
    hh = [x / 400 for x in range(4, 165)]
    ax1.plot(hh, [1.27 * pred(m, x) for x in hh], "-", color=col, lw=1.1, alpha=0.75)
    # cruce teorico de las dos ramas: m^{2/3} = sqrt(m/h)  <=>  h = m^{-1/3}
    ax1.axvline(m ** (-1 / 3), color=col, ls=":", lw=0.9, alpha=0.55)
ax1.set_xlabel(r"heterogeneity $h$")
ax1.set_ylabel(r"$F$ (exact, certified)")
ax1.set_title(r"measured $F$ vs $1.27\cdot\min(m^{2/3},\sqrt{m/h})$", fontsize=10)
ax1.legend(fontsize=8, frameon=False)
ax1.grid(alpha=0.25)

# ---- panel 2: el cociente F/prediccion contra h — deberia ser PLANO
ratios = {}
for r in cert:
    ratios.setdefault(r["h"], []).append(r["F"] / pred(r["m"], r["h"]))
hs = sorted(ratios)
med = [sorted(ratios[h])[len(ratios[h]) // 2] for h in hs]
lo_ = [min(ratios[h]) for h in hs]
hi_ = [max(ratios[h]) for h in hs]
for r in cert:
    ax2.plot(r["h"], r["F"] / pred(r["m"], r["h"]), "o", ms=3.2, alpha=0.35,
             color="#333333")
ax2.fill_between(hs, lo_, hi_, color="#1f77b4", alpha=0.15, label="range")
ax2.plot(hs, med, "-o", color="#1f77b4", lw=1.4, ms=4, label="median")
glob = sum(r["F"] / pred(r["m"], r["h"]) for r in cert) / len(cert)
ax2.axhline(glob, color="#d62728", lw=1.2, ls="--",
            label=fr"mean ${glob:.2f}$")
ax2.set_xlabel(r"heterogeneity $h$")
ax2.set_ylabel(r"$F\,/\,\min(m^{2/3},\sqrt{m/h})$")
ax2.set_title(f"ratio stays flat across the crossover ({len(cert)} points)",
              fontsize=9.5)
ax2.set_ylim(0.9, 1.9)
ax2.legend(fontsize=8, frameon=False)
ax2.grid(alpha=0.25)

plt.tight_layout()
out = os.path.join(os.path.dirname(RUTA) or ".", "figura_transicion.pdf")
plt.savefig(out)
print("figura:", out)

# ---- tabla LaTeX: F/pred medio por (m, h), solo certificados
hs_tab = [0.0, 0.05, 0.12, 0.20, 0.30, 0.40]
ms_tab = sorted({r["m"] for r in cert})
print("\n% tabla LaTeX")
print(r"\begin{tabular}{r" + "c" * len(hs_tab) + "}")
print(r"\hline")
print(r"$m$ & " + " & ".join(f"$h={h}$" for h in hs_tab) + r"\\ \hline")
for m in ms_tab:
    fila = [f"${m}$"]
    for h in hs_tab:
        v = [r["F_sobre_pred"] for r in cert
             if r["m"] == m and abs(r["h"] - h) < 1e-9]
        fila.append(f"${sum(v) / len(v):.2f}$" if v else "--")
    print(" & ".join(fila) + r"\\")
print(r"\hline")
print(r"\end{tabular}")
rr = [r["F_sobre_pred"] for r in cert]
print(f"\n% global: n={len(rr)}  media={sum(rr) / len(rr):.3f}  "
      f"min={min(rr):.2f}  max={max(rr):.2f}")
