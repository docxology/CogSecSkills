import Closure
noncomputable section
namespace Border
open RamanujanBound.HardFields.Witness
variable (K : Type) [Field K]
abbrev M := Fin 4 → Fin 4 → K
def block (A : M K) : Prop := ∀ i j, 2 ≤ i.val ∨ 2 ≤ j.val → A i j = 0
def two : Set (M K) := {X | ∃ (A : M K) (u v w z : Fin 4 → K),
    block K A ∧ ∀ i j, X i j = A i j + u i * v j + w i * z j}
def entry (a b : Fin 4) : M K := fun i j => if i=a ∧ j=b then 1 else 0
def flip : M K := entry K 0 0 + entry K 1 2 + entry K 2 1 + entry K 3 3

theorem line (t : K) (h : t ≠ 0) : flip K + t • entry K 2 2 ∈ two K := by
  refine ⟨entry K 0 0 - t⁻¹ • entry K 1 1,
    (fun i => if i=1 then 1 else if i=2 then t else 0),
    (fun i => if i=1 then t⁻¹ else if i=2 then 1 else 0),
    (fun i => if i=3 then 1 else 0), (fun i => if i=3 then 1 else 0), ?_,?_⟩
  · intro i j d
    simp only [Pi.sub_apply, Pi.smul_apply,smul_eq_mul,entry]
    split_ifs <;> first | omega | ring
  · intro i j
    fin_cases i <;> fin_cases j <;> simp [flip,entry,h]

theorem limit [Infinite K] : flip K ∈ zariskiClosure₂ K (two K) :=
  mem_zariskiClosure_of_line (y := entry K 2 2) fun t h => subset_zariskiClosure (line K t h)

-- The 3 by 3 minor on indices 1,2,3 is -1 for every exact correction.
theorem obstruction (A : M K) (h : block K A) :
    let Y := flip K - A
    Y 1 1 * (Y 2 2 * Y 3 3 - Y 2 3 * Y 3 2) -
    Y 1 2 * (Y 2 1 * Y 3 3 - Y 2 3 * Y 3 1) +
    Y 1 3 * (Y 2 1 * Y 3 2 - Y 2 2 * Y 3 1) = -1 := by
  simp [flip,entry, h 2 2 (by decide), h 3 3 (by decide), h 2 3 (by decide),
    h 3 2 (by decide), h 1 2 (by decide), h 2 1 (by decide), h 3 1 (by decide), h 1 3 (by decide)]

theorem no_exact : flip K ∉ two K := by
  rintro ⟨A,u,v,w,z,h,e⟩
  have q := obstruction K A h
  have de (i j) : (flip K - A) i j = u i * v j + w i * z j := by
    rw [Pi.sub_apply, Pi.sub_apply,e]; ring
  dsimp only at q
  simp only [de] at q
  have eq : (0 : K) = -1 := by rw [← q]; ring
  exact neg_ne_zero.mpr one_ne_zero eq.symm
#print axioms line
#print axioms limit
#print axioms obstruction
#print axioms no_exact
end Border
