import Mathlib.Logic.Equiv.Fintype
-- GLN 9924a353b78b, Apache 2.0. Equal-length matching and target rescaling are parameters.
import Matching12
import Mathlib.Analysis.SpecialFunctions.Pow.Real
namespace RamanujanBound
open CategoryTheory Limits Filter Pigeon
class Rescale {p : ℕ} (F : Fld p) : Prop where
  out : ∀ {K : Type} [Field K] {C : LenCat K} {c : ℝ}, C.Over F → 0 ≤ c →
    ∃ D : LenCat K, D.Over F ∧ Nonempty (LenFunctor K C D c)
theorem LenCat.Over.exists_scale {p : ℕ} {F : Fld p} [Rescale F] {K : Type} [Field K] {C : LenCat K} {c : ℝ}
    (o : C.Over F) (h : 0 ≤ c) : ∃ D : LenCat K, D.Over F ∧ Nonempty (LenFunctor K C D c) := Rescale.out o h
namespace Pigeon
variable {p : ℕ} {F : Fld p} {K : Type} [Field K] {A : Type} [Fintype A] {C : LenCat K} {σ : ℝ}
variable (F) {V X : Type} [Fintype V] [Fintype X] (s t : X → V) (E : V → A → C) (f : ∀ x, E (s x) ⟶ E (t x)) {η η' : ℝ}
variable {F s t E f}

theorem Related.mono (h : Related F s t E f η) (l : η ≤ η') : Related F s t E f η' := h.imp fun _ => .imp fun _ h => h.trans l
variable [Rescale F]
theorem Means.related (P : Means F A C σ) (pos : 0 < σ) (φ) (h : err P.Φ s t E f φ ≤ σ * η) : Related F s t E f η := by
  obtain ⟨D, o, ⟨G⟩⟩ := P.isOver.exists_scale (inv_pos.2 pos).le
  exact ⟨P.comp G o (by positivity) (inv_mul_cancel₀ pos.ne'), _, (err_comp P.Φ s t E f G.toFunctor φ).trans_le ((inv_mul_le_iff₀ pos).2 h)⟩

end RamanujanBound.Pigeon
noncomputable section
namespace RamanujanBound.Pigeon
open CategoryTheory Limits Finset

attribute [local instance] Abelian.hasFiniteBiproducts

section
variable {B D : Type*} [Category B] [Abelian B] [Category D] [Abelian D]

@[reducible] def copies (n : ℕ) : B ⥤ B where
  obj X := ⨁ fun _ : Fin n => X
  map f := biproduct.map fun _ => f

instance (n) : (copies (B := B) n).Additive := ⟨by intros; ext; simp⟩
instance {K : Type} [Field K] [Linear K B] (n) : (copies (B := B) n).Linear K := ⟨by intros; ext; simp⟩

def copiesComm (n) (G : B ⥤ D) [G.Additive] : copies n ⋙ G ≅ G ⋙ copies n :=
  NatIso.ofComponents (fun X => G.mapBiproduct fun _ : Fin n => X) fun {X Y} f => by
    rw [Functor.mapBiproduct_hom, Functor.mapBiproduct_hom]
    change G.map (biproduct.map fun _ : Fin n => f) ≫ biproduct.lift (fun j => G.map (biproduct.π (fun _ => Y) j)) =
      biproduct.lift (fun j => G.map (biproduct.π (fun _ => X) j)) ≫ biproduct.map fun _ => G.map f
    ext; simp [-Functor.map_comp, ← G.map_comp]

def copiesMul {m n N : ℕ} (e : Fin n × Fin m ≃ Fin N) : copies (B := B) m ⋙ copies n ≅ copies N :=
  NatIso.ofComponents (fun X => show (⨁ fun _ : Fin n => ⨁ fun _ : Fin m => X) ≅ ⨁ fun _ : Fin N => X from
    ⟨biproduct.lift fun k => biproduct.π _ (e.symm k).1 ≫ biproduct.π _ (e.symm k).2,
      biproduct.lift fun i => biproduct.lift fun j => biproduct.π _ (e (i, j)),
      biproduct.hom_ext _ _ fun _ => biproduct.hom_ext _ _ (by simp), biproduct.hom_ext _ _ (by simp)⟩) fun f => by
    change biproduct.map (fun _ : Fin n => biproduct.map fun _ : Fin m => f) ≫ biproduct.lift _ = biproduct.lift _ ≫ biproduct.map fun _ : Fin N => f
    exact biproduct.hom_ext _ _ (by simp)

end

variable {p : ℕ} {F : Fld p} [Rescale F] {K : Type} [Field K] {A V X : Type} [Fintype A] [Fintype V] [Fintype X] {k η : ℝ} {C D : LenCat K} {d : ℕ} {s t : X → V}

theorem Degree.sum_le (h : Degree s d) {m : V → ℝ} (pos : ∀ v, 0 ≤ m v) : ∑ x, m (s x) ≤ d * ∑ v, m v := by
  classical
  obtain ⟨k, i⟩ := h
  exact (sum_le_sum_of_injOn (fun x => (k x, s x)) (g := (m ·.2)) (by intro; grind) (subset_univ _) (by simp) (by simp [pos])).trans_eq
    (by simp [Fintype.sum_prod_type])


def Enough (R : ℕ) (k : ℝ) (j : ℕ) (η : ℝ) : Prop := ∃ b : ℕ, 0 < b ∧ 2 ^ b ≤ R ∧ 1600 * j ^ 2 * k ^ 3 / √b ≤ η

theorem exists_enough (k : ℝ) (j : ℕ) (pos : 0 < η) : ∃ R, ∀ n ≥ R, Enough n k j η := by
  obtain ⟨b, b0, l⟩ := ((Filter.eventually_gt_atTop 0).and
    (((Real.tendsto_sqrt_atTop.comp tendsto_natCast_atTop_atTop).const_div_atTop (1600 * j ^ 2 * k ^ 3)).eventually_le_const pos)).exists
  exact ⟨2 ^ b, fun n h => ⟨b, b0, h, l⟩⟩

def EqualInput {p : ℕ} (F : Fld p) (k : ℝ) : Prop :=
  ∀ {K : Type} [Field K] {A V X : Type} [Fintype A] [Fintype V] [Fintype X] {η : ℝ} {C : LenCat K},
    C.Over F → [Nonempty V] → ∀ {d : ℕ}, Enough (Fintype.card A) k ((d * d + 1) * 2 + 1) η →
    ∀ {s t : X → V}, Degree s d → Degree t d → ∀ (E : V → A → C) (f : ∀ x, E (s x) ⟶ E (t x)),
      (∀ v a, len (E v a) ≤ 1) → Related F s t E f ((6 * d * d + 8) * η * Fintype.card V)
section
variable {V X : Type} [Fintype V] [Fintype X] {η k : ℝ}
theorem isoError_corner {D : Type*} [Category D] [Abelian D] [SemiLength D] {P Q P' Q' : D} {i : P ⟶ P'} {r : P' ⟶ P} {j : Q ⟶ Q'} {s : Q' ⟶ Q}
    (a : i ≫ r = 𝟙 _) (b : j ≫ s = 𝟙 _) (φ : P' ⟶ Q') : isoError (i ≫ φ ≫ s) ≤ isoError φ + rank ((r ≫ i) ≫ φ - φ ≫ s ≫ j) := by
  have := mono_of_mono_fac a; have := mono_of_mono_fac b; have := epi_of_epi_fac a; have := epi_of_epi_fac b
  have u := (abs_rank_sub_le (i ≫ φ) ((i ≫ φ ≫ s) ≫ j)).trans (le_of_eq_of_le (by simp [reassoc_of% a]) (le_refl (rank (i ≫ ((r ≫ i) ≫ φ - φ ≫ s ≫ j)))))
  have v := (abs_rank_sub_le (r ≫ i ≫ φ ≫ s) (φ ≫ s)).trans (le_of_eq_of_le (by simp [b]) (le_refl (rank (((r ≫ i) ≫ φ - φ ≫ s ≫ j) ≫ s))))
  rw [rank_comp_mono _ j, abs_le] at u; rw [rank_epi_comp r, abs_le] at v
  have f := rank_frobenius i ((r ≫ i) ≫ φ - φ ≫ s ≫ j) s
  have z : i ≫ ((r ≫ i) ≫ φ - φ ≫ s ≫ j) ≫ s = 0 := by simp [reassoc_of% a, b]
  rw [z, rank_zero, add_zero] at f
  rw [isoError_eq, isoError_eq]; linarith [rank_sylvester i φ, rank_sylvester φ s, rank_of_mono i, rank_of_epi s]

def PermInput {p : ℕ} (F : Fld p) (k : ℝ) : Prop :=
  ∀ {K : Type} [Field K] {C : LenCat K}, C.Over F →
    ∃ (B : LenCat K) (T : LenFunctor K C B 1) (U : B),
      (∀ Z : C, len Z ≤ 1 → ∃ (i : T.obj Z ⟶ U) (r : U ⟶ T.obj Z), i ≫ r = 𝟙 _) ∧
      ∀ {A V J : Type} [Fintype A] [Fintype V] [Fintype J] [Nonempty V] {η : ℝ},
      Enough (Fintype.card A) k (Fintype.card J * 2 + 1) η → ∀ (π : J → Equiv.Perm V)
      (x : J → V → ((fun _ : A => U) ⟶ fun _ => U)), ∃ (P : Means F A B 1) (φ : ∀ _ : V, (P.Φ true).obj (fun _ => U) ⟶ (P.Φ false).obj (fun _ => U)),
      ∑ v, isoError (φ v) ≤ 2 * η * Fintype.card V ∧ ∀ l, ∑ v, rank (defect P.Φ (x l v) (φ v) (φ (π l v))) ≤ 6 * η * Fintype.card V
theorem related_equal {C : LenCat K} (o : C.Over F) (hard : PermInput F k) [Nonempty V] {d : ℕ} (big : Enough (Fintype.card A) k ((d * d + 1) * 2 + 1) η)
    {s t : X → V} (ds : Degree s d) (dt : Degree t d) (E : V → A → C) (f : ∀ x, E (s x) ⟶ E (t x)) (le : ∀ v a, len (E v a) ≤ 1) :
    Related F s t E f ((6 * d * d + 8) * η * Fintype.card V) := by
  classical
  obtain ⟨B,T,U,ret,pr⟩ := hard o
  let G : (A → C) ⥤ (A → B) := .pi fun _ => T.toFunctor
  have : G.Additive := ⟨funext fun _ => T.toFunctor.map_add⟩
  have : G.Linear K := ⟨fun _ _ => funext fun _ => T.toFunctor.map_smul ..⟩
  have rG {X Y : A → C} (g : X ⟶ Y) (a) : rank (G.map g a) = rank (g a) := (rank_map T.toFunctor _).trans (one_mul _)
  have retract (v) : ∃ (i : G.obj (E v) ⟶ fun _ => U) (r : _), i ≫ r = 𝟙 _ := by
    choose i r e using fun a => ret (E v a) (le v a)
    exact ⟨i, r, funext e⟩
  clear_value G
  choose i r ir using retract
  obtain ⟨k₁, inj₁⟩ := ds; obtain ⟨k₂, inj₂⟩ := dt
  have is (l) : Function.Injective fun x : {x // (k₁ x, k₂ x) = l} => s x := fun x y e => by grind
  choose π eπ using fun l => Equiv.Perm.exists_extending_pair _ (fun x : {x // (k₁ x, k₂ x) = l} => t x) (is l) fun x y e => by grind
  obtain ⟨P, φ, iso, comm⟩ := pr (J := Option (Fin d × Fin d)) (η := η) (by simpa) (·.elim 1 π)
    (·.elim (fun v => r v ≫ i v) fun l => Function.extend (fun x : {x // (k₁ x, k₂ x) = l} => s x) (fun x => r _ ≫ G.map (f x) ≫ i _) 0)
  have ir' (b v) : (P.Φ b).map (i v) ≫ (P.Φ b).map (r v) = 𝟙 _ := by rw [← Functor.map_comp, ir]; simp
  refine ⟨⟨P.D, fun b => G ⋙ P.Φ b, P.w, P.isOver, P.nonneg, P.sum_eq, P.disjoint, fun b _ _ g => (P.rank_eq ..).trans (by simp only [rG]),
    inferInstance, inferInstance⟩, fun v => (P.Φ true).map (i v) ≫ φ v ≫ (P.Φ false).map (r v), ?_⟩
  change err P.Φ s t (G.obj <| E ·) (G.map <| f ·) (fun v => (P.Φ true).map (i v) ≫ φ v ≫ (P.Φ false).map (r v)) ≤ _
  refine (add_le_add (b := 8 * η * Fintype.card V) (d := ∑ _ : Fin d × Fin d, 6 * η * Fintype.card V) ?_ ?_).trans_eq (by simp; ring)
  · have := comm none
    simp only [defect, Option.elim, Functor.map_comp, Equiv.Perm.one_apply] at this
    grw [sum_le_sum fun v _ => isoError_corner (ir' true v) (ir' false v) (φ v), sum_add_distrib]; linarith
  · rw [← Fintype.sum_fiberwise fun x => (k₁ x, k₂ x)]
    refine sum_le_sum fun l _ => le_trans (sum_le_sum_of_injOn _ (is l).injOn (subset_univ _) (fun x _ => ?_) fun _ _ _ => rank_nonneg _) (comm (some l))
    refine le_of_eq_of_le (congrArg rank ?_) (rank_comp_comp_le ((P.Φ true).map (i (s x))) _ ((P.Φ false).map (r (t x))))
    simp [defect, (is l).extend_apply _ _ x, eπ, reassoc_of% ir', ir']

end
theorem equal_of_perm {k : ℝ} (h : PermInput F k) : EqualInput F k := by
  intro K _ A V X _ _ _ η C o _ d big s t ds dt E f le
  exact related_equal o h big ds dt E f le
variable (E : V → A → C) (f : ∀ x, E (s x) ⟶ E (t x))

theorem Related.of_map {c : ℝ} (T : LenFunctor K C D c) (pos : 0 < c)
    (h : Related F s t (fun v a => T.obj (E v a)) (fun x a => T.map (f x a)) (c * η)) : Related F s t E f η := by
  obtain ⟨P, φ, h⟩ := h
  let G : (A → C) ⥤ (A → D) := .pi fun _ => T.toFunctor
  have : G.Additive := ⟨funext fun _ => T.toFunctor.map_add⟩
  have : G.Linear K := ⟨fun _ _ => funext fun _ => T.toFunctor.map_smul ..⟩
  have rG {X Y : A → C} (g : X ⟶ Y) (a) : rank (G.map g a) = c * rank (g a) := rank_map T.toFunctor _
  exact Means.related ⟨P.D, fun b => G ⋙ P.Φ b, fun b a => P.w b a * c, P.isOver, fun b a => mul_nonneg (P.nonneg b a) pos.le,
    by simp [← sum_mul, P.sum_eq], by simpa [pos.ne'] using P.disjoint, fun b _ _ g => (P.rank_eq ..).trans (by simp only [rG, mul_assoc]),
    inferInstance, inferInstance⟩ pos φ h

variable (o : C.Over F) (hard : EqualInput F k) [Nonempty V] (big : Enough (Fintype.card A) k ((d * d + 1) * 2 + 1) η) (ds : Degree s d)
  (dt : Degree t d) {m : V → ℝ} (le : ∀ v a, len (E v a) ≤ m v)
include o hard big ds dt le

theorem related_classes {κ : Type} [Fintype κ] [DecidableEq κ] (c : V → κ) (N : κ → ℕ) (pos : ∀ j, 0 < N j) (small : ∀ v, N (c v) * m v ≤ 1) :
    Related F s t E f ((6 * d * d + 8) * η * ∑ v, (N (c v) : ℝ)⁻¹ + ∑ x with c (t x) ≠ c (s x), min (m (s x)) (m (t x))) := by
  obtain ⟨M, M0, dvd⟩ : ∃ M, 0 < M ∧ ∀ j, ∃ n, M = N j * n := ⟨∏ j, N j, prod_pos fun j _ => pos j, fun j => dvd_prod_of_mem N (mem_univ j)⟩
  choose n eM using dvd
  have n0 (j) : NeZero (n j) := ⟨right_ne_zero_of_mul (eM j ▸ M0.ne')⟩
  let s' (j) (x : {x // c (s x) = j ∧ c (t x) = j}) : {v // c v = j} := ⟨s x, x.2.1⟩
  let t' (j) (x : {x // c (s x) = j ∧ c (t x) = j}) : {v // c v = j} := ⟨t x, x.2.2⟩
  have : Nonempty (Σ i : (Σ j, Fin (n j)), {v // c v = i.1}) := ‹Nonempty V›.map fun v => ⟨⟨c v, 0⟩, v, rfl⟩
  have degree {u : X → V} (h : Degree u d) (u' : ∀ j, {x // c (s x) = j ∧ c (t x) = j} → {v // c v = j}) (e : ∀ j x, u' j x = u x) :
      Degree (fun x : Σ i : (Σ j, Fin (n j)), {x // c (s x) = i.1 ∧ c (t x) = i.1} =>
        (⟨x.1, u' x.1.1 x.2⟩ : Σ i : (Σ j, Fin (n j)), {v // c v = i.1})) d := by
    obtain ⟨k, inj⟩ := h
    refine ⟨(k ·.2), fun ⟨i, x⟩ ⟨i', y⟩ a b => ?_⟩
    obtain rfl : i = i' := congrArg Sigma.fst a
    exact congrArg _ (Subtype.ext (inj _ _ (by simpa only [e] using congrArg (·.2.1) a) b))
  obtain ⟨P, φ, h⟩ := hard o big (degree ds s' fun _ _ => rfl) (degree dt t' fun _ _ => rfl)
    (fun v => (copies (N v.1.1)).obj (E v.2)) (fun x => (copies (N x.1.1)).map (f x.2)) fun ⟨⟨j, _⟩, v, e⟩ a => by
      refine ((len_congr ((Pi.eval _ a).mapBiproduct fun _ : Fin (N j) => E v)).trans (len_biproduct _)).trans_le ?_
      exact (sum_le_sum fun _ _ => le v a).trans (by simpa [e] using small v)
  let e (j) (i : Fin (n j)) := err (copies (N j) ⋙ P.Φ ·) (s' j) (t' j) (E ·) (f ·) fun v => φ ⟨⟨j, i⟩, v⟩
  replace h := h.trans_eq' (c := ∑ j, ∑ i, e j i) (by unfold e err; simp only [sum_add_distrib, Fintype.sum_sigma]; rfl)
  obtain ⟨T, eT⟩ : ∃ T : ∀ n : ℕ, LenFunctor K P.D P.D n, ∀ n, (T n).toFunctor = copies n :=
    ⟨fun n => .ofRank (copies n) fun f => (rank_biproduct fun _ : Fin n => f).trans (by simp), fun _ => rfl⟩
  let Q := P.comp (T M) P.isOver (by simp) (mul_one _)
  have best (j) : ∃ ψ, err Q.Φ (s' j) (t' j) (E ·) (f ·) ψ ≤ ∑ i, e j i := by
    obtain ⟨i, l⟩ := Finite.exists_min (e j)
    obtain ⟨ψ, eq⟩ := err_iso (Φ := fun b => (copies (N j) ⋙ P.Φ b) ⋙ (T (n j)).toFunctor) (Ψ := Q.Φ) (s' j) (t' j) (E ·) (f ·)
      (fun b => by
        change _ ≅ P.Φ b ⋙ (T M).toFunctor; rw [eT, eT]
        exact Functor.isoWhiskerRight (copiesComm (N j) (P.Φ b)) (copies (n j)) ≪≫ Functor.isoWhiskerLeft (P.Φ b)
          (copiesMul (finProdFinEquiv.trans (finCongr ((mul_comm ..).trans (eM j).symm))))) fun v => (T (n j)).map (φ ⟨⟨j, i⟩, v⟩)
    exact ⟨ψ, (eq.trans (err_comp ..)).trans_le (by simpa using sum_le_sum (s := univ) fun i _ => l i)⟩
  have bound (b v) : len ((Q.Φ b).obj (E v)) ≤ M * m v := (len_obj (T M).toFunctor _).trans_le (by gcongr; exact P.len_le b (le v))
  clear_value Q e
  choose ψ good using best
  obtain ⟨χ, eq⟩ : ∃ χ : ∀ v, (Q.Φ true).obj (E v) ⟶ (Q.Φ false).obj (E v), ∀ j v, ψ j v = χ v :=
    ⟨fun v => ψ (c v) ⟨v, rfl⟩, by rintro _ ⟨v, rfl⟩; rfl⟩
  replace h := (sum_le_sum fun j _ => good j).trans h
  simp only [err, eq, sum_add_distrib] at h
  refine Q.related (by positivity) χ ?_
  rw [err, ← sum_filter_add_sum_filter_not univ fun x => c (t x) = c (s x), ← add_assoc, mul_add]
  refine add_le_add (le_of_eq_of_le (congrArg₂ _ (Fintype.sum_fiberwise c _).symm ?_) (h.trans_eq ?_)) ?_
  · rw [← sum_fiberwise _ fun x => c (s x)]
    exact sum_congr rfl fun j _ => sum_subtype _ (by clear * -; grind) _
  · rw [mul_left_comm (M : ℝ), ← Fintype.sum_fiberwise' c fun j => (N j : ℝ)⁻¹, mul_sum]; congr 1
    simp only [Fintype.card_sigma, Fintype.sum_sigma, Nat.cast_sum]
    exact sum_congr rfl fun j _ => (sum_const (Fintype.card {v // c v = j} : ℝ)).trans (by have := pos j; simp [eM j]; field_simp)
  · rw [mul_sum]; refine sum_le_sum fun x _ => ?_
    rw [mul_min_of_nonneg _ _ M.cast_nonneg]
    exact le_min ((rank_le_src _).trans (bound ..)) ((rank_le_tgt _).trans (bound ..))

theorem related_general (η0 : 0 ≤ η) (pos : ∀ v, 0 < m v) (sum : ∑ v, m v ≤ 1) {n : ℕ} (n0 : 0 < n) :
    Related F s t E f ((6 * d * d + 8) * η * 2 ^ (n + 1) + 4 * d / n) := by
  classical
  choose l lo hi using fun v => exists_nat_pow_near ((one_le_inv₀ (pos v)).2 ((single_le_sum (fun v _ => (pos v).le) (mem_univ v)).trans sum)) one_lt_two
  have hermite (a : ℕ) : ∑ u ∈ range n, (a + u) / n = a := by
    induction a with
    | zero => simp +contextual
    | succ a ih =>
      have := (sum_range_succ' (fun u => (a + u) / n) n).symm.trans (sum_range_succ ..)
      simp only [Nat.add_div_right _ n0, add_zero, add_assoc, add_comm 1] at this ⊢; omega
  have cut (v w) : ∑ u ∈ range n, (if (l w + u) / n ≠ (l v + u) / n then min (m v) (m w) else 0) ≤ 2 * (m v + m w) := by
    wlog h : l v ≤ l w generalizing v w
    · simpa only [ne_comm, min_comm, add_comm] using this w v (by omega)
    obtain ⟨j, e⟩ := Nat.exists_eq_add_of_le h
    refine (sum_le_sum (g := fun u => (((l w + u) / n : ℕ) - ((l v + u) / n : ℕ) : ℝ) * m w) fun u _ => ?_).trans ?_
    · split_ifs with q
      · exact (min_le_right ..).trans (le_mul_of_one_le_left (pos w).le (le_sub_iff_add_le'.2
          (mod_cast lt_of_le_of_ne' (Nat.div_le_div_right (by omega)) q)))
      · rw [not_not.1 q]; simp
    · have a := (le_inv_comm₀ (by positivity) (pos w)).1 (lo w)
      have b := (inv_le_comm₀ (pos v) (by positivity)).1 (hi v).le
      have : j * m w ≤ 2 * m v := by
        grw [a, ← b, show (j : ℝ) ≤ 2 ^ j from mod_cast j.lt_two_pow_self.le, e, pow_add, pow_succ]; field_simp; rfl
      rw [← sum_mul, sum_sub_distrib, ← Nat.cast_sum, ← Nat.cast_sum, hermite, hermite, e]; push_cast; linarith [pos w]
  obtain ⟨u, lt, few⟩ : ∃ u ∈ range n, ∑ x with (l (t x) + u) / n ≠ (l (s x) + u) / n, min (m (s x)) (m (t x)) ≤ 4 * d / n := by
    refine exists_le_of_sum_le (by simp; omega) ?_
    simp only [sum_filter]
    grw [sum_comm, sum_le_sum fun x _ => cut (s x) (t x), ← mul_sum, sum_add_distrib, ds.sum_le (pos · |>.le), dt.sum_le (pos · |>.le), sum]
    simp; field_simp; linarith
  have near (v) : (l v + u) / n * n - u ≤ l v ∧ l v ≤ (l v + u) / n * n - u + n := by
    have := Nat.div_mul_le_self (l v + u) n; have := Nat.lt_div_mul_add (a := l v + u) n0; omega
  refine (related_classes E f o hard big ds dt le (Set.rangeFactorization fun v => (l v + u) / n) (fun j => 2 ^ (j.1 * n - u)) (by simp) fun v => ?_).mono
    (add_le_add (mul_le_mul_of_nonneg_left ?_ (by positivity)) (by simpa using few))
  · refine (le_div_iff₀ (pos v)).1 (le_trans ?_ ((lo v).trans_eq (inv_eq_one_div _)))
    exact_mod_cast Nat.pow_le_pow_right two_pos (near v).1
  · refine (sum_le_sum (g := fun v => 2 ^ (n + 1) * m v) fun v _ => ?_).trans (by grw [← mul_sum, sum, mul_one])
    grw [← (inv_le_comm₀ (pos v) (by positivity)).1 (hi v).le]; push_cast; field_simp
    rw [← pow_add]; exact pow_le_pow_right₀ one_le_two (Nat.succ_le_succ (near v).2)

end RamanujanBound.Pigeon

namespace RamanujanBound.Pigeon
open CategoryTheory Finset

theorem related {p : ℕ} {F : Fld p} [Rescale F] {k : ℝ} (hard : EqualInput F k) (d : ℕ) (c : ℝ) {η : ℝ} (pos : 0 < η) : ∃ R : ℕ, 
    ∀ {K : Type} [Field K] {C : LenCat K}, C.Over F → ∀ {A V X : Type} [Fintype A] [Fintype V] [Fintype X], R ≤ Fintype.card A →
    ∀ {s t : X → V}, Degree s d → Degree t d → ∀ (E : V → A → C) (f : ∀ x, E (s x) ⟶ E (t x)) (m : V → ℝ),
    (∀ v a, len (E v a) ≤ m v) → ∑ v, m v ≤ c → Related F s t E f η := by
  have pos' : 0 < (|c| + 1)⁻¹ * η / 2 := by positivity
  obtain ⟨n, n0, few⟩ := ((Filter.eventually_gt_atTop 0).and ((tendsto_const_div_atTop_nhds_zero_nat (4 * d : ℝ)).eventually_le_const pos')).exists
  obtain ⟨R, big⟩ := exists_enough k ((d * d + 1) * 2 + 1) (η := (|c| + 1)⁻¹ * η / 2 / 2 ^ (n + 1) / (6 * d * d + 8)) (by positivity)
  refine ⟨R + 1, fun {K _ C} o A V X _ _ _ l s t ds dt E f m le sum => ?_⟩
  obtain ⟨a⟩ : Nonempty A := Fintype.card_pos_iff.1 (by omega)
  cases isEmpty_or_nonempty V
  · have := s.isEmpty
    obtain ⟨P, -⟩ := hard (A := A) (s := fun _ : X => ()) (t := fun _ => ()) o (big _ (by omega)) ⟨isEmptyElim, isEmptyElim⟩
      ⟨isEmptyElim, isEmptyElim⟩ (fun _ _ => open ZeroObject in 0) (fun _ => 0) (by simp)
    exact ⟨P, isEmptyElim, by simp [err, pos.le]⟩
  have m0 (v) := (len_nonneg _).trans (le v a)
  obtain ⟨D, o, ⟨T⟩⟩ := o.exists_scale (c := (|c| + 1)⁻¹) (by positivity)
  refine .of_map E f T (by positivity) ((related_general _ _ o hard (big _ (by omega)) ds dt (m := fun v => (|c| + 1)⁻¹ * (m v + (Fintype.card V : ℝ)⁻¹))
    (fun v a => ?_) (by positivity) (fun v => by have := m0 v; have pc : 0 < Fintype.card V := Fintype.card_pos; positivity) ?_ n0).mono ?_)
  · rw [len_obj T.toFunctor]; gcongr; exact le_add_of_le_of_nonneg (le v a) (by positivity)
  · rw [← mul_sum, inv_mul_le_one₀ (by positivity)]; simpa [sum_add_distrib] using sum.trans (le_abs_self c)
  · grw [few]; field_simp; norm_num

end RamanujanBound.Pigeon
namespace RamanujanBound
open CategoryTheory Pigeon
theorem from_perms {p : ℕ} (F : Fld p) [Rescale F] {k : ℝ} (hard : PermInput F k) {Ω : Type} [MeasurableSpace Ω] (𝒞 : Colours Ω) {Γ : Type*} [Group Γ] [MulAction Γ Ω]
    [𝒞.Invariant Γ] [𝒞.FiniteEntropy Γ] {V X : Type} [Fintype V] [Fintype X] (s t : X → V) (γ : X → Γ) (c : ℝ) {η : ℝ} (pos : 0 < η) :
    ∃ R : ℕ, ∀ {K : Type} [Field K] {C : LenCat K}, C.Over F → ∀ {A : Type} [Fintype A], R ≤ Fintype.card A →
    ∀ (E : V → A → Coloured 𝒞 C) (f : ∀ x a, (E (s x) a).obj ⟶ (E (t x) a).obj), (∀ v a B, rank ((E v a).e B) ≤ c * 𝒞.mass B) →
    (∀ x a, (E (s x) a).IsMap (γ x) (E (t x) a) (f x a)) →
    ∃ (D : LenCat K) (M N : Mean A C D) (φ : _), D.Over F ∧ M.Disjoint N ∧ M.error N s t (fun v a => (E v a).obj) f φ ≤ η ∧
      ∀ v B, (M.map fun a => (E v a).e B) ≫ φ v = φ v ≫ N.map fun a => (E v a).e B := by
  exact pigeonhole F (related (equal_of_perm hard)) 𝒞 s t γ c pos
end RamanujanBound
#print axioms RamanujanBound.Pigeon.related_general
#print axioms RamanujanBound.Pigeon.related_classes
#print axioms RamanujanBound.Pigeon.related
#print axioms RamanujanBound.from_perms

#print axioms RamanujanBound.Pigeon.isoError_corner
#print axioms RamanujanBound.Pigeon.equal_of_perm
