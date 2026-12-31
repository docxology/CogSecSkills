-- GLN 9924a353b78b Apache 2.0. Parameterized field condition and finite matching input.
import GaussianModel.Ramanujan.Pigeonhole.EntropyOfProducts
import GaussianModel.Ramanujan.Pigeonhole.MatchingError
import GaussianModel.Ramanujan.LengthCategory.Ultraproduct
namespace RamanujanBound
structure Fld (_p : ℕ) where
  accepts : ∀ {K : Type} [Field K], LenCat K → Prop
  closed : ∀ {K : Type} [Field K] {I : Type} (u : Ultrafilter I) {C : I → LenCat K},
    (∀ i, accepts (C i)) → accepts (LenCat.ultra u C)
def LenCat.Over {K : Type} [Field K] (C : LenCat K) {p : ℕ} (F : Fld p) := F.accepts C
theorem LenCat.Over.ultra {K : Type} [Field K] {p : ℕ} {F : Fld p} {I : Type} (u : Ultrafilter I) {C : I → LenCat K}
    (h : ∀ i, (C i).Over F) : (LenCat.ultra u C).Over F := F.closed u h
end RamanujanBound
noncomputable section
namespace RamanujanBound.Pigeon
open CategoryTheory Limits Finset

attribute [local instance] Abelian.hasFiniteBiproducts

section
variable {B D D' : Type*} [Category B] [Category D] [Abelian D] [SemiLength D] [Category D'] [Abelian D'] [SemiLength D'] (Φ : Bool → B ⥤ D)
  {V X : Type} [Fintype V] [Fintype X] (s t : X → V) (E : V → B) (f : ∀ x, E (s x) ⟶ E (t x))

def defect {P Q : B} (g : P ⟶ Q) (φ : (Φ true).obj P ⟶ (Φ false).obj P) (ψ : (Φ true).obj Q ⟶ (Φ false).obj Q) :=
  (Φ true).map g ≫ ψ - φ ≫ (Φ false).map g

def err (φ : ∀ v, (Φ true).obj (E v) ⟶ (Φ false).obj (E v)) : ℝ := ∑ v, isoError (φ v) + ∑ x, rank (defect Φ (f x) (φ (s x)) (φ (t x)))

