# Genera DenC.lean: Flat03 (tal cual) + escalas explícitas + copias de los lemas de Howe con esas escalas.
import re,os
H=os.path.expanduser('~/howe82/Conjectures/Erdos/P82/')
def thm(part,name):
    t=open(H+part).read()
    i=t.index('theorem '+name+' ')
    j=min([k for k in (t.find('\nset_option',i),t.find('\nend\n',i),t.find('\nend Bounty',i),t.find('\n/--',i)) if k>0])
    return t[i:j]+'\n'
def sub(s,*prs):
    for a,b in prs:
        assert s.count(a)==1,(s.count(a),a)
        s=s.replace(a,b)
    return s
here=os.path.dirname(os.path.abspath(__file__))
flat=open(here+'/../_gate_lean/Flat03.lean').read()
A=open(here+'/parteA.lean').read()
ft=sub(thm('Part034.lean','eventual_fixed_test'),
 ('theorem eventual_fixed_test','theorem fixed_testE'),
 ("(hσ' : σ ≤ 1/4) :\n    ∀ᶠ d : ℕ in atTop,","(hσ' : σ ≤ 1/4) {d : ℕ}\n    (hd : ∀ h : ℕ, d ≤ h → ∀ τ : ℝ, (d:ℝ)^(-(Ent.alpha C/2)) ≤ τ → PrefixOK C (packetB A d) τ h)\n    (hs : (d:ℝ)^(-(Ent.alpha C/2)) ≤ σ) :"),
 ("  have hα := Ent.alpha_pos hC\n",""),
 ("  have hlim := (tendsto_rpow_neg_atTop (half_pos hα)).comp tendsto_natCast_atTop_atTop\n",""),
 ("  filter_upwards [prefix_packet hC hA, hlim.eventually (ge_mem_nhds hσ)] with d hd hs\n",""))
fb=sub(thm('Part034.lean','eventual_fixed_bound'),
 ('theorem eventual_fixed_bound','theorem fixed_boundE'),
 ("(hσ' : σ ≤ 1/4) :\n    ∀ᶠ d : ℕ in atTop,","(hσ' : σ ≤ 1/4) {d : ℕ} (hdd : dq A ρ σ d₀ m ≤ d) :"),
 ("  have ha := eventual_fixed_test hm (Marton.ggmt hm') (entropyConstant_ge hm') hA hρ hσ hσ'\n  filter_upwards [ha] with d hd\n",
  "  have hd := fixed_testE hm (Marton.ggmt hm') (entropyConstant_ge hm') hA hρ hσ hσ' (d := d)\n    (prefixE (entropyConstant_ge hm') hA (((dq_ge hA hρ hσ m).2.1 hm').trans (by exact_mod_cast hdd)))\n    (small_of_ge (Ent.alpha_pos (entropyConstant_ge hm')) hσ (((dq_ge hA hρ hσ m).2.2 hm').trans (by exact_mod_cast hdd)))\n"))
fb=fb.replace('theorem fixed_boundE','theorem fixed_boundE {d₀ : ℕ}')
ps=sub(thm('Part035.lean','choose_prime_scale'),
 ('theorem choose_prime_scale','theorem prime_scaleE'),
 ("∃ d : ℕ, ∃ t : ℝ, ScaleOK A (ρ/10) d₀ d ∧ 0 < t ∧ FixedTest A ρ σ M Q q d t","∃ t : ℝ, ScaleOK A (ρ/10) d₀ (dq A ρ σ d₀ q) ∧ 0 < t ∧ FixedTest A ρ σ M Q q (dq A ρ σ d₀ q) t"),
 ("obtain ⟨d,hd,ht,htest⟩ := ((scale_ok_eventually hA (show 0 < ρ/10 by positivity) d₀).and\n    (eventual_fixed_bound hq hA hρ hσ hσ')).exists",
  "have hd := scaleE hA (show 0 < ρ/10 by positivity) d₀ (dq_ge (d₀ := d₀) hA hρ hσ q).1\n  obtain ⟨ht,htest⟩ := fixed_boundE hq hA hρ hσ hσ' (le_refl (dq A ρ σ d₀ q))"),
 ("refine ⟨d,_,hd,ht,?_⟩","refine ⟨_,hd,ht,?_⟩"))
