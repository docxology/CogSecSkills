from pathlib import Path
from hashlib import sha256
import re
root=Path('../gln/GaussianModel/Ramanujan')
def part(stem,a,b):
    s=(root/(stem+'.lean')).read_text().splitlines(True)
    b=b or len(s)
    t=''.join(s[a-1:b])
    print(stem,a,b,sha256(t.encode()).hexdigest())
    return t
src="""import Mathlib.Analysis.SpecialFunctions.Integrals.Basic
import Mathlib.MeasureTheory.Group.Integral
import Mathlib.MeasureTheory.Integral.Average
import Mathlib.MeasureTheory.Integral.Prod
import Mathlib.Analysis.Real.Pi.Bounds
import Cuts
-- GLN 9924a353b78b, Apache-2.0. Replace 'angles' by positivity.
noncomputable section
namespace AuditGrid
open Real Set MeasureTheory
variable {a b t : ℝ}
"""
src+=part('Stability/Rank',25,49).replace('by angles','by linarith [Real.pi_pos]')
src+='\n'+part('Descent/GenericCuts',14,38)
src+="""

-- Independent bridge for arbitrary finite angle measures.
def R (μ : Measure ℝ) (θ : ℝ) := ∫ t, arch (θ-t) ∂μ

theorem total (μ : Measure ℝ) [IsFiniteMeasure μ] :
    Integrable (R μ) ∧ ∫ θ, R μ θ = 2 * μ.real univ := by
  have I : Integrable (Function.uncurry fun t θ => arch (θ-t)) (μ.prod volume) := by
    refine (integrable_prod_iff (by fun_prop)).2 ⟨.of_forall integrable_arch.comp_sub_right, ?_⟩
    simp [abs_of_nonneg, integral_sub_right_eq_self arch]
  refine ⟨I.integral_prod_right,?_⟩
  unfold R
  rw [← integral_integral_swap I]
  simp [integral_sub_right_eq_self arch, integral_arch, mul_comm]

theorem defect (μ : Measure ℝ) [IsFiniteMeasure μ] (f k : ℝ → ℝ)
    (i : Integrable k) (z : ∫ t, k t = 0)
    (major : ∀ t, f t ≤ k t + (R μ (t-π/2) + 2 * R μ (t-π))) :
    IntegralLE f (6 * μ.real univ) := by
  obtain ⟨ir,hr⟩ := total μ
  have u : Integrable (fun t => R μ (t-π/2)) := ir.comp_sub_right _
  have v : Integrable (fun t => R μ (t-π)) := ir.comp_sub_right _
  refine ⟨_,i.add (u.add (v.const_mul 2)), ?_,major⟩
  rw [integral_add' i (u.add (v.const_mul 2)),z,integral_add' u (v.const_mul 2), integral_const_mul]
  simp only [integral_sub_right_eq_self (R μ),hr]; linarith

theorem shared {ι : Type} [Fintype ι] (μ : ι → Measure ℝ) [∀ j, IsFiniteMeasure (μ j)]
    (f k : ι → ℝ → ℝ) (i : ∀ j, Integrable (k j)) (z : ∀ j, ∫ t, k j t = 0)
    (major : ∀ j t, f j t ≤ k j t + (R (μ j) (t-π/2) + 2 * R (μ j) (t-π)))
    (p : ∀ j t, 0 ≤ f j t) (w : ℝ) (pw : 0<w) (a : ℝ) (N : ℕ)
    (c : ι → ℝ) (hc : ∀ j, 0 ≤ c j) :
    ∃ t ∈ Ioc a (a+w), ∑ l ∈ Finset.range N, ∑ j, c j * f j (t + l*w) ≤
      6/w * ∑ j, c j * (μ j).real univ := by
  obtain ⟨t,m,h⟩ := (IntegralLE.sum hc fun j => defect (μ j) (f j) (k j) (i j) (z j) (major j)).exists_grid
    (fun t => Finset.sum_nonneg fun j _ => mul_nonneg (hc _) (p j t)) pw a N
  exact ⟨t,m,h.trans_eq (by rw [Finset.sum_div,Finset.mul_sum]; exact Finset.sum_congr rfl fun _ _ => by ring)⟩
end AuditGrid
"""
for n in re.findall(r'theorem ([\w.]+)',src):
    src+='#print axioms AuditGrid.'+n+'\n'
Path('home/tenth/Angle.lean').write_text(src)
print('generated',sha256(src.encode()).hexdigest())