omit [SemiLength D] [SemiLength D'] in
theorem defect_comp (G : D ⥤ D') [G.Additive] {P Q : B} (g : P ⟶ Q) (φ ψ) :
    defect (Φ · ⋙ G) g (G.map φ) (G.map ψ) = G.map (defect Φ g φ ψ) := by simp [defect]

theorem rank_defect_comp (G : D ⥤ D') [G.Additive] [PreservesFiniteLimits G] [PreservesFiniteColimits G] {c} [Scales G c] {P Q : B} (g : P ⟶ Q) (φ ψ) :
    rank (defect (Φ · ⋙ G) g (G.map φ) (G.map ψ)) = c * rank (defect Φ g φ ψ) := (congrArg rank (defect_comp ..)).trans (rank_map G _)

theorem err_comp (G : D ⥤ D') [G.Additive] [PreservesFiniteLimits G] [PreservesFiniteColimits G] {c} [Scales G c] (φ) :
    err (Φ · ⋙ G) s t E f (fun v => G.map (φ v)) = c * err Φ s t E f φ := by
  simp only [err, mul_add, mul_sum]; congr! 2
  exacts [isoError_map G _, rank_defect_comp ..]

variable {Φ} in
theorem err_iso {Ψ : Bool → B ⥤ D} (e : ∀ b, Φ b ≅ Ψ b) (φ) : ∃ ψ, err Ψ s t E f ψ = err Φ s t E f φ := by
  refine ⟨fun v => (e true).inv.app _ ≫ φ v ≫ (e false).hom.app _, ?_⟩
  unfold err; congr! 2 with v _ x
  · simp [isoError_eq, fun b => len_congr ((e b).app (E v))]
  · exact (rank_congr ((e true).app _) ((e false).app _) (by simp [defect])).symm

end

variable {K : Type} [Field K] {A : Type} [Fintype A] {C D : LenCat K} {w : A → ℝ}

@[reducible] def sumFunctor (T : ∀ a, LenFunctor K C D (w a)) : (A → C) ⥤ D where
  obj X := ⨁ fun a => (T a).obj (X a)
  map f := biproduct.map fun a => (T a).map (f a)
  map_id _ := by ext; simp
  map_comp _ _ := by ext; simp

instance (T : ∀ a, LenFunctor K C D (w a)) : (sumFunctor T).Additive := ⟨by intros; ext; simp⟩
instance (T : ∀ a, LenFunctor K C D (w a)) : (sumFunctor T).Linear K := ⟨by intros; ext; simp⟩

theorem rank_biproduct {ι : Type} [Fintype ι] {X Y : ι → D} (f : ∀ i, X i ⟶ Y i) : rank (biproduct.map f) = ∑ i, rank (f i) :=
  (rank_eq_len (biproduct.map fun i => factorThruImage (f i)) (biproduct.map fun i => image.ι (f i)) (by ext; simp)).trans (by simp)

theorem rank_sumFunctor (T : ∀ a, LenFunctor K C D (w a)) {X Y : A → C} (f : X ⟶ Y) : rank ((sumFunctor T).map f) = ∑ a, w a * rank (f a) :=
  (rank_biproduct _).trans (sum_congr rfl fun a _ => rank_map (T a).toFunctor _)

@[reducible] def single [DecidableEq A] (a : A) : C ⥤ (A → C) where
  obj X a' := ⨁ fun _ : PLift (a = a') => X
  map f _ := biproduct.map fun _ => f
  map_id _ := by ext; simp
  map_comp _ _ := by ext; simp

instance [DecidableEq A] (a : A) : (single (C := C) a).Additive := ⟨by intros; ext; simp⟩
instance [DecidableEq A] (a : A) : (single (C := C) a).Linear K := ⟨by intros; ext; simp⟩

structure Means {p : ℕ} (F : Fld p) (A : Type) [Fintype A] (C : LenCat K) (σ : ℝ) where
  D : LenCat K
  Φ : Bool → (A → C) ⥤ D
  w : Bool → A → ℝ
  isOver : D.Over F
  nonneg (b a) : 0 ≤ w b a
  sum_eq (b) : ∑ a, w b a = σ
  disjoint (a) : w true a = 0 ∨ w false a = 0
  rank_eq (b) {X Y : A → C} (f : X ⟶ Y) : rank ((Φ b).map f) = ∑ a, w b a * rank (f a)
  additive (b) : (Φ b).Additive := by infer_instance
  linear (b) : (Φ b).Linear K := by infer_instance

variable {p : ℕ} {F : Fld p} {σ : ℝ}

namespace Means
attribute [instance] additive linear

abbrev comp (P : Means F A C σ) {c σ' : ℝ} (G : LenFunctor K P.D D c) (o : D.Over F) (l : 0 ≤ c) (e : c * σ = σ') : Means F A C σ' where
  D := D
  Φ b := P.Φ b ⋙ G.toFunctor
  w b a := c * P.w b a
  isOver := o
  nonneg b a := mul_nonneg l (P.nonneg b a)
  sum_eq b := by rw [← mul_sum, P.sum_eq, e]
  disjoint a := (P.disjoint a).imp (by simp +contextual) (by simp +contextual)
  rank_eq b _ _ f := (rank_map G.toFunctor _).trans (by simp [P.rank_eq, mul_sum, mul_assoc])

variable (P : Means F A C 1) {X Y : A → C} {r : ℝ}

theorem rank_le (b) {f : X ⟶ Y} (h : ∀ a, rank (f a) ≤ r) : rank ((P.Φ b).map f) ≤ r := by
  rw [P.rank_eq, ← one_mul r, ← congrArg (· * r) (P.sum_eq b), sum_mul]
  exact sum_le_sum fun a _ => mul_le_mul_of_nonneg_left (h a) (P.nonneg b a)

theorem len_le (b) (h : ∀ a, len (X a) ≤ r) : len ((P.Φ b).obj X) ≤ r := by simpa using P.rank_le b (f := 𝟙 X) (by simpa)

theorem exists_mean (b) : ∃ T : ∀ a, LenFunctor K C P.D (P.w b a), Nonempty (P.Φ b ≅ sumFunctor T) := by
  classical
  let i (X : A → C) (a) : (single a).obj (X a) ⟶ X := fun a' => biproduct.desc fun h => eqToHom (congrArg X h.down)
  let r (X : A → C) (a) : X ⟶ (single a).obj (X a) := fun a' => biproduct.lift fun h => eqToHom (congrArg X h.down.symm)
  have ir (X a) : i X a ≫ r X a = 𝟙 _ := by ext a' ⟨rfl⟩ ⟨_⟩; simp [i, r]
  have zero (X a a') (n : a ≠ a') : i X a ≫ r X a' = 0 := by ext _ ⟨rfl⟩ ⟨h⟩; exact (n h).elim
  have ri (X) : ∑ a, r X a ≫ i X a = 𝟙 X := funext fun a => ((Pi.eval _ a).map_sum ..).trans <| by
    refine (Fintype.sum_eq_single a fun a' n => ?_).trans ?_
    · exact biproduct.lift_desc.trans (sum_eq_zero fun h => (n h.down).elim)
    exact biproduct.lift_desc.trans ((Fintype.sum_subsingleton _ ⟨rfl⟩).trans (Category.id_comp _))
  have nat {X Y} (f : X ⟶ Y) (a) : f ≫ r Y a = r X a ≫ (single a).map (f a) := by ext _ ⟨rfl⟩; simp [r]
  clear_value i r
  refine ⟨fun a => .ofRank (single a ⋙ P.Φ b) fun f => (P.rank_eq ..).trans ?_, ⟨NatIso.ofComponents (fun X =>
    (⟨biproduct.lift fun a => (P.Φ b).map (r X a), biproduct.desc fun a => (P.Φ b).map (i X a), ?_, ?_⟩ :
      _ ≅ ⨁ fun a => (P.Φ b).obj ((single a).obj (X a)))) fun {X Y} f => ?_⟩⟩
  · refine (Fintype.sum_eq_single a fun a' n => ?_).trans ?_
    · exact mul_eq_zero_of_right _ ((rank_biproduct fun _ : PLift (a = a') => f).trans (sum_eq_zero fun h => (n h.down.symm).elim))
    · congr 1; exact (rank_biproduct fun _ : PLift (a = a) => f).trans (Fintype.sum_subsingleton _ (PLift.up rfl))
  · simp only [biproduct.lift_desc, ← Functor.map_comp, ← Functor.map_sum, ri, CategoryTheory.Functor.map_id]
  · refine biproduct.hom_ext' _ _ fun a => biproduct.hom_ext _ _ fun a' => ?_
    obtain rfl | n := eq_or_ne a a' <;> simp [-Functor.map_comp, ← Functor.map_comp, *]
  · change _ = _ ≫ biproduct.map fun a => (P.Φ b).map ((single a).map (f a))
    exact biproduct.hom_ext _ _ fun a => by simp [-Functor.map_comp, ← Functor.map_comp, nat]

end Means

variable (F) {V X : Type} [Fintype V] [Fintype X] (s t : X → V) (E : V → A → C) (f : ∀ x, E (s x) ⟶ E (t x)) {η η' : ℝ}

def Related (η : ℝ) : Prop := ∃ (P : Means F A C 1) (φ : _), err P.Φ s t E f φ ≤ η
def Degree {V X : Type} (s : X → V) (d : ℕ) : Prop := ∃ k : X → Fin d, ∀ x y, s x = s y → k x = k y → x = y
variable {d : ℕ} {s : X → V}
omit [Fintype V] in
theorem Degree.of_card (h : ∀ v, Nat.card {x // s x = v} ≤ d) : Degree s d := by
  classical
  have e (v) : {x // s x = v} ↪ Fin d := (Function.Embedding.nonempty_of_card_le (by simpa using h v)).some
  have q (x v) (h : s x = v) : e (s x) ⟨x, rfl⟩ = e v ⟨x, h⟩ := by subst h; rfl
  exact ⟨fun x => e (s x) ⟨x, rfl⟩, fun x y a b => congrArg Subtype.val ((e _).injective ((q x _ a).symm.trans b))⟩
end RamanujanBound.Pigeon
end
noncomputable section
namespace RamanujanBound.Pigeon
open CategoryTheory Limits Finset Preadditive

attribute [local instance] Abelian.hasFiniteBiproducts

section
variable {B D : Type*} [Category B] [Abelian B] [Category D] [Abelian D] (Φ : Bool → B ⥤ D) [∀ b, (Φ b).Additive] {ι : Type} [Fintype ι] {P Q : B}

theorem defect_sum {μ : Type} (s : Finset μ) (g : μ → (P ⟶ Q)) (φ ψ) : defect Φ (∑ j ∈ s, g j) φ ψ = ∑ j ∈ s, defect Φ (g j) φ ψ := by
  simp [defect, Preadditive.sum_comp, comp_sum]

theorem defect_sub (f g : P ⟶ Q) (φ ψ) : defect Φ (f - g) φ ψ = defect Φ f φ ψ - defect Φ g φ ψ := by simp [defect]; abel

structure Pieces (e : ι → (P ⟶ P)) where
  obj : ι → B
  i (j) : obj j ⟶ P
  r (j) : P ⟶ obj j
  ir (j) : i j ≫ r j = 𝟙 _
  ri (j) : r j ≫ i j = e j
  zero {j k} : j ≠ k → i j ≫ r k = 0

omit [Fintype ι] in
theorem _root_.RamanujanBound.SetRules.pieces {𝔅 : Type} [BooleanAlgebra 𝔅] {e : 𝔅 → (P ⟶ P)} (h : SetRules e) {c : ι → 𝔅}
    (d : Pairwise (Function.onFun Disjoint c)) : Nonempty (Pieces fun j => e (c j)) := by
  choose X i r ir ri using fun j => IsIdempotentComplete.idempotents_split P _ (h.idem (c j))
  refine ⟨X, i, r, ir, ri, fun {j k} n => ?_⟩
  simpa [← ri, ir, reassoc_of% ir] using i j ≫= h.disjoint (d n) =≫ r k

namespace Pieces
variable {e : ι → (P ⟶ P)} {e' : ι → (Q ⟶ Q)} (p : Pieces e) (q : Pieces e') {Φ} (φ : ∀ j, (Φ true).obj (p.obj j) ⟶ (Φ false).obj (p.obj j))
  (ψ : ∀ j, (Φ true).obj (q.obj j) ⟶ (Φ false).obj (q.obj j))

def glue : (Φ true).obj P ⟶ (Φ false).obj P := ∑ j, (Φ true).map (p.r j) ≫ φ j ≫ (Φ false).map (p.i j)

@[reassoc] theorem i_glue (j) : (Φ true).map (p.i j) ≫ p.glue φ = φ j ≫ (Φ false).map (p.i j) := by
  simp only [glue, comp_sum, ← Functor.map_comp_assoc]
  rw [Fintype.sum_eq_single j fun k n => by simp [p.zero n.symm], p.ir]; simp

@[reassoc] theorem glue_r (j) : p.glue φ ≫ (Φ false).map (p.r j) = (Φ true).map (p.r j) ≫ φ j := by
  simp only [glue, Preadditive.sum_comp, Category.assoc, ← Functor.map_comp]
  rw [Fintype.sum_eq_single j fun k n => by simp [p.zero n], p.ir]; simp

theorem defect_glue {j k} (g : p.obj j ⟶ q.obj k) :
    defect Φ (p.r j ≫ g ≫ q.i k) (p.glue φ) (q.glue ψ) = (Φ true).map (p.r j) ≫ defect Φ g (φ j) (ψ k) ≫ (Φ false).map (q.i k) := by
  simp [defect, i_glue, glue_r_assoc]

theorem defect_self (j) : defect Φ (e j) (p.glue φ) (p.glue φ) = 0 := by
  have := p.defect_glue p φ φ (𝟙 (p.obj j))
  rw [Category.id_comp, p.ri] at this; rw [this]; simp [defect]

theorem defect_off {g : P ⟶ P} (a : ∀ j, g ≫ e j = 0) (b : ∀ j, e j ≫ g = 0) : defect Φ g (p.glue φ) (p.glue φ) = 0 := by
  replace a (j) : g ≫ p.r j = 0 := by simpa [← p.ri, p.ir] using a j =≫ p.r j
  replace b (j) : p.i j ≫ g = 0 := by simpa [← p.ri, reassoc_of% p.ir] using p.i j ≫= b j
  simp only [defect, glue, comp_sum, Preadditive.sum_comp, Category.assoc, ← Functor.map_comp, ← Functor.map_comp_assoc, a, b]; simp

theorem isoError_glue [SemiLength D] {ε : ℝ} (h : ∀ b, rank ((Φ b).map (𝟙 P - ∑ j, e j)) ≤ ε) : isoError (p.glue φ) ≤ ∑ j, isoError (φ j) + 2 * ε := by
  have a (b) : len ((Φ b).obj P) ≤ ε + ∑ j, len ((Φ b).obj (p.obj j)) := by
    refine le_of_eq_of_le (by simp) ((rank_add_le _ (∑ j, (Φ b).map (e j))).trans (add_le_add (h b) ((rank_sum_le ..).trans (sum_le_sum fun j _ => ?_))))
    simpa only [← Functor.map_comp, p.ri] using rank_comp_le_mid ((Φ b).map (p.r j)) ((Φ b).map (p.i j))
  have b : ∑ j, rank (φ j) ≤ rank (p.glue φ) := by
    refine le_of_eq_of_le (.symm ?_) (rank_comp_comp_le (biproduct.desc fun j => (Φ true).map (p.i j)) _ (biproduct.lift fun j => (Φ false).map (p.r j)))
    refine (rank_eq_len (biproduct.map fun j => factorThruImage (φ j)) (biproduct.map fun j => image.ι (φ j)) ?_).trans (by simp)
    refine biproduct.hom_ext' _ _ fun j => biproduct.hom_ext _ _ fun k => ?_
    obtain rfl | n := eq_or_ne j k <;> simp [i_glue_assoc, -Functor.map_comp, ← Functor.map_comp, p.ir, p.zero, *]
  simp only [isoError_eq, sum_sub_distrib, sum_add_distrib, ← mul_sum]; linarith [a true, a false]

end Pieces
end

variable {p : ℕ} {F : Fld p} {K : Type} [Field K] {A V X ι : Type} [Fintype A] [Fintype V] [Fintype X] [Fintype ι] {C : LenCat K}

theorem Means.defect_le (P : Means F A C 1) {Y Z : A → C} {f g : Y ⟶ Z} {ε : ℝ} (h : ∀ a, rank (f a - g a) ≤ ε) (φ ψ) :
    rank (defect P.Φ f φ ψ) ≤ rank (defect P.Φ g φ ψ) + 2 * ε := by
  have := le_of_abs_le (abs_rank_sub_le (defect P.Φ f φ ψ) (defect P.Φ g φ ψ))
  rw [← defect_sub] at this
  have l : rank (defect P.Φ (f - g) φ ψ) ≤ ε + ε := (rank_sub_le ..).trans
    (add_le_add ((rank_comp_le_left ..).trans (P.rank_le _ h)) ((rank_comp_le_right ..).trans (P.rank_le _ h)))
  linarith

variable {Ω : Type} [MeasurableSpace Ω] {𝒞 : Colours Ω} {Γ : Type*} [Group Γ] [MulAction Γ Ω] [𝒞.Invariant Γ] {s t : X → V} (γ : X → Γ) (c : ι → 𝒞)

abbrev Block := {x : X × ι × ι // 𝒞.mass (γ x.1 • c x.2.1 ⊓ c x.2.2) ≠ 0}

variable {γ c} {G : Finset Γ} {ε ε' η r : ℝ} {d : ℕ} {𝔅 : Finset 𝒞} (h : 𝒞.IsCells c G ε d 𝔅 ε')
include h

omit [Fintype V] in
theorem degree_blocks (m : ∀ x, γ x ∈ G ∧ (γ x)⁻¹ ∈ G) : Degree (fun x : Block γ c => (s x.1.1, x.1.2.1)) (Fintype.card X * d) ∧
    Degree (fun x : Block γ c => (t x.1.1, x.1.2.2)) (Fintype.card X * d) := by
  have one (s : X → V) (γ : X → Γ) (m : ∀ x, γ x ∈ G) : Degree (fun x : Block γ c => (s x.1.1, x.1.2.1)) (Fintype.card X * d) := .of_card fun v => by
    refine (Nat.card_le_card_of_injective (β := Σ x, {j // 𝒞.mass (γ x • c v.2 ⊓ c j) ≠ 0})
      (fun x => ⟨x.1.1.1, x.1.1.2.2, by obtain ⟨x, rfl⟩ := x; exact x.2⟩) fun x y e => ?_).trans ?_
    · ext; exacts [congrArg (·.1) e, congrArg (·.2) (x.2.trans y.2.symm), congrArg (·.2.1) e]
    · simp only [Nat.card_eq_fintype_card, Fintype.card_sigma, Fintype.card_subtype]
      exact (sum_le_sum fun x _ => h.meets _ (m x) _).trans (by simp)
  obtain ⟨k, i⟩ := one t _ (m · |>.2)
  refine ⟨one s γ (m · |>.1), fun x => k ⟨(x.1.1, x.1.2.swap), ?_⟩, fun x y a b => ?_⟩
  · rw [← 𝒞.mass_smul (γ x.1.1), Colours.smul_inf, smul_inv_smul, inf_comm]; exact x.2
  · exact Subtype.ext (congrArg (fun x => (x.1.1, x.1.2.swap)) (i _ _ a b))

theorem of_cells {E : V → A → C} {f : ∀ x, E (s x) ⟶ E (t x)} {e : ∀ v, 𝒞 → (E v ⟶ E v)} (rules : ∀ v, SetRules (e v)) (r0 : 0 ≤ r)
    (dense : ∀ v a B, rank (e v B a) ≤ r * 𝒞.mass B) (maps : ∀ x B, e _ B ≫ f x = f x ≫ e _ (γ x • B)) (q : ∀ v, Pieces fun j => e v (c j))
    (rel : Related F (fun x : Block γ c => (s x.1.1, x.1.2.1)) (fun x => (t x.1.1, x.1.2.2)) (fun v => (q v.1).obj v.2)
      (fun x => (q _).i _ ≫ f x.1.1 ≫ (q _).r _) η) :
    ∃ (P : Means F A C 1) (φ : _), err P.Φ s t E f φ ≤ η + (2 * Fintype.card V + 4 * Fintype.card X) * (r * ε) ∧
      ∀ v, ∀ B ∈ 𝔅, rank (defect P.Φ (e v B) (φ v) (φ v)) ≤ 2 * (r * ε') := by
  obtain ⟨P, φ, rel⟩ := rel
  have sum (v) (u : Finset ι) := (rules v).sum (s := u) (h.disjoint.set_pairwise _)
  have rest (v a) : rank ((𝟙 (E v) - e v (univ.sup c) : E v ⟶ E v) a) ≤ r * ε := by grw [← (rules v).compl, dense, h.cover]
  refine ⟨P, fun v => (q v).glue fun j => φ (v, j), ?_, fun v B m => ?_⟩
  · have a (v) := (q v).isoError_glue (fun j => φ (v, j)) fun b => P.rank_le b (sum v univ ▸ rest v)
    have b (x) := P.defect_le (f := f x) (g := e _ (univ.sup c) ≫ f x ≫ e _ (univ.sup c)) (fun a => le_of_eq_of_le (congrArg rank (by simp))
      ((rank_add_le ..).trans (add_le_add ((rank_comp_le_left _ (f x a)).trans (rest _ a)) ((rank_comp_le_right (e _ (univ.sup c) a ≫ f x a) _).trans (rest _ a)))))
      ((q _).glue fun j => φ (s x, j)) ((q _).glue fun j => φ (t x, j))
    have blocks : ∑ x, rank (defect P.Φ (e _ (univ.sup c) ≫ f x ≫ e _ (univ.sup c)) ((q _).glue fun j => φ (s x, j)) ((q _).glue fun j => φ (t x, j))) ≤
        ∑ x : Block γ c, rank (defect P.Φ ((q _).i _ ≫ f x.1.1 ≫ (q _).r _) (φ (s x.1.1, x.1.2.1)) (φ (t x.1.1, x.1.2.2))) := by
      rw [← sum_subtype {x : X × ι × ι | 𝒞.mass (γ x.1 • c x.2.1 ⊓ c x.2.2) ≠ 0} (by simp)
        fun x => rank (defect P.Φ ((q _).i _ ≫ f x.1 ≫ (q _).r _) (φ (s x.1, x.2.1)) (φ (t x.1, x.2.2))), sum_filter_of_ne, Fintype.sum_prod_type]
      · refine sum_le_sum fun x _ => ?_
        rw [show e _ (univ.sup c) ≫ f x ≫ e _ (univ.sup c) = ∑ j : ι × ι, (q _).r j.1 ≫ ((q _).i j.1 ≫ f x ≫ (q _).r j.2) ≫ (q _).i j.2 by
          simp [sum, Fintype.sum_prod_type_right, Pieces.ri, reassoc_of% (q _).ri, comp_sum, Preadditive.sum_comp], defect_sum]
        exact (rank_sum_le ..).trans (sum_le_sum fun j _ => by rw [Pieces.defect_glue]; exact rank_comp_comp_le ..)
      · rintro ⟨x, j, k⟩ - n z
        have a : e (t x) (γ x • c j ⊓ c k) = 0 := funext fun a => rank_eq_zero_iff.1 (((dense ..).trans_eq (mul_eq_zero_of_right _ z)).antisymm (rank_nonneg _))
        have b : (q _).i j ≫ (((q _).r j ≫ (q _).i j) ≫ f x ≫ (q _).r k ≫ (q _).i k) ≫ (q _).r k = 0 := by
          rw [Pieces.ri, Pieces.ri, reassoc_of% maps, ← (rules _).inf, a]; simp
        simp only [Category.assoc, reassoc_of% (q _).ir, Pieces.ir, Category.comp_id] at b
        simp [b, defect] at n
    refine (add_le_add (sum_le_sum fun v _ => a v) (sum_le_sum fun x _ => b x)).trans ?_
    simp only [err, Fintype.sum_prod_type, sum_add_distrib, sum_const, card_univ, nsmul_eq_mul] at rel ⊢; linarith
  · obtain ⟨u, near⟩ := h.fine B m
    have dis (j) : Disjoint (B \ univ.sup c) (c j) := disjoint_sdiff_self_left.mono_right (le_sup (mem_univ j))
    have off := (q v).defect_off (fun j => φ (v, j)) (fun j => (rules v).disjoint (dis j)) fun j => (rules v).disjoint (dis j).symm
    rw [(rules v).sdiff, defect_sub, sub_eq_zero] at off
    beta_reduce; rw [off]
    refine (P.defect_le (g := e v (u.sup c)) (ε := r * ε') (fun a => ?_) ..).trans_eq ?_
    · exact (((rules v).map (Pi.eval _ a)).rank_sub ..).trans ((dense ..).trans (by gcongr))
    · rw [sum, defect_sum, sum_eq_zero fun j _ => (q v).defect_self _ j]; simp

end RamanujanBound.Pigeon
end
namespace RamanujanBound
open CategoryTheory Filter Topology Pigeon

namespace Pigeon.Means
variable {p : ℕ} {F : Fld p} {K : Type} [Field K] {A I : Type} [Fintype A] {C : LenCat K}

theorem exists_means (P : Means F A C 1) : ∃ (M N : Mean A C P.D) (m : ∀ {Y}, ((P.Φ true).obj Y ⟶ (P.Φ false).obj Y) → (M.obj Y ⟶ N.obj Y)),
    M.Disjoint N ∧ (∀ Y φ, isoError (@m Y φ) = isoError φ) ∧
      ∀ (Y Z : A → C) (f : ∀ a, Y a ⟶ Z a) φ ψ, rank (M.map f ≫ m ψ - m φ ≫ N.map f) = rank (defect P.Φ f φ ψ) := by
  choose T e using P.exists_mean
  replace e (b) := (e b).some
  refine ⟨⟨_, P.nonneg _, P.sum_eq _, T true⟩, ⟨_, P.nonneg _, P.sum_eq _, T false⟩, fun φ => (e true).inv.app _ ≫ φ ≫ (e false).hom.app _,
    P.disjoint, fun Y φ => ?_, fun Y Z (f : Y ⟶ Z) φ ψ => ?_⟩
  · have l (b) := len_congr ((e b).app Y)
    change isoError ((e true).inv.app Y ≫ φ ≫ (e false).hom.app Y) = _
    rw [isoError_eq, isoError_eq, rank_epi_comp, rank_comp_mono, l, l]
  · refine (rank_congr (g := defect (fun b => sumFunctor (T b)) f _ _) ((e true).app Y) ((e false).app Z) ?_).symm
    have n (b) := (e b).hom.naturality f
    simp only [defect, Iso.app_hom, Preadditive.comp_sub, Preadditive.sub_comp, Category.assoc] at n ⊢
    rw [← reassoc_of% n, n]; simp only [Iso.hom_inv_id_app_assoc]

theorem exists_limit (𝒰 : Ultrafilter I) (P : I → Means F A C 1) :
    ∃ (Q : Means F A C 1) (m : ∀ {Y}, (∀ n, ((P n).Φ true).obj Y ⟶ ((P n).Φ false).obj Y) → ((Q.Φ true).obj Y ⟶ (Q.Φ false).obj Y)),
      (∀ Y φ, Tendsto (fun n => isoError (φ n)) 𝒰 (𝓝 (isoError (@m Y φ)))) ∧
        ∀ (Y Z) (f : Y ⟶ Z) (φ : ∀ n, _) (ψ : ∀ n, _), Tendsto (fun n => rank (defect (P n).Φ f (φ n) (ψ n))) 𝒰 (𝓝 (rank (defect Q.Φ f (m φ) (m ψ)))) := by
  have lim (b a) : ∃ w ∈ Set.Icc (0 : ℝ) 1, Tendsto (fun n => (P n).w b a) 𝒰 (𝓝 w) :=
    isCompact_Icc.ultrafilter_le_nhds' (𝒰.map _) (mem_map.2 (univ_mem' fun n =>
      ⟨(P n).nonneg b a, (Finset.single_le_sum (fun a _ => (P n).nonneg b a) (Finset.mem_univ a)).trans_eq ((P n).sum_eq b)⟩))
  choose w mem t using lim
  have bdd (b) (Y : A → C) : isBdd 𝒰 (fun n => (P n).D) fun n => ((P n).Φ b).obj Y :=
    isBdd_of_le fun n => (P n).len_le b fun a => Finset.single_le_sum (fun a _ => len_nonneg (Y a)) (Finset.mem_univ a)
  refine ⟨⟨.ultra 𝒰 fun n => (P n).D, fun b => Ultra.lim 𝒰 _ (bdd b), w, .ultra 𝒰 fun n => (P n).isOver, fun b a => (mem b a).1,
    fun b => tendsto_nhds_unique (tendsto_finsetSum _ fun a _ => t b a) (by simp [Means.sum_eq]),
    fun a => mul_eq_zero.1 (tendsto_nhds_unique ((t true a).mul (t false a)) (by simp [fun n => mul_eq_zero.2 ((P n).disjoint a)])),
    fun b _ _ f => tendsto_nhds_unique (Ultra.rank_lim 𝒰 _ (bdd b) f) (by simpa only [Means.rank_eq] using tendsto_finsetSum _ fun a _ => (t b a).mul_const _),
    inferInstance, inferInstance⟩, fun φ => (NullSerreQuotient.Q _).map (BddFamily.homMk φ), fun Y φ => ?_, fun Y Z f φ ψ => ?_⟩
  · exact Ultra.tendsto_isoError (X := ⟨_, bdd true Y⟩) (Y := ⟨_, bdd false Y⟩) (BddFamily.homMk φ)
  · have := BddFamily.tendsto_rank (defect (fun b => BddFamily.lift 𝒰 _ (bdd b)) f (BddFamily.homMk φ) (BddFamily.homMk ψ))
    rwa [← one_mul (rank (defect ..)), ← rank_defect_comp _ (NullSerreQuotient.Q _)] at this

end Pigeon.Means

theorem pigeonhole {p : ℕ} (F : Fld p) (related : ∀ (d : ℕ) (c : ℝ) {η : ℝ}, 0 < η → ∃ R : ℕ, ∀ {K : Type} [Field K] {C : LenCat K}, C.Over F → ∀ {A V X : Type} [Fintype A] [Fintype V] [Fintype X], R ≤ Fintype.card A →
    ∀ {s t : X → V}, Degree s d → Degree t d → ∀ (E : V → A → C) (f : ∀ x, E (s x) ⟶ E (t x)) (m : V → ℝ),
    (∀ v a, len (E v a) ≤ m v) → ∑ v, m v ≤ c → Related F s t E f η) {Ω : Type} [MeasurableSpace Ω] (𝒞 : Colours Ω) {Γ : Type*} [Group Γ] [MulAction Γ Ω]
    [𝒞.Invariant Γ] [𝒞.FiniteEntropy Γ] {V X : Type} [Fintype V] [Fintype X] (s t : X → V) (γ : X → Γ) (c : ℝ) {η : ℝ} (pos : 0 < η) :
    ∃ R : ℕ, ∀ {K : Type} [Field K] {C : LenCat K}, C.Over F → ∀ {A : Type} [Fintype A], R ≤ Fintype.card A →
    ∀ (E : V → A → Coloured 𝒞 C) (f : ∀ x a, (E (s x) a).obj ⟶ (E (t x) a).obj), (∀ v a B, rank ((E v a).e B) ≤ c * 𝒞.mass B) →
    (∀ x a, (E (s x) a).IsMap (γ x) (E (t x) a) (f x a)) →
    ∃ (D : LenCat K) (M N : Mean A C D) (φ : _), D.Over F ∧ M.Disjoint N ∧ M.error N s t (fun v a => (E v a).obj) f φ ≤ η ∧
      ∀ v B, (M.map fun a => (E v a).e B) ≫ φ v = φ v ≫ N.map fun a => (E v a).e B := by
  classical
  obtain ⟨ε, ε0, small⟩ := exists_pos_mul_lt (half_pos pos) ((2 * Fintype.card V + 4 * Fintype.card X) * |c|)
  obtain ⟨d, cells⟩ := Colours.FiniteEntropy.out (𝒞 := 𝒞) (Finset.univ.image γ ∪ Finset.univ.image fun x => (γ x)⁻¹) ε ε0
  obtain ⟨R, h⟩ := related (Fintype.card X * d) (∑ _ : V, |c|) (half_pos pos)
  refine ⟨R, fun {K _ C} o A _ big E f dense maps => ?_⟩
  replace dense (v a B) : rank ((E v a).e B) ≤ |c| * 𝒞.mass B := (dense v a B).trans (mul_le_mul_of_nonneg_right (le_abs_self c) (by simp))
  let e (v B) : (fun a => (E v a).obj) ⟶ fun a => (E v a).obj := fun a => (E v a).e B
  have rules (v) : SetRules (e v) := ⟨funext fun a => (E v a).rules.top, fun _ _ => funext fun a => (E v a).rules.inf .., fun d => funext fun a => (E v a).rules.sup d⟩
  have stage (n : Finset 𝒞 × ℕ) : ∃ (P : Means F A C 1) (φ : _), err P.Φ s t (fun v a => (E v a).obj) f φ ≤ η ∧
      ∀ v, ∀ B ∈ n.1, rank (defect P.Φ (e v B) (φ v) (φ v)) ≤ 2 * (|c| * (1 / (n.2 + 1))) := by
    obtain ⟨ι, _, cell, is⟩ := cells n.1 (1 / (n.2 + 1)) (by positivity)
    have q (v) := ((rules v).pieces is.disjoint).some
    obtain ⟨ds, dt⟩ := degree_blocks (s := s) (t := t) (γ := γ) is (by simp)
    refine (of_cells is (f := f) rules (abs_nonneg c) dense (fun x B => funext (maps x · B)) q (h o big ds dt _ _ (fun v => |c| * 𝒞.mass (cell v.2))
      (fun ⟨v, j⟩ a => le_of_eq_of_le ?_ (dense v a _)) ?_)).imp fun P => .imp fun φ => .imp_left fun l => by linarith
    · have := epi_of_epi_fac (congrFun ((q v).ir j) a); have := mono_of_mono_fac (congrFun ((q v).ir j) a)
      exact (rank_eq_len ((q v).r j a) ((q v).i j a) (congrFun ((q v).ri j) a)).symm
    · simp only [Fintype.sum_prod_type]; gcongr
      rw [← Finset.mul_sum, ← Colours.mass_sum (is.disjoint.set_pairwise _)]; exact mul_le_of_le_one_right (abs_nonneg c) (by simp)
  choose P φ l near using stage
  obtain ⟨Q, lim, iso, comm⟩ := Means.exists_limit (.of (atTop ×ˢ atTop)) P
  obtain ⟨M, N, m, dis, iso', comm'⟩ := Q.exists_means
  refine ⟨Q.D, M, N, fun v => m (lim (φ · v)), Q.isOver, dis, ?_, fun v B => ?_⟩
  · simp only [Mean.error, iso', comm']
    exact le_of_tendsto' ((tendsto_finsetSum _ fun v _ => iso ..).add (tendsto_finsetSum _ fun x _ => comm ..)) l
  · rw [← sub_eq_zero, ← rank_eq_zero_iff, comm']
    refine tendsto_nhds_unique (comm ..) (.mono_left (squeeze_zero' (by simp) ((tendsto_fst.eventually (eventually_ge_atTop {B})).mono
      fun n l => near n v B (l (by simp))) ?_) (Ultrafilter.of_le _))
    simpa using ((tendsto_one_div_add_atTop_nhds_zero_nat.comp tendsto_snd).const_mul |c|).const_mul 2

end RamanujanBound

#print axioms RamanujanBound.Pigeon.Means.exists_mean
#print axioms RamanujanBound.Pigeon.Means.exists_means
#print axioms RamanujanBound.Pigeon.Means.exists_limit
#print axioms RamanujanBound.Pigeon.of_cells
#print axioms RamanujanBound.Pigeon.degree_blocks
#print axioms RamanujanBound.pigeonhole