cf=sub(thm('Part035.lean','choose_fixed'),
 ('theorem choose_fixed','theorem choose_fixedE'),
 ("∃ Q : ℕ, ∃ d : FixedKind Q → ℕ, ∃ t : FixedKind Q → ℝ, FixedOK A ρ σ M d₀ Q d t","∃ t : FixedKind (QX A ρ d₀) → ℝ, FixedOK A ρ σ M d₀ (QX A ρ d₀) (dX A ρ σ d₀) t"),
 ("obtain ⟨d₁,hd₁⟩ := (scale_ok_eventually hA (show 0 < ρ/10 by positivity) d₀).exists","have hd₁ := scaleE hA (show 0 < ρ/10 by positivity) d₀ (Nat.le_ceil (scaleT A (ρ/10) d₀))"),
 ("let Q := 2 * radius A d₁ + 1","let Q := QX A ρ d₀"),
 ("choose a b hab using fun q : J => choose_prime_scale","choose b hab using fun q : J => prime_scaleE"),
 ("  let d : FixedKind Q → ℕ := fun i => i.elim d₁ a\n",""),
 ("refine ⟨Q,d,t,le_rfl,","refine ⟨t,le_rfl,"),
 ("untagged_test A ρ σ M Q d₁ 1","untagged_test A ρ σ M Q _ 1"))
bt=sub(thm('Part034.lean','eventual_binary_test'),
 ('theorem eventual_binary_test','theorem binary_testE'),
 ("τ n = (log (log n)) ^ (-b))) :\n    ∀ᶠ D : ℝ in atTop, ∃ K : ℝ, 0 < K ∧ ","τ n = (log (log n)) ^ (-b)))\n    {D : ℝ} (hD : 1 ≤ D) (hD' : prefT C A ≤ D) :\n    "),
 ("  filter_upwards [packet_parameters hC hA] with D hD\n  obtain ⟨K,hK,hparams⟩ := hD\n  refine ⟨K,hK,?_⟩\n","  have hparams := paramsE hC hA hD hD'\n"),
 ("(K * (1 + log (1 / τ n)) * log n) η","(KX C A D * (1 + log (1 / τ n)) * log n) η"))
bb=sub(thm('Part034.lean','eventual_binary_bound'),
 ('theorem eventual_binary_bound','theorem binary_boundE'),
 ("τ n = (log (log n)) ^ (-b))) :\n    ∀ᶠ D : ℝ in atTop, ∃ K : ℝ, 0 < K ∧ ","τ n = (log (log n)) ^ (-b)))\n    {D : ℝ} (hD : 1 ≤ D) (hD' : prefT (entropyConstant 2) A ≤ D) :\n    "),
 ("have ha := eventual_binary_test","have hk := binary_testE"),
 ("hA hσ hσ' M hτ\n","hA hσ hσ' M hτ hD hD'\n"),
 ("  filter_upwards [ha] with D hD\n  obtain ⟨K,hK,hk⟩ := hD\n  refine ⟨K,hK,?_⟩\n",""),
 ("(K * (1 + log (1 / τ n)) * log n) η","(KX (entropyConstant 2) A D * (1 + log (1 / τ n)) * log n) η"))
lb=sub(thm('Part035.lean','large_binary'),
 ('theorem large_binary','theorem large_binaryE'),
 ("{d : FixedKind Q → ℕ} {t : FixedKind Q → ℝ}\n    (h : FixedOK A ρ σ M d₀ Q d t)","{t : FixedKind (QX A ρ d₀) → ℝ}\n    (h : FixedOK A ρ σ M d₀ (QX A ρ d₀) (dX A ρ σ d₀) t)"),
 ("(hρ' : ρ ≤ 1) :\n    ∀ᶠ b : ℕ in atTop,","(hρ' : ρ ≤ 1) (hσ : 0 < σ) :\n    ∀ b : ℕ, DX A ρ σ d₀ ≤ b →\n      let Q := QX A ρ d₀\n      let d := dX A ρ σ d₀"),
 ("  have hdom : ∀ᶠ b : ℕ in atTop, ∀ i, d i ≤ b :=\n    eventually_all.mpr fun i => eventually_ge_atTop (d i)\n  filter_upwards [scale_ok_eventually hA hβ d₀, reserve_large Q hβ hθ, hdom] with b hb hlarge hmax\n",
  "  intro b hbb Q d\n  have hb := scaleE hA hβ d₀ ((DX_ge hA hρ hσ).1.trans hbb)\n  have hlarge := reserveE Q hβ hθ ((DX_ge hA hρ hσ).2.1.trans hbb)\n  have hmax : ∀ i, d i ≤ b := fun i => by exact_mod_cast ((DX_ge hA hρ hσ).2.2.2 i).trans hbb\n"))
