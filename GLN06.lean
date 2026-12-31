-- Audit note GLN-06. Standalone with Lean 4.34.1 and Mathlib d13f23b723b8.
-- The declarations before namespace Pole are from constantterm/gln 9924a353b78b.
-- Source Results/Clauses/LFunctions/Growth/SelbergClassDefs.lean, Apache 2.0.
-- The two records in Pole.different agree on every Dirichlet coefficient.
import Mathlib.Analysis.Complex.CauchyIntegral
-- GLN 9924a353b78b Apache-2.0. Only the imports change.
import Mathlib.NumberTheory.LSeries.Basic
import Mathlib.Analysis.SpecialFunctions.Gamma.Basic
import Mathlib.Algebra.IsPrimePow
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.FieldSimp

set_option autoImplicit false

open Complex Filter Asymptotics
open scoped ComplexConjugate

noncomputable section
namespace MainClauses.ArithmeticGeometry

def BoundedInStrips (f : ℂ → ℂ) : Prop := ∀ a b : ℝ, ∃ K : ℝ, ∀ s : ℂ, a ≤ s.re → s.re ≤ b → ‖f s‖ ≤ K

def Lindelof (L : ℂ → ℂ) : Prop := ∀ ε : ℝ, 0 < ε → ∃ K t : ℝ, ∀ s : ℂ, 1 / 2 ≤ s.re → t ≤ |s.im| → ‖L s‖ ≤ K * |s.im| ^ ε

def MertensSum (c : ℕ → ℂ) (n : ℕ) : Prop :=
  (fun x : ℕ => ∑ p ∈ Finset.Iic x with p.Prime, c p / p - n * (Real.log (Real.log x) : ℝ)) =O[atTop] fun _ => (1 : ℝ)

structure Selberg where
  a : ℕ → ℂ
  m : ℕ
  entire : ℂ → ℂ
  Q : ℝ
  gamma : Multiset (ℝ × ℂ)
  ω : ℂ
  one : a 1 = 1
  series : ∀ s : ℂ, 1 < s.re → LSeriesSummable a s ∧ entire s = (s - 1) ^ m * LSeries a s
  continuation : Differentiable ℂ entire ∧ ∃ ρ K : ℝ, 0 < ρ ∧ ∀ s, ‖entire s‖ ≤ K * Real.exp (‖s‖ ^ ρ)
  data : 0 < Q ∧ ‖ω‖ = 1 ∧ ∀ g ∈ gamma, 0 < g.1 ∧ 0 ≤ g.2.re
  equation : ∀ Φ : ℂ → ℂ, (∀ s, Φ s = (Q : ℂ) ^ s * (gamma.map fun g => Gamma (g.1 * s + g.2)).prod * (entire s / (s - 1) ^ m)) →
    ∀ s : ℂ, 0 < s.re → s.re < 1 → Φ s = ω * conj (Φ (1 - conj s))
  ramanujan : ∀ ε : ℝ, 0 < ε → a =O[atTop] fun n => (n : ℝ) ^ ε
  euler : ∃ (b : ℕ → ℂ) (θ : ℝ), θ < 1 / 2 ∧ (∀ n, ¬IsPrimePow n → b n = 0) ∧ (b =O[atTop] fun n => (n : ℝ) ^ θ) ∧
    ∀ s : ℂ, 1 < s.re → LSeriesSummable b s ∧ LSeries a s = exp (LSeries b s)

namespace Selberg
variable (F : Selberg)
def degree : ℝ := 2 * (F.gamma.map Prod.fst).sum
def conductor : ℝ := (2 * Real.pi) ^ F.degree * F.Q ^ 2 * (F.gamma.map fun g => g.1 ^ (2 * g.1)).prod
def RiemannHypothesis : Prop := ∀ s, F.entire s = 0 → s.re = 1 / 2 ∨ ∃ g ∈ F.gamma, ∃ n : ℕ, g.1 * s + g.2 = -n
end Selberg

end MainClauses.ArithmeticGeometry

end
noncomputable section
open MainClauses.ArithmeticGeometry Filter Asymptotics Complex
open scoped ComplexConjugate
namespace Pole

theorem finiteOrder (x r : ℝ) (hx : 0 ≤ x) (hr : 0 < r) :
    x + x ^ r ≤ 3 + x ^ (r+2) := by
  rcases le_or_gt x 1 with a|a
  · have b := Real.rpow_le_one hx a hr.le
    linarith [Real.rpow_nonneg hx (r+2)]
  rw [Real.rpow_add (by linarith : 0 < x), Real.rpow_two]
  have b := Real.one_le_rpow a.le hr.le
  have z := mul_le_mul_of_nonneg_right b (by nlinarith : 0 ≤ x^2 - 1)
  nlinarith [sq_nonneg (x-1)]

