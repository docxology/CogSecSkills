-- Integrate every admissible lag from pi/2 to pi and use one endpoint.
import GaussianModel.Ramanujan.Descent.GenericCuts
noncomputable section
namespace RamanujanBound.Descent.ContinuousCut
open CategoryTheory Limits Real Set MeasureTheory Slicing Stability

theorem scalar (t θ : ℝ) (p : θ-π ≤ t) (q : t ≤ θ) :
    1 ≤ cos (t-θ) + (arch (t-(θ-π)) + ∫ c in Ioc (θ-π) (θ-π/2), arch (t-c)) := by
  have one : -(π/2) ≤ t-(θ-π/2) := by linarith
  have two : t-(θ-π/2) ≤ π/2 := by linarith
  have a : sin (t-(θ-π/2)) = cos (t-θ) := by
    rw [show t-(θ-π/2)=t-θ+π/2 by ring,sin_add_pi_div_two]
  rcases le_total t (θ-π/2) with h|h
  · have r : t-(θ-π) ≤ π/2 := by linarith
    have l : 0 ≤ t-(θ-π) := by linarith
    rw [← intervalIntegral.integral_of_le (by linarith [pi_pos]),intervalIntegral.integral_comp_sub_left arch,
      intervalIntegral_arch one (by linarith [pi_pos]) r,a,arch_of_le (abs_le.mpr ⟨by linarith [pi_pos],r⟩)]
    have s := sin_nonneg_of_nonneg_of_le_pi l (by linarith [pi_pos])
    have c := cos_nonneg_of_mem_Icc (show t-(θ-π) ∈ Icc (-(π/2)) (π/2) from ⟨by linarith [pi_pos],r⟩)
    nlinarith [sin_sq_add_cos_sq (t-(θ-π)),mul_nonneg s c]
  · have sub : Ioc (t-π/2) (θ-π/2) ⊆ Ioc (θ-π) (θ-π/2) := Ioc_subset_Ioc (by linarith) le_rfl
    have i : (∫ c in Ioc (t-π/2) (θ-π/2), arch (t-c)) ≤ ∫ c in Ioc (θ-π) (θ-π/2), arch (t-c) := setIntegral_mono_set (integrable_arch.comp_sub_left t).integrableOn
      (Filter.Eventually.of_forall (fun c => arch_nonneg (t-c))) sub.eventuallyLE
    rw [← intervalIntegral.integral_of_le (by linarith),intervalIntegral.integral_comp_sub_left arch,
      sub_sub_cancel,intervalIntegral_arch one two le_rfl,sin_pi_div_two,a] at i
    linarith [arch_nonneg (t-(θ-π))]

variable {D : Type*} [Category D] [Preadditive D] [HasZeroObject D] [HasShift D ℤ] [∀ n : ℤ, (shiftFunctor D n).Additive]
  [Pretriangulated D] [IsTriangulated D] (σ : Stability D) {A B E : D} {θ : ℝ}

def window (E : D) (θ : ℝ) := ∫ c in Ioc (θ-π) (θ-π/2), σ.rk c E

