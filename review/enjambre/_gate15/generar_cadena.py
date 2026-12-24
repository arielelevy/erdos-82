# Arma Cadena15.lean: repite choose_budget ... construct_sample del original con choose_sparse_log y las constantes a la
# vista en los enunciados. Cada reemplazo exige aparecer una sola vez.  Uso: python3 -I generar_cadena.py P82 Sparse02 salida
import sys, re
P, S, OUT = sys.argv[1:4]
src = {n: open(f"{P}/Part0{n}.lean", encoding="utf-8").read() for n in ("08", "09", "14", "17")}
def lema(n, ini, ns):
    t = src[n][src[n].index(ns):]
    i = t.index(ini); m = re.search(r"\n(?:set_option|end\b|theorem|variable)", t[i:])
    return t[i:i+m.start()] + "\n"
def cambiar(s, *rs):
    for a, b in rs:
        assert s.count(a) == 1, (s.count(a), a)
        s = s.replace(a, b)
    return s
sp = open(S, encoding="utf-8").read()
sp = sp[sp.index("theorem choose_sparse_log"):sp.index("theorem weight_forced")]
PE = "exp T = peso A δ"; SI = "σ = δ^2 / (320000 * A * (peso A δ + g)^2)"; ET = "η = δ / (800 * A * (peso A δ + g))"
bud = cambiar(lema("09", "theorem choose_budget", "namespace Bounty.Regular82.Support82\nopen Finset Filter"),
  ("choose_budget", "choose_budget_log {A ξ δ : ℝ} {g : ℕ}"),
  ("0 < α ∧ ∀ᶠ", "0 < α ∧ exp (2*δ/α) = peso A δ ∧ ∀ᶠ"),
  ("⟨α, hα, hs⟩ := choose_sparse hA", "⟨α, hα, he, hs⟩ := choose_sparse_log hA"),
  ("⟨α, u, hα, ?_⟩", "⟨α, u, hα, he, ?_⟩"))
arc = "namespace Bounty.Regular82.Arc\nnoncomputable section\nopen Real Filter Scale CBS"
wid = cambiar(lema("09", "theorem choose_width", arc),
  ("choose_width", "choose_width_log"), ("(g : ℕ) :", "(g : ℕ)\n    (hw₀ : exp (2*δ/α) = peso A δ) :"),
  ("0 ≤ T ∧ 0 < σ ∧ 0 < η ∧", f"0 ≤ T ∧ 0 < σ ∧ 0 < η ∧ {PE} ∧ {SI} ∧\n      {ET} ∧"),
  ("⟨T,σ,η,hT,hσ,hη,?_⟩", "⟨T,σ,η,hT,hσ,hη,hw₀,?_,?_,?_⟩\n"
   "  · rw [← hw₀]; unfold σ y T; field_simp; ring\n  · rw [← hw₀]; unfold η y T; field_simp; ring"))
win = cambiar(lema("09", "theorem parameter_window", arc),
  ("parameter_window", "parameter_window_log"), ("(v : ℕ) :", "(v : ℕ)\n    (hw₀ : exp (2*δ/α) = peso A δ) :"),
  ("0 < σ ∧ ∀ᶠ", f"0 < σ ∧ {PE} ∧ {SI} ∧ ∀ᶠ"),
  ("⟨T,σ,η,hT,hσ,hη,hwidth⟩ := choose_width (zero_lt_one.trans_le hA) hδ hα g",
   "⟨T,σ,η,hT,hσ,hη,e₁,e₂,_,hwidth⟩ := choose_width_log (zero_lt_one.trans_le hA) hδ hα g hw₀"),
  ("⟨T,σ,hσ,?_⟩", "⟨T,σ,hσ,e₁,e₂,?_⟩"))
