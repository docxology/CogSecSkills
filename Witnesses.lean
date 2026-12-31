import Mathlib.Data.Fin.VecNotation
import Mathlib.Data.Setoid.Basic

noncomputable section
namespace Review
variable {Ω ι : Type}

def IsChart (q : ι → Setoid Ω) : Prop := Function.Bijective fun x k => Quotient.mk (q k) x
def complete (q : Setoid Ω) : Fin 2 → Setoid Ω := ![q, Classical.epsilon fun r => IsChart ![q, r]]

def unequal : Setoid (Fin 3) := Setoid.ker fun i => decide (i = 2)

theorem noComplement (r : Setoid (Fin 3)) : ¬IsChart ![unequal, r] := by
  intro H
  have allSame (x : Fin 3) : Quotient.mk r 2 = Quotient.mk r x := by
    obtain ⟨z,h⟩ := H.2 (fun k => Quotient.mk (![unequal,r] k) (if k.val = 0 then 2 else x))
    have hz : Quotient.mk unequal z = Quotient.mk unequal 2 := congrFun h 0
    have e : decide (z = 2) = decide ((2 : Fin 3) = 2) := Quotient.exact hz
    have he : z = 2 := of_decide_eq_true (e.trans (by decide))
    subst z
    exact congrFun h 1
  have ne : (0 : Fin 3) ≠ 1 := by decide
  apply ne
  apply H.1
  funext k
  have cases : k = 0 ∨ k = 1 := (show ∀ i : Fin 2, i = 0 ∨ i = 1 by decide) k
  rcases cases with h|h
  · subst k
    exact (show Quotient.mk unequal 0 = Quotient.mk unequal 1 from
      Quotient.sound (show decide ((0 : Fin 3) = 2) = decide ((1 : Fin 3) = 2) by decide))
  · subst k
    exact (allSame 0).symm.trans (allSame 1)

theorem completionFails : ¬IsChart (complete unequal) := noComplement _
#print axioms completionFails

-- Abstract logical form of both rank branches of C8225-8230.
def pairConditions (n m : Nat) (lower : Prop)
    (equal : ∀ k : Nat, n = k + 1 → m = k + 1 → Prop) : Prop :=
  (m < n → lower) ∧ ∀ k (h : n = k + 1) (h' : m = k + 1), equal k h h'

theorem reversedUnconstrained (n m : Nat) (rev : n < m ∨ (n = 0 ∧ m = 0))
    (lower : Prop) (equal : ∀ k : Nat, n = k + 1 → m = k + 1 → Prop) :
    pairConditions n m lower equal := by
  constructor
  · intro h; omega
  · intro k h h'; omega

theorem orderedRejectsFalse (n m : Nat) (pos : 0 < m) (ord : m ≤ n) :
    ¬pairConditions n m False (fun _ _ _ => False) := by
  intro h
  by_cases he : m = n
  · exact h.2 (m-1) (by omega) (by omega)
  · exact h.1 (by omega)

#print axioms reversedUnconstrained
#print axioms orderedRejectsFalse
end Review
