-- Independent two-angle majorant using the original GLN definitions.
import GaussianModel.Ramanujan.Descent.GenericCuts
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Inverse
noncomputable section
namespace RamanujanBound.Descent
open CategoryTheory Limits Real Set MeasureTheory Slicing
namespace Refined
open Stability
def δ := arccos (1/3)
theorem δpos : 0 ≤ δ := arccos_nonneg _
theorem δle : δ ≤ π/2 := arccos_le_pi_div_two.mpr (by norm_num)
theorem δcos : cos δ = 1/3 := cos_arccos (by norm_num) (by norm_num)
theorem δsin : sin δ = 2*√2/3 := by
  rw [δ, sin_arccos]
  apply (Real.sqrt_eq_iff_mul_self_eq_of_pos (by positivity)).2
  nlinarith [Real.sq_sqrt (by norm_num : (0:ℝ) ≤ 2)]

theorem major (x : ℝ) (l : 0 ≤ x) (h : x ≤ π) :
    1 ≤ cos x + (√2/2 * arch (π/2-x) + 3*√2/2 * arch (π/2+δ-x)) := by
  have u := sin_nonneg_of_nonneg_of_le_pi l h
  have q := Real.sq_sqrt (by norm_num : (0:ℝ) ≤ 2)
  rw [arch_of_le (abs_le.mpr ⟨by linarith,by linarith⟩ : |π/2-x| ≤ π/2),cos_pi_div_two_sub]
  rcases le_total x δ with a|a
  · have p := δcos ▸ (cos_le_cos_of_nonneg_of_le_pi l (arccos_le_pi _) a)
    have j : (1-cos x)^2 ≤ (√2/2*sin x)^2 := by
      rw [mul_pow,div_pow,q]
      nlinarith [sin_sq_add_cos_sq x,mul_nonneg (sub_nonneg.mpr (cos_le_one x))
        (show 0 ≤ 3*cos x-1 by linarith)]
    have k := le_of_sq_le_sq j (by positivity)
    linarith [mul_nonneg (by positivity : 0 ≤ 3*√2/2) (arch_nonneg (π/2+δ-x))]
  · have p := cos_le_cos_of_nonneg_of_le_pi δpos h a
    rw [δcos] at p
    have j : (1+cos x)^2 ≤ (√2*sin x)^2 := by
      rw [mul_pow,q]
      nlinarith [sin_sq_add_cos_sq x,mul_nonneg (show 0 ≤ 1+cos x by linarith [neg_one_le_cos x])
        (show 0 ≤ 1-3*cos x by linarith)]
    have k := le_of_sq_le_sq j (by positivity)
    rw [arch_of_le (abs_le.mpr ⟨by linarith [δpos],by linarith⟩ : |π/2+δ-x| ≤ π/2),
      show π/2+δ-x = π/2-(x-δ) by ring,cos_pi_div_two_sub,sin_sub,δsin,δcos]
    nlinarith [congrArg (fun y => y*cos x) q]

variable {D : Type*} [Category D] [Preadditive D] [HasZeroObject D] [HasShift D ℤ] [∀ n : ℤ, (shiftFunctor D n).Additive]
  [Pretriangulated D] [IsTriangulated D] (σ : Stability D) {A B E : D} {θ : ℝ}

theorem band (h : σ.Between (θ-π) θ E) : σ.mass E ≤ σ.proj θ E +
    (√2/2 * σ.rk (θ-π/2) E + 3*√2/2 * σ.rk (θ-(π/2+δ)) E) := by
  have i (c : ℝ) : Integrable (fun t => arch (t-c)) (σ.meas E) := σ.integrable (by fun_prop) E
  have j : Integrable (fun t => cos (t-θ)) (σ.meas E) := σ.integrable (by fun_prop) E
  rw [σ.proj_eq_integral, rk, rk, ← integral_const_mul, ← integral_const_mul,
    ← integral_add' ((i _).const_mul _) ((i _).const_mul _),
    ← integral_add j (((i (θ-π/2)).const_mul (√2/2)).add ((i (θ-(π/2+δ))).const_mul (3*√2/2)))]
  refine le_trans (by simp) (integral_mono_ae (integrable_const (1 : ℝ))
    (j.add (((i (θ-π/2)).const_mul (√2/2)).add ((i (θ-(π/2+δ))).const_mul (3*√2/2)))) ((σ.ae_of_between h).mono fun t m => ?_))
  simp only [Pi.add_apply]
  rw [← cos_neg (t-θ), neg_sub,show t-(θ-π/2) = π/2-(θ-t) by ring,
    show t-(θ-(π/2+δ)) = π/2+δ-(θ-t) by ring]
  exact major _ (by linarith [m.2]) (by linarith [m.1])