cb=sub(thm('Part035.lean','choose_binary'),
 ('theorem choose_binary','theorem choose_binaryE'),
 ("(hp : ∀ᶠ b : ℕ in atTop, P b)","{D : ℝ} (hD : 1 ≤ D)\n    (hD' : prefT (entropyConstant 2) A ≤ D) (hd₀ : ∀ b : ℕ, D ≤ b → P b)"),
 ("∃ (b : ℝ → ℕ) (t : ℝ → ℝ) (K : ℝ), BinaryOK A ρ σ M τ Q b t K ∧","∃ (b : ℝ → ℕ) (t : ℝ → ℝ), BinaryOK A ρ σ M τ Q b t (KX (entropyConstant 2) A D) ∧"),
 ("  obtain ⟨d₀,hd₀⟩ := eventually_atTop.1 hp\n",""),
 ("  obtain ⟨D,⟨K,hK,hb⟩,hd,hD⟩ := ((eventual_binary_bound hA hσ hu M hτ).and\n    ((eventually_ge_atTop (d₀:ℝ)).and (eventually_ge_atTop (1:ℝ)))).exists\n","  have hb := binary_boundE hA hσ hu M hτ hD hD'\n  have hK := KX_pos (entropyConstant_ge le_rfl) hA hD\n"),
 ("refine ⟨b,t,K,⟨hK,","refine ⟨b,t,⟨hK,"),
 ("    have hl := hd.trans (lengthScale_bounds hD hL.1 hL.2 hα).1\n    exact hd₀ _ (Nat.cast_le.mp hl)","    exact hd₀ _ (lengthScale_bounds hD hL.1 hL.2 hα).1"))
ct=sub(thm('Part035.lean','choose_types'),
 ('theorem choose_types','theorem choose_typesE'),
 ("∃ s : TypeChoice, 0 < s.K ∧","∃ s : TypeChoice, s.K = Kfin A ρ σ d₀ ∧ 0 < s.K ∧"),
 ("obtain ⟨Q,d,t,hfix⟩ := choose_fixed hA hρ hσ hσ' M d₀","obtain ⟨t,hfix⟩ := choose_fixedE hA hρ hσ hσ' M d₀\n  let Q := QX A ρ d₀\n  let d := dX A ρ σ d₀"),
 ("obtain ⟨b,u,K,hbin,hsize⟩ := choose_binary hA ρ hσ hσ' hM hτ Q\n    (large_binary hfix hA hρ hρ')","obtain ⟨b,u,hbin,hsize⟩ := choose_binaryE hA ρ hσ hσ' hM hτ Q (DX_one hA hρ hσ)\n    (DX_ge hA hρ hσ).2.2.1 (large_binaryE hfix hA hρ hρ' hσ)\n  let K := Kfin A ρ σ d₀"),
 ("refine ⟨s,hbin.positive,","refine ⟨s,rfl,hbin.positive,"))
ds=sub(thm('Part035.lean','direct_strong'),
 ('theorem direct_strong','theorem direct_strongE'),
 ("0 < s.K ∧","s.K = Residue.Kfin A ρ σ d₀ ∧ 0 < s.K ∧"),
 ("⟨s,hK,hh,_,hw,hm,he⟩","⟨s,hKe,hK,hh,_,hw,hm,he⟩"),
 ("Residue.choose_types","Residue.choose_typesE"),("refine ⟨s,hK,hh,","refine ⟨s,hKe,hK,hh,"))
