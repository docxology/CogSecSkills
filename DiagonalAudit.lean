import Mathlib.Algebra.Order.Field.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace DiagonalAudit
variable {F X A B : Type} [Field F] [LinearOrder F] [IsStrictOrderedRing F]
-- Agreements modulo one with possibly unequal tolerances.
def near (a b e : F) : Prop := ∃ z : ℤ, -e ≤ a-b-z ∧ a-b-z ≤ e

-- A indexes the first family of tiles, B the second family.
-- After narrowing, the second system agrees exactly with the first tile.
theorem noDiagonal (u : X → F) (small : X → Prop)
    (first : A → X → F) (second : B → X → F)
    (e d : F) (gap : e+d < 1/2)
    (encode : ∀ b, ∃ x, small x ∧ u x = second b x)
    (flip : ∃ a, ∀ x, small x → near (first a x) (u x + 1/2) e)
    (copy : ∀ a, ∃ b, ∀ x, near (second b x) (first a x) d) : False := by
  obtain ⟨a, ha⟩ := flip
  obtain ⟨b, hb⟩ := copy a
  obtain ⟨x, hx, h⟩ := encode b
  obtain ⟨m, m1, m2⟩ := ha x hx
  obtain ⟨n, n1, n2⟩ := hb x
  by_cases pos : 0 ≤ m+n
  · have t : (0:F) ≤ (m:F) + (n:F) := by exact_mod_cast pos
    linarith
  · have t : (m:F) + (n:F) ≤ -1 := by exact_mod_cast (show m+n ≤ -1 from by omega)
    linarith

theorem budget (t A B : ℕ) (h : A*B ≤ t) :
    2^t*(B*(2^t*(A*2^t))) ≤ 16^t := by
  calc
    _ = A*B*(2^t)^3 := by ring
    _ ≤ 2^t*(2^t)^3 := Nat.mul_le_mul_right _ (h.trans (Nat.lt_two_pow_self.le))
    _ = 16^t := by rw [← pow_succ', pow_right_comm]; rfl

-- Sharpness: at two equal errors 1/4 both relations can hold.
theorem quarter : near (1/4:F) (0+1/2) (1/4) ∧ near (0:F) (1/4) (1/4) := by
  constructor <;> refine ⟨0, ?_, ?_⟩ <;> simp only [Int.cast_zero] <;> linarith

#print axioms noDiagonal
#print axioms budget
#print axioms quarter
end DiagonalAudit
