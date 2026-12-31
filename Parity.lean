import EulerCheck
noncomputable section
open MainClauses.IntegralRep
namespace Parity
def atom (k m : ℕ) : ℂ → ℂ := (· - ((k : ℂ)+1)) ^ m

theorem at_center (k m : ℕ) : analyticOrderNatAt (atom k m) (k+1) = m := by
  simp [atom,analyticOrderNatAt]

theorem oddAll (k m : ℕ) (P : Type) (S : Set P) :
    IsPartialLForFactors (fun _ _ => 1) S (2*k+1) m (atom k m) := by
  have t : (2*k+1)/2 = k := by omega
  have r : (((2*k+1:ℕ) : ℝ)+1)/2 = (k:ℝ)+1 := by push_cast; ring
  have z : (((2*k+1:ℕ) : ℂ)+1)/2 = (k:ℂ)+1 := by push_cast; ring
  constructor
  · intro s h
    have n : s - ((k:ℂ)+1) ≠ 0 := by
      intro hs
      rw [sub_eq_zero.mp hs] at h
      simp only [Complex.add_re,Complex.one_re,Complex.natCast_re,Nat.cast_add,Nat.cast_mul,Nat.cast_one,Nat.cast_ofNat] at h
      linarith
    rw [t,sub_sub]
    change HasProd _ ((s-((k:ℂ)+1))^m / (s-((k:ℂ)+1))^m)
    rw [div_self (pow_ne_zero m n)]
    exact hasProd_one
  · unfold atom
    fun_prop
  · intro s _ hs
    by_cases a : s = (k:ℂ)+1
    · rw [a,r];simp
    exact (pow_ne_zero m (sub_ne_zero.mpr a) hs).elim
  · have l : 0 < Real.log 2 := Real.log_pos (by norm_num)
    refine ⟨m / Real.log 2, fun u T _ => ?_⟩
    calc
      _ ≤ ∑ γ ∈ T, if γ = 0 then (m:ℝ) else 0 := by
        refine Finset.sum_le_sum fun γ _ => ?_
        rw [z]
        by_cases a : γ = 0
        · simp [a,at_center]
        have ne : (k:ℂ)+1+γ*Complex.I ≠ (k:ℂ)+1 := by simp [a]
        have b : atom k m ((k:ℂ)+1+γ*Complex.I) ≠ 0 := pow_ne_zero m (sub_ne_zero.mpr ne)
        simp [a,analyticOrderNatAt,analyticOrderAt_eq_zero.mpr (.inr b)]
      _ ≤ (m:ℝ) := by rw [Finset.sum_ite_eq']; split <;> simp
      _ ≤ _ := by
        have a := Real.log_le_log (by norm_num : (0:ℝ)<2) (le_add_of_nonneg_right (abs_nonneg u))
        exact (div_mul_cancel₀ (m:ℝ) l.ne').symm.le.trans (mul_le_mul_of_nonneg_left a (by positivity))

theorem even_reject (k m : ℕ) (pos : 0 < m) (P : Type) (S : Set P) :
    ¬ IsPartialLForFactors (fun _ _ => 1) S (2*k) m (atom k m) := by
  intro h
  have q := h.riemann ((k:ℂ)+1) (by simp) (by simp [atom,zero_pow pos.ne'])
  simp at q
  linarith

#print axioms at_center
#print axioms oddAll
#print axioms even_reject
end Parity
