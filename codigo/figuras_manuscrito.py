"""Figuras del manuscrito (Erdos #82). Datos REALES de paper/validaciones/.
Salida: paper/figuras/*.svg (vectorial, para LaTeX) + un panel resumen .png.
Ejecutar desde la raiz del repo.  python3.13 codigo/figuras_manuscrito.py
"""
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.ticker import NullFormatter, NullLocator

OUT = "paper/figuras"
os.makedirs(OUT, exist_ok=True)
plt.rcParams.update({
    "font.size": 9, "axes.grid": True, "grid.alpha": 0.25,
    "axes.spines.top": False, "axes.spines.right": False, "figure.dpi": 130,
})
AZUL, ROJO, VERDE, GRIS = "#1f4e8c", "#c0392b", "#1e8449", "#7f8c8d"


def guardar(fig, nombre):
    for ext in ("svg", "png"):
        fig.savefig(f"{OUT}/{nombre}.{ext}", bbox_inches="tight")
    plt.close(fig)
    print(f"  {OUT}/{nombre}.svg")


# ---------------------------------------------------------------- fig 1: la vara
def fig_vara(ax):
    k = np.array([3, 4, 5, 6, 7])
    gnp    = np.array([1.625, 1.700, 1.811, 1.655, 1.869])
    spread = np.array([1.651, 1.724, 1.827, 1.680, 1.880])
    # twin: del log crudo, k=3..6 (la nota los tenia corridos una columna)
    k_tw   = np.array([3, 4, 5, 6])
    twin   = np.array([1.8575, 1.9554, 1.9054, 1.9351])
    hi_gnp = np.array([1.655, 1.730, 1.829, 1.695, 1.885])
    hi_spr = np.array([1.679, 1.761, 1.850, 1.713, 1.895])
    VARA = 1.94739

    ax.axhline(VARA, color=ROJO, lw=1.6, ls="--", zorder=1)
    ax.text(6.95, VARA + 0.012, "vara  1,947", color=ROJO, ha="right", fontsize=8.5)
    ax.fill_between(k, gnp, hi_gnp, color=AZUL, alpha=0.13, lw=0)
    ax.fill_between(k, spread, hi_spr, color=VERDE, alpha=0.13, lw=0)
    ax.plot(k, gnp, "o-", color=AZUL, ms=4, lw=1.4, label="gnp (sano)")
    ax.plot(k, spread, "s-", color=VERDE, ms=4, lw=1.4, label="spread (sano)")
    ax.plot(k_tw, twin, "^-", color=ROJO, ms=5, lw=1.4, label="twin (control)")
    ax.annotate("el control SUPERA\nla vara en k = 4,5,6",
                xy=(4, 1.9554), xytext=(4.15, 1.60), fontsize=7.5, color=ROJO,
                arrowprops=dict(arrowstyle="->", color=ROJO, lw=0.8))
    ax.annotate("margen certificado\n2,8 % (cota S2)", xy=(7, 1.895), xytext=(5.5, 1.99),
                fontsize=7.5, color=GRIS,
                arrowprops=dict(arrowstyle="->", color=GRIS, lw=0.8))
    ax.set_xlabel("k"); ax.set_ylabel(r"$\Sigma^{1/k}$")
    ax.set_title("(a) La vara: el único Medido que carga peso", fontsize=9.5, loc="left")
    ax.set_xticks(k); ax.set_ylim(1.55, 2.03)
    ax.legend(fontsize=7.5, loc="lower right", framealpha=0.9)