theorem band (h : σ.Between (θ-π) θ E) :
    σ.mass E ≤ σ.proj θ E + (σ.rk (θ-π) E + window σ E θ) := by
  have i : Integrable (Function.uncurry fun t c => arch (t-c))
      ((σ.meas E).prod (volume.restrict (Ioc (θ-π) (θ-π/2)))) :=
    .of_bound (by fun_prop) 1 (.of_forall fun x => by
      simp only [Function.uncurry,Real.norm_eq_abs,abs_of_nonneg (arch_nonneg _),arch_le_one])
  have j : Integrable (fun t => cos (t-θ)) (σ.meas E) := σ.integrable (by fun_prop) E
  have k : Integrable (fun t => arch (t-(θ-π))) (σ.meas E) := σ.integrable (by fun_prop) E
  have iw : Integrable (fun t => ∫ c in Ioc (θ-π) (θ-π/2), arch (t-c)) (σ.meas E) := i.integral_prod_left
  rw [σ.proj_eq_integral, window, σ.setIntegral_rk,rk,
    ← integral_add' k iw, ← integral_add j (k.add iw)]
  refine le_trans (by simp) (integral_mono_ae (integrable_const (1 : ℝ))
    (j.add (k.add iw)) ((σ.ae_of_between h).mono fun t m => ?_))
  exact scalar t θ m.1 m.2

theorem integral_window (E : D) : Integrable (window σ E) ∧
    ∫ θ, window σ E θ = π * σ.mass E := by
  have e : window σ E = fun θ => ∫ u in Ioc (π/2) π, σ.rk (θ-u) E := by
    funext θ
    rw [← intervalIntegral.integral_of_le (by linarith [pi_pos]),intervalIntegral.integral_comp_sub_left (σ.rk · E),
      intervalIntegral.integral_of_le (by linarith [pi_pos])]
    rfl
  have i : Integrable (Function.uncurry fun θ u => σ.rk (θ-u) E)
      (volume.prod (volume.restrict (Ioc (π/2) π))) := by
    refine Integrable.swap (f := fun x : ℝ × ℝ => σ.rk (x.2-x.1) E) ?_
    refine (integrable_prod_iff (by fun_prop)).2 ⟨.of_forall fun _ => (σ.integrable_rk E).comp_sub_right _,?_⟩
    simp [Real.norm_eq_abs,abs_of_nonneg,integral_sub_right_eq_self (σ.rk · E)]
  rw [e]
  refine ⟨i.integral_prod_left,?_⟩
  rw [integral_integral_swap i]
  simp only [integral_sub_right_eq_self (σ.rk · E),σ.integral_rk,setIntegral_const,
    Real.volume_real_Ioc_of_le (show π/2 ≤ π by linarith [pi_pos]),smul_eq_mul]
  ring

-- Based in part on GenericCuts.lean 104-175, GLN 9924a353b78b, Apache 2.0.
variable (f : A ⟶ B) (θ)
theorem defect_le : defect σ θ f ≤ σ.proj θ (σ.lo θ B) - σ.proj θ (σ.lo θ A) + σ.proj (θ - π) (σ.lo (θ - π) (cone f)) +
    (σ.rk (θ-π) (cone f) + window σ (cone f) θ) := by
  obtain ⟨t, ⟨e⟩⟩ := ext_defect σ θ f
  have k := ((ext_cone (σ.loMap θ f)).below₃ (σ.below_lo θ A) (σ.below_lo θ B)).between_hi (θ - π)
  have z := σ.proj_additive θ (σ.isExt (θ - π) (cone (σ.loMap θ f)))
  unfold defect
  generalize σ.hi (θ - π) (cone (σ.loMap θ f)) = K at *
  have r (c) (l : c + π / 2 ≤ θ) : σ.rk c K ≤ σ.rk c (cone f) := by
    have : σ.above (θ - π) (cone (σ.hiMap θ f)) := (ext_cone _).above₃ (σ.above_hi θ A) (σ.above_hi θ B).mono
    linarith [σ.rk_le₁ t c, σ.rk_of_above (θ := c - π) this, σ.rk_cuts (θ := c) (σ.cuts (θ - π) (cone f)),
      σ.rk_nonneg c (σ.lo (θ - π) (cone f))]
  have l := band σ k
  have p := r (θ-π) (by angles)
  have q : window σ K θ ≤ window σ (cone f) θ :=
    setIntegral_mono_on (σ.integrable_rk _).integrableOn (σ.integrable_rk _).integrableOn
      measurableSet_Ioc (fun x m => r x (by linarith [m.2]))
  linarith [(σ.proj_additive θ).iso e, proj_sub_pi σ θ (σ.lo (θ - π) (cone f)), σ.proj_additive θ (ext_cone (σ.loMap θ f))]

theorem integral_defect : IntegralLE (defect σ · f) ((2+π) * σ.mass (cone f)) := by
  obtain ⟨R, p, hA, hB⟩ := ((Filter.eventually_ge_atTop 0).and ((σ.eventually_between A).and (σ.eventually_between B))).exists
  have hD : σ.Between (-R - π) R (cone f) := ⟨(ext_cone f).above₃ hA.above hB.above.mono, (ext_cone f).below₃ hA.below hB.below⟩
  have l : -R ≤ R + π := by angles
  obtain ⟨iA, eA⟩ := integral_proj_lo σ hA.mono l
  obtain ⟨iB, eB⟩ := integral_proj_lo σ hB.mono l
  obtain ⟨iD, eD⟩ := integral_proj_lo σ hD (by angles)
  replace iD := iD.comp_sub_right π
  rw [sub_add_cancel] at iD
  let k (θ : ℝ) := σ.proj θ (σ.lo θ B) - σ.proj θ (σ.lo θ A) + σ.proj (θ - π) (σ.lo (θ - π) (cone f))
  have z (θ) (n : θ ∉ Ioc (-R) (R + π)) : k θ = 0 := by
    obtain n | n : θ ≤ -R ∨ R + π < θ := by grind
    · have z {a θ E} (h : σ.above a E) (l : θ ≤ a) : σ.proj θ (σ.lo θ E) = 0 := (σ.proj_additive θ).zero (isZero_lo.2 h.mono)
      simp only [k, z hA.above n, z hB.above n, z hD.above (sub_le_sub_right n π)]; ring
    · have z {a θ E} (h : σ.below a E) (l : a ≤ θ) : σ.proj θ (σ.lo θ E) = σ.proj θ E := (σ.proj_additive θ).iso (h.mono l).loIso
      simp only [k]
      rw [z hA.below (by angles), z hB.below (by angles), z hD.below (by angles), proj_sub_pi, σ.proj_additive θ (ext_cone f)]; ring
  have ik : Integrable k := ((iB.sub iA).add iD).1.integrable_of_forall_notMem_eq_zero z
  have ek : ∫ θ, k θ = 0 := by
    rw [← setIntegral_eq_integral_of_forall_compl_eq_zero z, ← intervalIntegral.integral_of_le l, intervalIntegral.integral_add (iB.sub iA) iD,
      intervalIntegral.integral_sub iB iA, intervalIntegral.integral_comp_sub_right fun θ => σ.proj θ (σ.lo θ (cone f)), add_sub_cancel_right,
      eA, eB, eD, show R - π / 2 = R + π - π / 2 - π by ring, proj_sub_pi, σ.proj_additive _ (ext_cone f)]; ring
  have ir := (σ.integrable_rk (cone f)).comp_sub_right π
  obtain ⟨iw,ew⟩ := integral_window σ (cone f)
  refine ⟨_, ik.add (ir.add iw), ?_, fun θ => defect_le σ θ f⟩
  rw [integral_add' ik (ir.add iw), ek, integral_add' ir iw,ew,integral_sub_right_eq_self (σ.rk · (cone f)),σ.integral_rk]
  exact le_of_eq (by ring)

theorem exists_grid {ι : Type*} [Fintype ι] {A B : ι → D} (f : ∀ i, A i ⟶ B i) {c : ι → ℝ} (p : ∀ i, 0 ≤ c i) {w : ℝ} (hw : 0 < w)
    (a : ℝ) (N : ℕ) : ∃ t ∈ Ioc a (a + w), ∑ k ∈ .range N, ∑ i, c i * defect σ (t + k * w) (f i) ≤
      (2+π) / w * ∑ i, c i * σ.mass (cone (f i)) := by
  obtain ⟨t, m, l⟩ := (IntegralLE.sum p fun i => integral_defect σ (f i)).exists_grid
    (fun t => Finset.sum_nonneg fun i _ => mul_nonneg (p i) (by simp)) hw a N
  exact ⟨t, m, l.trans_eq (by rw [Finset.sum_div, Finset.mul_sum]; exact Finset.sum_congr rfl fun _ _ => by ring)⟩

theorem exists_slices {ι : Type*} [Fintype ι] {A B : ι → D} (f : ∀ i, A i ⟶ B i) {c : ι → ℝ} (p : ∀ i, 0 ≤ c i) {w : ℝ} (hw : 0 < w)
    (a : ℝ) (N : ℕ) : ∃ t ∈ Ioc a (a + w), ∑ k ∈ .range N, ∑ i, c i * σ.mass (cone (σ.sliceMap (t + k * w) (t + (k + 1 : ℕ) * w) (f i))) ≤
      (1 + (2*(2+π)) / w) * ∑ i, c i * σ.mass (cone (f i)) := by
  obtain ⟨t, m, l⟩ := exists_grid σ f p hw a (N + 1)
  let d (k : ℕ) := ∑ i, c i * defect σ (t + k * w) (f i)
  let M (k : ℕ) := ∑ i, c i * σ.mass (σ.lo (t + k * w - π) (cone (f i)))
  have pd k : 0 ≤ d k := Finset.sum_nonneg fun i _ => mul_nonneg (p i) (by simp)
  have p0 : 0 ≤ M 0 := Finset.sum_nonneg fun i _ => mul_nonneg (p i) (by simp)
  have lN : M N ≤ ∑ i, c i * σ.mass (cone (f i)) := Finset.sum_le_sum fun i _ => mul_le_mul_of_nonneg_left (σ.mass_lo_le ..) (p i)
  refine ⟨t, m, (Finset.sum_le_sum (g := fun k => d k + d (k + 1) + (M (k + 1) - M k)) fun k _ => ?_).trans ?_⟩
  · simp only [d, M, ← Finset.sum_add_distrib, ← Finset.sum_sub_distrib, ← mul_add, ← mul_sub]
    exact Finset.sum_le_sum fun i _ => mul_le_mul_of_nonneg_left (mass_cone_slice σ _ (by angles)) (p i)
  · rw [Finset.sum_add_distrib, Finset.sum_add_distrib, Finset.sum_range_sub, show (2*(2+π)) / w = 2 * ((2+π) / w) by ring]
    change ∑ k ∈ .range (N + 1), d k ≤ _ at l
    linarith [Finset.sum_range_succ d N, Finset.sum_range_succ' d N, pd 0, pd N]

#print axioms defect_le
#print axioms integral_defect
#print axioms exists_grid
#print axioms exists_slices

-- Dual test for mixtures of admissible rank kernels.
def lag (u x : ℝ) : ℝ := arch (π/2+u-x)

theorem lag_cost {u : ℝ} (h : 0 ≤ u) :
    (∫ x in 0..π/2, lag u x) + lag u π ≤ 1 := by
  have z (v : ℝ) (p : 0 ≤ v) (q : v ≤ u) : (∫ x in 0..v, lag u x) = 0 := by
    have i : (∫ x in 0..v, lag u x) = ∫ _x in (0:ℝ)..v, (0:ℝ) := by
      apply intervalIntegral.integral_congr
      intro x hx
      rw [uIcc_of_le p] at hx
      exact arch_of_ge ((show π/2 ≤ π/2+u-x by linarith [hx.2]).trans (le_abs_self _))
    simp [i]
  rcases le_total u (π/2) with a|a
  · have i (b c) : IntervalIntegrable (lag u) volume b c :=
      (show Continuous (lag u) by unfold lag; fun_prop).intervalIntegrable ..
    rw [← intervalIntegral.integral_add_adjacent_intervals (i 0 u) (i u (π/2)),z u h le_rfl]
    unfold lag
    rw [intervalIntegral.integral_comp_sub_left arch,add_sub_cancel_left,add_sub_cancel_right,
        intervalIntegral_arch (by linarith [pi_pos]) a le_rfl,sin_pi_div_two,
        show π/2+u-π = -(π/2-u) by ring, arch_of_le (abs_le.mpr ⟨by linarith [pi_pos],by linarith [pi_pos]⟩),
        cos_neg,cos_pi_div_two_sub]
    linarith
  · rw [z _ (half_pos pi_pos).le a,zero_add]
    exact arch_le_one _

theorem finite_lower {ι : Type} [Fintype ι] (u w : ι → ℝ)
    (p : ∀ i, 0 ≤ u i) (q : ∀ i, 0 ≤ w i)
    (h : ∀ x ∈ Icc (0 : ℝ) π, 1 - cos x ≤ ∑ i, w i * lag (u i) x) :
    2 + π ≤ 2 * ∑ i, w i := by
  have it (i) : IntervalIntegrable (fun x => w i * lag (u i) x) volume 0 (π/2) :=
    (show Continuous (fun x => w i * lag (u i) x) by unfold lag; fun_prop).intervalIntegrable ..
  have l := intervalIntegral.integral_mono_on (μ := volume) (half_pos pi_pos).le
    ((show Continuous (fun x : ℝ => 1 - cos x) by fun_prop).intervalIntegrable ..)
    (show IntervalIntegrable (fun x => ∑ i, w i * lag (u i) x) volume 0 (π/2) from
      (show Continuous (fun x => ∑ i, w i * lag (u i) x) by unfold lag; fun_prop).intervalIntegrable ..)
    (fun x m => h x ⟨m.1,by linarith [m.2,pi_pos]⟩)
  rw [intervalIntegral.integral_sub intervalIntegrable_const (continuous_cos.intervalIntegrable ..),
      intervalIntegral.integral_const,integral_cos,sin_zero,sin_pi_div_two,smul_eq_mul,
      intervalIntegral.integral_finsetSum (fun i _ => it i)] at l
  have k := h π ⟨pi_pos.le,le_rfl⟩
  rw [cos_pi] at k
  have d := add_le_add l k
  rw [← Finset.sum_add_distrib] at d
  have b := d.trans (Finset.sum_le_sum (g := w) fun i _ => by
    rw [intervalIntegral.integral_const_mul,← mul_add]
    exact mul_le_of_le_one_right (q i) (lag_cost (p i)))
  linarith

#print axioms lag_cost
#print axioms finite_lower
#print axioms scalar
#print axioms band
#print axioms integral_window
end RamanujanBound.Descent.ContinuousCut
