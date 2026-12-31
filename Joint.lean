import Mathlib.Analysis.Complex.Exponential
import Mathlib.Topology.Order.IntermediateValue
import Mathlib.Tactic.LinearCombination
noncomputable section
namespace Joint
open Filter Topology
-- All generic and standard data are fixed parameters. One target D per functional.
theorem grid {K Φ Cat V : Type} (a : ℕ → K) (inj : Function.Injective a)
    (ok : Φ → Prop) (s : ℕ) (arc : (Fin s → K) → Prop)
    (free : ∀ u : Fin s → ℕ, Function.Injective u → arc (a ∘ u))
    (lift : Φ → Cat → (Fin s → K) → V → Prop)
    (all : ∀ φ, ok φ → ∃ D, ∀ w, arc w → ∃ E, lift φ D w E)
    (n : ℕ) : ∃ t : Fin s → Fin n → K, Function.Injective (fun j : Fin s × Fin n => t j.1 j.2) ∧
      ∀ φ, ok φ → ∃ D, ∃ E : (Fin s → Fin n) → V, ∀ j, lift φ D (fun i => t i (j i)) (E j) := by
  refine ⟨fun i x => a (Nat.pair i x), ?_, ?_⟩
  · intro u v e
    have h := Nat.pair_eq_pair.mp (inj e)
    exact Prod.ext (Fin.ext h.1) (Fin.ext h.2)
  intro φ h
  obtain ⟨D,d⟩ := all φ h
  have k (j : Fin s → Fin n) := d _ (free (fun i => Nat.pair i (j i))
    (fun i i' e => Fin.ext (Nat.pair_eq_pair.mp e).1))
  choose E e using k
  exact ⟨D,E,e⟩

-- Uniform jet depth for any finite list of requests. No finiteness of sheaves.
theorem depth {G V : Type} (s : Finset G) (P : G → ℕ → V → Prop)
    (h : ∀ g ∈ s, ∀ᶠ m in atTop, ∀ E, P g m E) :
    ∃ m > 0, ∀ E, ∀ g ∈ s, P g m E := by
  obtain ⟨m,p,q⟩ := ((eventually_gt_atTop 0).and ((eventually_all_finset s).mpr h)).exists
  exact ⟨m,p,fun E g hg => q g hg E⟩

-- Defect tending to zero for every fixed colour under a common refinement.
theorem refine_zero {B : Type} {l : Filter (Finset B × ℕ)} [l.NeBot]
    (h : l ≤ atTop) (d : Finset B × ℕ → B → ℝ) (q : B → ℝ) (c : ℝ)
    (pos : ∀ n b, 0 ≤ d n b)
    (small : ∀ n, ∀ b ∈ n.1, d n b ≤ 2 * (|c| * (1 / ((n.2 : ℝ)+1))))
    (lim : ∀ b, Tendsto (fun n => d n b) l (𝓝 (q b))) : ∀ b, q b = 0 := by
  classical
  intro b
  have z : 0 ≤ q b := ge_of_tendsto' (lim b) fun n => pos n b
  by_contra ne
  have q0 := z.lt_of_ne (Ne.symm ne)
  obtain ⟨m,hm⟩ := exists_nat_gt (4 * |c| / q b)
  obtain ⟨n,low,high⟩ := (((eventually_ge_atTop ({b},m)).filter_mono h).and
    ((lim b).eventually (Ioi_mem_nhds (half_lt_self q0)))).exists
  have k := small n b (low.1 (by simp))
  have big : 4 * |c| < ((n.2 : ℝ)+1) * q b := by
    rw [← div_lt_iff₀ q0]
    exact (hm.trans_le (Nat.cast_le.mpr low.2)).trans (lt_add_one _)
  have small' : q b / 2 < 2 * (|c| * (1 / ((n.2 : ℝ)+1))) := lt_of_lt_of_le high k
  rw [← mul_div_assoc, ← mul_div_assoc, lt_div_iff₀ (by positivity)] at small'
  linarith

-- Disjoint means remain normalized even if the supports move on a fixed finite set.
theorem means {I A : Type} [Fintype A] {l : Filter I} [l.NeBot]
    (u v : I → A → ℝ) (x y : A → ℝ)
    (mass : ∀ i, (∑ a, u i a) = 1 ∧ (∑ a, v i a) = 1)
    (dis : ∀ i a, u i a = 0 ∨ v i a = 0)
    (hu : ∀ a, Tendsto (fun i => u i a) l (𝓝 (x a)))
    (hv : ∀ a, Tendsto (fun i => v i a) l (𝓝 (y a))) :
    (∑ a, x a) = 1 ∧ (∑ a, y a) = 1 ∧ ∀ a, x a = 0 ∨ y a = 0 := by
  refine ⟨tendsto_nhds_unique (tendsto_finsetSum _ fun a _ => hu a) ?_,
    tendsto_nhds_unique (tendsto_finsetSum _ fun a _ => hv a) ?_,fun a =>
      mul_eq_zero.mp (tendsto_nhds_unique ((hu a).mul (hv a)) ?_)⟩
  · simp [fun i => (mass i).1]
  · simp [fun i => (mass i).2]
  · simp [fun i => mul_eq_zero.mpr (dis i a)]

theorem budget {v x c ε η base lost : ℝ} (stage : base ≤ η/2)
    (cost : lost ≤ base + (2*v+4*x)*(|c| * ε))
    (choice : ε*((2*v+4*x)*|c|) < η/2) : lost < η := by
  linear_combination stage + cost + choice

#print axioms grid
#print axioms depth
#print axioms refine_zero
#print axioms means
#print axioms budget
end Joint
