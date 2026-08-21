"""Figuras del paper A (retencion), al estandar de figuras_manuscrito.py (RAM):
paleta, anotaciones con flechas, grilla suave, spines off. Datos REALES de los JSONs.
Ejecutar desde codigo/.  Salida: paper/retencion/fig_retention.pdf, fig_band.pdf"""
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
ms = [20, 24, 28, 32, 36]
por_semilla, minimos = {}, []
for m in ms:
    vals = [json.load(open(f"resultados_funsearch/adversarial_halving_m{m}.json"))
            ["mejor_retencion_halving"]]
    for s in (7, 19):
        vals.append(json.load(
            open(f"resultados_funsearch/adversarial_halving_m{m}_s{s}.json"))
            ["mejor_retencion_halving"])
    por_semilla[m] = vals
    minimos.append(min(vals))

fig, ax = plt.subplots(figsize=(5.6, 4.6))
rng = np.random.default_rng(3)
for m in ms:
    jit = rng.uniform(-0.25, 0.25, len(por_semilla[m]))
    ax.plot(m + jit, por_semilla[m], "o", ms=4, color=GRIS, alpha=0.75, zorder=2)
ax.plot(ms, minimos, "s-", color=AZUL, ms=6, lw=1.8, zorder=4,
        label="best certified retention (min over 3 seeds)")

ax.axhline(0.5, color=ROJO, lw=1.6, ls="--", zorder=1)
ax.text(19.6, 0.512, r"threshold $\frac{1}{2}$ (Problem P)", color=ROJO,
        ha="left", fontsize=8.5)
ax.axhline(2 ** -0.5, color=VERDE, ls=":", lw=1.4)
ax.text(35.9, 0.688, r"$2^{-1/2}\!\approx 0.707$ (band mechanism)",
        color=VERDE, fontsize=8, ha="right")
ax.axhline(0.75, color=NARANJA, ls=":", lw=1.4)
ax.text(19.6, 0.757, r"$\frac{3}{4}$ (deletion mechanism)", color=NARANJA, fontsize=8)
ax.axhline(2 ** (-1 + 3 / 4), color=GRIS, ls="-.", lw=1.2)
ax.text(35.9, 0.848, r"conditional ceiling $2^{-1/4}$  ($\gamma=\frac{2}{3}$)",
        color=GRIS, ha="right", fontsize=8)

ax.annotate("all 3 seeds land on\n$14/20 = 0.700$ exactly",
            xy=(20, 0.697), xytext=(20.3, 0.585), fontsize=7.5, color=AZUL,
            arrowprops=dict(arrowstyle="->", color=AZUL, lw=0.8))
ax.annotate("certified minimum\n$20/28 = 0.714$",
            xy=(28.15, 0.711), xytext=(29.9, 0.648), fontsize=7.5, color=AZUL,
            arrowprops=dict(arrowstyle="->", color=AZUL, lw=0.8))
ax.annotate("plateau at the deletion\nconstant $\\frac{3}{4}$",
            xy=(34, 0.752), xytext=(29.4, 0.800), fontsize=7.5, color=NARANJA,
            arrowprops=dict(arrowstyle="->", color=NARANJA, lw=0.8))
ax.text(19.6, 0.757, "", fontsize=1)  # (etiqueta 3/4 ya en x izquierdo)

ax.plot([], [], "o", ms=4, color=GRIS, alpha=0.75,
        label="individual seeds (upper bounds on the minimum)")
ax.set_xlabel(r"order $m$")
ax.set_ylabel("one-halving retention")
ax.set_xticks(ms)
ax.set_ylim(0.46, 0.92)
ax.legend(fontsize=7.5, loc="upper left", framealpha=0.95)
fig.tight_layout()
fig.savefig("../paper/retencion/fig_retention.pdf", bbox_inches="tight")
print("fig_retention.pdf OK  minimos:", minimos)

# ── Fig 2: banda por tipo (pendiente 2) vs azar (pendiente 1), m = 1024 ──────
hosts = ["AKS kernel", "12-type ladder"]
theta_banda = [0.484, 0.495]
theta_azar = [0.704, 0.725]
beta = 0.71

fig2, ax2 = plt.subplots(figsize=(4.4, 3.4))
x = np.array([0, 1])
ax2.plot(x, theta_azar, "o", ms=8, color=GRIS,
         label=r"uniformly random, $|S| = \beta m$")
ax2.plot(x, theta_banda, "s", ms=8, color=AZUL, label="type band (Theorem 4.1)")

ax2.axhline(beta, color=GRIS, ls="--", lw=1.4)
ax2.text(1.42, beta + 0.010, r"$\beta = 0.71$", fontsize=8.5, color=GRIS)
ax2.text(1.42, beta - 0.022, "slope 1", fontsize=8, color=GRIS, style="italic")
ax2.axhline(beta ** 2, color=AZUL, ls="--", lw=1.4)
ax2.text(1.42, beta ** 2 + 0.010, r"$\beta^{2} = 0.504$", fontsize=8.5, color=AZUL)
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
