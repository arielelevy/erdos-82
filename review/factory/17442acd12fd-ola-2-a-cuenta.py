"""Control chico de 171, 172 y las fe de erratas. Sólo biblioteca estándar y archivos versionados.
No prueba nada asintótico ni reemplaza al Lean: atrapa cuentas mal copiadas y textos perdidos."""
import math
from fractions import Fraction as Q
from pathlib import Path

ENJ = Path(__file__).resolve().parent.parent / "enjambre"


def leer(n):
    return (ENJ / n).read_text(encoding="utf-8")


# 171: un paso de cap_double, exacto. v = R(13H+1)/(13H(1+e)+1) es R/(1+theta e) y satura la contracción.
for H in (1, 2, 7, 100):
    for e in (Q(0), Q(1, 3), Q(5), Q(10**6)):
        R, th = Q(17), Q(13 * H, 13 * H + 1)
        v = R * (13 * H + 1) / (13 * H * (1 + e) + 1)
        assert v == R / (1 + th * e)
        assert (R - v) / (1 + e) == 13 * H * (v - R / (1 + e))

# 171: la cota de xi_inv_le contra la definición de depth y xi de Todo40.
for H in (1, 3, 50):
    for s in (1e-6, 0.1, 0.24):
        for D in (1e-3, 1, 1e4):
            capL = min(1, s / 4096 / (4 * D * math.log(2)))
            depth = 2 * math.ceil((13 * H + 1) * math.log(4 / capL))
            ln_inv_xi = math.log(128) + 2 * depth * math.log(2)
            cota = math.log(2048) + (13 * H + 1) * math.log(16) * math.log(4 * (1 + 16384 * math.log(2) * D / s))
            assert ln_inv_xi <= cota * (1 + 1e-12)

# 172: constante de 65.
assert abs(100 * math.log(2) * math.log(4) * 4 * math.log(2) - 266.4) < 0.1

# 172: Teorema 1 de 68, en logaritmos: g(C) <= y para y >= y0.
for K in (1e-3, 1, 10, 1e4):
    a = 5 ** 1.2 * K ** -0.2
    for ly in (6, 20, 100, 700, 5000):  # ly = ln y
        lC = math.log(a) + ly / 5 - 1.2 * math.log(ly)
        if lC <= 0 or ly < a ** (5 / 6):
            continue
        assert math.log(K) + 5 * lC + 6 * math.log(lC) <= ly + 1e-9

# 172: 69, cota de 2/alpha_q, eventually_poly (enteros) y exponentes del techo.
for q in (2, 3, 5, 61, 1001):
    C = 64 * q ** 3
    alpha = -math.log1p(-1 / (100 * 100 * (C + 1))) / math.log(2)
    assert 2 / alpha >= math.log(2) * 1e4 * (C + 1)
for L in (2, 3, 10, 101):
    for u in range(12):
        # peor caso: 2AL+1 = L^2; e < 2.7183
        assert Q(27183, 10000) * L ** (2 * u) + 1 <= L ** (2 * u + 2)
assert 128 * 10 - 1 == 1279 and 128 * 6 - 1 == 767
assert 1 / (256 * 6 * 3.5e6) <= 1.9e-10

# Los enunciados de 40 que cita 171 siguen en el Lean versionado.
lean = leer("_gate40/Todo40.lean")
for t in (
    "theorem cap_double",
    "theorem cap_decay_fast",
    "def depth (H σ D : ℝ) : ℕ := 2 * ⌈(13*H+1) * log (4 / capL σ D)⌉₊",
    "def xi (H σ D : ℝ) : ℝ := 1 / (128 * (2:ℝ) ^ (2 * depth H σ D))",
    "(xi H σ D)⁻¹ ≤ 2048 * (4 * (1 + 16384 * log 2 * (D / σ))) ^ ((13*H+1) * log 16)",
    "theorem target_flat_fast",
):
    assert t in lean, t

# Las fe de erratas están antes del cuerpo y los informes nuevos cierran con ESTADO.
for n, claves in (
    ("06_potencia_estructura_bajo_F_chico.md", ("Fe de erratas", "γ′ < γ", "qb ≤ n^c", "factor 2", "R pierde")),
    ("39_recorte_pattern_uniform.md", ("Fe de erratas", "A ≤ L", "sublineal", "raíz es 79")),
):
    cabeza = leer(n).split("\n## ")[0]
    for c in claves:
        assert c in cabeza, (n, c)
for n in ("171_cotejo_40_65.md", "172_gate_65_68_69.md"):
    assert leer(n).rstrip().split("\n")[-1].startswith("ESTADO: "), n

print("OK: cuentas de 171 y 172, enunciados de 40 y fe de erratas de 06 y 39")
