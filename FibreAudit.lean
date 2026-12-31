import Mathlib.Analysis.Complex.Exponential
import Mathlib.Topology.Order.IntermediateValue
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Module

noncomputable section
namespace FibreAudit
open Set Filter Topology
variable {ι : Type*}
abbrev Space (ι : Type*) := ι → ℝ
def cost (s : Finset ι) (x y : Space ι) := ∑ i ∈ s, (x i - y i)^2
def probe (s : Finset ι) (p : Space ι) : Space ι →ₗ[ℝ] ℝ where
  toFun y := ∑ i ∈ s, p i * y i
  map_add' := by intros; simp [mul_add, Finset.sum_add_distrib]
  map_smul' := by intros; simp [Finset.mul_sum, mul_left_comm]

def Segment (C : Set (Space ι)) : Prop :=
  ∀ y ∈ C, ∀ z ∈ C, ∀ t : ℝ, 0 ≤ t → t ≤ 1 → (1-t) • y + t • z ∈ C

lemma expand (s : Finset ι) (x y z : Space ι) (t : ℝ) :
    cost s x ((1-t) • y + t • z) = cost s x y +
      (t^2 * cost s z y - 2*t*(probe s (x-y) z - probe s (x-y) y)) := by
  simp only [cost,probe,LinearMap.coe_mk, AddHom.coe_mk, Pi.add_apply, Pi.sub_apply,Pi.smul_apply,smul_eq_mul,
      Finset.mul_sum, ← Finset.sum_sub_distrib, ← Finset.sum_add_distrib]
  apply Finset.sum_congr rfl
  intros
  ring

lemma direction {A B : ℝ} (ha : 0 ≤ A)
    (h : ∀ t : ℝ, 0 ≤ t → t ≤ 1 → 0 ≤ t^2 * A - 2*t*B) : B ≤ 0 := by
  by_contra! p
  let t := min 1 (B / (A+1))
  have ht : 0 < t := lt_min one_pos (by positivity)
  have k := (le_div_iff₀ (show 0 < A+1 by positivity)).mp (show t ≤ B/(A+1) from min_le_right ..)
  have l : t*A < 2*B := by linarith
  linarith [mul_lt_mul_of_pos_left l ht,h t ht.le (min_le_left ..)]

theorem separate {C : Set (Space ι)} (hc : IsCompact C) (hne : C.Nonempty) (seg : Segment C)
    {x : Space ι} (out : x ∉ C) : ∃ s p, ∀ z ∈ C, probe s p z < probe s p x := by
  let U := fun i : ι => {y : Space ι | y i ≠ x i}
  have cov : C ⊆ ⋃ i, U i := by
    intro y hy
    exact mem_iUnion.mpr (Function.ne_iff.mp (show y ≠ x by rintro rfl; contradiction))
  obtain ⟨s,hs⟩ := hc.elim_finite_subcover U (fun i => isOpen_ne_fun (continuous_apply i) continuous_const) cov
  have cont : Continuous (cost s x) :=
    continuous_finsetSum s fun i _ => (continuous_const.sub (continuous_apply i)).pow 2
  obtain ⟨y,hy,m⟩ := hc.exists_isMinOn hne cont.continuousOn
  obtain ⟨i,hi,hix⟩ := mem_iUnion₂.mp (hs hy)
  have pos : 0 < cost s x y :=
    Finset.sum_pos' (fun j _ => sq_nonneg _) ⟨i,hi,sq_pos_of_ne_zero (sub_ne_zero.mpr (Ne.symm hix))⟩
  have e : probe s (x-y) x - probe s (x-y) y = cost s x y := by
    simp only [probe,LinearMap.coe_mk, AddHom.coe_mk,Pi.sub_apply, ← Finset.sum_sub_distrib,cost]
    apply Finset.sum_congr rfl
    intros
    ring
  refine ⟨s,x-y,fun z hz => ?_⟩
  have d : probe s (x-y) z - probe s (x-y) y ≤ 0 := by
    apply direction (A := cost s z y) (Finset.sum_nonneg fun _ _ => sq_nonneg _)
    intro t ht h1
    have a : cost s x y ≤ cost s x ((1-t) • y + t • z) := m (seg y hy z hz t ht h1)
    rw [expand] at a
    linarith
  linarith

def Support (C : Set (Space ι)) (D : Module.End ℝ (Space ι)) (δ W : ℝ) (x : Space ι) :=
  ∀ s p (a b : ℝ), (∀ y ∈ C, |probe s p y| ≤ a ∧ |probe s p (D y)| ≤ b) →
     |probe s p x| ≤ δ * a + W * b

lemma max_signed {C : Set (Space ι)} (hc : IsCompact C) (ne : C.Nonempty)
    (symm : ∀ y ∈ C, -y ∈ C) (f : Space ι →ₗ[ℝ] ℝ) (cf : Continuous f) :
    ∃ y ∈ C, ∀ z ∈ C, |f z| ≤ f y := by
  obtain ⟨y,hy,m⟩ := hc.exists_isMaxOn ne cf.continuousOn
  exact ⟨y,hy,fun z hz => abs_le'.mpr ⟨m hz,by simpa using m (symm z hz)⟩⟩

