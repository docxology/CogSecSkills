import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.Field.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
open Finset
namespace CasimirAudit
variable {F : Type} [Field F] [CharZero F]

-- Arbitrary translation of the grid. Keep the center fixed during induction.
theorem centered (n : ℕ) (c : F) :
    ∑ i ∈ range n, (c - (i:F))^2 =
      n*(c-((n:F)-1)/2)^2 + ((n:F)^3 - n)/12 := by
  induction n with
  | zero => simp
  | succ n ih => rw [sum_range_succ,ih]; push_cast; ring

theorem rho (n : ℕ) :
    ∑ i ∈ range n, (((n:F)-1)/2 - (i:F))^2 = ((n:F)^3-n)/12 := by
  rw [centered,sub_self]; ring

-- Product order matters. For i<j, p is D_ij D_ji and q is D_ji D_ij.
-- u,v are diagonal first derivatives. r is D_ii D_jj.
theorem pair (p q u v r : F) (bracket : p-q=u-v) :
    p+q = 2*r - 2*(r-q) + (u-v) := by
  rw [← bracket]; ring

-- Use doubled coefficients so that no division is needed in the cancellation.
-- d is the sum of diagonal second derivatives, t the mixed diagonal sum,
-- b the reversed off-diagonal sum, w the sum of all first derivative differences.
theorem eliminate (d t b w e s z k : F)
    (trace : d + 2*t = e)
    (minor : 2*(t-b)-w-k = s)
    (newton : e-s = z) :
    d + 2*b + w = z-k := by
  rw [← newton,← trace,← minor]
  ring

theorem lower {R : Type} [Field R] [LinearOrder R] [IsStrictOrderedRing R]
    (n : ℕ) (imagSq x : R) (hx : x ≤ 0 - imagSq) (hp : 0 ≤ imagSq) :
    ((n:R)^3-n)/24 ≤ ((n:R)^3-n)/24 - x/2 := by linarith

#print axioms centered
#print axioms rho
#print axioms pair
#print axioms eliminate
#print axioms lower
end CasimirAudit
