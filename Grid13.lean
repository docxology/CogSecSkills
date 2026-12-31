import Mathlib.RingTheory.Algebraic.Cardinality
import Mathlib.RingTheory.AlgebraicIndependent.Transcendental
import Mathlib.RingTheory.AlgebraicIndependent.TranscendenceBasis
import Mathlib.Algebra.MvPolynomial.Cardinal
import Mathlib.RingTheory.PowerSeries.NoZeroDivisors
namespace Grid13
open Polynomial in
open Cardinal in
theorem exists_arcs (k : Type) [Field k] [Countable k] : ∃ a : ℕ → PowerSeries k, AlgebraicIndependent k a ∧ ∀ i, (a i).constantCoeff = 0 := by
  obtain ⟨s, h⟩ := exists_isTranscendenceBasis k (PowerSeries k)
  have : Infinite s := not_finite_iff_infinite.1 fun _ => by
    have := h.isAlgebraic
    have c : #(Algebra.adjoin k (.range (Subtype.val : s → _))) ≤ ℵ₀ :=
      (mk_congr h.1.aevalEquiv.toEquiv).ge.trans (MvPolynomial.cardinalMk_le_max.trans (max_le (max_le mk_le_aleph0 mk_le_aleph0) le_rfl))
    have l : #(ℕ → k) ≤ ℵ₀ := (mk_le_of_surjective (f := fun (p : PowerSeries k) n => p.coeff n) fun f => ⟨.mk f, by simp⟩).trans
      ((Algebra.IsAlgebraic.cardinalMk_le_max _ _).trans (max_le c le_rfl))
    rw [← power_def, mk_nat] at l
    exact (cantor' ℵ₀ (one_lt_iff_nontrivial.2 (inferInstance : Nontrivial k))).not_ge l
  let a := Infinite.natEmbedding s
  refine ⟨_, (h.1.comp a a.injective).polynomial_aeval_of_transcendental (f := fun i => X - C (a i).1.constantCoeff) fun i =>
    Polynomial.transcendental _ (by simp) (by simp), by simp⟩

open MvPolynomial

theorem universal (k : Type) [Field k] [Countable k] :
    ∃ t : ℕ × ℕ → PowerSeries k, (∀ i, (t i).constantCoeff = 0) ∧
    (∀ (I : Type) (p : I → MvPolynomial (ℕ × ℕ) k) (f g : MvPolynomial I k),
       aeval (fun i => aeval t (p i)) f = aeval (fun i => aeval t (p i)) g ↔
       aeval p f = aeval p g) ∧
    ∀ (I : Type) (u : I → ℕ × ℕ), AlgebraicIndependent k (t ∘ u) ↔ Function.Injective u := by
  obtain ⟨a,free,z⟩ := exists_arcs k
  let t (i : ℕ × ℕ) := a (Nat.pair i.1 i.2)
  have T : AlgebraicIndependent k t := free.comp (fun i : ℕ × ℕ => Nat.pair i.1 i.2) fun i j e =>
    Prod.ext (Nat.pair_eq_pair.mp e).1 (Nat.pair_eq_pair.mp e).2
  refine ⟨t,fun _ => z _,?_,fun I u => ⟨fun h => Function.Injective.of_comp h.injective, T.comp u⟩⟩
  intro I p f g
  have iden : (aeval t).comp (aeval p) = aeval (fun i => aeval t (p i)) := by ext; simp
  rw [← iden]
  exact (show Function.Injective (aeval t : MvPolynomial (ℕ × ℕ) k →ₐ[k] PowerSeries k) from T).eq_iff

theorem rectangle (k : Type) [Field k] (a b : Bool → PowerSeries k) :
    ¬ AlgebraicIndependent k (fun v : Bool × Bool => a v.1 + b v.2) := by
  intro h
  let f : MvPolynomial (Bool × Bool) k := X (false,false) + X (true,true)
  let g : MvPolynomial (Bool × Bool) k := X (false,true) + X (true,false)
  have e : f = g := (show Function.Injective (aeval (fun v : Bool × Bool => a v.1 + b v.2) :
      MvPolynomial (Bool × Bool) k →ₐ[k] PowerSeries k) from h) (by simp [f,g]; ring)
  have c := congrArg (aeval (fun v : Bool × Bool => if v = (false,false) then (1 : k) else 0)) e
  simp [f,g] at c

#print axioms universal
#print axioms rectangle
end Grid13
