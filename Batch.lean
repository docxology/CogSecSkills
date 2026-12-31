import Mathlib.Data.Nat.Log
import GaussianModel.Ramanujan.LengthCategory.Ultraproduct
open CategoryTheory Filter Topology RamanujanBound
open RamanujanBound.NullSerreQuotient (Q)
namespace Batch
universe u v w
variable {ι : Type w} {𝒰 : Ultrafilter ι} {C : ι → Type u}
  [∀ i, Category.{v} (C i)] [∀ i, Abelian (C i)] [∀ i, SemiLength (C i)]

-- A common row of maps and a finite list of equalities in the quotient.
-- The comparison maps and the two sides of the equations can use different objects.
theorem exactOfTotal {A B : Type} [Fintype A] [Fintype B]
    {X Y : A → BddFamily 𝒰 C} {U V : B → BddFamily 𝒰 C}
    (f : ∀ a, X a ⟶ Y a) (g h : ∀ b, U b ⟶ V b)
    (zero : Tendsto (fun i => (∑ a, isoError ((f a).hom i)) +
        ∑ b, rank ((g b).hom i - (h b).hom i)) 𝒰 (𝓝 0)) :
    (∀ a, IsIso ((Q _).map (f a))) ∧ (∀ b, (Q _).map (g b) = (Q _).map (h b)) := by
  constructor
  · intro a
    apply Ultra.isIso_iff.mpr
    refine squeeze_zero (fun i => isoError_nonneg _) (fun i => ?_) zero
    exact (Finset.single_le_sum (f := fun j => isoError ((f j).hom i))
      (fun j _ => isoError_nonneg _) (Finset.mem_univ a)).trans
      (le_add_of_nonneg_right (Finset.sum_nonneg fun j _ => rank_nonneg _))
  · intro b
    apply Ultra.map_eq_iff.mpr
    refine squeeze_zero (fun i => rank_nonneg _) (fun i => ?_) zero
    exact (Finset.single_le_sum (f := fun j => rank ((g j).hom i - (h j).hom i))
      (fun j _ => rank_nonneg _) (Finset.mem_univ b)).trans
      (le_add_of_nonneg_left (Finset.sum_nonneg fun j _ => isoError_nonneg _))
-- A family indexed by arbitrary colours. Only each fixed colour needs
-- to be eventually present. The comparison error may stay positive.
theorem colours {B : Type} (st : ι → Finset B) (e : ι → ℝ)
    (small : Tendsto e 𝒰 (𝓝 0)) (late : ∀ b, ∀ᶠ i in 𝒰, b ∈ st i)
    {X Y : B → BddFamily 𝒰 C} (g h : ∀ b, X b ⟶ Y b)
    (le : ∀ i, ∀ b ∈ st i, rank ((g b).hom i - (h b).hom i) ≤ e i) :
    ∀ b, (Q _).map (g b) = (Q _).map (h b) := by
  intro b
  apply Ultra.map_eq_iff.mpr
  exact squeeze_zero' (.of_forall fun _ => rank_nonneg _) ((late b).mono fun i hi => le i b hi) small

-- Schedules in HardFields/AllSizes. At stage 2^j the slot t=2^j-1
-- exists for the first time. The same tail works for every finite request.
theorem gates (A : Finset ℕ) :
    ∀ᶠ N : ℕ in atTop, ∀ j ∈ A, ∃ t : Fin N, Nat.log 2 (t.val + 1) = j := by
  rw [eventually_all_finset A]
  intro j _
  filter_upwards [eventually_ge_atTop (2^j)] with N h
  have p : 0 < 2^j := by positivity
  refine ⟨⟨2^j-1,by omega⟩,?_⟩
  change Nat.log 2 (2^j-1+1) = j
  rw [Nat.sub_add_cancel p,Nat.log_pow one_lt_two]

theorem noLastGate (N : ℕ) : ∃ j : ℕ, N < 2^j := ⟨N,N.lt_two_pow_self⟩

#print axioms colours
#print axioms gates
#print axioms noLastGate
#print axioms NullSerreQuotient.isIso_map_iff
#print axioms NullSerreQuotient.map_eq_zero_iff
#print axioms BddFamily.tendsto_rank
#print axioms Ultra.map_eq_iff
#print axioms Ultra.tendsto_isoError
#print axioms Ultra.isIso_iff
#print axioms Ultra.rank_lim
#print axioms Ultra.limNat
#print axioms Ultra.exactAt_lim_iff
#print axioms exactOfTotal
end Batch
