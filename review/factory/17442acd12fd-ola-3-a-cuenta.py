"""Control de 173 y 174: cuentas de 61 y 67, y recuento de las rutas de la línea 4."""
import collections, math, pathlib, re

d = pathlib.Path(__file__).resolve().parents[1] / "enjambre"
g = (d / "173_gate_60_61_67.md").read_text(encoding="utf-8")
c = (d / "174_cierre_lineas_3_y_4.md").read_text(encoding="utf-8")

l2 = math.log(2)
K = 4*l2 * 51200*math.log(8) * 16384*l2 * 1024 * (10*51300/l2) * 8 * 14*640000*l2 * 192**3
assert f"{K/1e32:.4f}" == "8.9344" and f"{(5**6/K)**0.2*1e6:.4f}" == "1.7724"
assert round(2**(81/56), 3) == 2.725
assert 565 > 80*math.log(1130) and 565 > 24*math.log(565) + l2

rutas = re.findall(r"^\|[^|]+\| (\d\d) / [^|]+\| \**([A-Z]{5,})", c, re.M)
assert sorted(int(n) for n, _ in rutas) == [41, 42, *range(70, 85)]
cuenta = collections.Counter(e for _, e in rutas)
assert cuenta == {"REFUTADO": 2, "CORTADO": 3, "PARCIAL": 12}, cuenta
assert "0 PROBADO, 2 REFUTADO, 3 CORTADO, 12 PARCIAL" in c

for n in ("60", "61", "67"):
    assert f"\n## {n} ·" in g
for cuello in ("pattern_uniform", "prior_density", "tilt_window"):
    assert f"| `{cuello}` |" in c
for t in (g, c):
    assert t.rstrip().splitlines()[-1].startswith("ESTADO: ")
print("OK: constantes de 173 y 17 rutas de 174")
