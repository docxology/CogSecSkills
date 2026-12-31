import TraceBand
import Mathlib.Topology.Order.IntermediateValue

namespace SignBridge
open Filter Topology
variable {P : ℝ → Prop}

-- A single open interval plus addition forces an entire tail if P contains a positive number.
-- Here only the even positive integers are used.
theorem obstruction (add : ∀ {x y}, P x → P y → P (x+y))
    (avoid : ∀ a : ℕ, ¬P (2*((a:ℝ)+1)))
    {x t : ℝ} (band : ∀ᶠ y in 𝓝 x, P y) (ht : P t) : t ≤ 0 := by
  by_contra! pos
  obtain ⟨ε,hε,h⟩ := Metric.eventually_nhds_iff.mp band
  obtain ⟨m,hm⟩ := exists_nat_gt (-x/t)
  have hx : 0 < x + m*t := by linarith [(div_lt_iff₀ pos).mp hm]
  obtain ⟨n,hn⟩ := exists_nat_gt (2/ε)
  have hn' := (div_lt_iff₀ hε).mp hn
  have pn : (0:ℝ) < n := (by positivity : (0:ℝ) < 2/ε).trans hn
  let a := ⌊n*(x+m*t)/2⌋₊
  have lo : (a:ℝ) ≤ n*(x+m*t)/2 := Nat.floor_le (by positivity)
  have hi : n*(x+m*t)/2 < (a:ℝ)+1 := Nat.lt_floor_add_one _
  let u := 2*((a:ℝ)+1)/n
  have p : x < u - m*t := by
    rw [lt_sub_iff_add_lt, lt_div_iff₀ pn]; linarith
  have q : u - m*t < x+ε := by
    rw [sub_lt_iff_lt_add, div_lt_iff₀ pn]; linarith
  have mem : P (u - m*t) := h (by rw [Real.dist_eq,abs_lt]; constructor <;> linarith)
  have shift (k : ℕ) : P (u - m*t + k*t) := by
    induction k with
    | zero => simpa using mem
    | succ k ih => simpa [add_mul,add_assoc] using add ih ht
  have pu : P u := by simpa using shift m
  have copies (k : ℕ) : 0 < k → P (k*u) := by
    induction k with
    | zero => simp
    | succ k ih =>
      intro _
      by_cases e : k = 0
      · simpa [e] using pu
      simpa [add_mul] using add (ih (by omega)) pu
  apply avoid a
  have id : n*u = 2*((a:ℝ)+1) := by unfold u; field_simp
  exact id ▸ copies n (by exact_mod_cast pn)

