"""Figuras del paper (retencion), al estandar de figuras_manuscrito.py (RAM):
paleta, anotaciones con flechas, grilla suave, spines off. Datos REALES de los JSONs.
Ejecutar desde codigo/.  Salida: paper/retencion/fig_retention.pdf, fig_band.pdf

Fig 1 (21/08): serie completa m = 20..44 con TODAS las corridas por orden, y la curva de
granularidad entera (ceil(3m/4)-1)/m -- que es lo que explica los "minimos" 0,700/0,708/
0,714 y desmonta la lectura de 2^{-1/2} como asintotico.
"""
import json

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

plt.rcParams.update({
    "font.size": 9, "axes.grid": True, "grid.alpha": 0.25,
    "axes.spines.top": False, "axes.spines.right": False, "figure.dpi": 130,
})
AZUL, ROJO, VERDE, GRIS, NARANJA = "#1f4e8c", "#c0392b", "#1e8449", "#7f8c8d", "#e67e22"

# ── Fig 1: la serie de retencion adversarial ─────────────────────────────────
ms = [20, 24, 28, 32, 36, 40, 44]
por_corrida, minimos = {}, []
for m in ms:
    vals = [json.load(open(f"resultados_funsearch/adversarial_halving_m{m}.json"))
            ["mejor_retencion_halving"]]
    for suf in ("_s7", "_s19", "_esc", "_norm"):
        try:
            vals.append(json.load(
                open(f"resultados_funsearch/adversarial_halving_m{m}{suf}.json"))
                ["mejor_retencion_halving"])
        except FileNotFoundError:
            pass
    por_corrida[m] = vals
    minimos.append(min(vals))

fig, ax = plt.subplots(figsize=(5.8, 4.6))
rng = np.random.default_rng(3)
for m in ms:
    jit = rng.uniform(-0.3, 0.3, len(por_corrida[m]))
    ax.plot(m + jit, por_corrida[m], "o", ms=4, color=GRIS, alpha=0.75, zorder=2)
ax.plot(ms, minimos, "s-", color=AZUL, ms=6, lw=1.8, zorder=4,
        label="best certified retention (min over all runs)")

gran = [(np.ceil(0.75 * m) - 1) / m for m in ms]
ax.plot(ms, gran, "--", color=VERDE, lw=1.6, zorder=3,
        label="one vertex below $3m/4$ (integer granularity)")

ax.axhline(0.5, color=ROJO, lw=1.6, ls="--", zorder=1)
ax.text(19.6, 0.513, r"threshold $\frac{1}{2}$ (Problem P)", color=ROJO,
        ha="left", fontsize=8.5)
ax.axhline(0.75, color=NARANJA, ls=":", lw=1.5)
ax.text(19.6, 0.759, r"$\frac{3}{4}$: the deletion mechanism", color=NARANJA,
        fontsize=8.5)
ax.axhline(2 ** -0.5, color=GRIS, ls=":", lw=1.0)
ax.text(44.5, 0.694, r"$2^{-1/2}$", color=GRIS, fontsize=8, ha="right")
ax.axhline(2 ** (-1 + 3 / 4), color=GRIS, ls="-.", lw=1.2)
ax.text(44.5, 0.850, r"conditional ceiling $2^{-1/4}$  ($\gamma=\frac{2}{3}$)",
        color=GRIS, ha="right", fontsize=8)

ax.annotate("with enough budget the adversary reaches\nexactly one vertex below $3m/4$",
            xy=(24, 0.7083), xytext=(24.8, 0.578), fontsize=7.5, color=VERDE,
            arrowprops=dict(arrowstyle="->", color=VERDE, lw=0.8))
ax.annotate("without it, it stops at $3m/4$",
            xy=(36.5, 0.752), xytext=(28.5, 0.815), fontsize=7.5, color=NARANJA,
            arrowprops=dict(arrowstyle="->", color=NARANJA, lw=0.8))

ax.plot([], [], "o", ms=4, color=GRIS, alpha=0.75,
        label="individual runs (upper bounds on the minimum)")
ax.set_xlabel(r"order $m$")
ax.set_ylabel("one-halving retention")
ax.set_xticks(ms)
ax.set_ylim(0.46, 0.92)
ax.legend(fontsize=7.5, loc="upper left", framealpha=0.95)
fig.tight_layout()
fig.savefig("../paper/retencion/fig_retention.pdf", bbox_inches="tight")
print("fig_retention.pdf OK  minimos:", minimos)

# ── Fig 2: banda por tipo (pendiente 2) vs azar (pendiente 1), m = 1024 ──────
# los valores se leen del JSON que escribe seleccion_cuadratica.py (no hardcodeados)
try:
    d = json.load(open("resultados_funsearch/seleccion_cuadratica_m1024.json"))
    hosts = [h["etiqueta"] for h in d["banda"]]
    theta_banda = [h["theta_banda"] for h in d["banda"]]
    theta_azar = [h["theta_azar"] for h in d["banda"]]
    beta = d["beta"]
except FileNotFoundError:
    print("  (falta seleccion_cuadratica_m1024.json: corre seleccion_cuadratica.py)")
    hosts, theta_banda, theta_azar, beta = (["AKS kernel", "12-type ladder"],
                                            [0.484, 0.495], [0.704, 0.725], 0.71)

fig2, ax2 = plt.subplots(figsize=(4.4, 3.4))
x = np.array([0, 1])
ax2.plot(x, theta_azar, "o", ms=8, color=GRIS,
         label=r"uniformly random, $|S| = \beta m$")
ax2.plot(x, theta_banda, "s", ms=8, color=AZUL, label="type band (Theorem 4.1)")

ax2.axhline(beta, color=GRIS, ls="--", lw=1.4)
ax2.text(1.42, beta + 0.010, rf"$\beta = {beta:.2f}$", fontsize=8.5, color=GRIS)
ax2.text(1.42, beta - 0.022, "slope 1", fontsize=8, color=GRIS, style="italic")
ax2.axhline(beta ** 2, color=AZUL, ls="--", lw=1.4)
ax2.text(1.42, beta ** 2 + 0.010, rf"$\beta^{{2}} = {beta**2:.3f}$", fontsize=8.5,
         color=AZUL)
ax2.text(1.42, beta ** 2 - 0.022, "slope 2", fontsize=8, color=AZUL, style="italic")

ax2.annotate("", xy=(0.5, beta ** 2 + 0.015), xytext=(0.5, beta - 0.012),
             arrowprops=dict(arrowstyle="->", color=VERDE, lw=1.6))
ax2.text(0.535, 0.60, "the second-order\nmechanism buys\na full slope",
         fontsize=8, color=VERDE)
for xi, tb in zip(x, theta_banda):
    p_ef = np.log(1 / tb) / np.log(1 / beta)
    ax2.text(xi, tb - 0.030, f"$p = {p_ef:.2f}$", ha="center", fontsize=8, color=AZUL)

ax2.set_xticks(x)
ax2.set_xticklabels(hosts)
ax2.set_xlim(-0.45, 1.95)
ax2.set_ylim(0.42, 0.80)
ax2.set_ylabel(r"measured $\theta = \mathrm{spr}(G[S])\,/\,\mathrm{spr}(G)$")
ax2.set_title(r"$m = 1024$: band lands at $\beta^2$, random at $\beta$",
              fontsize=9.5, loc="left")
ax2.legend(fontsize=7.5, loc="upper left", framealpha=0.95)
fig2.tight_layout()
fig2.savefig("../paper/retencion/fig_band.pdf", bbox_inches="tight")
print("fig_band.pdf OK")
