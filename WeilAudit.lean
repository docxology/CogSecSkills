import Mathlib.Algebra.Order.Field.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace WeilAudit
variable {F : Type} [Field F] [LinearOrder F] [IsStrictOrderedRing F]

-- Separate the normalization from the choice of scale. No sign on D.
theorem heights (s h μ X D : F) (normalized : s * ((1+h)*μ) = 1) :
    s * (μ+D*s) + s*h*X*(μ+D*(s*h)) =
    s^2 * ((1+h)*μ^2 + D + h*X*((1+h)*μ^2+D*h)) := by
  calc
    _ = s*(μ*(s*((1+h)*μ))+D*s) + s*h*X*(μ*(s*((1+h)*μ))+D*(s*h)) := by rw [normalized]; ring
    _ = _ := by ring

theorem loss (r u C A : F) (hr : 0 < r) (hu : 0 < u) :
    C * ((1/r)^2 / u + 1/(u*r^2)) * A = (1/r)*(2*C*A/u/r) := by
  field_simp
  <;> ring

theorem envelope (r μ D E : F) (hr : 1 ≤ r) (he : 3*μ^2+2*D ≤ E) :
    (1+1/r)*μ^2 + D + (1/r)*r^2*((1+1/r)*μ^2+D*(1/r))
      ≤ (1/r)*(μ^2*r^2 + E*r) := by
  have p : 0 < r := lt_of_lt_of_le one_pos hr
  have slack := mul_nonneg (sub_nonneg.mpr he) p.le
  have extra := mul_nonneg (sub_nonneg.mpr hr) (sq_nonneg μ)
  field_simp
  <;> linarith

theorem restore (r T W M C D : F) (hr : 0 < r) (hc : 0 ≤ C)
    (hs : T-W*(C/r) ≤ M*r^2+C*r) (hw : W ≤ D*r^2) :
    T ≤ M*r^2+(C+D*C)*r := by
  have a := mul_le_mul_of_nonneg_right hw (div_nonneg hc hr.le)
  have b : D*r^2*(C/r) = D*C*r := by field_simp
  rw [b] at a
  linarith

theorem sparse (N L C R : F) (h : N * (L/2) ≤ C*R) :
    N*L ≤ 2*C*R := by linarith

#print axioms heights
#print axioms loss
#print axioms envelope
#print axioms restore
#print axioms sparse
end WeilAudit