ts=thm('Part035.lean','trials_of_single')
ts='''/-- `SplitLemma` con la constante explícita. -/
theorem splitE {ρ σ A M : ℝ} (hρ : 0 < ρ) (hρ' : ρ < 1/4) (hσ : 0 < σ) (hσ' : σ < 1/4)
    (hA : 0 < A) (hM : 0 < M) (τ : ℕ → ℝ) (hτ : ((∃ t : ℝ, 0 < t ∧ t ≤ σ ∧ ∀ n, τ n = t) ∨
      (∃ b : ℝ, 0 < b ∧ ∀ n, τ n = (log (log n)) ^ (-b)))) :
    ∀ᶠ n : ℕ in atTop, ∀ {V : Type} [Fintype V] (G : SimpleGraph V) (W : Set V), W.ncard = n →
    Pool.Rich5 G W ρ σ →
      (∃ S ⊆ W, Regular G S ∧ ⌈A * log n⌉₊ ≤ S.ncard) ∨
      Pool.RefSplit G W ((n : ℝ) ^ (1 - τ n / 64)) ((n : ℝ) ^ (1 - τ n / 16))
        (Residue.Kfin A ρ σ 2 * (1 + log (1 / τ n)) * log n) (exp (-((log (log n)) ^ M))) := by
  obtain ⟨s,hKe,hK,_,hs⟩ := direct_strongE hρ hρ' hσ hσ' hA hM hτ (by norm_num : (3:ℝ) ≤ 4) 2
  rw [← hKe]
  filter_upwards [hs] with n hn
  obtain ⟨ht,_,helig,J,Q,R,T,E,f,hsel,hpre⟩ := hn
  intro V _ G W hW hr
  apply or_iff_not_imp_left.mpr
  intro hno
  by_contra hfree
  exact hno (trial_of_local (hpre G W hW hr)
    (fun a => single_lists hσ hσ' hA hM ht helig hsel hr hfree (hpre G W hW hr) a)).regular
'''
ls=sub(thm('Part014.lean','local_splits'),
 ('theorem local_splits (split : SplitLemma)','theorem local_splitsE'),
 ("∃ D : ℝ, 0 < D ∧ ∀ᶠ n : ℕ in atTop, LocalSplits C ρ σ M D τ n","∀ᶠ n : ℕ in atTop, LocalSplits C ρ σ M (Residue.Kfin (4*(C+1)) ρ (σ/4) 2) τ n"),
 ("obtain ⟨D,hD,h⟩ := split ρ (σ/4) (4 * (C+1)) M hρ hρ' (by positivity)\n    (by linarith) (by positivity) hM τ hτ","have h := Update.splitE hρ hρ' (show 0 < σ/4 by positivity)\n    (by linarith) (show 0 < 4*(C+1) by positivity) hM τ hτ"),
 ("  refine ⟨D,hD,?_⟩\n",""))
def fthm(name):
    i=flat.index('theorem '+name+' ')
    j=min([k for k in (flat.find('\n/--',i),flat.find('\ntheorem ',i+5),flat.find('\nend\n',i)) if k>0])
    return flat[i:j]+'\n'
cs=sub(fthm('const_split'),
 ('theorem const_split (split : SplitLemma)','theorem const_splitE'),
 ("∃ D : ℝ, 0 < D ∧ ∀ᶠ","∀ᶠ"),("(D * log n)","(Dflat C ρ σ * log n)"),
 ("obtain ⟨D, hD, hsp⟩ := local_splits (τ := fun _ => σ/2048) split hC","have hD := Residue.Kfin_pos (d₀ := 2) (show 0 < 4*(C+1) by positivity) hρ (show 0 < σ/4 by positivity)\n  have hsp := local_splitsE (τ := fun _ => σ/2048) hC"),
 ("have hd : 0 < D * (1 + log (1 / (σ/2048))) := by","have hd : 0 < Dflat C ρ σ := by\n    unfold Dflat"),
 ("  refine ⟨_, hd, ?_⟩\n",""))
fo=sub(fthm('four_at_once'),
 ('theorem four_at_once (split : SplitLemma)','theorem four_at_onceE'),
 ("    ∃ D : ℝ, 0 < D ∧ ∀ᶠ","    ∀ᶠ"),
 ("(D * log n) (power n (xi H σ D))","(Dflat C ρ σ * log n) (power n (xi H σ (Dflat C ρ σ)))"),
 ("  obtain ⟨D, hD, hsplit⟩ := const_split split hC hρ hρ' hσ hσ' hM\n  refine ⟨D, hD, ?_⟩\n","  have hsplit := const_splitE hC hρ hρ' hσ hσ' hM\n  have hD := Dflat_pos hC hρ hσ hσ'\n  generalize Dflat C ρ σ = D at hsplit hD ⊢\n"))
