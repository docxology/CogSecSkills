import Mathlib.Algebra.Order.GroupWithZero.Basic
import Mathlib.Algebra.Order.Monoid.Unbundled.Pow

-- Abstract form of the all-place test. Input v is the nonzero value of z
-- at a pole, u is the value of a uniformizer, d is the coefficient of D.
theorem allPlaceConflict {G : Type} [GroupWithZero G] [PartialOrder G] [MulRightMono G]
    (v u : G) (d : ℤ) (nz : v ≠ 0) (pole : v⁻¹ < 1) (uniformizer : u < 1)
    (effective : 0 ≤ d) (bound : v ≤ u ^ (-(-d))) : False := by
  have n : (d.toNat : ℤ) = d := Int.toNat_of_nonneg effective
  rw [Int.neg_neg, ← n, zpow_natCast] at bound
  have powers : ∀ k : ℕ, u ^ k ≤ 1 := by
    intro k
    induction k with
    | zero => exact (pow_zero u).le
    | succ k ih =>
      rw [pow_succ]
      exact (mul_le_of_le_one_left' ih).trans uniformizer.le
  have small : v ≤ 1 := bound.trans (powers _)
  have h : v * v⁻¹ ≤ v⁻¹ := mul_le_of_le_one_left' small
  rw [mul_inv_cancel₀ nz] at h
  exact (not_lt_of_ge h) pole

-- In the support-restricted test the same pole may have coefficient zero.
example : ¬ (0 : ℤ) < 0 := lt_irrefl _
#print axioms allPlaceConflict
