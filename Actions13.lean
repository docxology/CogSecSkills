-- GLN 9924a353b78b Apache 2.0. Reduce assembly to the local action problem.
import GaussianModel.Ramanujan.Field.Brackets.Cokernels
import Matching12
import GaussianModel.Ramanujan.Lifting.DepthLimit
import Mathlib.CategoryTheory.Abelian.FunctorCategory
noncomputable section
namespace RamanujanBound
open CategoryTheory Limits Filter
variable {p : ℕ} {F : Fld p} {Λ K : Type} [CommRing Λ] [Field K] [Algebra Λ K] {𝓛 : Type} [SmallCategory 𝓛] [Preadditive 𝓛] [Linear Λ 𝓛]
  [HasFiniteBiproducts 𝓛] {ν : 𝓛 → ℝ} {S : Set (ShortComplex 𝓛)}
namespace Brackets
local instance : HasBinaryBiproducts 𝓛 := hasBinaryBiproducts_of_finite_biproducts _
def LocalActions (F : Fld p) (Λ K : Type) [CommRing Λ] [Field K] [Algebra Λ K] [Linear Λ 𝓛]
    (ν : 𝓛 → ℝ) (S : Set (ShortComplex 𝓛)) : Prop :=
    ∀ X : 𝓛, ∃ (D : LenCat K) (Y : D) (φ : End X →+* End Y), D.Over F ∧
      (∀ a : Λ, φ (a • 𝟙 X) = algebraMap Λ K a • 𝟙 Y) ∧
      ∀ (a b : X ⟶ X) w, Pair K ν S a b w → rank (φ a) = w
variable [M : HasModel K ν S] (action : LocalActions F Λ K ν S)
include action
theorem exists_stage (I : Finset 𝓛) : ∃ (D : LenCat K) (T : 𝓛 → D) (m : ∀ {X Y}, (X ⟶ Y) →+ (T X ⟶ T Y)), D.Over F ∧ (∀ X, m (𝟙 X) = 𝟙 _) ∧
    (∀ {X Y Z} (f : X ⟶ Y) (g : Y ⟶ Z), Y ∈ I → m (f ≫ g) = m f ≫ m g) ∧ (∀ (a : Λ) {X Y} (f : X ⟶ Y), m (a • f) = algebraMap Λ K a • m f) ∧
      ∀ X ∈ I, ∀ (a b : X ⟶ X) w, Pair K ν S a b w → rank (m a) = w := by
  obtain ⟨B, e⟩ : ∃ B : 𝓛, ∀ X ∈ I, ∃ X', Nonempty (B ≅ X ⊞ X') := by
    induction I using Finset.cons_induction with
    | empty => exact ⟨⨁ Fin.elim0, by simp⟩
    | cons X I _ k =>
      obtain ⟨B, k⟩ := k
      exact ⟨X ⊞ B, (Finset.forall_mem_cons ..).2 ⟨⟨B, ⟨.refl _⟩⟩, fun Y m =>
        let ⟨_, ⟨e⟩⟩ := k Y m; ⟨_, ⟨biprod.braiding .. ≪≫ biprod.mapIso e (.refl _) ≪≫ biprod.associator ..⟩⟩⟩⟩
  obtain ⟨D, Y, φ, o, s, r⟩ := action B
  obtain ⟨ψ, mul, s, r⟩ : ∃ ψ : (B ⟶ B) →+ (Y ⟶ Y), (∀ x y, ψ x ≫ ψ y = ψ (x ≫ y)) ∧ (∀ a : Λ, ψ (a • 𝟙 B) = algebraMap Λ K a • 𝟙 Y) ∧
    ∀ a b w, Pair K ν S a b w → rank (ψ a) = w := ⟨φ.toAddMonoidHom, fun x y => (φ.map_mul y x).symm, s, r⟩
  replace s (a : Λ) (x) : ψ (a • x) = algebraMap Λ K a • ψ x := by simpa [s] using (mul (a • 𝟙 B) x).symm
  have part (X : 𝓛) : ∃ (i : X ⟶ B) (p : B ⟶ X), p ≫ i ≫ p = p ∧ (X ∈ I → i ≫ p = 𝟙 X ∧ ∀ a b w, Pair K ν S a b w → rank (ψ (p ≫ a ≫ i)) = w) := by
    by_cases m : X ∈ I; swap; exact ⟨0, 0, by simp [m]⟩
    obtain ⟨_, ⟨e⟩⟩ := e X m
    exact ⟨biprod.inl ≫ e.inv, e.hom ≫ biprod.fst, by simp, fun _ => ⟨by simp, fun _ _ _ t => (t.extend e).elim (r _ · _)⟩⟩
  choose i q qi k using part
  choose T u v uv vu using fun X => IsIdempotentComplete.idempotents_split Y (ψ (q X ≫ i X)) (by simp [mul, reassoc_of% qi])
  refine ⟨D, T, fun {X Z} => .mk' (fun f => u X ≫ ψ (q X ≫ f ≫ i Z) ≫ v Z) (by simp), o, by simp [← vu, uv],
    fun f g m => by simp [reassoc_of% vu, reassoc_of% mul, reassoc_of% (k _ m).1], by simp [s], fun X m a b w t => .trans ?_ ((k X m).2 a b w t)⟩
  have := mono_of_mono_fac (uv X); have := epi_of_epi_fac (uv X)
  rw [← rank_comp_mono _ (u X), ← rank_epi_comp (v X)]; congr 1
  simp [vu, reassoc_of% vu, mul, reassoc_of% (k _ m).1]

