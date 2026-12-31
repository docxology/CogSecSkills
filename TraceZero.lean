import LoopCheck
import Mathlib.Topology.Order.IntermediateValue
noncomputable section
namespace RamanujanBound.Sign
open Function Set
variable {w d : ℤ → ℝ}
def fac (w : ℤ → ℝ) : ℕ → ℝ
| 0 => 1
| n+1 => fac w n * w (n+1)

lemma fac_ne (hw : ∀ j, w j ≠ 0) (n : ℕ) : fac w n ≠ 0 := by
  induction n with
  | zero => simp [fac]
  | succ n ih => exact mul_ne_zero ih (hw _)

def sc (w d : ℤ → ℝ) (x y : ℝ) (n : ℕ) (μ : ℝ) := fac w n * wave w d x y μ (n+1)

lemma sc_rec (hw : ∀ j, w j ≠ 0) (d : ℤ → ℝ) (x y μ : ℝ) (n : ℕ) :
    sc w d x y (n+2) μ = (μ - d (n+1+1)) * sc w d x y (n+1) μ -
        w (n+1)^2 * sc w d x y n μ := by
  have h := hw (n+1+1)
  unfold sc
  rw [fac, wave, Nat.cast_succ, fac]
  field_simp

lemma first (hw : ∀ j, w j ≠ 0) (d : ℤ → ℝ) (x y μ : ℝ) :
    sc w d x y 1 μ = (μ-d 1)*y - w 0*x := by
  have := hw 1
  simp [sc,fac,wave]
  field_simp

lemma last_zero {a M : ℝ} {f : ℝ → ℝ} (hf : Continuous f) (h : a ≤ M)
    (neg : f a < 0) (pos : 0 < f M) :
    ∃ z ∈ Ioo a M, f z = 0 ∧ ∀ y ∈ Ioc z M, 0 < f y := by
  obtain ⟨x,hx,ex⟩ := intermediate_value_Icc h hf.continuousOn (show (0:ℝ) ∈ Icc (f a) (f M) from ⟨neg.le,pos.le⟩)
  have c := (isCompact_Icc (a := a) (b := M)).inter_right (isClosed_eq hf continuous_const (g := fun _ => (0:ℝ)))
  obtain ⟨z,⟨hz,ez⟩,maxz⟩ := c.exists_isMaxOn ⟨x,hx,ex⟩ continuous_id.continuousOn
  change f z = 0 at ez
  refine ⟨z, ⟨hz.1.lt_of_ne (by rintro rfl; linarith), hz.2.lt_of_ne (by rintro rfl; linarith)⟩,ez,?_⟩
  intro y hy
  by_contra! hn
  obtain ⟨t,ht,et⟩ := intermediate_value_Icc hy.2 hf.continuousOn (show (0:ℝ) ∈ Icc (f y) (f M) from ⟨hn,pos.le⟩)
  exact (hy.1.trans_le ht.1).not_ge (maxz (a := t) ⟨⟨hz.1.trans (hy.1.le.trans ht.1),ht.2⟩,et⟩)

lemma bound (w d : ℤ → ℝ) (b : ℕ) :
    ∃ M : ℝ, ∀ n : ℕ, n ≤ b → 1 + w n ^ 2 < M - d (n+1) := by
  induction b with
  | zero =>
    refine ⟨2 + w 0 ^ 2 + d 1, fun n hn => ?_⟩
    have : n = 0 := by omega
    subst n
    simp only [Nat.cast_zero,zero_add]
    linarith
  | succ b ih =>
    obtain ⟨M,h⟩ := ih
    refine ⟨max M (2 + w (↑(b+1:ℕ))^2 + d (↑(b+1:ℕ)+1)), fun n hn => ?_⟩
    rcases Nat.eq_or_lt_of_le hn with he|hl
    · subst n
      linarith [le_max_right M (2 + w (↑(b+1:ℕ))^2 + d (↑(b+1:ℕ)+1))]
    · exact (h n (by omega)).trans_le (sub_le_sub_right (le_max_left _ _) _)

