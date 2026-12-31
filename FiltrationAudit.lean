import Mathlib.Algebra.Order.Field.Basic
import Mathlib.Tactic.Linarith

namespace FiltrationAudit
variable {F : Type} [Field F] [LinearOrder F] [IsStrictOrderedRing F]

-- r is rank, d degree, j is join and m meet. Compare the two maximizers
-- of d - t*r by exchanging their join and meet.
theorem nested (s t rx ry rj rm dx dy dj dm : F)
    (lt : s < t) (mono : rm ≤ ry) (rank : rj + rm = rx + ry)
    (degree : dx + dy ≤ dj + dm)
    (first : dj - s*rj ≤ dx - s*rx)
    (second : dm - t*rm ≤ dy - t*ry) : ry = rm := by
  by_contra ne
  have bad := mul_pos (sub_pos.mpr lt) (sub_pos.mpr (lt_of_le_of_ne mono (Ne.symm ne)))
  have h : s * (rj + rm) = s * (rx + ry) := by rw [rank]
  linarith

theorem closedJoin (t rx ry rj rm dx dy dj dm v : F)
    (rank : rj + rm = rx + ry) (degree : dx + dy ≤ dj + dm)
    (x : dx-t*rx = v) (y : dy-t*ry = v)
    (j : dj-t*rj ≤ v) (m : dm-t*rm ≤ v) :
    dj-t*rj = v ∧ dm-t*rm = v := by
  have h : t * (rj + rm) = t * (rx + ry) := by rw [rank]
  constructor <;> linarith

-- Exact Riemann-Roch deficiency squeeze.
-- J is the rank at width w, fixed by widening. L is a larger cut.
theorem deficiency (J W G H P Q K : F)
    (compare : G-H ≤ J-W)
    (dual : K-Q ≤ G) (rr : H-P=K-Q)
    (upper : J ≤ W) : 0 ≤ W-J ∧ W-J ≤ P := by
  constructor <;> linarith

-- Generation of sections. M is the rank lost in the map modulo the low cut.
theorem generation (w v a b h k p q D M : F)
    (left : h-p=D+w*(a+b)) (right : k-q=D+v*(a+b))
    (bound : M ≤ h+(v-w)*b) (nq : 0 ≤ q) :
    (v-w)*a-p ≤ k-M := by linarith

-- Defect inequality for any two consecutive partition points.
theorem telescope (g h : ℕ → F)
    (step : ∀ i, g i - g (i+1) ≤ h i - h (i+1)) (n : ℕ) :
    g 0 - h 0 ≤ g n - h n := by
  induction n with
  | zero => exact le_rfl
  | succ n ih => linarith [step n]

#print axioms nested
#print axioms closedJoin
#print axioms deficiency
#print axioms generation
#print axioms telescope
end FiltrationAudit