end Brackets

open Brackets
theorem realize [M : HasModel K ν S] (action : LocalActions F Λ K ν S) :
    ∃ (D : LenCat K) (T : 𝓛 ⥤ D) (_ : T.Additive), D.Over F ∧ (∀ (a : Λ) {X Y} (f : X ⟶ Y), T.map (a • f) = algebraMap Λ K a • T.map f) ∧
      (∀ E, len (T.obj E) = ν E) ∧ ∀ s ∈ S, (s.map T).ShortExact := by
  classical
  have := hasBinaryBiproducts_of_finite_biproducts 𝓛
  obtain ⟨D, T, _, o, s, r⟩ : ∃ (D : LenCat K) (T : 𝓛 ⥤ D) (_ : T.Additive), D.Over F ∧ (∀ (a : Λ) {X Y} (f : X ⟶ Y), T.map (a • f) = algebraMap Λ K a • T.map f) ∧
      ∀ {X} {a b : X ⟶ X} {w}, Pair K ν S a b w → rank (T.map a) = w := by
    choose D T m o one comp s r using exists_stage action
    obtain ⟨𝒰, ev⟩ : ∃ 𝒰 : Ultrafilter (Finset 𝓛), ∀ X : 𝓛, ∀ᶠ I : Finset 𝓛 in 𝒰, X ∈ I :=
      ⟨.of atTop, fun X => Ultrafilter.of_le _ ((eventually_ge_atTop {X}).mono (by simp))⟩
    let V (X : 𝓛) : BddFamily 𝒰 fun I => D I := ⟨(T · X), ν X, (ev X).mono fun I n => by rw [← r I X n _ _ _ (pair_id X), one, rank_id]⟩
    let v {X Y : 𝓛} (f : X ⟶ Y) : V X ⟶ V Y := BddFamily.homMk (m · f)
    let Q := NullSerreQuotient.Q (BddFamily 𝒰 fun I => D I)
    refine ⟨.ultra 𝒰 D, ⟨fun X => Q.obj (V X), fun f => Q.map (v f), fun X => .trans (congrArg Q.map (BddFamily.hom_ext (g := 𝟙 (V X)) (one · X))) (Q.map_id _), fun f g => ?_⟩,
      ⟨.trans (congrArg Q.map (BddFamily.hom_ext fun I => (m I).map_add ..)) Q.map_add⟩, .ultra 𝒰 o,
      fun a _ _ f => .trans (congrArg Q.map (BddFamily.hom_ext (g := algebraMap Λ K a • v f) (s · a f))) (Q.map_smul ..), fun {X a _ _} t => (NullSerreQuotient.rank_map (v a)).trans ?_⟩
    · exact .trans (Ultra.map_eq_iff.2 (tendsto_const_nhds.congr' ((ev _).mono fun I n => (rank_eq_zero_iff.2 (sub_eq_zero.2 (comp I f g n))).symm))) (Q.map_comp ..)
    exact tendsto_nhds_unique (BddFamily.tendsto_rank _) (tendsto_const_nhds.congr' ((ev X).mono fun I n => (r I X n _ _ _ t).symm))
  have l (X) : len (T.obj X) = ν X := by simpa using r (pair_id X)
  refine ⟨D, T, ‹_›, o, s, l, fun s m => ?_⟩
  have e := r (pair_diff m)
  rw [T.map_add, T.map_comp, T.map_comp s.f, T.map_comp biprod.fst, T.map_comp s.g] at e
  replace e := e.ge.trans ((rank_add_le ..).trans (add_le_add (rank_comp_comp_le ..) (rank_comp_comp_le ..)))
  have f : rank (T.map s.f) = len (T.obj s.X₁) := by linarith [rank_le_src (T.map s.f), rank_le_tgt (T.map s.g), l s.X₁, l s.X₃]
  have g : rank (T.map s.g) = len (T.obj s.X₃) := by linarith [rank_le_tgt (T.map s.g), l s.X₁, l s.X₃]
  exact .mk' ((exact_iff_len _).2 (show len (T.obj _) = rank (T.map _) + rank (T.map _) by rw [f, g, l, l, l, M.add m])) ((mono_iff_rank _).2 f) ((epi_iff_rank _).2 g)


end RamanujanBound
end
noncomputable section

namespace RamanujanBound.Lift
open CategoryTheory Limits

section
variable {A D : Type*} [Category A] [Abelian A] [Category D] [Abelian D]

theorem resolves_of_short {P : ObjectProperty A} (closed : ∀ {X Y Z} {f : X ⟶ Y} {g : Y ⟶ Z}, Short f g → P X → P Y → P Z)
    (T : P.FullSubcategory ⥤ D) (hT : ∀ {X Y Z : P.FullSubcategory} (f : X ⟶ Y) (g : Y ⟶ Z), Short f.hom g.hom → Short (T.map f) (T.map g)) {m : ℕ}
    {X : ℕ → P.FullSubcategory} {d : ∀ j, X j ⟶ X (j + 1)} (h : Resolves m (X := fun j => (X j).obj) fun j => (d j).hom) :
    Resolves m (X := fun j => T.obj (X j)) fun j => T.map (d j) := by
  have quot {X Y : P.FullSubcategory} (f : X ⟶ Y) (_ : Mono f.hom) : ∃ (Z : _) (g : Y ⟶ Z), Short f.hom g.hom :=
    have s := short_of (shortExact_cokernel f.hom)
    ⟨⟨_, closed s X.2 Y.2⟩, ObjectProperty.homMk (cokernel.π _), s⟩
  let H (j) := ∃ (Z : _) (e : X j ⟶ Z) (i : Z ⟶ X (j + 1)), e ≫ i = d j ∧ Epi (T.map e) ∧ Epi e.hom ∧ Mono i.hom
  have step (j) (l : j < m) : H j → H (j + 1) ∧ Exact (T.map (d j)) (T.map (d (j + 1))) := by
    rintro ⟨Z, e, i, w, _, _, hi⟩
    obtain ⟨Z', e', s⟩ := quot i hi
    have x : Exact i.hom (d (j + 1)).hom := (exact_congr e.hom (𝟙 _)).1 (by simpa [← w] using h.2 j l)
    have := s.epi
    obtain ⟨i', w'⟩ : ∃ i', e' ≫ i' = d (j + 1) := ⟨ObjectProperty.homMk (s.exact.2.desc _ x.zero), P.hom_ext (s.exact.2.g_desc ..)⟩
    have hi' : Mono i'.hom := mono_iff_elementMap.2 fun z hz => by
      obtain ⟨y, rfl⟩ := epi_iff_elementMap.1 s.epi z
      rwa [exact_iff_elementMap.1 s.exact, ← exact_iff_elementMap.1 x, ← w', ObjectProperty.FullSubcategory.comp_hom, elementMap_comp₃]
    obtain ⟨_, _, s'⟩ := quot i' hi'
    have := (hT _ _ s').mono
    exact ⟨⟨_, _, _, w', (hT _ _ s).epi, s.epi, hi'⟩, by rw [← w, ← w', T.map_comp, T.map_comp, exact_congr]; exact (hT _ _ s).exact⟩
  have all (j) (l : j < m) : H j := by
    induction j with
    | zero => exact ⟨_, 𝟙 _, d 0, by simp, inferInstance, inferInstanceAs (Epi (𝟙 _)), h.1⟩
    | succ j ih => exact (step j (by omega) (ih (by omega))).1
  obtain ⟨_, _, s⟩ := quot _ h.1
  exact ⟨(hT _ _ s).mono, fun j l => (step j l (all j l)).2⟩


end

variable {Λ : Type} [CommRing Λ]

section
variable {T T' C C' : Cat Λ} {a b : ℝ}

theorem linear_of_total {A D : Type*} [Category A] [Preadditive A] [Linear Λ A] [Category D] [Preadditive D] [Linear Λ D] {F G H : A ⥤ D}
    {r : G ⟶ F} {α : F ⟶ G} {β : G ⟶ H} {s : H ⟶ G} (t : r ≫ α + β ≫ s = 𝟙 _) (_ : F.Additive) (_ : F.Linear Λ) (_ : H.Additive)
    (_ : H.Linear Λ) : G.Additive ∧ G.Linear Λ := by
  have e {X Y} (f : X ⟶ Y) : G.map f = r.app X ≫ F.map f ≫ α.app Y + β.app X ≫ H.map f ≫ s.app Y := by
    simpa using congrArg (·.app X ≫ G.map f) t.symm
  exact ⟨⟨fun {_ _ _ _} => by simp only [e, F.map_add, H.map_add, Preadditive.add_comp, Preadditive.comp_add]; abel⟩,
    ⟨fun _ _ => by simp only [e, F.map_smul, H.map_smul, Linear.smul_comp, Linear.comp_smul, smul_add]⟩⟩

theorem IsOp.sum {o p q : ExactLengthFunctor T' C ⥤ T ⥤ C'} {r : p ⟶ o} {α : o ⟶ p} {β : p ⟶ q} {s : q ⟶ p} (t : r ≫ α + β ≫ s = 𝟙 _)
    (e : ∀ F U, Short ((α.app F).app U) ((β.app F).app U)) (ho : IsOp o a) (hq : IsOp q b) : IsOp p (a + b) := by
  obtain ⟨_, _⟩ := linear_of_total t ho.additive ho.linear hq.additive hq.linear
  refine ⟨‹_›, ‹_›, fun {F c} h => ?_, fun {_ _ _ f g} h U => short₂ (α := Functor.whiskerRight α ((evaluation _ _).obj U))
    (β := Functor.whiskerRight β ((evaluation _ _).obj U)) (e · U) ?_ (ho.short h U) (hq.short h U)⟩
  · have x := ho.isLen h
    have y := hq.isLen h
    obtain ⟨_, _⟩ := linear_of_total (NatTrans.congr_app t F) x.additive x.linear y.additive y.linear
    exact ⟨‹_›, ‹_›, fun h => short₂ (e F) (by rw [← Functor.map_comp, h.zero, Functor.map_zero]) (x.short h) (y.short h),
      fun U => by rw [(e F U).len, x.len_obj, y.len_obj]; ring⟩
  · have : f ≫ g = 0 := by ext U; exact (h U).zero
    rw [← Functor.map_comp, this, Functor.map_zero]

theorem IsOp.zero {o : ExactLengthFunctor T' C ⥤ T ⥤ C'} (h : IsZero o) : IsOp o 0 :=
  have z (F U) := (h.obj F).obj U
  have s {X Y Z : C'} {f : X ⟶ Y} {g : Y ⟶ Z} (a : IsZero X) (b : IsZero Y) (c : IsZero Z) : Short f g :=
    ⟨a.mono _, ⟨a.eq_of_src .., ShortComplex.exact_of_isZero_X₂ _ b⟩, c.epi _⟩
  ⟨⟨(h.obj _).eq_of_src ..⟩, ⟨fun _ _ => (h.obj _).eq_of_src ..⟩, fun _ => ⟨⟨(z ..).eq_of_src ..⟩, ⟨fun _ _ => (z ..).eq_of_src ..⟩,
    fun _ => s (z ..) (z ..) (z ..), fun _ => by simpa using len_of_isZero (z ..)⟩, fun _ _ => s (z ..) (z ..) (z ..)⟩

end

section
variable {ι : Type} (T T' C C' : ι → Cat Λ)

abbrev Operations := ∀ i, ExactLengthFunctor (T' i) (C i) ⥤ T i ⥤ C' i

def isOp : ObjectProperty (Operations T T' C C') := fun o => ∃ ν, ∀ i, IsOp (o i) ν

abbrev ev (i : ι) (F : ExactLengthFunctor (T' i) (C i)) (U : T i) : Operations T T' C C' ⥤ C' i := Pi.eval _ i ⋙ (evaluation _ _).obj F ⋙ (evaluation _ _).obj U

instance (i F U) : PreservesFiniteLimits (ev T T' C C' i F U) := ⟨fun _ _ _ => inferInstance⟩
instance (i F U) : PreservesFiniteColimits (ev T T' C C' i F U) := ⟨fun _ _ _ => inferInstance⟩

instance : (isOp T T' C C').IsClosedUnderLimitsOfShape (Discrete PEmpty.{1}) where
  limitsOfShape_le X := fun ⟨p⟩ => ⟨0, fun i => .zero ((Pi.eval _ i).map_isZero ((IsZero.iff_id_eq_zero X).2 (p.isLimit.hom_ext (·.as.elim))))⟩

instance : (isOp T T' C C').IsClosedUnderBinaryProducts where
  limitsOfShape_le := by
    rintro X ⟨p⟩
    let e := biprod.isoProd _ _ ≪≫ (p.isLimit.conePointsIsoOfNatIso (limit.isLimit _) (diagramIsoPair _)).symm
    obtain ⟨a, ha⟩ := p.prop_diag_obj ⟨.left⟩
    obtain ⟨b, hb⟩ := p.prop_diag_obj ⟨.right⟩
    have t : (e.inv ≫ biprod.fst) ≫ (biprod.inl ≫ e.hom) + (e.inv ≫ biprod.snd) ≫ (biprod.inr ≫ e.hom) = 𝟙 X := by
      rw [← cancel_epi e.hom, ← cancel_mono e.inv]; simp
    have s : Short (biprod.inl ≫ e.hom) (e.inv ≫ biprod.snd) :=
      short_of (S := .mk _ _ (by simp)) (ShortComplex.Splitting.shortExact ⟨_, _, by simp, by simp, t⟩)
    exact ⟨_, fun i => (ha i).sum (congrFun t i) (fun F U => s.map (ev T T' C C' i F U)) (hb i)⟩

instance : (isOp T T' C C').IsClosedUnderFiniteProducts := .mk'
instance : HasFiniteBiproducts (isOp T T' C C').FullSubcategory := .of_hasFiniteProducts

variable {T T' C C'}

theorem Short.ev {X Y Z : Operations T T' C C'} {f : X ⟶ Y} {g : Y ⟶ Z} (s : Short f g) (i F U) :
    Short (((f i).app F).app U) (((g i).app F).app U) := s.map (Lift.ev T T' C C' i F U)

theorem joint_ev : Joint fun x : Σ i, ExactLengthFunctor (T' i) (C i) × T i => ev T T' C C' x.1 x.2.1 x.2.2 :=
  fun e => funext fun i => NatTrans.ext (funext fun F => NatTrans.ext (funext fun U => e ⟨i, F, U⟩))

theorem short_of_ev {X Y Z : Operations T T' C C'} {f : X ⟶ Y} {g : Y ⟶ Z} (h : ∀ i F U, Short (((f i).app F).app U) (((g i).app F).app U)) :
    Short f g := Joint.short joint_ev fun _ => h ..

theorem resolves_of_ev {m : ℕ} {X : ℕ → Operations T T' C C'} {d : ∀ j, X j ⟶ X (j + 1)}
    (h : ∀ i F U, Resolves m (X := fun j => ((X j i).obj F).obj U) fun j => ((d j i).app F).app U) : Resolves m d :=
  Joint.resolves joint_ev fun _ => h ..

end

structure Sequence (L : Type*) [Category L] where
  m : ℕ
  X : ℕ → L
  d (j) : X j ⟶ X (j + 1)

variable {L : Type} [SmallCategory L] [Preadditive L] [Linear Λ L]

def Operates (ν : L → ℝ) (R : Set (Sequence L)) (R' : Set (ShortComplex L)) (T T' : Cat Λ) : Prop :=
  ∀ C : Cat Λ, ∃ (C' : Cat Λ) (o : L ⥤ ExactLengthFunctor T' C ⥤ T ⥤ C'), o.Additive ∧ o.Linear Λ ∧ (∀ E, IsOp (o.obj E) (ν E)) ∧
    (∀ K ∈ R', ∀ F U, Short (((o.map K.f).app F).app U) (((o.map K.g).app F).app U)) ∧
    ∀ K ∈ R, ∀ F U, Resolves K.m (X := fun j => ((o.obj (K.X j)).obj F).obj U) fun j => ((o.map (K.d j)).app F).app U

theorem exists_functor {C₀ : Type} [SmallCategory C₀] [Abelian C₀] [Length C₀]
    (unit : ∃ W : C₀, len W = 1) {ϖ : Λ} (K : Type) [Field K] [Algebra Λ K]
    {p : ℕ} (F : Fld p)
    (localModel : ∀ {𝓛 : Type} [SmallCategory 𝓛] [Preadditive 𝓛] [Linear Λ 𝓛] [HasFiniteBiproducts 𝓛]
      (ν : 𝓛 → ℝ) (S : Set (ShortComplex 𝓛)), (∀ r, ∃ (D : LenCat K) (B : (Fin r → 𝓛) ⥤ C₀ ⥤ D), (∀ E, (B.obj E).Additive) ∧
      ∀ W, RamanujanBound.IsBracket Λ K ν S (B.flip.obj W) (len W)) →
    Brackets.LocalActions F Λ K ν S)
    [IsLocalization.Away ϖ K] {ν : L → ℝ} {R : Set (Sequence L)} {R' : Set (ShortComplex L)} {T : ℕ → Cat Λ} (deep : ∀ d, Deep ϖ (C₀) (T 0) d)
    (h : ∀ n, Operates ν R R' (T n) (T (n + 1))) : ∃ (D : LenCat K) (Φ : L ⥤ D), Φ.Additive ∧ D.Over F ∧
      (∀ (a : Λ) {X Y} (f : X ⟶ Y), Φ.map (a • f) = algebraMap Λ K a • Φ.map f) ∧ (∀ E, len (Φ.obj E) = ν E) ∧
      (∀ S ∈ R', Short (Φ.map S.f) (Φ.map S.g)) ∧ ∀ S ∈ R, Resolves S.m (X := fun j => Φ.obj (S.X j)) fun j => Φ.map (S.d j) := by
  choose plus o add lin op sh res using h
  let C : ℕ → ℕ → Cat Λ := Nat.rec (motive := fun _ => ℕ → Cat Λ) T fun _ C n => plus n (C (n + 1))
  let P := isOp (fun i : ℕ × ℕ => T i.2) (fun i => T (i.2 + 1)) (fun i => C i.1 (i.2 + 1)) fun i => plus i.2 (C i.1 (i.2 + 1))
  choose w hw using fun E : P.FullSubcategory => E.2
  let S : Set (ShortComplex P.FullSubcategory) := {S | Short S.f.hom S.g.hom}
  have br (r n : ℕ) : ∃ B, IsBracket (r := r) (T := T n) (C := C r n) w S B := by
    induction r generalizing n with
    | zero => exact ⟨_, .nil w S (T n)⟩
    | succ r ih =>
      obtain ⟨B, hB⟩ := ih (n + 1)
      exact hB.cons (P.ι ⋙ Pi.eval _ (r, n)) (fun E => hw E (r, n)) fun _ s => Short.ev s (r, n)
  have family : ∀ r, ∃ (D : LenCat K) (B : (Fin r → P.FullSubcategory) ⥤ C₀ ⥤ D),
      (∀ E, (B.obj E).Additive) ∧ ∀ W, RamanujanBound.IsBracket Λ K w S (B.flip.obj W) (len W) := fun r => by
    obtain ⟨B, hB⟩ := br r 0
    obtain ⟨D, M, _, add, smul, hl, hs⟩ := exists_limit K deep (C r 0)
    let B₁ := (isLen _ _).lift B fun E => ⟨_, hB.isLen E⟩
    refine ⟨D, B₁ ⋙ M, fun _ => add _, fun W => ⟨fun E => (hl W (hB.isLen E)).trans (mul_comm ..), fun {E E'} f g h i e u v => ?_,
      fun {E E'} f g i a e u => ?_, fun f g i w s u v => ⟨_, (hs (f := B₁.map f) (g := B₁.map g)
        (hB.short f g i w s fun j n => ⟨u j n, v j n⟩) W).shortExact⟩⟩⟩ <;> obtain ⟨m, hm⟩ := hB.multilinear E E'
    · have x := m.map_update_add h i (f i) (g i)
      rw [← Function.eq_update_iff.2 ⟨rfl, u⟩, ← Function.eq_update_iff.2 ⟨rfl, v⟩, ← e, Function.update_eq_self, hm, hm, hm] at x
      have : B₁.map h = B₁.map f + B₁.map g := ObjectProperty.hom_ext _ x
      simp [this]
    · have x := m.map_update_smul g i a (f i)
      rw [← Function.eq_update_iff.2 ⟨rfl, u⟩, ← e, Function.update_eq_self, hm, hm] at x
      have : B₁.map g = a • B₁.map f := ObjectProperty.hom_ext _ x
      simp [this, smul]
  have model : Brackets.HasModel K w S := by
    obtain ⟨D,B,_,b⟩ := family 1
    obtain ⟨W,l⟩ := unit
    have a := b W
    rw [l] at a
    exact a.hasModel
  obtain ⟨D, Φ, _, hD, smul, hl, hs⟩ := realize (localModel w S family)
  let J : L ⥤ P.FullSubcategory := P.lift (Functor.pi' fun i => o _ _) fun E => ⟨_, fun _ => op _ _ E⟩
  have : J.Additive := ⟨P.hom_ext (funext fun _ => (o _ _).map_add)⟩
  have : J.Linear Λ := ⟨fun _ _ => P.hom_ext (funext fun _ => (o _ _).map_smul ..)⟩
  refine ⟨D, J ⋙ Φ, inferInstance, hD, fun a _ _ f => by simp [smul], fun E => (hl _).trans ?_, fun K hK => ?_, fun K hK => ?_⟩
  · obtain ⟨W, hW⟩ : ∃ W : C₀, len W = 1 := unit
    have := (((hw (J.obj E) (0, 0)).isLen (F := ⟨_, _, .id _⟩) (.id _)).len_obj ((deep 0).obj W)).symm.trans
      (((op 0 _ E).isLen (F := ⟨_, _, .id _⟩) (.id _)).len_obj _)
    simpa [Deep.len_obj, hW] using this
  · have s : Short (J.map K.f).hom (J.map K.g).hom := short_of_ev fun _ => sh _ _ K hK
    exact short_of (hs (.mk _ _ (P.hom_ext s.zero)) s)
  · refine resolves_of_short (fun s ⟨_, a⟩ ⟨_, b⟩ => ⟨_, fun i => (a i).quot (s.ev i) (b i)⟩) Φ
      (fun f g s => short_of (hs (.mk f g (P.hom_ext s.zero)) s)) (d := fun j => J.map (K.d j)) ?_
    exact resolves_of_ev fun _ => res _ _ K hK

end RamanujanBound.Lift

#print axioms RamanujanBound.Lift.exists_functor
#print axioms RamanujanBound.Lift.resolves_of_short
#print axioms RamanujanBound.Lift.resolves_of_ev
#print axioms RamanujanBound.Lift.short_of_ev

#print axioms RamanujanBound.Brackets.exists_stage
#print axioms RamanujanBound.realize
#print axioms RamanujanBound.IsBracket.rank_le
#print axioms RamanujanBound.Brackets.pair_diff
