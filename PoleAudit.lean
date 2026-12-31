import Init
namespace PoleAudit

-- On the aligned lattice let m=s+z+i/2 be integral. Then the Gamma
-- argument is max(m,m-i) and the dual argument is 1-min(m,m-i).
def hit (p : Prop) [Decidable p] : Nat := if p then 1 else 0
def front (i m : Int) : Nat := hit (m ≤ 0 ∧ m ≤ i)
def back (i m : Int) : Nat := hit (1 ≤ m ∧ i < m)
def extra (i m : Int) : Nat := hit (i = 0 ∧ m = 0)
theorem balance (i m : Int) :
    front i m + 1 = back i m + hit (m ≤ 0) + hit (m ≤ i) := by
  unfold front back hit
  repeat' first | split | omega
theorem shift (i m : Int) :
    front i m + front i (m+1) = front (i+1) (m+1) + front (i-1) m + extra i m ∧
    back i m + back i (m+1) = back (i+1) (m+1) + back (i-1) m + extra i m := by
  constructor
  · unfold front extra hit
    repeat' first | split | omega
  · unfold back extra hit
    repeat' first | split | omega

theorem three (i m : Int) (strip : -2 < 2*m-i) (pole : front i m = 1) :
    (i=0 ∧ m=0) ∨ (i=1 ∧ m=0) ∨ (i= -1 ∧ m= -1) := by
  unfold front hit at pole
  split at pole <;> omega

theorem boundary : front 0 (-1) = 1 ∧ front 2 0 = 1 ∧ front (-2) (-2) = 1 ∧
    front 0 0 + front 0 1 ≠ front 1 1 + front (-1) 0 := by decide

#print axioms balance
#print axioms shift
#print axioms three
#print axioms boundary
end PoleAudit