sc = "namespace Bounty.Regular82.ScaleCB\nopen Real Filter Scale CBS\nopen scoped Classical\nnoncomputable section\nset_option maxRecDepth 8000 in\nset_option maxHeartbeats 4000000 in\nstructure Ready"
SI0 = SI.replace("σ =", "η₀ ="); PW = PE.replace("exp T", "exp W")
uni = cambiar(lema("09", "theorem uniform ", sc),
  ("theorem uniform", "theorem uniform_log"), ("(v N : ℕ) :", "(v N : ℕ)\n    (hw₀ : exp (2*δ/α) = peso A δ) :"),
  ("0 < η₀ ∧ ∀ᶠ", f"0 < η₀ ∧ {PW} ∧ {SI0} ∧ ∀ᶠ"),
  ("⟨W, η₀, houter, hp⟩ := Arc.parameter_window hA hδ hα hg v", "⟨W, η₀, houter, e₁, e₂, hp⟩ := parameter_window_log hA hδ hα hg v hw₀"),
  ("⟨W, η₀, houter, ?_⟩", "⟨W, η₀, houter, e₁, e₂, ?_⟩"))
cho = cambiar(lema("09", "theorem choose ", sc),
  ("theorem choose", "theorem choose_log"), ("0 < η₀ ∧\n", f"0 < η₀ ∧ {PW} ∧ {SI0} ∧\n"),
  ("0 < δ ∧ 0 < α ∧", "0 < δ ∧ δ = ξ/100/(m+1) ∧ 0 < α ∧"),
  ("obtain ⟨δ, hδ, hd, hm⟩ := Support82.choose_delta m hξ", "obtain ⟨δ, e₀, hδ, hd, hm⟩ := choose_delta_exp m hξ"),
  ("⟨α, u, hα, hb⟩ := Support82.choose_budget", "⟨α, u, hα, he, hb⟩ := choose_budget_log"),
  ("⟨δ, α, u, hδ, hα, hb, fun _ hg => uniform hA hδ hα hB hg (u+1) N⟩",
   "⟨δ, α, u, hδ, e₀, hα, hb, fun _ hg => uniform_log hA hδ hα hB hg (u+1) N he⟩"))
par = cambiar(lema("14", "theorem parameters ", "section SourcePostParameters"),
  ("theorem parameters", "theorem parameters_log"),
  ("Nonempty (Parameters A ξ (capRate ξ σ D) D a L)", "∃ z : Parameters A ξ (capRate ξ σ D) D a L,\n"
   "      z.δ = ξ/8/100/(z.m+1) ∧ exp z.W = peso A z.δ ∧\n      z.η = z.δ^2 / (320000 * A * (peso A z.δ + z.g)^2)"),
  ("⟨δ,α,u,hδ,_,hb,hr⟩ := ScaleCB.choose", "⟨δ,α,u,hδ,e₀,_,hb,hr⟩ := choose_log"),
  ("⟨W,η,hη,hw⟩", "⟨W,η,hη,e₁,e₂,hw⟩"),
  ("⟨⟨m,g,u,N,δ,α,W,η,ρ,he,hc',hr₁.2,hr₂.2,hp,hw',hb',hN⟩⟩", "⟨⟨m,g,u,N,δ,α,W,η,ρ,he,hc',hr₁.2,hr₂.2,hp,hw',hb',hN⟩,e₀,e₁,e₂⟩"))
con = cambiar(lema("17", "theorem construct_sample ", "section SourceReduction"),
  ("construct_sample", "construct_sample_log"), ("Post.parameters", "parameters_log"), ("⟨z⟩ := hp", "⟨z,_⟩ := hp"))
