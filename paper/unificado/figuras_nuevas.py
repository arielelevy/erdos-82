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

KAPPA = math.sqrt(0.9) / 4          # = 0,2371708...  (no hardcodear el redondeo)
C0 = -2 * math.log(2) / math.log(KAPPA + 0.5)

# ------------------------------------------------------------------ fig_cap
fig, ax = plt.subplots(figsize=(4.6, 3.0))
Cs = [2.0 + 0.01 * i for i in range(1, 1001)]
dens = [2 ** (1 - 2 / C) - 1 for C in Cs]        # |1-2q| que la clase ADMITE
kap = [2 ** (-2 / C) - 0.5 for C in Cs]          # kappa que la clase ADMITE

ax.plot(Cs, dens, color="k", lw=1.4, label=r"density attained: $|1-2q| = 2^{1-2/C}-1$")
ax.plot(Cs, kap, color="k", lw=1.4, ls="--",
        label=r"modularity attained: $\kappa = 2^{-2/C}-\frac{1}{2}$")
ax.axhline(KAPPA, color="0.45", lw=0.9, ls=":")
ax.axvline(C0, color="0.45", lw=0.9, ls=":")
ax.plot([C0], [KAPPA], "o", color="k", ms=3.5)

ax.annotate(r"$\kappa^\ast=0.237$", xy=(11.85, KAPPA - 0.055),
            ha="right", color="0.3", fontsize=8)
ax.annotate(r"$C_0=4.546$", xy=(C0, 0.0), xytext=(C0 + 0.15, 0.055),
            color="0.3", fontsize=8)
ax.annotate("what the second-moment\nchain needs: $\\to 0$",
            xy=(9.7, 0.006), xytext=(6.5, 0.055), fontsize=8, color="0.3",
            ha="left", va="bottom",
            arrowprops=dict(arrowstyle="->", lw=0.7, color="0.55"))
ax.plot(Cs, [0.0] * len(Cs), color="0.7", lw=1.0)

ax.set_xlim(2, 12)
ax.set_ylim(-0.03, 1.0)
ax.set_xlabel(r"$C$  (the Ramsey hypothesis is $\hom\leq C\log_2 m$)")
ax.set_ylabel("admissible value")
ax.legend(frameon=False, fontsize=8, loc="upper left")

fig.savefig("fig_cap.pdf", bbox_inches="tight")
print("fig_cap.pdf   C0 =", round(C0, 3))

# ---------------------------------------------------------------- fig_bound
fig, ax = plt.subplots(figsize=(4.6, 3.0))
hitos = [
    (1935, 4.0, "Erdős–Szekeres"),
    (2023, 3.992, "CGMS"),
    (2024, 3.8, "GNNW"),
]
xs = [h[0] for h in hitos]
ys = [1 / math.log2(h[1]) for h in hitos]

ax.step(xs + [2031], ys + [ys[-1]], where="post", color="k", lw=1.5)
ax.plot(xs, ys, "o", color="k", ms=4)

ax.axhline(2.0, color="k", lw=1.1, ls="--")
ax.annotate("ceiling of every bound of this kind:", xy=(1945, 2.09), fontsize=8,
            color="0.2")
ax.annotate(r"$\hom \leq 2\log_2 n$   (Erdős 1947)", xy=(1945, 1.86), fontsize=8,
            color="0.2")
ax.annotate("the conjecture asks for  $\\infty$", xy=(1945, 2.72), fontsize=9, color="k")
ax.annotate("", xy=(2020, 3.00), xytext=(2020, 2.15),
            arrowprops=dict(arrowstyle="->", lw=1.1, color="k"))

ax.annotate("every proved bound lives here:\n"
            r"$0.5000$ (1935) $\to$ $0.5007$ (CGMS) $\to$ $0.5192$ (GNNW)"
            "\n89 years, $+0.019$",
            xy=(2000, 0.53), xytext=(1933, 1.00), fontsize=8, color="0.2",
            arrowprops=dict(arrowstyle="->", lw=0.7, color="0.55",
                            connectionstyle="arc3,rad=-0.15"))

ax.set_xlim(1928, 2033)
ax.set_ylim(0, 3.05)
ax.set_xlabel("year")
ax.set_ylabel(r"proved constant $c$ in $f(n)\geq c\log_2 n$")
fig.savefig("fig_bound.pdf", bbox_inches="tight")
print("ok")
print("fig_bound.pdf  constantes:", [round(y, 4) for y in ys])
