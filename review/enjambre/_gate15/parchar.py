# Copia de Part009 con otro testigo en choose_sparse; el enunciado no se toca. Uso: python3 -I parchar.py origen destino
import sys
t = open(sys.argv[1], encoding="utf-8").read()
a = "  let d := 4000 * A / δ\n  have hd : 0 < d := by unfold d; positivity\n"
b = ("  have hx : 0 < 4000 * A / δ := by positivity\n  have hx1 : 0 < 1 + 4000 * A / δ := by linarith\n"
     "  let d := log (1 + 4000 * A / δ)\n  have hd : 0 < d := log_pos (by linarith)\n")
i = t.index("theorem choose_sparse (hA"); j = t.index("theorem linear_exp")
s = t[i:j]
assert s.count(a) == 1
s = s.replace(a, b)
k = s.index("  have hdec :"); m = s.index("set_option", k)
s = s[:k] + """  have hdec : exp (-d) ≤ δ / (4000 * A) := by
    rw [exp_neg, exp_log hx1, show δ / (4000 * A) = (4000 * A / δ)⁻¹ by field_simp]
    exact inv_anti₀ hx (by linarith)
  calc
    _ ≤ 2 * A * L * (δ / (4000 * A)) + 10 * (α * L) * d := by
      gcongr
      exact Nat.floor_le (by positivity)
    _ = _ := by
      have he : α * d = δ / 20000 := by unfold α; field_simp
      have he' : A * (δ / (4000 * A)) = δ / 4000 := by field_simp
      linear_combination 10 * L * he + 2 * L * he'
""" + s[m:]
open(sys.argv[2], "w", encoding="utf-8").write(t[:i] + s + t[j:])
