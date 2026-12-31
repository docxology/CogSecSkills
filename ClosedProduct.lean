import Mathlib.Analysis.Real.Pi.Bounds

namespace AuditGLN

theorem closed_product (A D U : ℝ) (W : ℕ → ℝ → ℝ) (hD : 1 ≤ D)
    (zero : ∀ t, W 0 t = 1 / t)
    (step : ∀ n t, t ∈ Set.Ioc (0:ℝ) 1 →
      W (n+1) t = (1+A/t) * (U * W n (t/D))) (n : ℕ) (t : ℝ)
    (ht : t ∈ Set.Ioc (0:ℝ) 1) :
    W n t = (D*U)^n / t * ∏ j ∈ Finset.range n, (1 + A * D^j / t) := by
  have hp : 0 < D := by linarith
  induction n generalizing t with
  | zero => simp [zero]
  | succ n ih =>
    have sm : t / D ∈ Set.Ioc (0:ℝ) 1 :=
      ⟨div_pos ht.1 hp, (div_le_iff₀ hp).2 (by linarith [ht.2])⟩
    rw [step n t ht, ih _ sm, Finset.prod_range_succ']
    simp only [pow_zero, mul_one, div_div_eq_mul_div, pow_succ]
    ring_nf

#print axioms closed_product
end AuditGLN