theorem decompose {C : Set (Space ι)} (hc : IsCompact C) (seg : Segment C)
    (symm : ∀ y ∈ C, -y ∈ C) {D : Module.End ℝ (Space ι)} (cd : Continuous D)
    {δ W : ℝ} {x : Space ι} (hp : 0 < δ) (test : Support C D δ W x) :
    ∃ y ∈ C, ∃ z ∈ C, δ • y + W • D z = x := by
  have ne : C.Nonempty := by
    by_contra empty
    have := test ∅ 0 (-1) 0 (fun y h => (empty ⟨y,h⟩).elim)
    linarith [abs_nonneg (probe ∅ 0 x)]
  let f := fun q : Space ι × Space ι => δ • q.1 + W • D q.2
  have cf : Continuous f := continuous_pi fun i =>
    (continuous_const.mul ((continuous_apply i).comp continuous_fst)).add
      (continuous_const.mul ((continuous_apply i).comp (cd.comp continuous_snd)))
  have seg' : Segment (f '' (C ×ˢ C)) := by
    rintro _ ⟨⟨y,z⟩,⟨hy,hz⟩,rfl⟩ _ ⟨⟨u,v⟩,⟨hu,hv⟩,rfl⟩ t ht h1
    refine ⟨((1-t) • y + t • u,(1-t) • z + t • v), ⟨seg y hy u hu t ht h1,seg z hz v hv t ht h1⟩,?_⟩
    simp only [f,map_add,map_smul]
    module
  suffices x ∈ f '' (C ×ˢ C) by
    obtain ⟨⟨y,z⟩,⟨hy,hz⟩,e⟩ := this
    exact ⟨y,hy,z,hz,e⟩
  by_contra out
  obtain ⟨s,p,lt⟩ := separate ((hc.prod hc).image cf) ((ne.prod ne).image _) seg' out
  have cont : Continuous (probe s p) :=
    continuous_finsetSum s fun i _ => continuous_const.mul (continuous_apply i)
  obtain ⟨y,hy,a⟩ := max_signed hc ne symm _ cont
  obtain ⟨z,hz,b⟩ := max_signed hc ne symm ((probe s p).comp D) (cont.comp cd)
  have e := lt _ ⟨(y,z),⟨hy,hz⟩,rfl⟩
  simp only [f,map_add,map_smul,smul_eq_mul] at e
  exact e.not_ge (le_of_abs_le (test s p _ _ fun u hu => ⟨a u hu,b u hu⟩))


theorem vanishing {C : Set (Space ι)} (hc : IsCompact C) (seg : Segment C)
    (symm : ∀ y ∈ C, -y ∈ C) {D : Module.End ℝ (Space ι)} (cd : Continuous D)
    {L : ℕ → Space ι} (near : ∀ δ : ℝ, 0 < δ → ∃ W, ∀ n, Support C D δ W (L n))
    (E : (ℕ → Space ι) → ℂ)
    (bound : ∃ K : ℝ, ∀ S, (∀ n, S n ∈ C) → ‖E S‖ ≤ K)
    (ann : ∀ S T : ℕ → Space ι, (∀ n, S n ∈ C) → (∀ n, T n ∈ C) → ∀ δ W : ℝ,
      E (fun n => δ • S n + W • D (T n)) = δ * E S) : E L = 0 := by
  obtain ⟨K,hK⟩ := bound
  by_contra hn
  have p := norm_pos_iff.mpr hn
  let δ := ‖E L‖ / (|K|+1)
  have pos : 0 < δ := by unfold δ; positivity
  obtain ⟨W,h⟩ := near δ pos
  choose S hS T hT eq using fun n => decompose hc seg symm cd pos (h n)
  have eq' := ann S T hS hT δ W
  rw [funext eq] at eq'
  have le : ‖E L‖ ≤ δ * |K| := by
    rw [eq', Complex.norm_mul,Complex.norm_real,Real.norm_eq_abs,abs_of_pos pos]
    exact mul_le_mul_of_nonneg_left ((hK S hS).trans (le_abs_self _)) pos.le
  have key : δ * (|K|+1) = ‖E L‖ := div_mul_cancel₀ _ (by positivity)
  linarith


def Box (H : Submodule ℝ (Space ι)) (b : Space ι) := {y : Space ι | y ∈ H ∧ ∀ i, |y i| ≤ b i}

theorem compact_box (H : Submodule ℝ (Space ι)) (cl : IsClosed (H : Set (Space ι))) (b : Space ι) :
    IsCompact (Box H b) := by
  have e : Box H b = Icc (-b) b ∩ (H : Set (Space ι)) := by
    ext y
    exact ⟨fun h => ⟨⟨fun i => (abs_le.mp (h.2 i)).1,fun i => (abs_le.mp (h.2 i)).2⟩,h.1⟩,
      fun h => ⟨h.2,fun i => abs_le.mpr ⟨h.1.1 i,h.1.2 i⟩⟩⟩
  rw [e]
  exact isCompact_Icc.inter_right cl

theorem segment_box (H : Submodule ℝ (Space ι)) (b : Space ι) : Segment (Box H b) := by
  intro y hy z hz t ht h1
  refine ⟨H.add_mem (H.smul_mem _ hy.1) (H.smul_mem _ hz.1), fun i => ?_⟩
  simp only [Pi.add_apply,Pi.smul_apply,smul_eq_mul]
  apply (abs_add_le ..).trans
  rw [abs_mul,abs_mul, abs_of_nonneg ht, abs_of_nonneg (sub_nonneg.mpr h1)]
  linarith [mul_le_mul_of_nonneg_left (hy.2 i) (sub_nonneg.mpr h1),mul_le_mul_of_nonneg_left (hz.2 i) ht]

theorem symmetric_box (H : Submodule ℝ (Space ι)) (b : Space ι) : ∀ y ∈ Box H b, -y ∈ Box H b :=
  fun _ hy => ⟨H.neg_mem hy.1, fun i => by simpa using hy.2 i⟩

#print axioms compact_box
#print axioms segment_box
#print axioms symmetric_box
#print axioms separate
#print axioms decompose
#print axioms vanishing

end FibreAudit
