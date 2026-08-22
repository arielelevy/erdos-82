"""Las dos figuras que faltaban: el cap contra C, y la cota inferior contra su propio techo.

fig_cap.pdf     §7. Las DOS consecuencias del cap de primer momento h(C) = 2^{-2/C}, contra
                el umbral de escape kappa* y contra lo que la cadena de 2o momento pide.
                Es la afirmacion central del paper y hoy vive solo en prosa + una tabla.
fig_bound.pdf   el remate. 77 anos de progreso en la constante, contra el TECHO 2 de toda
                la ruta via hom (Erdos 1947) y contra el blanco, que es infinito.

Determinista, sin RNG. Genera PDF vectorial.
"""

import math

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

plt.rcParams.update({
    "font.family": "serif",
    "font.size": 9,
    "axes.linewidth": 0.6,
    "xtick.direction": "in",
    "ytick.direction": "in",
})

KAPPA = 0.2372
C0 = -2 * math.log(2) / math.log(KAPPA + 0.5)

# ------------------------------------------------------------------ fig_cap
fig, ax = plt.subplots(figsize=(4.6, 3.0))
Cs = [2.0 + 0.01 * i for i in range(1, 1001)]
dens = [2 ** (1 - 2 / C) - 1 for C in Cs]        # |1-2q| que la clase ADMITE
kap = [2 ** (-2 / C) - 0.5 for C in Cs]          # kappa que la clase ADMITE

ax.plot(Cs, dens, color="k", lw=1.4, label=r"density freedom $|1-2q|\leq 2^{1-2/C}-1$")
ax.plot(Cs, kap, color="k", lw=1.4, ls="--", label=r"modularity $\kappa\leq 2^{-2/C}-\frac{1}{2}$")
ax.axhline(KAPPA, color="0.45", lw=0.9, ls=":")
ax.axvline(C0, color="0.45", lw=0.9, ls=":")
ax.plot([C0], [KAPPA], "o", color="k", ms=3.5)

ax.annotate(r"$\kappa^\ast=0.237$", xy=(11.6, KAPPA), xytext=(11.6, KAPPA - 0.075),
            ha="right", color="0.3", fontsize=8)
ax.annotate(r"$C_0=4.546$", xy=(C0, 0.02), xytext=(C0 + 0.25, 0.02),
            color="0.3", fontsize=8)
ax.annotate("what the second-moment\nchain requires: $\\to 0$",
            xy=(9.0, 0.012), xytext=(6.4, 0.30), fontsize=8, color="0.3",
            arrowprops=dict(arrowstyle="->", lw=0.7, color="0.5"))
ax.plot(Cs, [0.0] * len(Cs), color="0.7", lw=1.0)

ax.set_xlim(2, 12)
ax.set_ylim(-0.02, 1.0)
ax.set_xlabel(r"$C$  (the Ramsey hypothesis is $\hom\leq C\log_2 m$)")
ax.set_ylabel("admissible value")
ax.legend(frameon=False, fontsize=8, loc="upper left")
fig.tight_layout()
fig.savefig("fig_cap.pdf")
print("fig_cap.pdf   C0 =", round(C0, 3))

# ---------------------------------------------------------------- fig_bound
fig, ax = plt.subplots(figsize=(4.6, 3.0))
hitos = [
    (1947, 4.0, "Erdős–Szekeres"),
    (2023, 3.992, "CGMS"),
    (2024, 3.8, "GNNW"),
]
xs = [h[0] for h in hitos]
ys = [1 / math.log2(h[1]) for h in hitos]

ax.step(xs + [2030], ys + [ys[-1]], where="post", color="k", lw=1.4)
ax.plot(xs, ys, "o", color="k", ms=4)
for (yr, B, nom), y in zip(hitos, ys):
    ax.annotate(f"{nom}\n{y:.4f}", xy=(yr, y), xytext=(yr + 1.5, y - 0.10),
                fontsize=8, color="0.25")

ax.axhline(2.0, color="k", lw=1.0, ls="--")
ax.annotate("ceiling of every bound of this kind:  hom $\\leq 2\\log_2 n$  (Erdos 1947)",
            xy=(1950, 2.0), xytext=(1950, 2.08), fontsize=8, color="0.25")
ax.annotate("the conjecture asks for  $\\infty$", xy=(1950, 2.55), fontsize=8.5, color="k")
ax.annotate("", xy=(1990, 2.95), xytext=(1990, 2.25),
            arrowprops=dict(arrowstyle="->", lw=1.0, color="k"))

ax.set_xlim(1940, 2032)
ax.set_ylim(0, 3.05)
ax.set_xlabel("year")
ax.set_ylabel(r"proved constant $c$ in $f(n)\geq c\log_2 n$")
fig.tight_layout()
fig.savefig("fig_bound.pdf")
print("fig_bound.pdf  constantes:", [round(y, 4) for y in ys])
