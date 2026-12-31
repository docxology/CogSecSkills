import Init
namespace Fourth
-- Prime valuations in an ordered Hecke composition. M,N are the
-- valuations of m,n; U is that of the product of the two upper-left entries.
def Admissible (M N U A : Nat) : Prop := A ≤ M ∧ A ≤ U ∧ U - A ≤ N
def RangeK (M N U K : Nat) : Prop :=
  K ≤ M ∧ K ≤ N ∧ K ≤ U ∧ K ≤ M + N - U

theorem forward {M N U A : Nat} (h : Admissible M N U A) :
    RangeK M N U (min (U-A) (M-A)) ∧
    min M U - min (U-A) (M-A) = A := by
  unfold Admissible at h
  unfold RangeK
  omega

theorem backward {M N U K : Nat} (bound : U ≤ M + N)
    (h : RangeK M N U K) :
    Admissible M N U (min M U - K) ∧
    min (U - (min M U - K)) (M - (min M U - K)) = K := by
  unfold RangeK at h
  unfold Admissible
  omega

-- Isolate the level and indexing guards in Challenge 18067-70.
def Away {X : Type} (prime : Nat → Prop) (N : Nat) (test : Nat → X → Prop) (a : Nat → X) :=
  ∀ p, prime p → ¬ p ∣ N → test p (a p)
theorem arbitraryAtZero {X : Type} (prime : Nat → Prop) (test : Nat → X → Prop)
    (a : Nat → X) : Away prime 0 test a := by
  intro p _ hp
  exact False.elim (hp (Nat.dvd_zero p))
theorem awayInvariant {X : Type} {prime : Nat → Prop} {test : Nat → X → Prop}
    {N : Nat} {a b : Nat → X} (h : ∀ p, prime p → ¬ p ∣ N → a p = b p) :
    Away prime N test a ↔ Away prime N test b := by
  constructor
  · intro H p t r
    rw [← h p t r]; exact H p t r
  · intro H p t r
    rw [h p t r]; exact H p t r
theorem positiveExcludesZero (N : Nat) (h : 0 < N) : N ≠ 0 := by omega

-- Gamma_0(0) over Z and determinant 1 guarantee the lower-right entry is a unit.
theorem unitEntry (a b c d : Int) (det : a*d-b*c=1) (hz : c=0) :
    ∃ u, u*d=1 := by
  subst c
  exact ⟨a, by simpa using det⟩

#print axioms forward
#print axioms backward
#print axioms arbitraryAtZero
#print axioms awayInvariant
#print axioms unitEntry
#print axioms positiveExcludesZero
end Fourth
