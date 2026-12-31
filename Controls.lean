import Lean
noncomputable section
structure Witness where n : Nat
instance : Nonempty Witness := ⟨⟨7⟩⟩
opaque witness : Witness
#print axioms witness
theorem deliberatelyMissing : False := sorry
#print axioms deliberatelyMissing
theorem reflexive (x : Nat) : x = x := rfl
#print axioms reflexive