# ---------------------------------------------------------------- fig 2: spike de B_spec
def fig_spike(ax):
    m = np.array([256, 512, 1024, 2048])
    b050 = np.array([3.899, 3.961, 3.913, 3.974])
    b054 = np.array([4.334, 6.028, 10.006, 17.868])
    b057 = np.array([6.761, 11.644, 21.836, 41.983])

    ax.loglog(m, b050, "o-", color=AZUL, ms=4, lw=1.4, label=r"$\bar q = 0{,}500$")
    ax.loglog(m, b054, "s-", color="#e67e22", ms=4, lw=1.4, label=r"$\bar q = 0{,}544$")
    ax.loglog(m, b057, "^-", color=ROJO, ms=4, lw=1.4, label=r"$\bar q = 0{,}570$")
    ax.loglog(m, (2*0.570-1)**2 * m, ":", color=GRIS, lw=1.5,
              label=r"predicción $(2\bar q-1)^2 m$")
    ax.plot([512], [3.980], "*", color=VERDE, ms=13, zorder=5)
    ax.annotate("re-centrada:\nvuelve a O(1)", xy=(512, 3.98), xytext=(560, 1.9),
                fontsize=7.5, color=VERDE,
                arrowprops=dict(arrowstyle="->", color=VERDE, lw=0.8))
    ax.set_xlabel("m"); ax.set_ylabel(r"$B_{\rm spec} = \lambda_{\max}^2/m$")
    ax.set_title("(b) Por qué (H2) va sobre la matriz re-centrada", fontsize=9.5, loc="left")
    ax.legend(fontsize=7.2, loc="upper left", framealpha=0.95)
    ax.set_ylim(1.5, 90)
    ax.set_xticks([256, 512, 1024, 2048])
    ax.set_xticklabels(["256", "512", "1024", "2048"])
    ax.xaxis.set_minor_locator(NullLocator()); ax.xaxis.set_minor_formatter(NullFormatter())


# ---------------------------------------------------------------- fig 3: piso CLT
def fig_piso_clt(ax):
    s = np.arange(2, 9)
    m1024 = np.array([2.10, 2.07, 2.12, 2.16, 2.27, 2.19, 2.01]) * 1e-2
    m8192 = np.array([0.62, 0.73, 0.74, 0.68, 0.78, 0.79, 0.81]) * 1e-2

    ax.semilogy(s, m1024, "o-", color=AZUL, ms=4, lw=1.4, label="m = 1024 (medido)")
    ax.semilogy(s, m8192, "s-", color=VERDE, ms=4, lw=1.4, label="m = 8192 (medido)")
    ax.axhline(3.13e-2, color=AZUL, ls=":", lw=1.2)
    ax.axhline(1.10e-2, color=VERDE, ls=":", lw=1.2)
    ax.text(8.05, 3.13e-2, r"piso $m^{-1/2}$", color=AZUL, fontsize=7.5, va="center")
    beta = 0.30
    ax.semilogy(s, 2.1e-2 * (beta ** ((s - 2) / 2)), "--", color=ROJO, lw=1.5,
                label=r"lo que la cota suponía: $\beta^{s/2}$")
    ax.set_xlabel("orden s"); ax.set_ylabel(r"mediana $|\beta_T|$")
    ax.set_title("(c) El piso CLT: plano en el orden, no geométrico", fontsize=9.5, loc="left")
    ax.legend(fontsize=7.2, loc="lower left", framealpha=0.9)


# ---------------------------------------------------------------- fig 4: objeto vs cota
def fig_objeto_cota(ax):
    x = np.array([0, 1])
    cota = np.array([1.0, 7.95])       # crece 7,4-8,5x de k=4 a k=5
    obj = np.array([1.0, 1/9.0])       # decrece 6-12x

    ax.plot(x, cota, "o-", color=ROJO, ms=6, lw=2, label="la COTA expandida")
    ax.plot(x, obj, "o-", color=AZUL, ms=6, lw=2, label="el OBJETO real")
    ax.fill_between(x, obj, cota, color=GRIS, alpha=0.10, lw=0)
    ax.set_yscale("log")
    ax.set_xticks(x); ax.set_xticklabels(["k = 4", "k = 5"])
    ax.set_ylabel("valor relativo (k=4 ≡ 1)")
    ax.set_title("(d) El principio de no expandir", fontsize=9.5, loc="left")
    ax.text(0.5, 3.2, "×8 hacia ARRIBA", color=ROJO, ha="center", fontsize=8)
    ax.text(0.5, 0.30, "×6–12 hacia ABAJO", color=AZUL, ha="center", fontsize=8)
    ax.annotate("la cota crece mientras\nel objeto decrece", xy=(0.5, 0.75),
                ha="center", fontsize=7.5, color=GRIS)
    ax.legend(fontsize=7.5, loc="upper left", framealpha=0.95)
    ax.set_ylim(0.06, 30)


