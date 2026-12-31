import Assembly
noncomputable section
namespace Window
open FibreAudit
variable {ι κ α : Type}

-- Each homogeneous law is an equation in a finite set of coordinates.
def laws (s : κ → Finset ι) (p : κ → Space ι) : Submodule ℝ (Space ι) where
  carrier := {x | ∀ k, probe (s k) (p k) x = 0}
  zero_mem' := by intro k; simp
  add_mem' := by intro x y a b k; rw [map_add, a k, b k, add_zero]
  smul_mem' := by intro c x a k; rw [map_smul, a k, smul_zero]

theorem closed (s : κ → Finset ι) (p : κ → Space ι) :
    IsClosed (laws s p : Set (Space ι)) := by
  change IsClosed {x | ∀ k, probe (s k) (p k) x = 0}
  rw [Set.ofPred_forall]
  apply isClosed_iInter
  intro k
  exact isClosed_eq (show Continuous (probe (s k) (p k)) from
    continuous_finsetSum _ fun i _ => continuous_const.mul (continuous_apply i)) continuous_const

def shift (r : ι → ι) : Module.End ℝ (Space ι) where
  toFun y i := y (r i)
  map_add' := by intros; rfl
  map_smul' := by intros; rfl

def diff (t : Finset α) (r : α → ι → ι) (w : α → ℤ) : Module.End ℝ (Space ι) :=
  ∑ j ∈ t, (w j : ℝ) • shift (r j)

theorem cont (t : Finset α) (r : α → ι → ι) (w : α → ℤ) : Continuous (diff t r w) := by
  rw [diff, LinearMap.coe_sum,Finset.sum_fn]
  exact continuous_finsetSum t fun j _ =>
    (show Continuous (shift (r j)) from continuous_pi fun i => continuous_apply (r j i)).const_smul (w j : ℝ)

theorem through (t : Finset α) (r : α → ι → ι) (w : α → ℤ)
    (f : Space ι →ₗ[ℝ] ℝ) (x : Space ι) :
    f (diff t r w x) = ∑ j ∈ t, w j • f (fun i => x (r j i)) := by
  simp only [diff, LinearMap.sum_apply, LinearMap.smul_apply, map_sum, map_zsmul, Int.cast_smul_eq_zsmul]
  rfl

-- Evaluation is only specified on the coordinates that occur in symbols.
-- No support bound is needed on the unrestricted sequence outside them.
theorem restricted (s : κ → Finset ι) (p : κ → Space ι) (b : Space ι)
    (t : Finset α) (r : α → ι → ι) (w : α → ℤ)
    (A : Set ι) (L X : ℕ → Space ι) (same : ∀ n i, i ∈ A → L n i = X n i)
    (near : ∀ δ : ℝ, 0 < δ → ∃ W : ℝ, ∀ n (f : Space ι →ₗ[ℝ] ℝ) (a c : ℝ),
      (∀ y, (∀ k, probe (s k) (p k) y = 0) → (∀ i, |y i| ≤ b i) →
        |f y| ≤ a ∧ |∑ j ∈ t, w j • f (fun i => y (r j i))| ≤ c) →
      |f (X n)| ≤ δ*a + W*c)
    (E : (ℕ → Space ι) → ℂ)
    (congr : ∀ S T, (∀ n i, i ∈ A → S n i = T n i) → E S = E T)
    (bound : ∃ K : ℝ, ∀ S, (∀ n, S n ∈ Box (laws s p) b) → ‖E S‖ ≤ K)
    (ann : ∀ S T : ℕ → Space ι, (∀ n, S n ∈ Box (laws s p) b) →
      (∀ n, T n ∈ Box (laws s p) b) → ∀ δ W : ℝ,
      E (fun n => δ • S n + W • diff t r w (T n)) = δ * E S) :
    E L = 0 := by
  rw [congr L X same]
  apply vanishing (compact_box _ (closed s p) b) (segment_box _ _) (symmetric_box _ _) (cont t r w) _ E bound ann
  intro δ pos
  obtain ⟨W,h⟩ := near δ pos
  refine ⟨W, fun n u v a c H => h n (probe u v) a c ?_⟩
  intro y eq le
  rw [← through]
  exact H y ⟨eq,le⟩

#print axioms closed
#print axioms cont
#print axioms through
#print axioms restricted
end Window
