-- Definitions copied from GLN 9924a353b78b, FarMatrices/Defs.lean 3-17 (Apache 2.0).
import Mathlib.LinearAlgebra.Matrix.Rank
import Mathlib.LinearAlgebra.Matrix.Kronecker
import Mathlib.Algebra.Polynomial.Roots
import Mathlib.Algebra.MvPolynomial.Eval
import Mathlib.Basic.Real.Basic
namespace RamanujanBound.HardFields

open Kronecker

variable (K : Type) [Field K] {ι : Type} [Fintype ι] [DecidableEq ι]

variable (ι) in
def exchange (d : Type) [DecidableEq d] : Matrix (ι × ι × d) (ι × ι × d) K :=
  .of fun a b => if a = (b.2.1, b.1, b.2.2) then 1 else 0

def IsFar (ε : ℝ) (𝓛 : Finset (Matrix ι ι ℤ)) : Prop :=
  ∀ (d : Type) [Fintype d] [DecidableEq d] [Nonempty d], ∃ f : MvPolynomial ((ι × ι × d) × ι × ι × d) K,
    f.eval (fun a => exchange K ι d a.1 a.2) ≠ 0 ∧
    ∀ (α : Matrix ι ι ℤ → Matrix (ι × d) (ι × d) K) (E : Matrix (ι × ι × d) (ι × ι × d) K),
      (E.rank : ℝ) ≤ ε * Fintype.card (ι × ι × d) → f.eval (fun a => (∑ w ∈ 𝓛, w.map (Int.cast : ℤ → K) ⊗ₖ α w + E) a.1 a.2) = 0

variable {K}

theorem polynomial_curve {I : Type} [Infinite K] (P : I → Polynomial K)
    (f : MvPolynomial I K) (zero : ∀ t : K, t ≠ 0 → f.eval (fun i => (P i).eval t) = 0) :
    f.eval (fun i => (P i).eval 0) = 0 := by
  obtain ⟨q,e⟩ : ∃ q : Polynomial K, ∀ t, f.eval (fun i => (P i).eval t) = q.eval t := by
    clear zero
    induction f using MvPolynomial.induction_on with
    | C a => exact ⟨.C a,by simp⟩
    | add f g u v =>
      obtain ⟨p,hp⟩ := u
      obtain ⟨q,hq⟩ := v
      exact ⟨p+q,by simp [hp,hq]⟩
    | mul_X f i u =>
      obtain ⟨p,hp⟩ := u
      exact ⟨p * P i,by simp [hp]⟩
  have a : q = 0 := q.eq_zero_of_infinite_isRoot
    ((Set.finite_singleton (0 : K)).infinite_compl.mono fun t ht => (e t).symm.trans (zero t ht))
  rw [e,a,Polynomial.eval_zero]

-- The residual factors and word coefficients can have poles individually.
-- Only the entire reconstructed matrix must admit polynomial entries.
theorem no_separator [Infinite K] {d : Type} [Fintype d] [DecidableEq d] [Nonempty d]
    {ε : ℝ} {𝓛 : Finset (Matrix ι ι ℤ)} {b : ℕ}
    (budget : (b : ℝ) ≤ ε * Fintype.card (ι × ι × d))
    (P : ((ι × ι × d) × (ι × ι × d)) → Polynomial K)
    (atZero : ∀ a, (P a).eval 0 = exchange K ι d a.1 a.2)
    (atUnits : ∀ t : K, t ≠ 0 →
      ∃ (α : Matrix ι ι ℤ → Matrix (ι × d) (ι × d) K)
        (L : Matrix (ι × ι × d) (Fin b) K) (R : Matrix (Fin b) (ι × ι × d) K),
        ∀ a, (P a).eval t = (∑ w ∈ 𝓛, w.map (Int.cast : ℤ → K) ⊗ₖ α w + L * R) a.1 a.2) :
    ¬ IsFar K ε 𝓛 := by
  intro h
  obtain ⟨f,ne,hf⟩ := h d
  apply ne
  rw [← funext atZero]
  apply polynomial_curve P f
  intro t n
  obtain ⟨α,L,R,e⟩ := atUnits t n
  rw [funext e]
  apply hf
  have r := (Matrix.rank_mul_le_left L R).trans (L.rank_le_card_width.trans (Fintype.card_fin b).le)
  exact le_trans (Nat.cast_le.mpr r) budget

#print axioms polynomial_curve
#print axioms no_separator
end RamanujanBound.HardFields