O = "set_option linter.constructorNameAsVariable false\nset_option maxRecDepth 8000\nset_option maxHeartbeats 4000000\n"
def sec(op, *xs): return "section\nopen " + op + "\nopen scoped Classical\n" + "\n".join(xs) + "end\n"
out = ("import Conjectures.Erdos.P82.Part036\n-- Generado por generar_cadena.py; no editar a mano.\n" + O +
"namespace Bounty.Regular82.Gate15\nnoncomputable section\n"
"def peso (A δ : ℝ) : ℝ := (1 + 4000*A/δ)^(40000:ℕ)\n" +
sec("Real", sp.replace("(1 + 4000*A/δ)^(40000:ℕ) ∧", "peso A δ ∧").replace("rw [h, exp_nat_mul, exp_log hx1]", "rw [h, exp_nat_mul, exp_log hx1, peso]")) +
sec("Finset Filter Real Spectrum Support82", """theorem choose_delta_exp {ξ : ℝ} (g : ℕ) (hξ : 0 < ξ) :
    ∃ δ : ℝ, δ = ξ/100/(g+1) ∧ 0 < δ ∧ δ ≤ ξ / 100 ∧ g * δ ≤ ξ / 100 := by
  refine ⟨ξ / 100 / (g + 1), rfl, by positivity, ?_, ?_⟩
  · exact div_le_self (by positivity) (by simp)
  · rw [← mul_div_assoc, div_le_iff₀ (by positivity)]
    linarith only [hξ]
""", bud) + sec("Real Filter Scale CBS Arc", wid, win) + sec("Real Filter Scale CBS ScaleCB", uni, cho) +
sec("Real Filter Scale Bank Parity Selection Post", par) + sec("Real Filter", con) +
sec("Real Scale CBS", """/-- Umbral a la vista: la condición que `tilt_window` pide con el `η` de `choose_width_log`. -/
theorem tilt_umbral {A δ L : ℝ} {g : ℕ} (hA : 1 ≤ A) (hδ : 0 < δ) (hL : 0 < L) (hl : 0 < log L)
    (hu : 4800 * A^2 * (peso A δ + g) / δ ≤ (log L)^56) :
    ∀ h : ℝ, |h - (senders L : ℝ)/2| ≤ 3 * tol A L →
      |2 * (h / (senders L : ℝ)) - 1| ≤ δ / (800 * A * (peso A δ + g)) := by
  intro h hh
  have hA' := zero_lt_one.trans_le hA
  have hp : 0 < peso A δ := by unfold peso; positivity
  have ht : 0 < (senders L : ℝ) := lt_of_lt_of_le (by unfold raw; positivity) (senders_low L)
  refine (tilt_angle ht hh).trans ((div_le_iff₀ ht).mpr ?_)
  have hη : 0 < δ / (800 * A * (peso A δ + g)) := by positivity
  have hk : 6*A ≤ log L ^ 56 * (δ / (800 * A * (peso A δ + g))) := by
    refine le_trans (le_of_eq ?_) (mul_le_mul_of_nonneg_right hu hη.le)
    field_simp; ring
  calc
    _ ≤ (6*A) * raw L 80 := by linarith only [tol_le hA hL hl]
    _ ≤ (log L ^ 56 * (δ / (800 * A * (peso A δ + g)))) * raw L 80 :=
      mul_le_mul_of_nonneg_right hk (by unfold raw; positivity)
    _ = (δ / (800 * A * (peso A δ + g))) * raw L 24 := by unfold raw; field_simp
    _ ≤ _ := mul_le_mul_of_nonneg_left (senders_low L) hη.le
""") + """end
end Bounty.Regular82.Gate15
/-- El teorema final, con `parameters_log` en lugar de `Post.parameters`. -/
theorem target_log : Filter.Tendsto (fun n : ℕ => (Erdos82.F n : ℝ) / Real.log n) Filter.atTop Filter.atTop := by
  open Bounty.Regular82 in
  obtain ⟨H, hH, hg⟩ := Marton.exists_ggmt (m := 2) le_rfl
  exact conditional_limit (Pool.pool_of_ggmt hg hH (Update.split_of_trials Update.direct_trials))
    (Gate15.construct_sample_log hg hH)
#print axioms Bounty.Regular82.Gate15.parameters_log
#print axioms Bounty.Regular82.Gate15.tilt_umbral
#print axioms target_log
""")
open(OUT, "w", encoding="utf-8").write(out)
