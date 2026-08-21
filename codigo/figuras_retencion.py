"""Figuras del paper A (retencion) desde los JSONs commiteados. Estilo academico sobrio,
apto B/N. Salida: paper/retencion/fig_retention.pdf y fig_band.pdf"""
import json

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

plt.rcParams.update({
    "font.family": "serif", "font.size": 9.5, "axes.linewidth": 0.6,
    "xtick.direction": "in", "ytick.direction": "in", "legend.frameon": False,
})

# ── Fig 1: la serie de retencion adversarial ─────────────────────────────────
ms = [20, 24, 28, 32, 36]
por_semilla = {}
minimos = []
for m in ms:
    vals = [json.load(open(f"resultados_funsearch/adversarial_halving_m{m}.json"))
            ["mejor_retencion_halving"]]
    for s in (7, 19):
        vals.append(json.load(
            open(f"resultados_funsearch/adversarial_halving_m{m}_s{s}.json"))
            ["mejor_retencion_halving"])
    por_semilla[m] = vals
    minimos.append(min(vals))

fig, ax = plt.subplots(figsize=(4.6, 3.0))
for m in ms:
    ax.plot([m] * len(por_semilla[m]), por_semilla[m], "o", ms=3.5,
            color="0.65", zorder=2)
ax.plot(ms, minimos, "s-", color="black", ms=4.5, lw=1.1, zorder=3,
        label="best certified retention (min over seeds)")
ax.axhline(0.5, color="black", ls="--", lw=0.9)
ax.text(35.8, 0.508, r"threshold $\frac{1}{2}$ (Problem P)", ha="right", fontsize=8.5)
ax.axhline(2 ** -0.5, color="0.35", ls=":", lw=0.9)
ax.text(35.8, 2 ** -0.5 - 0.013, r"$2^{-1/2}$ (band mechanism)", ha="right",
        fontsize=8.5, color="0.25")
ax.axhline(0.75, color="0.35", ls=":", lw=0.9)
ax.text(19.9, 0.755, r"$\frac{3}{4}$ (deletion mechanism)", ha="left", fontsize=8.5,
        color="0.25")
ax.axhline(2 ** (-1 + 1 / (2 * (2 / 3))), color="0.5", ls="-.", lw=0.9)
ax.text(35.8, 0.846, r"conditional ceiling $2^{-1/4}$ ($\gamma=\frac{2}{3}$)",
        ha="right", fontsize=8.5, color="0.35")
ax.set_xlabel(r"order $m$")
ax.set_ylabel("one-halving retention")
ax.set_xticks(ms)
ax.set_ylim(0.45, 0.90)
ax.plot([], [], "o", ms=3.5, color="0.65", label="individual seeds (upper bounds)")
ax.legend(loc="lower right", fontsize=8)
fig.tight_layout()
fig.savefig("../paper/retencion/fig_retention.pdf")
print("fig_retention.pdf OK  minimos:", minimos)

# ── Fig 2: banda (pendiente 2) vs azar (pendiente 1), datos medidos m = 1024 ──
hosts = ["AKS kernel", "12-type ladder"]
theta_banda = [0.484, 0.495]     # seleccion_cuadratica_2026-08-20.md §1 (aks, dm12)
theta_azar = [0.704, 0.725]
beta = 0.71

fig2, ax2 = plt.subplots(figsize=(3.4, 3.0))
x = [0, 1]
ax2.plot(x, theta_azar, "o", ms=6, color="0.6", label=r"random subset, $|S|=\beta m$")
ax2.plot(x, theta_banda, "s", ms=6, color="black", label="type band (Theorem 4.1)")
ax2.axhline(beta, color="0.6", ls="--", lw=0.9)
ax2.text(1.02, beta + 0.008, r"$\beta$ (slope 1)", fontsize=8.5, color="0.4")
ax2.axhline(beta ** 2, color="black", ls="--", lw=0.9)
ax2.text(1.02, beta ** 2 + 0.008, r"$\beta^2$ (slope 2)", fontsize=8.5)
ax2.set_xticks(x)
ax2.set_xticklabels(hosts)
ax2.set_xlim(-0.5, 1.75)
ax2.set_ylim(0.40, 0.80)
ax2.set_ylabel(r"measured contraction $\theta = \mathrm{spr}(G[S])/\mathrm{spr}(G)$")
ax2.legend(loc="upper left", fontsize=8)
fig2.tight_layout()
fig2.savefig("../paper/retencion/fig_band.pdf")
print("fig_band.pdf OK")
