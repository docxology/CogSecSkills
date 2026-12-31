import Mathlib.Analysis.Complex.Exponential
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.FieldSimp
namespace Hard
-- The two reductions fit in the common height.
theorem fit (a b t : ℕ) (h : a*b ≤ t) :
    2^t * (b * (2^t * (a * 2^t))) ≤ 16^t := by
  calc _ = (a*b) * (2^t)^3 := by ring
       _ ≤ 2^t * (2^t)^3 := Nat.mul_le_mul_right _ (h.trans t.lt_two_pow_self.le)
       _ = _ := by rw [← pow_succ',pow_right_comm]; rfl

-- A zero increment would invalidate the diagonal contradiction.
theorem diagonal (p : ℕ) (hp : 1 < p) (u v w : ℝ) (i j : ℤ)
    (h : v - (u+1) = i * (p : ℝ)) (k : w-v = j * (p : ℝ)) (e : w = u) : False := by
  have l : ((-(i+j) : ℤ) : ℝ) * p = 1 := by push_cast; linarith
  have z : -(i+j) * (p : ℤ) = 1 := by exact_mod_cast l
  have a : 1 < (p : ℤ) := by exact_mod_cast hp
  rcases le_or_gt (-(i+j)) 0 with n|n
  · linarith [mul_nonpos_of_nonpos_of_nonneg n (Int.natCast_nonneg p)]
  · have b : 1 ≤ -(i+j) := n
    linarith [mul_le_mul_of_nonneg_right b (Int.natCast_nonneg p)]

-- Keep the endpoints and the small-list condition together.
theorem strip {n q e c r L ε : ℝ} (lo : 7 ≤ n*e) (hi : n*e ≤ 8)
    (qn : n ≤ q) (nq : q ≤ 2*n) (he : 0 < e) (hn : 0 ≤ n)
    (hr : 0 ≤ r) (h : c*r^2 ≤ e) (eps : ε^2 ≤ c/8)
    (l : L ≤ ε * Real.sqrt n) :
    7 ≤ q*e ∧ q*e ≤ 16 ∧ L*r ≤ 1 := by
  refine ⟨lo.trans (mul_le_mul_of_nonneg_right qn he.le),?_,?_⟩
  · linarith [mul_le_mul_of_nonneg_right nq he.le]
  apply (mul_le_mul_of_nonneg_right l hr).trans
  have a : (ε * Real.sqrt n * r)^2 ≤ 1 := by
    rw [mul_pow,mul_pow,Real.sq_sqrt hn]
    linarith [mul_le_mul_of_nonneg_right eps (mul_nonneg hn (sq_nonneg r)),
      mul_le_mul_of_nonneg_left h hn]
  nlinarith

-- Rank normalization through the measured space and the nonzero subquotient.
theorem excess {ε n u w r s c x : ℝ} (pos : 0 < ε) (hn : 0 < n)
    (hc : 0 < c) (large : ε*n^2 ≤ r) (small : s ≤ 1)
    (hu : u = r/c) (hw : w = s/c) (cap : u ≤ n^2*w)
    (transfer : u ≤ x*w) : 0 < w ∧ ε*n^2 ≤ x := by
  have ep : 0 < ε*n^2 := by positivity
  have a : 0 < u := hu.symm ▸ div_pos (ep.trans_le large) hc
  have p : 0 < w := pos_of_mul_pos_right (a.trans_le cap) (sq_nonneg n)
  refine ⟨p, le_of_mul_le_mul_right (le_trans ?_ transfer) p⟩
  rw [hw,hu,← mul_div_assoc]
  exact div_le_div_of_nonneg_right ((mul_le_of_le_one_right ep.le small).trans large) hc.le

-- If all word matrices vanish on a rectangle, the exchange minor is an identity.
theorem minor {I R C D J : Type} [DecidableEq I] [DecidableEq D] (s : Finset J)
    (r : R → I) (c : C → I) (ir : Function.Injective r) (ic : Function.Injective c)
    (W : J → I → I → ℤ) (A : J → I × D → I × D → ℤ)
    (z : ∀ j ∈ s, ∀ a b, W j (r a) (c b) = 0)
    (x y : R × C × D) [DecidableEq (R × C × D)] :
    (if (r x.1,c x.2.1,x.2.2) = (r y.1,c y.2.1,y.2.2) then (1:ℤ) else 0) -
    (∑ j ∈ s, W j (r x.1) (c y.2.1) * A j (c x.2.1,x.2.2) (r y.1,y.2.2)) =
    if x = y then 1 else 0 := by
  rw [Finset.sum_eq_zero (fun j m => by rw [z j m,zero_mul]),sub_zero]
  simp only [Prod.mk.injEq,ir.eq_iff,ic.eq_iff,← Prod.ext_iff]
#print axioms fit
#print axioms diagonal
#print axioms strip
#print axioms excess
#print axioms minor
end Hard