rs=sub(thm('Part001.lean','reservoir'),('theorem reservoir','theorem reservoirE'),
 ("∃ ρ σ : ℝ, 0 < ρ ∧ ρ < 1 / 4 ∧ 0 < σ ∧ σ < 1 / 4 ∧\n      ∀ᶠ","∀ᶠ"),("IsRich G R ρ σ","IsRich G R (rhoC C) (sigC C)"),
 ("obtain ⟨ρ, σ, hr, hr', hs, hs', h⟩ := scales C hC","obtain ⟨hr, hr', hs, hs', h⟩ := scalesE C hC"),
 ("  refine ⟨ρ, σ, hr, hr', hs, hs', ?_⟩\n",""))
ex=sub(thm('Part001.lean','exclude'),('theorem exclude (hp : Pool.PoolLemma) ','theorem excludeE '),
 ("obtain ⟨ρ,σ,hρ,hρ',hσ,hσ',hr⟩ := Rich.reservoir C hC","obtain ⟨hρ,hρ',hσ,hσ',-⟩ := Rich.scalesE C hC\n  have hr := Rich.reservoirE C hC"),
 ("obtain ⟨D,ξ,hD,hξ,hm⟩ := hp (2*C) ρ σ 1100 83 (by positivity) hρ hρ' hσ hσ'\n    (by norm_num) (by norm_num)",
  "have hm := Size.pool_closed C hC (show (0:ℝ) < 1100 by norm_num) (show (0:ℝ) < 83 by norm_num)\n  have hD := Pool.Dflat_pos (show 0 < 2*C by positivity) hρ hσ hσ'\n  have hξ := Pool.xi_pos 512 (Rich.sigC C) (Pool.Dflat (2*C) (Rich.rhoC C) (Rich.sigC C))"),
 ("hs A ρ σ D ξ hA","hs A _ _ _ _ hA"))
hdr='namespace Bounty.Regular82.%s\nopen Finset Real Filter DirectScale\nopen scoped Classical\nnoncomputable section\n'
out=flat+'\n-- ===== Frente 55 =====\n'+A
vr='variable {m n h : ℕ} [NeZero m] {A B C ρ σ τ θ : ℝ}\n'
out+=hdr%'Residue'+vr+'\n'.join([ft,fb])+'end\nend Bounty.Regular82.Residue\n'
out+=hdr%'Residue'+'variable {A C ρ σ M : ℝ} {τ : ℕ → ℝ}\n'+bt+bb.replace('{τ : ℕ → ℝ}','')+'end\nend Bounty.Regular82.Residue\n'
out+=(hdr%'Residue').replace('Finset ','')+'open Finset\nvariable {A ρ σ M : ℝ} {Q d₀ : ℕ}\n'+'\n'.join([ps,cf,lb])+'end\nend Bounty.Regular82.Residue\n'
out+=(hdr%'Residue').replace('Finset ','')+'variable {A ρ σ M : ℝ} {τ : ℕ → ℝ}\n'+'\n'.join([cb,ct])+'end\nend Bounty.Regular82.Residue\n'
out+='namespace Bounty.Regular82.DirectScale\nopen Real Filter\nopen scoped Classical\nnoncomputable section\nvariable {ρ σ A M C : ℝ} {τ : ℕ → ℝ}\n'+ds+'end\nend Bounty.Regular82.DirectScale\n'
out+='namespace Bounty.Regular82.Update\nopen Control Selection DirectScale Real Filter\nopen scoped Classical\nnoncomputable section\n'+ts+'end\nend Bounty.Regular82.Update\n'
out+='namespace Bounty.Regular82.Pool\nopen Real Filter\nopen scoped Classical\nnoncomputable section\nvariable {C ρ σ M H : ℝ} {τ : ℕ → ℝ}\n'+ls+open(here+'/parteB.lean').read().replace('--CS--',cs).replace('--FO--',fo)
if os.path.exists(here+'/parteC.lean'): out+=open(here+'/parteC.lean').read().replace('--RES--',rs).replace('--EXC--',ex)
open(here+'/DenC.lean','w').write(out)
