import OriginalSelberg
noncomputable section
open MainClauses.ArithmeticGeometry Filter Asymptotics Complex
open scoped ComplexConjugate
namespace Pole

theorem finiteOrder (x r : ℝ) (hx : 0 ≤ x) (hr : 0 < r) :
    x + x ^ r ≤ 3 + x ^ (r+2) := by
  rcases le_or_gt x 1 with a|a
  · have b := Real.rpow_le_one hx a hr.le
    linarith [Real.rpow_nonneg hx (r+2)]
  rw [Real.rpow_add (by linarith : 0 < x), Real.rpow_two]
  have b := Real.one_le_rpow a.le hr.le
  have z := mul_le_mul_of_nonneg_right b (by nlinarith : 0 ≤ x^2 - 1)
  nlinarith [sq_nonneg (x-1)]

theorem regular (F : Selberg) (h : F.RiemannHypothesis) : F.entire 1 ≠ 0 := by
  intro e
  rcases h 1 e with a | ⟨g,m,n,b⟩
  · norm_num at a
  · have d := congrArg Complex.re b
    simp at d
    obtain ⟨u,v⟩ := F.data.2.2 g m
    linarith [Nat.cast_nonneg (α := ℝ) n]

def pad (F : Selberg) : Selberg where
  a := F.a
  m := F.m+1
  entire s := (s-1)*F.entire s
  Q := F.Q
  gamma := F.gamma
  ω := F.ω
  one := F.one
  series s p := by
    obtain ⟨a,b⟩ := F.series s p
    exact ⟨a,by rw [b,pow_succ'];ring⟩
  continuation := by
    obtain ⟨d,r,K,p,b⟩ := F.continuation
    refine ⟨(differentiable_id.sub (differentiable_const _)).mul d,r+2,|K| * Real.exp 3,by linarith,fun s => ?_⟩
    have a : ‖s-1‖ ≤ Real.exp ‖s‖ :=
      (norm_sub_le s (1:ℂ)).trans (by simpa using Real.add_one_le_exp ‖s‖)
    rw [norm_mul]
    calc
      _ ≤ Real.exp ‖s‖ * (|K| * Real.exp (‖s‖ ^ r)) := mul_le_mul a
        ((b s).trans (mul_le_mul_of_nonneg_right (le_abs_self K) (Real.exp_pos _).le)) (norm_nonneg _) (Real.exp_pos _).le
      _ = |K| * Real.exp (‖s‖ + ‖s‖ ^ r) := by rw [Real.exp_add];ring
      _ ≤ |K| * Real.exp (3 + ‖s‖ ^ (r+2)) :=
        mul_le_mul_of_nonneg_left (Real.exp_le_exp.mpr (finiteOrder _ _ (norm_nonneg s) p)) (abs_nonneg _)
      _ = _ := by rw [Real.exp_add,mul_assoc]
  data := F.data
  equation Φ h s hs ht := by
    let Ψ (z : ℂ) := (F.Q : ℂ) ^ z * (F.gamma.map fun g => Gamma (g.1 * z + g.2)).prod * (F.entire z / (z - 1) ^ F.m)
    have a (z : ℂ) (b : z.re < 1) : Φ z = Ψ z := by
      have q : z - 1 ≠ 0 := fun e => by rw [sub_eq_zero.mp e,one_re] at b;exact lt_irrefl _ b
      rw [h z,pow_succ',mul_div_mul_left _ _ q]
    rw [a s ht,a _ (by rw [sub_re,one_re,conj_re]; linarith)]
    exact F.equation Ψ (fun _ => rfl) s hs ht
  ramanujan := F.ramanujan
  euler := F.euler

theorem pad_fails (F : Selberg) : ¬ (pad F).RiemannHypothesis :=
  fun h => regular _ h (by simp [pad])

def unitL : Selberg where
  a := LSeries.delta
  m := 0
  entire := fun _ => 1
  Q := 1
  gamma := 0
  ω := 1
  one := by simp [LSeries.delta]
  series s _ := by
    have b : ∀ n : ℕ, n ≠ 1 → LSeries.term LSeries.delta s n = 0 := by
      intro n h; simp [LSeries.term_delta,h]
    exact ⟨summable_of_ne_finset_zero (s := {1}) (fun n h => b n (by simpa using h)),by simp [LSeries_delta]⟩
  continuation := by
    refine ⟨differentiable_const _,1,1,one_pos,fun s => ?_⟩
    simp
  data := by simp
  equation Φ h s hs ht := by simp [h]
  ramanujan ε _ := by
    refine IsBigO.of_bound 1 ?_
    filter_upwards [eventually_gt_atTop (1:ℕ)] with n hn
    simp [LSeries.delta,hn.ne']
  euler := by
    refine ⟨0,0,by norm_num,fun _ _ => rfl,IsBigO.of_bound 1 (.of_forall (by simp)),fun s _ => ?_⟩
    exact ⟨LSeriesSummable_zero,by simp [LSeries_delta,LSeries_zero]⟩

theorem unit_ok : unitL.RiemannHypothesis := by
  intro s h
  simp [unitL] at h

theorem different : ∃ F G : Selberg, F.a = G.a ∧ F.Q = G.Q ∧ F.ω = G.ω ∧
    F.gamma = G.gamma ∧ F.conductor = G.conductor ∧ LSeries F.a = 1 ∧
    F.RiemannHypothesis ∧ ¬ G.RiemannHypothesis :=
  ⟨unitL,pad unitL,rfl,rfl,rfl,rfl,rfl,LSeries_delta,unit_ok,pad_fails _⟩

#print axioms finiteOrder
#print axioms regular
#print axioms pad
#print axioms pad_fails
#print axioms unitL
#print axioms unit_ok
#print axioms different
end Pole