-- Adapted from GLN GenericCuts.lean 104–175, Apache 2.0, 9924a353b78b.
variable (f : A ⟶ B) (θ)
theorem defect_le : defect σ θ f ≤ σ.proj θ (σ.lo θ B) - σ.proj θ (σ.lo θ A) + σ.proj (θ - π) (σ.lo (θ - π) (cone f)) +
    (√2/2 * σ.rk (θ - π / 2) (cone f) + 3*√2/2 * σ.rk (θ - (π/2+δ)) (cone f)) := by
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
  have p := mul_le_mul_of_nonneg_left (r (θ-π/2) (by linarith)) (show 0 ≤ √2/2 by positivity)
  have q := mul_le_mul_of_nonneg_left (r (θ-(π/2+δ)) (by linarith [δpos])) (show 0 ≤ 3*√2/2 by positivity)
  linarith [(σ.proj_additive θ).iso e, proj_sub_pi σ θ (σ.lo (θ - π) (cone f)), σ.proj_additive θ (ext_cone (σ.loMap θ f))]

theorem integral_defect : IntegralLE (defect σ · f) ((4*√2) * σ.mass (cone f)) := by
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
  have ir := (σ.integrable_rk (cone f)).comp_sub_right
  have i : Integrable fun θ => √2/2 * σ.rk (θ - π / 2) (cone f) + 3*√2/2 * σ.rk (θ - (π/2+δ)) (cone f) := ((ir _).const_mul _).add ((ir _).const_mul _)
  refine ⟨_, ik.add i, ?_, fun θ => defect_le σ θ f⟩
  rw [integral_add' ik i, ek, integral_add ((ir _).const_mul _) ((ir _).const_mul _), integral_const_mul, integral_const_mul]
  simp only [integral_sub_right_eq_self (σ.rk · (cone f)), σ.integral_rk]; linarith

theorem exists_grid {ι : Type*} [Fintype ι] {A B : ι → D} (f : ∀ i, A i ⟶ B i) {c : ι → ℝ} (p : ∀ i, 0 ≤ c i) {w : ℝ} (hw : 0 < w)
    (a : ℝ) (N : ℕ) : ∃ t ∈ Ioc a (a + w), ∑ k ∈ .range N, ∑ i, c i * defect σ (t + k * w) (f i) ≤
      (4*√2) / w * ∑ i, c i * σ.mass (cone (f i)) := by
  obtain ⟨t, m, l⟩ := (IntegralLE.sum p fun i => integral_defect σ (f i)).exists_grid
    (fun t => Finset.sum_nonneg fun i _ => mul_nonneg (p i) (by simp)) hw a N
  exact ⟨t, m, l.trans_eq (by rw [Finset.sum_div, Finset.mul_sum]; exact Finset.sum_congr rfl fun _ _ => by ring)⟩

theorem exists_slices {ι : Type*} [Fintype ι] {A B : ι → D} (f : ∀ i, A i ⟶ B i) {c : ι → ℝ} (p : ∀ i, 0 ≤ c i) {w : ℝ} (hw : 0 < w)
    (a : ℝ) (N : ℕ) : ∃ t ∈ Ioc a (a + w), ∑ k ∈ .range N, ∑ i, c i * σ.mass (cone (σ.sliceMap (t + k * w) (t + (k + 1 : ℕ) * w) (f i))) ≤
      (1 + (8*√2) / w) * ∑ i, c i * σ.mass (cone (f i)) := by
  obtain ⟨t, m, l⟩ := exists_grid σ f p hw a (N + 1)
  let d (k : ℕ) := ∑ i, c i * defect σ (t + k * w) (f i)
  let M (k : ℕ) := ∑ i, c i * σ.mass (σ.lo (t + k * w - π) (cone (f i)))
  have pd k : 0 ≤ d k := Finset.sum_nonneg fun i _ => mul_nonneg (p i) (by simp)
  have p0 : 0 ≤ M 0 := Finset.sum_nonneg fun i _ => mul_nonneg (p i) (by simp)
  have lN : M N ≤ ∑ i, c i * σ.mass (cone (f i)) := Finset.sum_le_sum fun i _ => mul_le_mul_of_nonneg_left (σ.mass_lo_le ..) (p i)
  refine ⟨t, m, (Finset.sum_le_sum (g := fun k => d k + d (k + 1) + (M (k + 1) - M k)) fun k _ => ?_).trans ?_⟩
  · simp only [d, M, ← Finset.sum_add_distrib, ← Finset.sum_sub_distrib, ← mul_add, ← mul_sub]
    exact Finset.sum_le_sum fun i _ => mul_le_mul_of_nonneg_left (mass_cone_slice σ _ (by angles)) (p i)
  · rw [Finset.sum_add_distrib, Finset.sum_add_distrib, Finset.sum_range_sub, show (8*√2) / w = 2 * ((4*√2) / w) by ring]
    change ∑ k ∈ .range (N + 1), d k ≤ _ at l
    linarith [Finset.sum_range_succ d N, Finset.sum_range_succ' d N, pd 0, pd N]

theorem improves : 4*√2 < 6 := by
  nlinarith [Real.sq_sqrt (by norm_num : (0:ℝ) ≤ 2)]

-- Any two nonnegative weights satisfying the tests at the switch and pi
-- obey this bound. s,c are sine and cosine of the switch.
theorem two_lower {s c a b : ℝ} (p : 0 < s) (q : s^2 + c^2 = 1)
    (x : 1 ≤ c+a*s) (y : 2 ≤ b*s) : 2*√2 ≤ a+b := by
  have h : 0 ≤ 3-c := by nlinarith [sq_nonneg s]
  have u : 2*√2*s ≤ 3-c := by
    apply le_of_sq_le_sq _ h
    rw [mul_pow,mul_pow,Real.sq_sqrt (by norm_num : (0:ℝ) ≤ 2)]
    nlinarith [sq_nonneg (3*c-1)]
  exact le_of_mul_le_mul_right (by linarith) p


-- Any candidate whose lagged arcs are supported only after nonnegative
-- delays must use an unshifted sine, or it loses all sufficiently small x.
def fits (u v a b : ℝ) : Prop := ∀ x : ℝ, 0 ≤ x → x ≤ π →
  1 ≤ cos x + (a * arch (π/2+u-x) + b * arch (π/2+v-x))

theorem optimal {u v a b : ℝ} (p : 0 ≤ u) (q : u ≤ v) (h : fits u v a b) :
    2*√2 ≤ a+b := by
  have z (t x : ℝ) (l : x ≤ t) : arch (π/2+t-x) = 0 :=
    arch_of_ge ((show π/2 ≤ π/2+t-x by linarith).trans (le_abs_self _))
  have u0 : u = 0 := by
    by_contra n
    let x := min (u/2) (π/2)
    have ux : x ≤ u := (min_le_left ..).trans (by linarith)
    have xp : 0 < x := lt_min (half_pos (lt_of_le_of_ne p (Ne.symm n))) (half_pos pi_pos)
    have xq : x ≤ π := (min_le_right ..).trans (by linarith [pi_pos])
    have c := cos_lt_cos_of_nonneg_of_le_pi (le_refl 0) xq xp
    have w := h x xp.le xq
    rw [z _ _ ux,z _ _ (ux.trans q)] at w
    rw [cos_zero] at c
    linarith
  subst u
  have y := h π pi_pos.le le_rfl
  rw [cos_pi,show π/2+0-π = -(π/2) by ring,arch_of_ge (by rw [abs_neg,abs_of_pos (half_pos pi_pos)])] at y
  have j : v < π := by
    by_contra! m
    rw [z _ _ m] at y
    linarith
  have w := h v q j.le
  rw [z _ _ le_rfl,add_zero (π/2),arch_of_le (abs_le.mpr ⟨by linarith,by linarith⟩ : |π/2-v| ≤ π/2),cos_pi_div_two_sub] at w
  rw [show π/2+v-π = -(π/2-v) by ring,arch_of_le (abs_le.mpr ⟨by linarith,by linarith⟩ : |-(π/2-v)| ≤ π/2),cos_neg,cos_pi_div_two_sub] at y
  have t : 0 < sin v := lt_of_le_of_ne (sin_nonneg_of_nonneg_of_le_pi q j.le) (by intro e; rw [← e] at y; linarith)
  exact two_lower (c := cos v) (a := a) (b := b) t (sin_sq_add_cos_sq v) (by linarith) (by linarith)

#print axioms optimal
#print axioms two_lower
#print axioms major
#print axioms band
#print axioms defect_le
#print axioms integral_defect
#print axioms exists_grid
#print axioms exists_slices
#print axioms improves
end Refined
end RamanujanBound.Descent

