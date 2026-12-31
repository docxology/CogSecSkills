import Mathlib.Algebra.Order.Field.Basic
import Mathlib.Algebra.Order.Archimedean.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace GrowthAudit
variable {R : Type} [Field R] [LinearOrder R] [IsStrictOrderedRing R]

-- The scalar comparison through scaled moments, without any positivity of
-- the functional. b and a bound the two neighboring moments.
theorem adjacent (x b a C t : R) (bt : b ≤ C*t) (at' : a ≤ C*t)
    (triangle : x ≤ b+a) : x ≤ 2*C*t := by linarith

-- Uniform error on the lower side, using a separate inductive inequality.
theorem lowerPoly (y : R) (p : 0 ≤ y) (m : ℕ) :
    (1+(m:R)*(1-y))*y^m ≤ 1 := by
  induction m with
  | zero => simp
  | succ m ih =>
    rw [pow_succ, Nat.cast_succ]
    have h := mul_nonneg (mul_nonneg (show 0 ≤ (m:R)+1 by exact add_nonneg (Nat.cast_nonneg _) zero_le_one)
      (sq_nonneg (1-y))) (pow_nonneg p m)
    linarith

theorem lower (y u : R) (p : 0 ≤ y) (l : y ≤ 1) (m : ℕ)
    (approx : 1-u ≤ y^m) (unit : u ≤ 1) :
    0 ≤ (m:R)*(1-y)*(1-u) ∧ (m:R)*(1-y)*(1-u) ≤ 1 := by
  have b := mul_nonneg (Nat.cast_nonneg (α:=R) m) (sub_nonneg.mpr l)
  exact ⟨mul_nonneg b (sub_nonneg.mpr unit), (mul_le_mul_of_nonneg_left approx b).trans
    (by linarith [lowerPoly y p m, pow_nonneg p m])⟩

theorem upper (y u : R) (p : 1 ≤ y) (m : ℕ)
    (pos : 0 ≤ u) (approx : (1+y^m)*u ≤ 1) :
    0 ≤ (m:R)*(y-1)*u ∧ (m:R)*(y-1)*u ≤ 1 := by
  have g : (m:R)*(y-1)+1 ≤ y^m := by
    clear approx
    induction m with
    | zero => simp
    | succ m ih =>
      rw [pow_succ,Nat.cast_succ]
      linarith [mul_le_mul_of_nonneg_right ih (zero_le_one.trans p),
        mul_nonneg (Nat.cast_nonneg (α:=R) m) (sq_nonneg (y-1))]
  exact ⟨mul_nonneg (mul_nonneg (Nat.cast_nonneg _) (sub_nonneg.mpr p)) pos,
    (mul_le_mul_of_nonneg_right (by linarith : (m:R)*(y-1) ≤ 1+y^m) pos).trans approx⟩

-- The root equation gives a bound B for every power along a progression.
theorem noEscape [Archimedean R] {x B : R} (n : ℕ) (pos : 0 < n)
    (bounds : ∀ k : ℕ, x^(n*k) ≤ B) : x ≤ 1 := by
  by_contra! h
  obtain ⟨k,hk⟩ := pow_unbounded_of_one_lt B (one_lt_pow₀ h pos.ne')
  rw [← pow_mul] at hk
  exact hk.not_ge (bounds k)

theorem productGuard {x p : R} (nn : 0 ≤ x) (upper : x ≤ 1) (rest : p ≤ 1)
    (product : x*p=1) : x=1 :=
  upper.antisymm (by linarith [mul_le_mul_of_nonneg_left rest nn])

#print axioms adjacent
#print axioms lowerPoly
#print axioms lower
#print axioms upper
#print axioms noEscape
#print axioms productGuard
end GrowthAudit
