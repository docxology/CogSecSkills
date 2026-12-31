-- An abstract simultaneous construction with the original GLN types.
-- Compare Lifting/DeFinetti.lean lines 142-166, GLN 9924a353b78b (Apache 2.0).
import GaussianModel.Ramanujan.Lifting.DepthLimit
noncomputable section
namespace RamanujanBound.Lift
open CategoryTheory Limits
namespace Audit
variable {Λ : Type} [CommRing Λ] {L : Type} [SmallCategory L] [Preadditive L] [Linear Λ L]
    {ν : L → ℝ} {S : Set (ShortComplex L)} {T : ℕ → Lift.Cat Λ}

def Step (ν : L → ℝ) (S : Set (ShortComplex L)) (T : ℕ → Lift.Cat Λ) : Prop :=
  ∀ n (C : Lift.Cat Λ), ∃ (C' : Lift.Cat Λ) (o : L ⥤ ExactLengthFunctor (T (n+1)) C ⥤ T n ⥤ C'),
    o.Additive ∧ o.Linear Λ ∧ (∀ E, IsOp (o.obj E) (ν E)) ∧
    (∀ K ∈ S, ∀ F U, Short (((o.map K.f).app F).app U) (((o.map K.g).app F).app U))

-- Induct on tensor length while retaining all starting levels.
theorem tower (op : Step ν S T) (r n : ℕ) :
    ∃ (C : Lift.Cat Λ) (B : (Fin r → L) ⥤ T n ⥤ C), IsBracket ν S B := by
  induction r generalizing n with
  | zero => exact ⟨T n, _, .nil ν S (T n)⟩
  | succ r ih =>
    obtain ⟨C,B,h⟩ := ih (n+1)
    obtain ⟨D,o,_,_,m,t⟩ := op n C
    exact ⟨D,h.cons o m t⟩

variable {ϖ : Λ} {C₀ : Type} [SmallCategory C₀] [Abelian C₀] [Length C₀]
    (K : Type) [Field K] [Algebra Λ K] [IsLocalization.Away ϖ K]

-- D and the functor are chosen before W, test tuples, and morphisms.
theorem simultaneous (deep : ∀ d, Deep ϖ C₀ (T 0) d) (op : Step ν S T) (r : ℕ) :
    ∃ (D : LenCat K) (G : (Fin r → L) ⥤ C₀ ⥤ D),
      (∀ E, (G.obj E).Additive) ∧
      (∀ E W, len ((G.obj E).obj W) = (∏ i, ν (E i)) * len W) ∧
      (∀ {E E' : Fin r → L} (f g : E ⟶ E') (i : Fin r) (a : Λ),
        g i = a • f i → (∀ j ≠ i, f j = g j) →
        ∀ W, (G.map g).app W = algebraMap Λ K a • (G.map f).app W) ∧
      (∀ {E₁ E₂ E₃ : Fin r → L} (f : E₁ ⟶ E₂) (g : E₂ ⟶ E₃) (i : Fin r) (w),
        ShortComplex.mk (f i) (g i) w ∈ S → (∀ j ≠ i, IsIso (f j) ∧ IsIso (g j)) →
        ∀ W, Short ((G.map f).app W) ((G.map g).app W)) := by
  obtain ⟨C,B,hB⟩ := tower op r 0
  obtain ⟨D,M,_,add,smul,hl,hs⟩ := exists_limit K deep C
  let J := (isLen _ _).lift B fun E => ⟨_, hB.isLen E⟩
  refine ⟨D,J ⋙ M,fun _ => add _,fun E W => hl W (hB.isLen E),?_,?_⟩
  · intro E E' f g i a e u W
    obtain ⟨m,hm⟩ := hB.multilinear E E'
    have x := m.map_update_smul g i a (f i)
    rw [← Function.eq_update_iff.2 ⟨rfl,u⟩, ← e, Function.update_eq_self,hm,hm] at x
    have eq : J.map g = a • J.map f := ObjectProperty.hom_ext _ x
    simp [eq,smul]
  · intro E₁ E₂ E₃ f g i w v a W
    exact hs (f := J.map f) (g := J.map g) (hB.short f g i w v a) W

#print axioms tower
#print axioms simultaneous
#print axioms Lift.exists_limit
#print axioms Lift.deep
#print axioms Lift.IsBracket.cons
end Audit
end RamanujanBound.Lift
