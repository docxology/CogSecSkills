import Mathlib.Order.Filter.AtTopBot.Basic
import Mathlib.Data.Nat.Find

namespace SelectionAudit
open Filter

-- Choose a SINGLE witness per index, from an arbitrary dependent family.
-- The level zero predicate need not be possible at every index.
theorem selectPrefix {I : Type} {X : I → Type} [∀ i, Nonempty (X i)]
    (L : Filter I) (cap : I → ℕ) (escape : Tendsto cap L atTop)
    (ok : ℕ → (i : I) → X i → Prop)
    (finite : ∀ m : ℕ, ∀ᶠ i in L, ∃ x : X i, ∀ k ≤ m, ok k i x) :
    ∃ x : ∀ i, X i, ∀ k, ∀ᶠ i in L, ok k i (x i) := by
  classical
  let admissible (i : I) (m : ℕ) := ∃ x : X i, ∀ k ≤ m, ok k i x
  let last (i : I) := Nat.findGreatest (admissible i) (cap i)
  have pick (i : I) : ∃ x : X i, admissible i (last i) → ∀ k ≤ last i, ok k i x := by
    by_cases h : admissible i (last i)
    · obtain ⟨x,hx⟩ := h
      exact ⟨x,fun _ => hx⟩
    · exact ⟨Classical.arbitrary _,fun a => (h a).elim⟩
  choose x hx using pick
  refine ⟨x,fun k => ?_⟩
  exact ((escape.eventually (eventually_ge_atTop k)).and (finite k)).mono fun i h =>
    hx i (Nat.findGreatest_spec (P := admissible i) h.1 h.2) k
      (Nat.le_findGreatest (P := admissible i) h.1 h.2)

-- A principal one-point filter makes finite feasibility insufficient.
theorem singleton :
    (∀ m : ℕ, ∀ᶠ _ : Unit in pure (), ∃ x : ℕ, ∀ k ≤ m, k ≤ x) ∧
    ¬ (∃ x : Unit → ℕ, ∀ k : ℕ, ∀ᶠ i in pure (), k ≤ x i) := by
  constructor
  · exact fun m => Eventually.of_forall fun _ => ⟨m,fun _ h => h⟩
  · rintro ⟨x,h⟩
    have a : x () + 1 ≤ x () := h (x () + 1)
    omega

-- Even at infinity, changing the order of "eventually" and "for all" fails.
theorem moving :
    (∀ k : ℕ, ∀ᶠ i : ℕ in atTop, k ≤ i) ∧
    ¬ (∀ᶠ i : ℕ in atTop, ∀ k : ℕ, k ≤ i) := by
  refine ⟨eventually_ge_atTop,fun h => ?_⟩
  obtain ⟨i,hi⟩ := h.exists
  exact (Nat.not_succ_le_self i) (hi (i+1))

#print axioms selectPrefix
#print axioms singleton
#print axioms moving
end SelectionAudit
