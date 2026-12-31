import Mathlib.Tactic.Ring

namespace OrbitalAudit
variable {R : Type} [CommRing R]
def norm (c a b : R) := a*b-c*(a-b)^2
def P (c s a : R) := norm c a (s-a)

theorem trace (c a b : R) : P c (a+b) a = norm c a b := by
  simp [P]

-- Matrix U* diag(t,w) U has off-diagonal coordinates ta,tb and
-- final diagonal w+t N(a,b). Their determinant is unchanged.
theorem determinant (c t w a b : R) :
    t*(w+t*norm c a b)-norm c (t*a) (t*b) = t*w := by
  unfold norm
  ring

theorem linearization (c s a v : R) :
    P c s (a+v) = P c s a + (1+4*c)*((s-2*a)*v-v^2) := by
  unfold P norm
  ring

-- This descent involves no division by 2.
theorem singular (c r p S z : R) :
    P c (2*r+p*S) (r+p*z) = r*(r+p*S)+p^2*P c S z := by
  unfold P norm
  ring

theorem defect (u v p a b e : R) :
    (u+p*a)-e*(v+p*b) = (u-e*v)+p*(a-e*b) := by ring

-- Stability under a two-step recursion. The input rules are hypotheses,
-- not an assumption that every residue system satisfies Hensel lifting.
theorem twoStep (Q : Nat → Prop) (one : Q 1) (two : Q 2)
    (lift : ∀ k, Q (k+1) → Q (k+3)) (k : Nat) : Q (k+1) := by
  induction k using Nat.strong_induction_on with
  | h k ih =>
    cases k with
    | zero => exact one
    | succ k =>
      cases k with
      | zero => exact two
      | succ k => exact lift k (ih k (by omega))

#print axioms trace
#print axioms determinant
#print axioms linearization
#print axioms singular
#print axioms defect
#print axioms twoStep
end OrbitalAudit
