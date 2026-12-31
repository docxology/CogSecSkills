import GaussianModel.Ramanujan.Descent.RoofCube
namespace RamanujanBound.Descent
open Set
variable {c δ ε : ℝ} (hc : 0 ≤ c) (R : ℕ)
include hc

theorem weight_anti13 (s : ℕ) (hd : 0 < δ) (he : δ ≤ ε) : weight c s ε R ≤ weight c s δ R := by
  have hp : 0 < ε := hd.trans_le he
  induction s generalizing δ ε with
  | zero => rw [weight, weight]; gcongr
  | succ s ih =>
    rw [weight, weight]
    apply Finset.sup'_le
    intro r hr
    refine le_trans ?_ (Finset.le_sup' _ hr)
    have p := weight_pos c s (δ := δ / (4 * (1+c) * (r+1))) (by positivity) R
    have q := weight_pos c s (δ := ε / (4 * (1+c) * (r+1))) (by positivity) R
    gcongr
    exact ih (by positivity) (by gcongr) (by positivity)

omit hc in
theorem weight_ge13 (s : ℕ) (hd : δ ∈ Ioc 0 1) : 1 ≤ weight c s δ R := by
  obtain ⟨p,u⟩ := hd
  cases s with
  | zero => rw [weight]; exact (le_div_iff₀ p).2 (by linarith)
  | succ s =>
    rw [weight]
    refine le_trans ?_ (Finset.le_sup' _ (show 0 ∈ Finset.range (R+1) by simp))
    refine one_le_mul_of_one_le_of_one_le (by simp; positivity) (le_trans (by norm_num : (1:ℝ) ≤ 20) (le_max_left ..))

theorem weight_endpoint13 (s : ℕ) (hd : δ ∈ Ioc 0 1) :
    weight c (s+1) δ R = (1+96/δ) * (39 * (13*c+1)^R * (1+c) * weight c s (δ / (4*(1+c)*(R+1))) R) := by
  obtain ⟨p,u⟩ := hd
  have b : 1 ≤ 1+c := by linarith
  have t : (1:ℝ) ≤ R+1 := by simp
  have q : δ / (4*(1+c)*(R+1)) ∈ Ioc (0:ℝ) 1 :=
    ⟨by positivity, (div_le_iff₀ (by positivity)).2 (by nlinarith [one_le_mul_of_one_le_of_one_le b t])⟩
  have a : 1 ≤ 13*c+1 := by linarith
  have l := weight_ge13 R s q (c := c)
  have h : 20 ≤ 39 * (13*c+1)^R * (1+c) * weight c s (δ / (4*(1+c)*(R+1))) R := by
    calc
      (20:ℝ) ≤ 39 * 1 * 1 * 1 := by norm_num
      _ ≤ _ := by gcongr; exact one_le_pow₀ a
  rw [weight]
  apply le_antisymm
  · apply Finset.sup'_le
    intro r hr
    have m : r ≤ R := Nat.lt_succ_iff.mp (Finset.mem_range.mp hr)
    apply mul_le_mul_of_nonneg_left _ (by positivity)
    apply max_le h
    have hl : 0 ≤ weight c s (δ / (4*(1+c)*(R+1))) R := by linarith
    apply mul_le_mul _ _ (weight_pos c s (by positivity) R).le (by positivity)
    · gcongr
    · exact weight_anti13 hc R s q.1 (by gcongr)
  · refine le_trans ?_ (Finset.le_sup' _ (show R ∈ Finset.range (R+1) by simp))
    exact mul_le_mul_of_nonneg_left (le_max_right ..) (by positivity)
#print axioms weight_endpoint13
end RamanujanBound.Descent