lemma growing {M : ℝ} {b : ℕ}
    (hm : ∀ n : ℕ, n ≤ b → 1 + w n ^ 2 < M - d (n+1))
    (F : ℕ → ℝ) (h0 : F 0 = 1) (h1 : 1 < F 1)
    (recF : ∀ n : ℕ, F (n+2) = (M-d (n+1+1)) * F (n+1) - w (n+1)^2 * F n)
    (n : ℕ) (hn : n ≤ b) : 0 < F n ∧ F n < F (n+1) := by
  induction n with
  | zero => rw [h0]; exact ⟨one_pos,h1⟩
  | succ n ih =>
    obtain ⟨h,k⟩ := ih (by omega)
    have h' := hm _ hn
    rw [Nat.cast_succ] at h'
    refine ⟨h.trans k, ?_⟩
    rw [recF]
    linarith [mul_lt_mul_of_pos_right h' (h.trans k), mul_le_mul_of_nonneg_left k.le (sq_nonneg (w (n+1)))]


lemma roots {M : ℝ} {b : ℕ} (hw : ∀ j, w j ≠ 0)
    (hm : ∀ n : ℕ, n ≤ b → 1 + w n ^ 2 < M - d (n+1))
    (pos : ∀ n : ℕ, n ≤ b → 0 < sc w d 0 1 (n+1) M)
    (n : ℕ) (hn : n ≤ b) :
    ∃ z < M, sc w d 0 1 (n+1) z = 0 ∧ 0 < sc w d 0 1 n z ∧
      ∀ y ∈ Ioc z M, 0 < sc w d 0 1 (n+1) y := by
  induction n with
  | zero =>
    have h := hm 0 hn
    simp only [Nat.cast_zero,zero_add] at h
    refine ⟨d 1, by linarith [sq_nonneg (w 0)], ?_, ?_, fun y hy => ?_⟩
    · simp [first hw]
    · simp [sc,fac,wave]
    · simpa [first hw] using hy.1
  | succ n ih =>
    obtain ⟨z,hz,e,p,q⟩ := ih (by omega)
    have c : Continuous (sc w d 0 1 (n+2)) :=
      continuous_const.mul (continuous_wave 0 1 _)
    have neg : sc w d 0 1 (n+2) z < 0 := by
      rw [sc_rec hw, e, mul_zero]
      exact sub_neg.mpr (mul_pos (sq_pos_of_ne_zero (hw _)) p)
    obtain ⟨x,hx,ex,r⟩ := last_zero c hz.le neg (pos _ hn)
    exact ⟨x,hx.2,ex,q x ⟨hx.1,hx.2.le⟩,r⟩

lemma traceZero {b : ℕ} (hw : ∀ j, w j ≠ 0) (hb : 0 < b) (pw : Periodic w b)
    (d : ℤ → ℝ) : ∃ μ : ℝ, wave w d 1 0 μ b + wave w d 0 1 μ (b+1) = 0 := by
  match b with
  | 0 => omega
  | 1 => exact ⟨d 1, by simp [wave]⟩
  | n+2 =>
    obtain ⟨M,hm⟩ := bound w d (n+1)
    have h := hm 0 (by omega)
    simp only [Nat.cast_zero,zero_add] at h
    let P := sc w d 0 1
    let Q := sc w d 1 0
    have G := growing hm (fun i => P i M) (by simp [P,sc,fac,wave])
        (by simp [P,first hw]; linarith [sq_nonneg (w 0)]) (sc_rec hw d 0 1 M)
    have H := growing hm (fun i => P i M + w 0 * Q i M) (by simp [P,Q,sc,fac,wave])
        (by simp [P,Q,first hw]; linarith)
        (fun i => by dsimp [P,Q]; rw [sc_rec hw, sc_rec hw d 1 0 M]; ring)
    obtain ⟨z,hz,e,p,_⟩ := roots hw hm (fun i hi => (G i hi).1.trans (G i hi).2) n (by omega)
    let T := fun μ => fac w (n+2) * (wave w d 1 0 μ (n+2) + wave w d 0 1 μ (n+2+1))
    have c : Continuous T := continuous_const.mul ((continuous_wave 1 0 _).add (continuous_wave 0 1 _))
    have top : 0 < T M := by
      have id : T M = w 0 * Q (n+1) M + P (n+2) M := by
        have pe := pw.eq
        rw [show (↑(n+2:ℕ) : ℤ) = n+1+1 by omega] at pe
        dsimp [T,P,Q,sc]
        rw [fac, Nat.cast_succ, pe]
        ring
      rw [id]
      linarith [(G (n+1) le_rfl).2, (H (n+1) le_rfl).1]
    have low : T z < 0 := by
      have neg : sc w d 0 1 (n+2) z < 0 := by
        rw [sc_rec hw, e, mul_zero]
        exact sub_neg.mpr (mul_pos (sq_pos_of_ne_zero (hw _)) p)
      have bz := (mul_eq_zero.mp e).resolve_left (fac_ne hw _)
      have det := wronskian (d := d) (μ := z) hw (n+2)
      rw [pw.eq, mul_eq_left₀ (hw 0), bz, mul_zero, sub_zero] at det
      have id : T z = sc w d 0 1 (n+2) z * (wave w d 1 0 z (n+2)^2 + 1) := by
        dsimp [T,sc]
        linear_combination -fac w (n+2) * wave w d 1 0 z (n+2) * det
      rw [id]
      exact mul_neg_of_neg_of_pos neg (by positivity)
    obtain ⟨x,_,ex⟩ := intermediate_value_Icc hz.le c.continuousOn (show (0:ℝ) ∈ Icc (T z) (T M) from ⟨low.le,top.le⟩)
    exact ⟨x,(mul_eq_zero.mp ex).resolve_left (fac_ne hw _)⟩

#print axioms traceZero

end RamanujanBound.Sign
