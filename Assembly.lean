import FibreAudit
import Transfer
noncomputable section
namespace Assembly
open FibreAudit Filter Topology
variable {V : Type} [AddCommGroup V] [Module ℂ V] {ι : Type}
abbrev Seq (ι : Type) := ℕ → Space ι

-- Test by a moving sequence of indicators and by the zero functional.
-- L is the common standard contribution, M the moving correction.
theorem projected
    (H : Submodule ℝ (Space ι)) (cl : IsClosed (H : Set (Space ι))) (b : Space ι)
    (D : Module.End ℝ (Space ι)) (cd : Continuous D)
    (L M : Seq ι) (near : ∀ δ : ℝ, 0 < δ → ∃ W, ∀ n,
      Support (Box H b) D δ W (L n) ∧ Support (Box H b) D δ W (L n + M n))
    (E : Seq ι → V →ₗ[ℂ] ℂ)
    (bound : ∀ x, ∃ K : ℝ, ∀ S, (∀ n, S n ∈ Box H b) → ‖E S x‖ ≤ K)
    (tw : V →ₗ[ℂ] V)
    (pair : ∀ S T : Seq ι, (∀ n, S n ∈ Box H b) → (∀ n, T n ∈ Box H b) → ∀ δ W : ℝ,
      ∀ x, E (fun n => δ • S n + W • D (T n)) x = δ * E S x + W * E T (tw x))
    (θ : Module.End ℂ V) (kill : ∀ x, θ x = 0 → tw x = 0)
    (B : ℕ → Submodule ℂ V) (base : B 0 = ⊥) (all : ∀ x, ∃ j, x ∈ B j)
    (T U : ℕ → Module.End ℂ V)
    (ct : ∀ n x, θ (T n x) = T n (θ x)) (cu : ∀ n x, θ (U n x) = U n (θ x))
    (lt : ∀ n j x, x ∈ B (j+1) → T n x - x ∈ B j)
    (lu : ∀ n j x, x ∈ B (j+1) → U n x - x ∈ B j)
    (f g : V →ₗ[ℂ] ℂ) {l : Filter ℕ} [l.NeBot]
    (lim₁ : ∀ x, Tendsto (fun n => f (T n x)) l (𝓝 (g x)))
    (lim₂ : ∀ x, Tendsto (fun n => g (U n x)) l (𝓝 ((E (L+M) - E L) x)))
    (x : V) (z : θ x = 0) : f x = 0 := by
  have last : ∀ y, θ y = 0 → (E (L+M) - E L) y = 0 := by
    intro y hy
    have zero (Z : Seq ι) (h : ∀ δ : ℝ, 0 < δ → ∃ W, ∀ n, Support (Box H b) D δ W (Z n)) :
        E Z y = 0 := by
      apply vanishing (compact_box H cl b) (segment_box H b) (symmetric_box H b) cd h (fun S => E S y) (bound y)
      intro A C a c d w
      simpa [kill y hy] using pair A C a c d w y
    have e₁ : E L y = 0 := zero L (fun δ p => (near δ p).imp fun _ h n => (h n).1)
    have e₂ : E (L+M) y = 0 := zero _ (fun δ p => (near δ p).imp fun _ h n => (h n).2)
    rw [LinearMap.sub_apply,e₁,e₂,sub_zero]
  have mid (y) (hy : θ y = 0) : g y = 0 := by
    obtain ⟨j,hj⟩ := all y
    exact Transfer.descend B base U θ cu lu g _ lim₂ last j y hj hy
  obtain ⟨j,hj⟩ := all x
  exact Transfer.descend B base T θ ct lt f g lim₁ mid j x hj z

theorem four_parts (x : ℝ) : max x 0 + max (-x) 0 = |x| := by
  rcases le_total x 0 with h|h
  · simp [max_eq_right h, max_eq_left (neg_nonneg.mpr h), abs_of_nonpos h]
  · simp [max_eq_left h, max_eq_right (neg_nonpos.mpr h), abs_of_nonneg h]

theorem dominate (z w : ℂ) (c : ℝ) (h : ‖w‖ ≤ c) :
    ‖z*w‖ ≤ (max z.re 0 + max (-z.re) 0 + (max z.im 0 + max (-z.im) 0))*c := by
  rw [four_parts,four_parts,Complex.norm_mul]
  exact mul_le_mul (Complex.norm_le_abs_re_add_abs_im _) h (norm_nonneg _) (by positivity)

#print axioms projected
#print axioms four_parts
#print axioms dominate
end Assembly
