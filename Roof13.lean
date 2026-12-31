import GaussianModel.Ramanujan.Descent.Line
import ContinuousCut
import Mathlib.Analysis.Real.Pi.Bounds

noncomputable section

namespace RamanujanBound.Descent

open CategoryTheory Limits Real Set Slicing

variable {D : Type*} [Category D] [Preadditive D] [HasZeroObject D] [HasShift D ℤ] [∀ n : ℤ, (shiftFunctor D n).Additive]
  [Pretriangulated D] [IsTriangulated D] {σ : Stability D} {J J' : Type*} [Category J] [Category J'] {G G' : (J ⥤ D) → ℝ} {c w θ : ℝ}

def IsWeightedConeMassSumCost (σ : Stability D) (G : (J ⥤ D) → ℝ) : Prop :=
  ∃ (ι : Type) (_ : Fintype ι) (c : ι → ℝ) (f : ι → Σ a b : J, a ⟶ b), (∀ i, 0 ≤ c i) ∧ ∀ X, G X = ∑ i, c i * σ.mass (cone (X.map (f i).2.2))

theorem exists_cut {ι : Type*} [Fintype ι] (σ : Stability D) {A B : ι → D} (f : ∀ i, A i ⟶ B i) {c : ι → ℝ} (p : ∀ i, 0 ≤ c i) (a : ℝ) :
    ∃ θ ∈ Ioc a (a + π / 6), ∑ i, c i * σ.mass (cone (σ.hiMap θ (f i))) ≤ 11 * ∑ i, c i * σ.mass (cone (f i)) ∧
      ∑ i, c i * σ.mass (cone (σ.loMap θ (f i))) ≤ 11 * ∑ i, c i * σ.mass (cone (f i)) := by
  obtain ⟨θ, m, l⟩ := ContinuousCut.exists_grid σ f p (show 0 < π / 6 by positivity) a 1
  norm_num at l
  have factor : (2+π) / (π/6) ≤ (10:ℝ) := (div_le_iff₀ (by positivity)).2 (by linarith [pi_gt_three])
  have better := mul_le_mul_of_nonneg_right factor (show 0 ≤ ∑ i, c i * σ.mass (cone (f i)) from Finset.sum_nonneg fun i _ => mul_nonneg (p i) (σ.mass_nonneg _))
  have k {g : ι → ℝ} (h : ∀ i, g i ≤ defect σ θ (f i) + σ.mass (cone (f i))) : ∑ i, c i * g i ≤ 11 * ∑ i, c i * σ.mass (cone (f i)) := by
    refine (Finset.sum_le_sum fun i _ => mul_le_mul_of_nonneg_left (h i) (p i)).trans ?_
    simp only [mul_add, Finset.sum_add_distrib]; linarith
  exact ⟨θ, m, k fun i => by linarith [mass_cone_hi σ θ (f i), σ.mass_hi_le (θ - π) (cone (f i))],
    k fun i => by linarith [mass_cone_lo σ θ (f i), σ.mass_lo_le (θ - π) (cone (f i))]⟩

abbrev both (X Y : J ⥤ D) : J ⥤ D where
  obj j := X.obj j ⊞ Y.obj j
  map f := biprod.map (X.map f) (Y.map f)

section

variable {X Y : J ⥤ D} (f : X ⟶ Y) {i j : J}

def coneHom (u : i ⟶ j) : cone (f.app i) ⟶ cone (f.app j) := (nine (tri_cone _) (tri_cone _) (f.naturality u).symm).choose

@[reassoc (attr := simp)] theorem toCone_coneHom (u : i ⟶ j) : toCone _ ≫ coneHom f u = Y.map u ≫ toCone _ :=
  (nine (tri_cone _) (tri_cone _) (f.naturality u).symm).choose_spec.1

theorem ext_coneHom (u : i ⟶ j) : IsExt (cone (X.map u)) (cone (Y.map u)) (cone (coneHom f u)) :=
  (nine (tri_cone _) (tri_cone _) (f.naturality u).symm).choose_spec.2

abbrev cokernels (h : ∀ j, σ.below (θ + π) (X.obj j)) : J ⥤ D where
  obj j := σ.hi θ (cone (f.app j))
  map u := σ.hiMap θ (coneHom f u)
  map_id j := push_ext (h j) (σ.above_hi ..) (by simp)
  map_comp _ _ := push_ext (h _) (σ.above_hi ..) (by simp)

end

namespace IsWeightedConeMassSumCost

theorem single {a b : J} (f : a ⟶ b) : IsWeightedConeMassSumCost σ fun X : J ⥤ D => σ.mass (cone (X.map f)) :=
  ⟨Unit, inferInstance, 1, fun _ => ⟨a, b, f⟩, by simp, by simp⟩

theorem zero : IsWeightedConeMassSumCost σ fun _ : J ⥤ D => 0 := ⟨Empty, inferInstance, 0, nofun, nofun, by simp⟩

theorem add : IsWeightedConeMassSumCost σ G → IsWeightedConeMassSumCost σ G' → IsWeightedConeMassSumCost σ fun X => G X + G' X := fun ⟨ι, _, c, f, p, e⟩ ⟨ι', _, c', f', p', e'⟩ =>
  ⟨ι ⊕ ι', inferInstance, Sum.elim c c', Sum.elim f f', Sum.rec p p', fun X => by rw [Fintype.sum_sum_type]; exact congr($(e X) + $(e' X))⟩

theorem mul (h : 0 ≤ w) : IsWeightedConeMassSumCost σ G → IsWeightedConeMassSumCost σ fun X => w * G X := fun ⟨ι, _, c, f, p, e⟩ =>
  ⟨ι, inferInstance, (w * c ·), f, fun i => mul_nonneg h (p i), by simp [e, Finset.mul_sum, mul_assoc]⟩

theorem sum {ι : Type*} {G : ι → (J ⥤ D) → ℝ} (s : Finset ι) (h : ∀ i, IsWeightedConeMassSumCost σ (G i)) : IsWeightedConeMassSumCost σ fun X => ∑ i ∈ s, G i X := by
  induction s using Finset.cons_induction with
  | empty => exact zero
  | cons i s _ k => simpa only [Finset.sum_cons] using (h i).add k

theorem comp (F : J ⥤ J') : IsWeightedConeMassSumCost σ G → IsWeightedConeMassSumCost σ fun X => G (F ⋙ X) := fun ⟨ι, _, c, f, p, e⟩ =>
  ⟨ι, inferInstance, c, fun i => ⟨_, _, F.map (f i).2.2⟩, p, fun _ => e _⟩

theorem nonneg (h : IsWeightedConeMassSumCost σ G) (X : J ⥤ D) : 0 ≤ G X :=
  have ⟨_, _, _, _, p, e⟩ := h; e X ▸ Finset.sum_nonneg fun i _ => mul_nonneg (p i) (by simp)

theorem up_le (h : IsWeightedConeMassSumCost σ G) (L : Line σ c) (X : J ⥤ D) : G (X ⋙ L.up) ≤ c * G X := by
  obtain ⟨_, _, _, _, p, e⟩ := h
  simp only [e, Finset.mul_sum, mul_left_comm c]
  exact Finset.sum_le_sum fun i _ => mul_le_mul_of_nonneg_left ((σ.mass_iso (coneMap L.up _)).trans_le (L.mass_le _)) (p i)

theorem exists_hi (h : IsWeightedConeMassSumCost σ G) (X : J ⥤ D) (φ : ℝ) : ∃ θ, φ - π / 2 ≤ θ ∧ θ ≤ φ - π / 3 ∧ G (X ⋙ σ.hiFunctor θ) ≤ 11 * G X := by
  obtain ⟨_, _, _, f, p, e⟩ := h
  obtain ⟨θ, m, l, -⟩ := exists_cut σ (fun i => X.map (f i).2.2) p (φ - π / 2)
  exact ⟨θ, m.1.le, by linarith [m.2, pi_gt_three], by rw [e, e]; exact l⟩

theorem both_le (h : IsWeightedConeMassSumCost σ G) (X Y : J ⥤ D) : G (both X Y) ≤ G X + G Y := by
  obtain ⟨_, _, _, f, p, e⟩ := h
  simp only [e, ← Finset.sum_add_distrib, ← mul_add]
  refine Finset.sum_le_sum fun i _ => mul_le_mul_of_nonneg_left ?_ (p i)
  obtain ⟨u, e, t⟩ := nine (.biprod _ _) (.biprod _ _) (biprod.inl_map (X.map (f i).2.2) (Y.map (f i).2.2))
  obtain rfl : u = Y.map (f i).2.2 := by simpa using biprod.inr ≫= e
  exact σ.isNorm.le_add t

theorem exists_cokernels (h : IsWeightedConeMassSumCost σ G) {X Y : J ⥤ D} (g : X ⟶ Y) (φ : ℝ) :
    ∃ θ, φ - π / 2 ≤ θ ∧ θ ≤ φ - π / 3 ∧ ∀ b, G (cokernels (σ := σ) (θ := θ) g b) ≤ 11 * (G X + G Y) := by
  obtain ⟨_, _, _, f, p, e⟩ := h
  obtain ⟨θ, m, l, -⟩ := exists_cut σ (fun i => coneHom g (f i).2.2) p (φ - π / 2)
  refine ⟨θ, m.1.le, by linarith [m.2, pi_gt_three], fun b => (e _).trans_le (l.trans ?_)⟩
  simp only [e, ← Finset.sum_add_distrib, ← mul_add]
  gcongr with i
  exacts [p i, σ.isNorm.le₃ (ext_coneHom g _)]

theorem of_narrow (h : IsWeightedConeMassSumCost σ G) {S : J → D → Prop} (hS : ∀ j, Hereditary σ (S j)) {ζ : D → ℝ} (add : TriAdditive ζ) (hw : 0 < w)
    {o : J} {l : ℝ} (H : ∀ φ (X : J ⥤ D), (∀ j, S j (X.obj j)) → (∀ j, σ.Between (φ - w) φ (X.obj j)) →
      ζ (X.obj o) ≤ l * σ.mass (X.obj o) + G X) (X : J ⥤ D) (s : ∀ j, S j (X.obj j)) :
    ζ (X.obj o) ≤ l * σ.mass (X.obj o) + (1 + (21 / 2) / w) * G X := by
  obtain ⟨_, _, _, f, p, e⟩ := h
  obtain ⟨R, -, b⟩ := σ.exists_between (X.obj o)
  obtain ⟨N, hN⟩ := exists_nat_ge ((2 * R + w) / w)
  rw [div_le_iff₀ hw] at hN
  obtain ⟨t, ⟨m, m'⟩, k⟩ := ContinuousCut.exists_slices σ (fun i => X.map (f i).2.2) p hw (-R - w) N
  replace k := k.trans (mul_le_mul_of_nonneg_right (add_le_add le_rfl
    (div_le_div_of_nonneg_right (show 2*(2+π) ≤ (21:ℝ)/2 by linarith [pi_lt_d2]) hw.le))
    (Finset.sum_nonneg fun i _ => mul_nonneg (p i) (σ.mass_nonneg _)))
  let F (k : ℕ) := ζ (σ.lo (t + k * w) (X.obj o)) - l * σ.mass (σ.lo (t + k * w) (X.obj o))
  have step (k : ℕ) : F (k + 1) - F k ≤ G (X ⋙ σ.sliceFunctor (t + k * w) (t + (k + 1 : ℕ) * w)) := by
    have c := σ.cuts_lo (a := t + k * w) (b := t + (k + 1 : ℕ) * w) (by angles) (X.obj o)
    have : ζ (σ.slice _ _ _) ≤ l * σ.mass (σ.slice _ _ _) + _ := H (t + (k + 1 : ℕ) * w) (X ⋙ σ.sliceFunctor (t + k * w) (t + (k + 1 : ℕ) * w))
      (fun j => (hS j).hi _ ((hS j).lo _ (s j))) fun j => (σ.between_slice _ _ _).mono
    simp only [F, add c.isExt, σ.mass_cuts c]; linarith
  have total := (Finset.sum_le_sum (s := .range N) fun k _ => (step k).trans_eq (e _)).trans k
  have z : IsZero (σ.lo (t + (0 : ℕ) * w) (X.obj o)) := isZero_lo.2 b.above.mono
  have i := (b.below.mono (θ := t + N * w)).loIso
  rw [Finset.sum_range_sub, ← e] at total
  simp only [F, add.zero z, σ.isNorm.zero z, add.iso i, σ.mass_iso i] at total
  linarith

end IsWeightedConeMassSumCost

end RamanujanBound.Descent

end

noncomputable section

namespace RamanujanBound.Descent

open CategoryTheory Limits Real Set Slicing

variable {D : Type*} [Category D] [Preadditive D] [HasZeroObject D] [HasShift D ℤ] [∀ n : ℤ, (shiftFunctor D n).Additive]
  [Pretriangulated D] [IsTriangulated D] {σ : Stability D} {J J' : Type*} [Category J] [Category J'] {G : (J ⥤ D) → ℝ} {S : J → D → Prop} {o : J}
  {a c l w θ φ η : ℝ} {ζ : D → ℝ} {A B T : D} {L : Line σ c}

theorem rk_retract (r : Retract A B) : σ.rk θ A ≤ σ.rk θ B := by
  obtain ⟨C, ⟨e⟩⟩ := exists_biprod_of_retract r
  let F := σ.sliceFunctor (θ - π / 2) (θ + π / 2)
  have := preservesBinaryBiproducts_of_preservesBiproducts F
  have : σ.rk θ B = σ.rk θ A + σ.rk θ C := by
    simp only [σ.rk_eq_slice]; exact ((σ.proj_additive θ).iso (F.mapIso e ≪≫ F.mapBiprod A C)).trans ((σ.proj_additive θ).biprod ..)
  linarith [σ.rk_nonneg θ C]

theorem mass_le_two_proj (h : σ.Between (θ - π / 3) (θ + π / 3) A) : σ.mass A ≤ 2 * σ.proj θ A := by
  have := σ.mass_mul_cos_le h (by angles)
  rw [cos_pi_div_three] at this; linarith

structure Bounds (L : Line σ c) (S : J → D → Prop) (o : J) (G : (J ⥤ D) → ℝ) (ζ : D → ℝ) (a l : ℝ) : Prop where
  c_nonneg : 0 ≤ c
  a_nonneg : 0 ≤ a
  l_nonneg : 0 ≤ l
  cost : IsWeightedConeMassSumCost σ G
  hereditary (j) : Hereditary σ (S j)
  up (j E) : S j E → S j (L.up.obj E)
  additive : TriAdditive ζ
  bound (E) : |ζ E| ≤ a * σ.mass E
  fibre (Y : J ⥤ D) : (∀ j, S j (Y.obj j)) → ζ (Y.obj o) - ζ (L.up.obj (Y.obj o)) ≤ l * σ.mass (Y.obj o) + G Y

namespace Bounds

variable (H : Bounds L S o G ζ a l)
include H

theorem le (h : σ.mass A ≤ η) : ζ A ≤ a * η := (le_of_abs_le (H.bound A)).trans (mul_le_mul_of_nonneg_left h H.a_nonneg)

theorem iterate (n : ℕ) (B : J ⥤ D) (s : ∀ j, S j (B.obj j)) (b : σ.Between (φ - π / 2) φ (B.obj o))
    (f : σ.below (φ - π) (L.fib (B.obj o))) (e : T ⟶ B.obj o) (k : L.Kills n e) (r : σ.rk (φ - π / 3) (cone e) ≤ η) :
    ζ (B.obj o) ≤ 2 * a * (σ.proj (φ - π / 2) (B.obj o) + η) + 2 * n * l * σ.proj (φ - π / 3) (B.obj o) + (11 * c + 1) ^ n * G B := by
  have := H.c_nonneg; have := H.a_nonneg; have := H.l_nonneg
  have pos {θ E} (h : σ.Between (θ - π / 2) (θ + π / 2) E) : 0 ≤ σ.proj θ E := σ.rk_eq_proj h ▸ σ.rk_nonneg ..
  induction n generalizing B with
  | zero =>
    obtain ⟨u, hu⟩ := (tri_cone e).desc (𝟙 _) ((Category.comp_id e).trans k)
    have := H.le (A := B.obj o) (η := 2 * η) (by
      linarith [rk_retract (σ := σ) (θ := φ - π / 3) ⟨_, u, hu⟩, σ.rk_eq_proj (θ := φ - π / 3) b.mono, mass_le_two_proj (θ := φ - π / 3) b.mono])
    simp only [Nat.cast_zero, pow_zero]
    linarith [H.cost.nonneg B, mul_nonneg H.a_nonneg (pos (θ := φ - π / 2) b.mono)]
  | succ n ih =>
    obtain ⟨θ, l₁, l₂, g⟩ := H.cost.exists_hi (B ⋙ L.up) φ
    replace g := g.trans (mul_le_mul_of_nonneg_left (H.cost.up_le L B) (by simp))
    let A := L.up.obj (B.obj o)
    have bA : σ.Between (φ - 2 * π / 3) φ A := ⟨(L.turns.above b.above).mono, (ext_cone _).below₂ b.below f.mono⟩
    have bW := bA.above.between_lo θ
    have bC : σ.below (φ - π) (cone (σ.hiπ θ A)) := ((σ.below_lo θ A).shift 1).of_iso (σ.isTri θ A).coneIso'.symm
    have bF : σ.Between (φ - π / 2) φ ((L.fib (B.obj o))⟦(-1 : ℤ)⟧) := ⟨(L.above_fib b.above).shift _, f.shift _⟩
    have z t : σ.proj t (B.obj o) = σ.proj t ((L.fib (B.obj o))⟦(-1 : ℤ)⟧) + (σ.proj t (σ.lo θ A) + σ.proj t (σ.hi θ A)) := by
      rw [← σ.proj_additive t (σ.isExt θ A)]; exact σ.proj_additive t (ext_cone _).inv
    have h₁ : ζ (σ.hi θ A) ≤ 2 * a * (σ.proj (φ - π / 2) (σ.hi θ A) + η) + 2 * n * l * σ.proj (φ - π / 3) (σ.hi θ A) + _ :=
      ih ((B ⋙ L.up) ⋙ σ.hiFunctor θ) (fun j => (H.hereditary j).hi θ (H.up j _ (s j))) (bA.below.between_hi θ).mono
        (L.below_fib_of_map (σ.hiπ θ A) (f.of_iso (L.koszul _).some.symm) bC) ((e ≫ L.x _) ≫ σ.hiπ θ A) (Line.Kills.comp (n := n) (e := e ≫ L.x _) k _)
        ((σ.rk_le₂ (ext_comp (Category.assoc e (L.x _) (σ.hiπ θ A)).symm) _).trans (by
          rw [σ.rk_of_below ((ext_comp rfl).below₂ f bC)]; linarith))
    have h₂ : ζ (σ.hi θ A) ≤ 2 * a * (σ.proj (φ - π / 2) (B.obj o) - σ.proj (φ - π / 2) (σ.lo θ A) + η) +
        2 * n * l * σ.proj (φ - π / 3) (B.obj o) + (11 * c + 1) ^ n * (11 * (c * G B)) := by
      refine h₁.trans ?_
      gcongr
      · linarith [z (φ - π / 2), pos (θ := φ - π / 2) bF.mono]
      · linarith [z (φ - π / 3), pos (θ := φ - π / 3) bF.mono, pos (θ := φ - π / 3) bW.mono]
    have h₃ : G B ≤ (11 * c + 1) ^ n * G B := le_mul_of_one_le_left (H.cost.nonneg B) (one_le_pow₀ (by linarith))
    rw [pow_succ]; push_cast
    linarith [H.fibre B s, H.additive (σ.isExt θ A), H.le (mass_le_two_proj (θ := φ - π / 2) bW.mono),
      mul_le_mul_of_nonneg_left (mass_le_two_proj (θ := φ - π / 3) b.mono) H.l_nonneg]

theorem narrow {O P N : J ⥤ D} (p : O ⟶ P) (n : O ⟶ N) (sO : ∀ j, S j (O.obj j)) (sP : ∀ j, S j (P.obj j)) (sN : ∀ j, S j (N.obj j))
    (hw : w ∈ Icc 0 1) (bO : ∀ j, σ.Between (φ - w) φ (O.obj j)) (bP : σ.Between (φ - w) φ (P.obj o)) (bN : σ.Between (φ - w) φ (N.obj o))
    {R : ℕ} (sep : L.Apart R (P.obj o) (N.obj o)) :
    ζ (P.obj o) ≤ (4 * a * w + 2 * R * l) * σ.mass (P.obj o) +
      ((9 * a + 2 * R * l) * (σ.mass (cone (p.app o)) + σ.mass (cone (n.app o))) + 11 * (11 * c + 1) ^ R * (G O + G P + G N)) := by
  have := H.c_nonneg; have := H.a_nonneg; have := H.l_nonneg; have := hw.1; have := hw.2; have := pi_gt_three
  let g : O ⟶ both P N := { app j := biprod.lift (p.app j) (-n.app j) }
  obtain ⟨θ, l₁, l₂, cost⟩ := H.cost.exists_cokernels g φ
  have low j : σ.below (θ + π) (O.obj j) := (bO j).below.mono
  let f := biprod.lift (p.app o) (-n.app o)
  let u := biprod.inl ≫ toCone f
  generalize hη : σ.mass (cone (p.app o)) + σ.mass (cone (n.app o)) = η
  have mu : σ.mass (cone u) = σ.mass (cone (n.app o)) := by
    rw [σ.mass_iso (cross (tri_cone f) (.biprod _ _)).some, biprod.lift_snd, σ.mass_iso (coneNeg _)]
  have lu : σ.mass (cone u) ≤ η := by linarith [σ.mass_nonneg (cone (p.app o))]
  have bA : σ.Between (φ - w - π) φ (cone f) :=
    ⟨(ext_cone f).above₃ (bO o).above (bP.biprod bN).above.mono, (ext_cone f).below₃ (bO o).below (bP.biprod bN).below⟩
  have bC : σ.below (φ - π) (cone (σ.hiπ θ (cone f))) := ((σ.below_lo θ _).shift 1).of_iso (σ.isTri θ _).coneIso'.symm
  have bF : σ.below (φ - π) (L.fib (cone f)) := L.below_fib_of_map (toCone f) (.zero (L.isIso_iff.1 (L.avoids_biprod sep.left sep.right)))
    (((bO o).below.shift 1).of_iso (tri_cone f).coneIso'.symm)
  have k := sep.kills (p.app o) u (n.app o) (biprod.inr ≫ toCone f) (by
    have := (congrArg (· ≫ toCone f) biprod.lift_eq).symm.trans (tri_cone f).zero
    simpa [add_neg_eq_zero] using this)
  have h₁ : ζ (σ.hi θ (cone f)) ≤ 2 * a * (σ.proj (φ - π / 2) (σ.hi θ (cone f)) + η) + 2 * R * l * σ.proj (φ - π / 3) (σ.hi θ (cone f)) + _ :=
    H.iterate R (cokernels g low) (fun j => (H.hereditary j).push (g.app j) (low j) (sO j) (sP j) (sN j)) (bA.below.between_hi θ).mono
      (L.below_fib_of_map _ bF bC) ((p.app o ≫ u) ≫ σ.hiπ θ _) (k.comp _) ((σ.rk_le₂ (ext_comp (g := σ.hiπ θ (cone f)) rfl) _).trans (by
        rw [σ.rk_of_below bC]
        linarith [σ.rk_le_mass (φ - π / 3) (cone (p.app o ≫ u)), σ.isNorm.le_add (ext_comp (f := p.app o) (g := u) rfl)]))
  have pm t E := abs_le.1 ((σ.abs_proj_le t E).trans (σ.norm_Z_le E))
  have mA := (σ.mass_lo_add_hi θ _).trans_le (σ.isNorm.le_add (ext_cone u))
  have mW : σ.mass (σ.lo θ (cone f)) ≤ 2 * w * σ.mass (P.obj o) + 4 * η := by
    have h₁ := σ.mass_mul_cos_le (θ := φ - π) (w := π - π / 3) (bA.above.between_lo θ).mono (by angles)
    rw [cos_pi_sub, cos_pi_div_three, proj_sub_pi] at h₁
    have h₂ : 1 - w ≤ cos w := by nlinarith [one_sub_sq_div_two_le_cos (x := w)]
    linarith [σ.mass_mul_cos_le (θ := φ) (w := w) bP.mono (by angles), mul_le_mul_of_nonneg_left h₂ (σ.mass_nonneg (P.obj o)),
      σ.proj_additive φ (ext_cone u), σ.proj_additive φ (σ.isExt θ (cone f)), (pm φ (cone u)).1, (pm φ (σ.hi θ (cone f))).2]
  have h₂ : ζ (σ.hi θ (cone f)) ≤ 2 * a * (w * σ.mass (P.obj o) + η + η) + 2 * R * l * (σ.mass (P.obj o) + η) +
      (11 * c + 1) ^ R * (11 * (G O + G P + G N)) := by
    refine h₁.trans ?_
    gcongr
    · have h₁ := σ.mass_mul_cos_le (θ := φ - π / 2 + π) (w := w + π / 2) bP.mono (by angles)
      have h₂ := proj_sub_pi σ (φ - π / 2 + π) (P.obj o)
      rw [cos_add_pi_div_two] at h₁; rw [add_sub_cancel_right] at h₂
      linarith [σ.rk_eq_proj (θ := φ - π / 2) (bA.below.between_hi θ).mono, σ.rk_eq_proj (θ := φ - π / 2) bP.mono,
        σ.rk_le₂ (ext_cone (σ.hiπ θ (cone f))) (φ - π / 2), σ.rk_of_below (θ := φ - π / 2) bC, σ.rk_le₂ (ext_cone u) (φ - π / 2),
        σ.rk_le_mass (φ - π / 2) (cone u), mul_le_mul_of_nonneg_left (sin_le hw.1) (σ.mass_nonneg (P.obj o))]
    · linarith [(pm (φ - π / 3) (σ.hi θ (cone f))).2, σ.mass_nonneg (σ.lo θ (cone f))]
    · linarith [cost low, H.cost.both_le P N]
  linarith [H.le mW, H.additive (ext_cone u), H.additive (σ.isExt θ (cone f)), neg_le_of_abs_le (H.bound (cone u)),
    mul_le_mul_of_nonneg_left lu H.a_nonneg]

theorem roof {O P N : J ⥤ J'} (p : O ⟶ P) (n : O ⟶ N) {S' : J' → D → Prop} (hS : ∀ j, Hereditary σ (S' j))
    (sO : ∀ j E, S' (O.obj j) E → S j E) (sP : ∀ j E, S' (P.obj j) E → S j E) (sN : ∀ j E, S' (N.obj j) E → S j E) (hw : w ∈ Ioc 0 1)
    {R : ℕ} (sep : ∀ X Y, S' (P.obj o) X → S' (N.obj o) Y → L.Apart R X Y) (X : J' ⥤ D) (s : ∀ j, S' j (X.obj j)) :
    ζ (X.obj (P.obj o)) ≤ (4 * a * w + 2 * R * l) * σ.mass (X.obj (P.obj o)) + (1 + (21 / 2) / w) *
      ((9 * a + 2 * R * l) * (σ.mass (cone (X.map (p.app o))) + σ.mass (cone (X.map (n.app o)))) +
        11 * (11 * c + 1) ^ R * (G (O ⋙ X) + G (P ⋙ X) + G (N ⋙ X))) :=
  have := H.c_nonneg; have := H.a_nonneg; have := H.l_nonneg
  ((((IsWeightedConeMassSumCost.single (p.app o)).add (.single (n.app o))).mul (w := 9 * a + 2 * R * l) (by positivity)).add
    ((((H.cost.comp O).add (H.cost.comp P)).add (H.cost.comp N)).mul (w := 11 * (11 * c + 1) ^ R) (by positivity))).of_narrow hS H.additive hw.1
    (fun _ X s b => H.narrow (Functor.whiskerRight p X) (Functor.whiskerRight n X) (fun _ => sO _ _ (s _)) (fun _ => sP _ _ (s _))
      (fun _ => sN _ _ (s _)) (Ioc_subset_Icc_self hw) (fun _ => b _) (b _) (b _) (sep _ _ (s _) (s _))) X s

end Bounds

end RamanujanBound.Descent

end

noncomputable section

namespace RamanujanBound.Descent

open CategoryTheory Limits Set

@[ext] structure Cube (s : ℕ) where
  side : Fin s → Option Bool

namespace Cube

variable {s : ℕ}

instance : Preorder (Cube s) where
  le u v := ∀ i b, u.side i = some b → v.side i = some b
  le_refl _ _ _ := id
  le_trans _ _ _ h k i b e := k i b (h i b e)

theorem le_def {u v : Cube s} : u ≤ v ↔ ∀ i b, u.side i = some b → v.side i = some b := .rfl

def corner : Cube s := ⟨fun _ => some true⟩

structure Step (i : Fin s) (u v : Cube s) : Prop where
  zero : u.side i = none
  later : ∀ j > i, u.side j = some true
  update : ∃ b, v.side = Function.update u.side i (some b)

theorem Step.le {i : Fin s} {u v : Cube s} (h : Step i u v) : u ≤ v := fun j b e => by
  obtain ⟨z, -, _, k⟩ := h
  rwa [k, Function.update_of_ne (by grind)]

abbrev cons (a : Option Bool) (v : Cube s) : Cube (s + 1) := ⟨Fin.cons a v.side⟩

abbrev face (a : Option Bool) : Cube s ⥤ Cube (s + 1) where
  obj := cons a
  map f := homOfLE (Fin.cases (fun _ => id) f.le)

def edge (b : Bool) : face (s := s) none ⟶ face (some b) where
  app _ := homOfLE (Fin.cases (by simp) fun _ _ => id)

theorem cons_corner : cons (some true) (corner : Cube s) = corner := Cube.ext (funext (Fin.cases rfl fun _ => rfl))

theorem step_zero (b : Bool) : Step 0 (cons none (corner : Cube s)) (cons (some b) corner) :=
  ⟨rfl, Fin.cases (by simp) fun _ _ => rfl, b, by simp⟩

theorem Step.cons {i : Fin s} {u v : Cube s} (h : Step i u v) (a : Option Bool) : Step i.succ (cons a u) (cons a v) :=
  ⟨h.zero, Fin.cases (by simp) fun j l => h.later j (by simpa using l), h.update.imp fun b e => by simp [e]⟩

end Cube

open Cube

variable {D : Type*} [Category D] [Preadditive D] [HasZeroObject D] [HasShift D ℤ] [∀ n : ℤ, (shiftFunctor D n).Additive]
  [Pretriangulated D] [IsTriangulated D] {σ : Stability D} {s : ℕ}

def Tight (σ : Stability D) (X : Cube s ⥤ D) (η : Fin s → ℝ) : Prop := ∀ i u v (f : u ⟶ v), Step i u v → σ.mass (cone (X.map f)) ≤ η i

def weight (c : ℝ) : ℕ → ℝ → ℕ → ℝ
  | 0, δ, _ => 1 / δ
  | s + 1, δ, R => (Finset.range (R + 1)).sup' (by simp) fun r =>
    (1 + 84 / δ) * max 20 (33 * (11 * c + 1) ^ r * (1 + c) * weight c s (δ / (4 * (1 + c) * (r + 1))) R)

theorem weight_pos (c : ℝ) (s : ℕ) {δ : ℝ} (h : 0 < δ) (R : ℕ) : 0 < weight c s δ R := by
  cases s with
  | zero => rw [weight]; positivity
  | succ s => rw [weight, Finset.lt_sup'_iff]; exact ⟨0, by simp, by positivity⟩

theorem descent {c δ a : ℝ} (hc : 0 ≤ c) (hδ : δ ∈ Ioc 0 1) (ha : 0 ≤ a) (L : Fin s → Line σ c) (R : Fin s → ℕ) (ρ : ℕ → ℕ)
    (hρ : ∀ (j : Fin s) (i : ℕ), j < i → R j ≤ ρ i) (S : Fin s → Bool → D → Prop) (hS : ∀ i b, Hereditary σ (S i b))
    (up : ∀ i b j E, S i b E → S i b ((L j).up.obj E)) (sep : ∀ i A B, S i true A → S i false B → (L i).Apart (R i) A B)
    (ζ : ℕ → D → ℝ) (add : TriAdditive (ζ 0)) (next : ∀ (i : Fin s) E, ζ (i + 1) E = ζ i E - ζ i ((L i).up.obj E))
    (first : ∀ E, |ζ 0 E| ≤ a * σ.mass E) (last : ∀ E, weight c s δ (ρ s) * ζ s E ≤ a * σ.mass E) :
    ∃ G, IsWeightedConeMassSumCost σ G ∧ (∀ X η, 0 ≤ η → Tight σ X η → G X ≤ a * ∑ i : Fin s, weight c s δ (ρ i) * η i) ∧
      ∀ X : Cube s ⥤ D, (∀ v i b, v.side i = some b → S i b (X.obj v)) → ζ 0 (X.obj corner) ≤ a * δ * σ.mass (X.obj corner) + G X := by
  induction s generalizing δ a ρ ζ with
  | zero =>
    refine ⟨_, .zero, by simp, fun X _ => ?_⟩
    have := last (X.obj corner)
    rw [weight, one_div, inv_mul_le_iff₀ hδ.1] at this; linarith
  | succ s ih =>
    obtain ⟨δ0, δ1⟩ := hδ
    let δ' := δ / (4 * (1 + c) * (R 0 + 1))
    have r0 := (R 0).cast_nonneg (α := ℝ)
    have pos : 0 < δ' := by positivity
    have k1 : 1 ≤ (11 * c + 1) ^ R 0 := one_le_pow₀ (by linarith)
    have big i (h : 0 < i) : (1 + 84 / δ) * (33 * (11 * c + 1) ^ R 0 * (1 + c) * weight c s δ' (ρ i)) ≤ weight c (s + 1) δ (ρ i) := by
      rw [weight]
      exact (Finset.le_sup'_iff _).2 ⟨R 0, Finset.mem_range_succ_iff.2 (hρ 0 i h), mul_le_mul_of_nonneg_left (le_max_right ..) (by positivity)⟩
    have big0 : (1 + 84 / δ) * 20 ≤ weight c (s + 1) δ (ρ 0) := by
      rw [weight]
      exact Finset.le_sup'_of_le _ (b := 0) (by simp) (mul_le_mul_of_nonneg_left (le_max_left ..) (by positivity))
    have z1 : ∀ E, ζ 1 E = ζ 0 E - ζ 0 ((L 0).up.obj E) := next 0
    obtain ⟨G, cost, small, H⟩ := ih (δ := δ') (a := (1 + c) * a) ⟨pos, div_le_one_of_le₀ (by nlinarith [mul_nonneg hc r0]) (by positivity)⟩
      (by positivity) (fun i => L i.succ) (fun i => R i.succ) (fun i => ρ (i + 1)) (fun j i l => hρ _ _ (by simpa)) (fun i => S i.succ)
      (fun _ => hS _) (fun _ _ _ => up _ _ _) (fun _ => sep _) (fun i => ζ (i + 1)) (funext z1 ▸ add.sub (add.comp (L 0).up))
      (fun i => next i.succ) (fun E => by
        rw [z1]; linarith [abs_sub (ζ 0 E) (ζ 0 ((L 0).up.obj E)), first E, first ((L 0).up.obj E), mul_le_mul_of_nonneg_left ((L 0).mass_le E) ha])
      fun E => by
        have p := weight_pos c s pos (ρ (s + 1))
        have m := σ.mass_nonneg E
        obtain n | n := le_total (ζ (s + 1) E) 0
        · exact (mul_nonpos_of_nonneg_of_nonpos p.le n).trans (by positivity)
        have : 1 * (1 * 1 * 1 * weight c s δ' (ρ (s + 1))) ≤ _ := le_trans (by gcongr <;> simp <;> positivity) (big (s + 1) s.succ_pos)
        linarith [last E, mul_le_mul_of_nonneg_right this n, mul_nonneg hc (mul_nonneg ha m)]
    let l := (1 + c) * a * δ'
    have hl : 2 * R 0 * l ≤ a * δ / 2 := calc
      _ ≤ 2 * (R 0 + 1) * l := by gcongr; simp
      _ = _ := by simp only [l, δ']; field_simp; ring
    have B : Bounds (L 0) (fun (v : Cube s) E => ∀ i b, v.side i = some b → S i.succ b E) corner G (ζ 0) a l :=
      ⟨hc, ha, by positivity, cost, fun _ => .forall fun _ => .forall fun _ => .forall fun _ => hS _ _, fun _ _ h i b e => up _ _ _ _ (h i b e),
        add, first, fun Y h => z1 _ ▸ H Y h⟩
    refine ⟨_, ((((IsWeightedConeMassSumCost.single ((edge true).app corner)).add (.single ((edge false).app corner))).mul (w := 9 * a + 2 * R 0 * l) (by positivity)).add
      ((((cost.comp (face none)).add (cost.comp (face (some true)))).add (cost.comp (face (some false)))).mul (w := 11 * (11 * c + 1) ^ R 0)
        (by positivity))).mul (w := 1 + (21 / 2) / (δ / 8)) (by positivity), fun X η p t => ?_, fun X h => ?_⟩
    · have f e := small (face e ⋙ X) (fun i => η i.succ) (fun _ => p _) fun i u v f k => t _ _ _ _ (k.cons e)
      have e b := t 0 _ _ ((edge b).app corner) (step_zero b)
      have p0 : 0 ≤ η 0 := p 0
      calc _ ≤ (1 + (21 / 2) / (δ / 8)) * (10 * a * (η 0 + η 0) + 11 * (11 * c + 1) ^ R 0 *
            (3 * ((1 + c) * a * ∑ i : Fin s, weight c s δ' (ρ (i + 1)) * η i.succ))) := by
            gcongr _ * (?_ * ?_ + _ * ?_)
            exacts [add_nonneg (σ.mass_nonneg _) (σ.mass_nonneg _), by nlinarith, add_le_add (e _) (e _), by linarith [f none, f (some true), f (some false)]]
        _ = a * ((1 + 84 / δ) * 20 * η 0 + ∑ i : Fin s, (1 + 84 / δ) * (33 * (11 * c + 1) ^ R 0 * (1 + c) * weight c s δ' (ρ (i + 1))) * η i.succ) := by
            simp only [mul_assoc, ← Finset.mul_sum]; field_simp; ring
        _ ≤ _ := by
            rw [Fin.sum_univ_succ]
            gcongr _ * (?_ * _ + ∑ i, ?_ * _) with i
            exacts [big0, p _, big _ i.1.succ_pos]
    · rw [← cons_corner]
      refine (B.roof (edge true) (edge false) (S' := fun v E => ∀ i b, v.side i = some b → S i b E)
        (fun _ => .forall fun _ => .forall fun _ => .forall fun _ => hS _ _) (fun _ _ h i => h i.succ) (fun _ _ h i => h i.succ)
        (fun _ _ h i => h i.succ) (w := δ / 8) ⟨by positivity, by linarith⟩ (fun _ _ h k => sep 0 _ _ (h 0 _ rfl) (k 0 _ rfl)) X h).trans ?_
      gcongr ?_ * _ + _
      exacts [σ.mass_nonneg _, by linarith]

end RamanujanBound.Descent

open RamanujanBound.Descent
#print axioms RamanujanBound.Descent.exists_cut
#print axioms IsWeightedConeMassSumCost.of_narrow
#print axioms Bounds.iterate
#print axioms Bounds.roof
#print axioms RamanujanBound.Descent.descent