# ---------------------------------------------------------------- fig 5: piso diagonal
def fig_piso_diag(ax):
    ell = np.array([6, 8, 10])
    total = np.array([2.9026e-2, 1.2015e-1, 4.9522e-1])
    diag = np.array([3.1342e-2, 1.2549e-1, 5.0245e-1])
    w = 0.34
    ax.bar(ell - w/2, total, w, color=AZUL, label=r"$Q$ total (medido)")
    ax.bar(ell + w/2, diag, w, color=ROJO, alpha=0.85,
           label=r"$Q_{\rm diag}$ predicho = medido")
    for e, t, d in zip(ell, total, diag):
        ax.text(e, max(t, d)*1.06, f"{d/t*100:.0f} %", ha="center", fontsize=7.5, color=GRIS)
    ax.set_xlabel(r"$\ell$"); ax.set_ylabel("valor")
    ax.set_xticks(ell)
    ax.set_title(r"(e) El piso diagonal es el 100 % de $Q$", fontsize=9.5, loc="left")
    ax.legend(fontsize=7.5, loc="upper left", framealpha=0.9)


# ---------------------------------------------------------------- fig 6: (H2) por escala
def fig_h2_escala(ax):
    m = np.array([2048, 1091, 613, 374, 254])
    crudo = np.array([10.76, 6.24, 4.39, 3.96, 3.81])
    rank = np.array([1, 1, 8, 12, 14])
    tope = m ** 0.20

    ax.semilogx(m, crudo, "o-", color=ROJO, ms=5, lw=1.5, label=r"$B_{\rm spec}$ crudo")
    ax.semilogx(m, tope, "--", color=GRIS, lw=1.4, label=r"tope $m^{b_0}$, $b_0=0{,}20$")
    ax.invert_xaxis()
    ax.set_xlabel("m del inducido  (encogiendo →)")
    ax.set_ylabel(r"$B_{\rm spec}$")
    ax.set_title("(f) (H2) no es hereditaria: infla al encoger", fontsize=9.5, loc="left")
    ax.legend(fontsize=7.5, loc="upper right", framealpha=0.95)
    ax2 = ax.twinx()
    ax2.semilogx(m, rank, "s:", color=VERDE, ms=4, lw=1.2)
    ax2.set_ylabel("rank removido por el corte", color=VERDE, fontsize=8)
    ax2.tick_params(axis="y", labelcolor=VERDE)
    ax2.grid(False); ax2.set_ylim(0, 20)
    for a in (ax, ax2):
        a.set_xticks([2048, 1024, 512, 256])
        a.xaxis.set_minor_locator(NullLocator()); a.xaxis.set_minor_formatter(NullFormatter())
    ax.set_xticklabels(["2048", "1024", "512", "256"])
    ax2.text(620, 4.5, r"lo removido es chico ($O(\log^3 m)$)",
             color=VERDE, fontsize=7.2, ha="center")


PANELES = [
    ("vara", fig_vara), ("spike_bspec", fig_spike), ("piso_clt", fig_piso_clt),
    ("no_expandir", fig_objeto_cota), ("piso_diagonal", fig_piso_diag),
    ("h2_escala", fig_h2_escala),
]

if __name__ == "__main__":
    print("figuras individuales (svg para LaTeX + png):")
    for nombre, f in PANELES:
        fig, ax = plt.subplots(figsize=(4.4, 3.2))
        f(ax)
        guardar(fig, nombre)

    fig, axes = plt.subplots(2, 3, figsize=(13.6, 7.2))
    for (nombre, f), ax in zip(PANELES, axes.ravel()):
        f(ax)
    fig.suptitle("Erdős #82 — la evidencia numérica del manuscrito, en un panel",
                 fontsize=12, y=0.99)
    fig.tight_layout(rect=[0, 0, 1, 0.97])
    guardar(fig, "panel_resumen")
    print("listo")