theorem regular (F : Selberg) (h : F.RiemannHypothesis) : F.entire 1 ≠ 0 := by
  intro e
  rcases h 1 e with a | ⟨g,m,n,b⟩
  · norm_num at a
  · have d := congrArg Complex.re b
    simp at d
    obtain ⟨u,v⟩ := F.data.2.2 g m
    linarith [Nat.cast_nonneg (α := ℝ) n]

def pad (F : Selberg) : Selberg where
  a := F.a
  m := F.m+1
  entire s := (s-1)*F.entire s
  Q := F.Q
  gamma := F.gamma
  ω := F.ω
  one := F.one
  series s p := by
    obtain ⟨a,b⟩ := F.series s p
    exact ⟨a,by rw [b,pow_succ'];ring⟩
  continuation := by
    obtain ⟨d,r,K,p,b⟩ := F.continuation
    refine ⟨(differentiable_id.sub (differentiable_const _)).mul d,r+2,|K| * Real.exp 3,by linarith,fun s => ?_⟩
    have a : ‖s-1‖ ≤ Real.exp ‖s‖ :=
      (norm_sub_le s (1:ℂ)).trans (by simpa using Real.add_one_le_exp ‖s‖)
    rw [norm_mul]
    calc
      _ ≤ Real.exp ‖s‖ * (|K| * Real.exp (‖s‖ ^ r)) := mul_le_mul a
        ((b s).trans (mul_le_mul_of_nonneg_right (le_abs_self K) (Real.exp_pos _).le)) (norm_nonneg _) (Real.exp_pos _).le
      _ = |K| * Real.exp (‖s‖ + ‖s‖ ^ r) := by rw [Real.exp_add];ring
      _ ≤ |K| * Real.exp (3 + ‖s‖ ^ (r+2)) :=
        mul_le_mul_of_nonneg_left (Real.exp_le_exp.mpr (finiteOrder _ _ (norm_nonneg s) p)) (abs_nonneg _)
      _ = _ := by rw [Real.exp_add,mul_assoc]
  data := F.data
  equation Φ h s hs ht := by
    let Ψ (z : ℂ) := (F.Q : ℂ) ^ z * (F.gamma.map fun g => Gamma (g.1 * z + g.2)).prod * (F.entire z / (z - 1) ^ F.m)
    have a (z : ℂ) (b : z.re < 1) : Φ z = Ψ z := by
      have q : z - 1 ≠ 0 := fun e => by rw [sub_eq_zero.mp e,one_re] at b;exact lt_irrefl _ b
      rw [h z,pow_succ',mul_div_mul_left _ _ q]
    rw [a s ht,a _ (by rw [sub_re,one_re,conj_re]; linarith)]
    exact F.equation Ψ (fun _ => rfl) s hs ht
  ramanujan := F.ramanujan
  euler := F.euler

theorem pad_fails (F : Selberg) : ¬ (pad F).RiemannHypothesis :=
  fun h => regular _ h (by simp [pad])

def unitL : Selberg where
  a := LSeries.delta
  m := 0
  entire := fun _ => 1
  Q := 1
  gamma := 0
  ω := 1
  one := by simp [LSeries.delta]
  series s _ := by
    have b : ∀ n : ℕ, n ≠ 1 → LSeries.term LSeries.delta s n = 0 := by
      intro n h; simp [LSeries.term_delta,h]
    exact ⟨summable_of_ne_finset_zero (s := {1}) (fun n h => b n (by simpa using h)),by simp [LSeries_delta]⟩
  continuation := by
    refine ⟨differentiable_const _,1,1,one_pos,fun s => ?_⟩
    simp
  data := by simp
  equation Φ h s hs ht := by simp [h]
  ramanujan ε _ := by
    refine IsBigO.of_bound 1 ?_
    filter_upwards [eventually_gt_atTop (1:ℕ)] with n hn
    simp [LSeries.delta,hn.ne']
  euler := by
    refine ⟨0,0,by norm_num,fun _ _ => rfl,IsBigO.of_bound 1 (.of_forall (by simp)),fun s _ => ?_⟩
    exact ⟨LSeriesSummable_zero,by simp [LSeries_delta,LSeries_zero]⟩

theorem unit_ok : unitL.RiemannHypothesis := by
  intro s h
  simp [unitL] at h

theorem different : ∃ F G : Selberg, F.a = G.a ∧ F.Q = G.Q ∧ F.ω = G.ω ∧
    F.gamma = G.gamma ∧ F.conductor = G.conductor ∧ LSeries F.a = 1 ∧
    F.RiemannHypothesis ∧ ¬ G.RiemannHypothesis :=
  ⟨unitL,pad unitL,rfl,rfl,rfl,rfl,rfl,LSeries_delta,unit_ok,pad_fails _⟩

#print axioms finiteOrder
#print axioms regular
#print axioms pad
#print axioms pad_fails
#print axioms unitL
#print axioms unit_ok
#print axioms different
end Pole
end
noncomputable section
open MainClauses.ArithmeticGeometry Filter Complex Topology
namespace Pole

-- Equality of series on the common right half-plane suffices.
def same (F G : Selberg) : Prop :=
  ∀ z : ℂ, 1 < z.re → LSeries F.a z = LSeries G.a z

theorem extend {F G : Selberg} (h : same F G) (n : ℕ) (m : G.m = F.m+n) :
    G.entire = fun z => (z-1)^n * F.entire z := by
  have d : Differentiable ℂ (fun z => (z-1)^n * F.entire z) :=
    ((differentiable_id.sub (differentiable_const _)).pow n).mul F.continuation.1
  refine AnalyticOnNhd.eq_of_eventuallyEq (fun z _ => G.continuation.1.analyticAt z)
    (fun z _ => d.analyticAt z) (z₀ := (2:ℂ)) ?_
  have e : ∀ᶠ z : ℂ in 𝓝 2, 1 < z.re :=
    continuous_re.continuousAt.eventually (Ioi_mem_nhds (by norm_num : 1 < (2:ℂ).re))
  filter_upwards [e] with z hz
  rw [(G.series z hz).2,(F.series z hz).2,h z hz,m,pow_add]
  ring

theorem minimal {F G : Selberg} (h : same F G) (g : G.entire 1 ≠ 0) : G.m ≤ F.m := by
  by_contra! l
  obtain ⟨n,b⟩ := Nat.exists_eq_add_of_lt l
  have q := extend h (n+1) (by omega)
  exact g (by simp [q])

theorem unique {F G : Selberg} (h : same F G) (f : F.entire 1 ≠ 0)
    (g : G.entire 1 ≠ 0) : F.m = G.m ∧ F.entire = G.entire := by
  have e := le_antisymm (minimal (F := G) (G := F) (fun z p => (h z p).symm) f) (minimal h g)
  exact ⟨e,by simpa using (extend h 0 (by omega)).symm⟩

-- Keep the genuine gamma exceptions unchanged.
theorem normalized {F G : Selberg} (h : same F G) (f : F.entire 1 ≠ 0)
    (g : G.entire 1 ≠ 0) (gam : F.gamma = G.gamma) :
    F.RiemannHypothesis ↔ G.RiemannHypothesis := by
  unfold Selberg.RiemannHypothesis
  rw [(unique h f g).2,gam]

theorem exact_test {F G : Selberg} (h : same F G) (f : F.RiemannHypothesis)
    (gam : F.gamma = G.gamma) :
    G.RiemannHypothesis ↔ G.m = F.m := by
  constructor
  · exact fun g => (unique h (regular _ f) (regular _ g)).1.symm
  intro m
  have e : G.entire = F.entire := by simpa using extend h 0 (by omega)
  unfold Selberg.RiemannHypothesis at *
  rwa [e,← gam]

#print axioms extend
#print axioms minimal
#print axioms unique
#print axioms normalized
#print axioms exact_test
end Pole
end

namespace Pole
open MainClauses.ArithmeticGeometry

-- A possible interface for users asking a question about the underlying series
-- with a fixed gamma multiset. No extra axiom of normalization is assumed.
def intrinsic (F : Selberg) : Prop :=
  ∃ G : Selberg, same F G ∧ F.gamma = G.gamma ∧ G.RiemannHypothesis

theorem invariant {F G : Selberg} (h : same F G) (g : F.gamma = G.gamma) :
    intrinsic F ↔ intrinsic G := by
  constructor
  · rintro ⟨S,a,b,c⟩
    exact ⟨S,fun z p => (h z p).symm.trans (a z p),g.symm.trans b,c⟩
  · rintro ⟨S,a,b,c⟩
    exact ⟨S,fun z p => (h z p).trans (a z p),g.trans b,c⟩

theorem characterize (F : Selberg) :
    F.RiemannHypothesis ↔ intrinsic F ∧ F.entire 1 ≠ 0 := by
  constructor
  · exact fun h => ⟨⟨F,fun _ _ => rfl,rfl,h⟩,regular F h⟩
  · rintro ⟨⟨G,h,b,c⟩,f⟩
    exact (normalized h f (regular G c) b).mpr c

#print axioms invariant
#print axioms characterize
end Pole
