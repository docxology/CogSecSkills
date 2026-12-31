import Joint
namespace Degree
open Finset

-- No independence on the family of labels is assumed. Collisions between
-- neighbours are excluded by recording the entire tuple of coordinates.
theorem product {I : Type} [Fintype I] {C : I → Type}
    (good : ∀ i, Finset (C i)) (d : I → ℕ) (h : ∀ i, (good i).card ≤ d i)
    (J : Type) [Fintype J] (f : J → ∀ i, C i)
    (unique : Function.Injective f) (proj : ∀ j i, f j i ∈ good i) :
    Fintype.card J ≤ ∏ i, d i := by
  classical
  let e : J → ↥(Fintype.piFinset good) := fun j => ⟨f j,Fintype.mem_piFinset.mpr (proj j)⟩
  have he : Function.Injective e := fun _ _ eq => unique (congrArg Subtype.val eq)
  have k := Fintype.card_le_of_injective e he
  rw [Fintype.card_coe,Fintype.card_piFinset] at k
  exact k.trans (Finset.prod_le_prod fun i _ => h i)

-- For every good input point the label is determined by the cell.
-- No representatives are needed on cells made entirely of bad points.
theorem transfer {Ω I T : Type} (label : Ω → Prop) (covered bad : Ω → Prop)
    (cell : Ω → I) (test : T → Ω → Prop)
    (det : ∀ x y, (∀ t, test t x ↔ test t y) → (label x ↔ label y))
    (read : ∀ x y, covered x → covered y → ¬ bad x → ¬ bad y →
      cell x = cell y → ∀ t, test t x ↔ test t y) :
    ∃ s : Set I, ∀ x, covered x → ¬ bad x → (label x ↔ cell x ∈ s) := by
  refine ⟨{i | ∃ y, covered y ∧ ¬ bad y ∧ cell y = i ∧ label y},fun x hx bx => ?_⟩
  exact ⟨fun l => ⟨x,hx,bx,rfl,l⟩,fun ⟨y,hy,by',e,l⟩ => (det y x (read y x hy hx by' bx e)).mp l⟩

-- Incoming neighbours of a cell become outgoing under the inverse.
theorem inverse {Ω I : Type} (p : Equiv.Perm Ω) (c : I → Set Ω)
    (i j : I) :
    (∃ x ∈ c j, p x ∈ c i) ↔ (∃ y ∈ c i, p.symm y ∈ c j) := by
  constructor
  · rintro ⟨x,h,k⟩
    exact ⟨p x,k,by simpa using h⟩
  · rintro ⟨y,h,k⟩
    exact ⟨p.symm y,k,by simpa using h⟩

#print axioms product
#print axioms transfer
#print axioms inverse
end Degree
