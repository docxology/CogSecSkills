import Angle
noncomputable section
namespace Sharp
open AuditGrid Real Set MeasureTheory Filter Topology

-- Model for 0 -> C at a unit mass atom of phase zero.
def cost (t : ℝ) := (Ico (0:ℝ) π).indicator (fun _ => (1:ℝ)) t
def corr (t : ℝ) := (Ico (0:ℝ) π).indicator cos t

theorem area : ∫ t, cost t = π := by
  unfold cost
  rw [integral_indicator measurableSet_Ico,setIntegral_const,Real.volume_real_Ico_of_le pi_pos.le]
  simp

theorem cancellation : ∫ t, corr t = 0 := by
  unfold corr
  rw [integral_indicator measurableSet_Ico,integral_Ico_eq_integral_Ioc,
    ← intervalIntegral.integral_of_le pi_pos.le,integral_cos]
  simp

-- If the same form of majorant works, neither coefficient can decrease.
theorem coeff (u v : ℝ)
    (h : ∀ t, cost t ≤ corr t + (u * arch (t - π/2) + v * arch (t - π))) :
    1 ≤ u ∧ 2 ≤ v := by
  have p := pi_pos
  have z (t) (ht : t ∈ Ico 0 π) :
      1 ≤ cos t + (u * arch (t - π/2) + v * arch (t - π)) := by
    simpa only [cost,corr,indicator_of_mem ht] using h t
  constructor
  · have a : arch (π/2-π) = 0 := arch_of_ge (le_abs.mpr (.inr (by linarith)))
    have b : arch (π/2-π/2) = 1 := by simp [arch,min_eq_left (by linarith : (0:ℝ) ≤ π/2)]
    have e := z (π/2) ⟨by linarith,by linarith⟩
    rw [cos_pi_div_two,a,b] at e
    linarith
  · have c : Continuous (fun t => cos t + (u * arch (t - π/2) + v * arch (t - π))) := by fun_prop
    have e : 1 ≤ cos π + (u * arch (π - π/2) + v * arch (π - π)) := le_of_tendsto_of_tendsto tendsto_const_nhds
      (c.continuousWithinAt (x := π) (s := Iio π)).tendsto
      ((eventually_mem_nhdsWithin.and (eventually_nhdsWithin_of_eventually_nhds
        (Ioi_mem_nhds p))).mono fun t ht => z t ⟨le_of_lt ht.2,ht.1⟩)
    have a : arch (π-π/2) = 0 := arch_of_ge (le_abs.mpr (.inl (by linarith)))
    have b : arch (π-π) = 1 := by simp [arch,min_eq_left (by linarith : (0:ℝ) ≤ π/2)]
    rw [cos_pi,a,b] at e
    linarith
#print axioms area
#print axioms cancellation
#print axioms coeff
end Sharp