theorem convert_band {c x : ℝ} (hc : 0 < c)
    (H : ∀ᶠ μ in 𝓝 x, μ ≠ 0 → ∀ l, l*(μ+c) = μ → P l) :
    ∃ y, ∀ᶠ z in 𝓝 y, P z := by
  obtain ⟨μ,h,avoid⟩ := ((infinite_of_mem_nhds _ H.eventually_nhds).sdiff (Set.toFinite {0,-c})).nonempty
  obtain ⟨a,b⟩ : μ ≠ 0 ∧ μ+c ≠ 0 := by simpa [add_eq_zero_iff_eq_neg] using avoid
  have n : 1 - μ/(μ+c) ≠ 0 := by field_simp; simp [hc.ne', b]
  let f := fun t => t*c/(1-t)
  have cont : ContinuousAt f (μ/(μ+c)) := by unfold f; fun_prop (disch := assumption)
  have e : f (μ/(μ+c)) = μ := by unfold f; rw [div_eq_iff n]; field_simp; ring
  have lim := cont.tendsto
  rw [e] at lim
  refine ⟨μ/(μ+c), ?_⟩
  filter_upwards [lim.eventually h, lim.eventually_ne a, eventually_ne_nhds (sub_ne_zero.mp n).symm] with l hl nz ne
  apply hl nz
  have : 1-l ≠ 0 := sub_ne_zero.mpr ne.symm
  unfold f
  field_simp
  ring

theorem sign {c μ : ℝ} (s : ℝ) (hs : s^2 = 1) (hc : 0 < c)
    (H : μ ≠ 0 → ∀ l, l * (μ - s*c) = μ → P l)
    (nonpos : ∀ l, P l → l ≤ 0) : 0 ≤ s*μ := by
  by_contra! neg
  have lt : s*μ-c < 0 := by linarith
  have bad := div_pos_of_neg_of_neg neg lt
  refine bad.not_ge (nonpos _ (H (by intro e; simp [e] at neg) _ ?_))
  rw [div_mul_eq_mul_div, div_eq_iff lt.ne]
  linear_combination -μ*c*hs

theorem cancel (a c l V S : ℂ) (h : a+c ≠ 0) (e : c*l = 2*(a+c)) :
    c*V+c*S - c/(a+c)*((a+c)*(V-S)+c*l*S) = 0 := by
  rw [e]
  field_simp
  ring

theorem wave_seq {Ω : Type} (T : Ω → Ω) (θ : ℂ)
    (waves : ∀ ε : ℝ, 0 < ε → ∃ f : Ω → ℂ, ∀ ω, ‖f ω‖ = 1 ∧ ‖f (T ω) - θ * f ω‖ ≤ ε) :
    ∃ F : ℕ → Ω → ℂ, (∀ n ω, F n ω * star (F n ω) = 1) ∧
      ∀ ε : ℝ, 0 < ε → ∀ᶠ n in atTop, ∀ ω, ‖F n (T ω) - θ * F n ω‖ ≤ ε := by
  choose F norm near using fun n : ℕ => waves (1/(n+1)) (by positivity)
  refine ⟨F, fun n ω => ?_, fun ε hε => ?_⟩
  · simp [Complex.mul_conj, Complex.normSq_eq_norm_sq, norm]
  obtain ⟨m,hm⟩ := exists_nat_gt (1/ε)
  filter_upwards [eventually_ge_atTop m] with n hn
  intro ω
  refine (near n ω).trans ((div_le_iff₀ (by positivity : (0:ℝ) < n+1)).mpr ?_)
  have e : (m:ℝ) ≤ n := by exact_mod_cast hn
  linarith [mul_le_mul_of_nonneg_left e hε.le, (div_lt_iff₀ hε).mp hm]

-- Exact sufficient hypotheses, leaving only geometric inputs as premises.
open RamanujanBound.Sign
theorem from_jacobi {b : ℕ} {w d : ℤ → ℝ} (hb : 0 < b) (hw : ∀ j, w j ≠ 0)
    (pw : Function.Periodic w b) (pd : Function.Periodic d b)
    (add : ∀ {x y}, P x → P y → P (x+y)) (avoid : ∀ a : ℕ, ¬P (2*((a:ℝ)+1)))
    {c : ℝ} (hc : 0 < c)
    (lift : ∀ (μ : ℝ) (θ : ℂ) (v : ℤ → ℂ), ‖θ‖ = 1 → θ ≠ 1 → v ≠ 0 →
      Bloch b θ v → (∀ j, jacobi w d v j = μ * v j) → μ ≠ 0 → ∀ l, l*(μ+c) = μ → P l)
    {C ν : ℝ} (s : ℝ) (hs : s^2 = 1) (hC : 0 < C)
    (target : ν ≠ 0 → ∀ l, l * (ν - s*C) = ν → P l) : 0 ≤ s*ν := by
  obtain ⟨x,band⟩ := direct_band hw hb pw pd
  obtain ⟨_,tune⟩ := convert_band (P := P) hc (x := x)
    (band.mono fun μ ⟨θ,n,h,v,ne,bl,e⟩ => lift μ θ v n h ne bl e)
  exact sign s hs hC target (fun _ ht => obstruction add avoid tune ht)

#print axioms from_jacobi
#print axioms obstruction
#print axioms convert_band
#print axioms sign
#print axioms cancel
#print axioms wave_seq
end SignBridge
