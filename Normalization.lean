import Padding
import Mathlib.Analysis.Complex.CauchyIntegral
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
