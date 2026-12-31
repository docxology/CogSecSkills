import Mathlib.Analysis.Complex.Exponential
import Mathlib.Tactic.Module
import Mathlib.Tactic.LinearCombination
import Mathlib.Topology.Order.IntermediateValue
noncomputable section
namespace Transfer
open Filter Topology
variable {𝕜 : Type} [Field 𝕜] [TopologicalSpace 𝕜] [IsTopologicalRing 𝕜] [T2Space 𝕜]
variable {V : Type} [AddCommGroup V] [Module 𝕜 V]

-- No continuity of the test functional is assumed. The convergence of the
-- finitely many scalar coefficients suffices.
omit [T2Space 𝕜] in
theorem finite_limit {ι : Type} (t : Finset ι) (u : ι → V) (a : ℕ → ι → 𝕜) (b : ι → 𝕜)
    (f : V →ₗ[𝕜] 𝕜) {l : Filter ℕ} (h : ∀ i ∈ t, Tendsto (a · i) l (𝓝 (b i))) :
    Tendsto (fun n => f (∑ i ∈ t, a n i • u i)) l (𝓝 (f (∑ i ∈ t, b i • u i))) := by
  simp only [map_sum,map_smul,smul_eq_mul]
  exact tendsto_finsetSum _ fun i hi => (h i hi).mul_const _

-- Normalized operators congruent to the identity one level down.
omit [IsTopologicalRing 𝕜] in
theorem descend (B : ℕ → Submodule 𝕜 V) (base : B 0 = ⊥)
    (T : ℕ → Module.End 𝕜 V) (θ : Module.End 𝕜 V) (comm : ∀ n x, θ (T n x) = T n (θ x))
    (low : ∀ n j x, x ∈ B (j+1) → T n x - x ∈ B j)
    (f g : V →ₗ[𝕜] 𝕜) {l : Filter ℕ} [l.NeBot]
    (lim : ∀ x, Tendsto (fun n => f (T n x)) l (𝓝 (g x)))
    (zero : ∀ x, θ x = 0 → g x = 0) (j : ℕ) (x : V) (hx : x ∈ B j) (h : θ x = 0) :
    f x = 0 := by
  induction j generalizing x with
  | zero =>
    rw [base,Submodule.mem_bot] at hx
    simp [hx]
  | succ j ih =>
    have e (n) : f (T n x) = f x := by
      rw [← sub_eq_zero,← map_sub]
      exact ih _ (low n j x hx) (by simp [comm,h])
    exact (tendsto_nhds_unique (tendsto_const_nhds.congr (fun n => (e n).symm)) (lim x)).trans (zero _ h)

omit [TopologicalSpace 𝕜] [IsTopologicalRing 𝕜] [T2Space 𝕜]
-- Independent list proof. Equal degrees remain distinct positions.
variable {I : Type} (A T : I → Module.End 𝕜 V)
def diff (l : List I) (x : V) := (l.map (fun i => 1 - T i)).prod x

theorem commute_diff (h : ∀ i j x, A j (T i x) = T i (A j x)) (i : I) (l : List I) (x : V) :
    (l.map A).prod (x - T i x) = (l.map A).prod x - T i ((l.map A).prod x) := by
  induction l with
  | nil => simp
  | cons j l ih => rw [List.map_cons,List.prod_cons,Module.End.mul_apply,ih,map_sub,h]; rfl

theorem twists (comm : ∀ i j x, A j (T i x) = T i (A j x))
    (ker : ∀ i x, A i x = 0 → T i x = x)
    (l : List I) (x : V) (hx : (l.map A).prod x = 0) :
    diff T l.reverse x = 0 := by
  induction l generalizing x with
  | nil => simpa [diff] using hx
  | cons i l ih =>
    simp only [List.map_cons,List.prod_cons,Module.End.mul_apply] at hx
    have h := ih (x - T i x) (by rw [commute_diff A T comm,ker i _ hx,sub_self])
    simpa [diff] using h

-- Total variation on a partition for real charges bounded on every union.
theorem variation {ι : Type} (s : Finset ι) (a : ι → ℝ) (b : ℝ)
    (h : ∀ t ⊆ s, |∑ i ∈ t, a i| ≤ b) :
    ∑ i ∈ s, |a i| ≤ 2*b := by
  let P := fun i => 0 ≤ a i
  let : DecidablePred P := fun i => inferInstanceAs (Decidable (0 ≤ a i))
  have u := (abs_le.mp (h _ (Finset.filter_subset P s))).2
  have v := (abs_le.mp (h _ (Finset.filter_subset (fun i => ¬ P i) s))).1
  rw [← Finset.sum_filter_add_sum_filter_not s P]
  have e : ∑ i ∈ s with P i, |a i| = ∑ i ∈ s with P i, a i :=
    Finset.sum_congr rfl fun i hi => abs_of_nonneg (Finset.mem_filter.mp hi).2
  have e' : ∑ i ∈ s with ¬P i, |a i| = -(∑ i ∈ s with ¬P i, a i) := by
    rw [← Finset.sum_neg_distrib]
    exact Finset.sum_congr rfl fun i hi => abs_of_neg (lt_of_not_ge (Finset.mem_filter.mp hi).2)
  rw [e,e']
  linarith

#print axioms finite_limit
#print axioms descend
#print axioms commute_diff
#print axioms twists
#print axioms variation
end Transfer
