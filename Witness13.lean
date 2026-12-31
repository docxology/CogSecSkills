import GaussianModel.Foundations.Ultralimits.SubquotientRank
import GaussianModel.Ramanujan.HardFields.Witness.RankComplexityCost
import GaussianModel.Ramanujan.HardFields.FarMatrices.Defs
import GaussianModel.Ramanujan.HardFields.Witness.MeasuredModule

noncomputable section

namespace RamanujanBound

open GaussianFoundations Lin.Sub

class HasChar (L : Lin) (p : ℕ) : Prop where
  nsmul_eq_zero (x : L.M) : p • x = 0

def nsmulMat (ι : Type) (p : ℕ) : Mat ι ι := .of fun x i => p • x i

@[simp] theorem nsmulMat_app {ι M : Type} [AddCommGroup M] (p : ℕ) (x : ι → M) : (nsmulMat ι p).app x = p • x := Mat.of_app ..

variable {L L' : Lin} {p : ℕ}

theorem hasChar_iff : HasChar L p ↔ (ker (nsmulMat Unit p) : L.Sub Unit) = ⊤ := by
  refine ⟨fun h => by ext x; simp [funext_iff, h.nsmul_eq_zero], fun h => ⟨fun x => ?_⟩⟩
  have : (fun _ => x) ∈ (ker (nsmulMat Unit p) : L.Sub Unit) := h ▸ mem_top
  simpa [funext_iff] using this

namespace HasChar

theorem of_hom [HasChar L p] (φ : Hom L L') : HasChar L' p :=
  hasChar_iff.2 (by simpa using congrArg (φ ·) (hasChar_iff.1 ‹_›))

end HasChar
end RamanujanBound
end
namespace RamanujanBound.HardFields

open GaussianFoundations

variable {ι : Type} [Fintype ι]

def HasWitness (p : ℕ) (ε : ℝ) (𝓛 : Finset (Matrix ι ι ℤ)) : Prop :=
  ∃ (L : Lin) (_ : Ranked L) (_ : HasChar L p) (S S' : L.Sub ι), (∀ w ∈ 𝓛, ∀ x ∈ S, (fun i => ∑ j, w i j • x j) ∈ S') ∧
    ε * Fintype.card ι ^ 2 ≤ exc (S.right ι) (S'.left ι)

end RamanujanBound.HardFields

set_option maxSynthPendingDepth 3

noncomputable section

namespace RamanujanBound.HardFields

open GaussianFoundations Lin.Sub Kronecker

namespace Witness

variable {ι : Type} [Fintype ι] {p : ℕ} {ε : ℝ} {𝓛 : Finset (Matrix ι ι ℤ)}

instance hasChar_subquot {L : Lin} [HasChar L p] {α : Type} [Finite α] (Q : Subquot L α) : HasChar Q.lin p where
  nsmul_eq_zero x := by
    obtain ⟨t, e⟩ := Q.cls_surjective fun _ : Unit => x
    have : p • t = 0 := Q.flat_injective (by rw [map_nsmul, map_zero]; exact funext fun _ => HasChar.nsmul_eq_zero _)
    have := congrArg Q.cls this
    rw [map_nsmul, map_zero, e] at this; exact congrFun this ()

def letter (w : Matrix ι ι ℤ) : Mat ι ι := .of fun x i => ∑ j, w i j • x j

def partialTraceMat : Mat (ι × ι × ι) ι := .of fun x k => ∑ i, x (i, i, k)

def evalBoth : Mat (ι × ι × ι × ι) Unit := .of fun x _ => ∑ k, ∑ i, x (k, i, k, i)

theorem hasWitness_of {L : Lin} [Ranked L] [HasChar L p] {W : L.Sub (ι × ι)} {S : L.Sub (ι × ι × ι)} {U : L.Sub Unit}
    (hS : S ≤ W.right ι) (h : ∀ w ∈ 𝓛, (S.map (Subquot.mat _ (letter w))).map partialTraceMat ≤ ⊥) (hU : U ≤ (S.right ι).map evalBoth)
    (pos : 0 < rk U) (le : ε * Fintype.card ι ^ 2 * rk W ≤ rk U) : HasWitness p ε 𝓛 := by
  have hW : 0 < rk W := by
    have := (rk_strictMono.monotone hU).trans (rk_map_le ..)
    have h' := rk_strictMono.monotone hS
    rw [rk_right] at this h'
    exact pos_of_mul_pos_right ((pos_of_mul_pos_right (pos.trans_le this) (Nat.cast_nonneg _)).trans_le h') (Nat.cast_nonneg _)
  let Q : Subquot L (ι × ι) := ⟨⊥, W, bot_lt_iff_ne_bot.2 fun e => by simp [e] at hW⟩
  have b : Q.bot.right ι = ⊥ := by ext; simp [Q, funext_iff]
  refine ⟨Q.lin, inferInstance, inferInstance, Q.induce S, Q.induce (ker partialTraceMat), fun w hw x hx => ?_, ?_⟩
  · simpa [letter] using Q.induce_le_comap (map_le_iff.1 (map_le_iff.1 (h w hw))) hx
  refine le_of_mul_le_mul_right (le.trans ?_) hW
  rw [mul_comm, show rk W = Q.size by simp [Subquot.size, Q], ← Q.excess_subquotient_lift, ← excess_bot₂]
  refine (excess_mono₃ (hU.trans ?_) ?_).trans (excess_map_le₃ (.of fun x (_ : Unit) => ∑ k, ∑ i, x ((k, i), k, i)) ..)
  · rintro _ ⟨x, hx, rfl⟩
    replace hx := mem_right.1 hx
    let t (a : ι × ι) : Q.top := ⟨fun c => x (a.1, a.2, c), mem_right.1 (hS (hx a.1)) a.2⟩
    refine mem_map.2 ⟨Q.flat t, (Q.flat_mem_lift _).2 (mem_right.2 fun k => Q.mem_induce.2 ⟨fun i => t (k, i), hx k, rfl⟩), ?_⟩
    simp only [evalBoth, Mat.of_app]; rfl
  · refine map_le_iff.2 fun x hx => ?_
    obtain ⟨t, ht, rfl⟩ := (Q.mem_lift _).1 hx
    have z i : ∑ k, Q.flat t ((k, i), k, i) = 0 := by
      have := (Q.cls_mem_induce (t := fun k => t (k, i))).1 (mem_left.1 ht i)
      rw [b, sup_bot_eq, mem_comap, mem_bot, partialTraceMat, Mat.of_app] at this
      exact congrFun this i
    rw [mem_comap, mem_bot, Mat.of_app, Finset.sum_comm]; simp [z, funext_iff]

variable [DecidableEq ι] (K : Type) [Field K]

variable (𝓛) in
def words : Submodule K (Matrix (ι × ι) (ι × ι) K) where
  carrier := .range fun α : Matrix ι ι ℤ → Matrix ι ι K => ∑ w ∈ 𝓛, w.map (Int.cast : ℤ → K) ⊗ₖ α w
  zero_mem' := ⟨0, by simp⟩
  add_mem' := by rintro _ _ ⟨α, rfl⟩ ⟨β, rfl⟩; exact ⟨α + β, by simp [Matrix.kronecker_add, Finset.sum_add_distrib]⟩
  smul_mem' := by rintro c _ ⟨α, rfl⟩; exact ⟨c • α, by simp [Matrix.kronecker_smul, Finset.smul_sum]⟩

variable (ι) in
def swap : Matrix Unit Unit (Matrix (ι × ι) (ι × ι) K) := .of fun _ _ => ∑ k, ∑ i, .single (k, i) (i, k) 1

variable {K}

theorem le_of_near (h : IsFar K ε 𝓛) (n k : ℕ) (hn : 0 < n)
    (z : (Matrix.blockDiagonal fun _ : Fin n => swap ι K) ∈ zariskiClosure₂ K (near (words 𝓛 K) k)) : ε * Fintype.card ι ^ 2 * n ≤ k := by
  by_contra! lt
  have : Nonempty (Fin n) := ⟨⟨0, hn⟩⟩
  obtain ⟨f, ne, hf⟩ := h (Fin n)
  let e (a : ι × ι × Fin n) : (Unit × Fin n) × ι × ι := (((), a.2.2), a.1, a.2.1)
  let l (a : (ι × ι × Fin n) × ι × ι × Fin n) : Matrix (Unit × Fin n) (Unit × Fin n) (Matrix (ι × ι) (ι × ι) K) →ₗ[K] K :=
    ⟨⟨fun X => Matrix.comp _ _ _ _ _ X (e a.1) (e a.2), fun _ _ => rfl⟩, fun _ _ => rfl⟩
  refine ne (.trans (congrArg (f.eval ·) (funext ?_)) (z _ (eval_mem_poly l f) ?_))
  · rintro ⟨⟨a, b, c⟩, a', b', c'⟩
    simp [l, e, exchange, swap, Matrix.blockDiagonal_apply, ite_and]
    by_cases c = c' <;> simp [*, Matrix.sum_apply, Matrix.single_apply, ite_and]
    grind
  rintro X ⟨E, r, m⟩
  choose α hα using m
  refine .trans (congrArg (f.eval ·) (funext fun a => ?_))
    (hf (fun w => .of fun a b => α ((), a.2) ((), b.2) w a.1 b.1) ((Matrix.comp _ _ _ _ _ E).submatrix e e) ?_)
  · have := congr($(hα ((), a.1.2.2) ((), a.2.2.2)) (a.1.1, a.1.2.1) (a.2.1, a.2.2.1))
    simp [Matrix.sum_apply] at this
    simp [l, e, Matrix.sum_apply, this]
  · refine (Nat.cast_le.2 ((Matrix.rank_submatrix_le ..).trans r)).trans (lt.le.trans_eq ?_)
    simp; ring

end Witness

open Witness Cube.Space

theorem IsFar.hasWitness {K ι : Type} [Field K] [Infinite K] (p : ℕ) [CharP K p] [Fintype ι] [DecidableEq ι] [Nonempty ι]
    {ε : ℝ} (hε : 0 < ε) {𝓛 : Finset (Matrix ι ι ℤ)} (h : IsFar K ε 𝓛) : HasWitness p ε 𝓛 := by
  obtain ⟨r, hr, big, small⟩ := exists_rankFun (words 𝓛 K) (swap ι K) (le_of_near h)
  have δ : 0 < ε * Fintype.card ι ^ 2 := by positivity
  obtain ⟨L, _, φ, c, hc, e⟩ := hr.exists_space (δ.trans_le big)
  have : HasChar (generic (Alg K (ι × ι))) p := ⟨fun x => by
    rw [← Nat.cast_smul_eq_nsmul (Alg K (ι × ι)), show (p : Alg K (ι × ι)) = 0 by ext1 <;> simp, zero_smul]⟩
  have : HasChar L p := .of_hom φ
  let T : Matrix (ι × ι) (ι × ι) (Matrix (ι × ι) (ι × ι) K) := .of fun a b => .single a b 1
  let S : Matrix (ι × ι × ι) ι (Matrix (ι × ι) (ι × ι) K) := .of fun a l => T a.2 (a.1, l)
  refine hasWitness_of (W := φ (image (tau T))) (S := φ (image (tau S))) (U := φ (image (tau (swap ι K)))) ?_ (fun w hw => ?_) ?_
    ((div_pos (δ.trans_le big) hc).trans_eq (e (tau (swap ι K))).symm) ?_
  · suffices image (tau S) ≤ (image (tau T)).right ι by simpa using φ.mono this
    intro y hy
    obtain ⟨v, rfl⟩ := mem_image.1 hy
    refine mem_right.2 fun i => mem_image.2 ⟨fun b => if b.1 = i then v b.2 else 0, funext fun a => ?_⟩
    simp [act_apply, tau, S, Fintype.sum_prod_type]
  · let X : Matrix ι ι (Matrix (ι × ι) (ι × ι) K) := .of fun k l => ∑ i, ∑ j, w i j • T (i, k) (j, l)
    have z : r (tau X) ≤ (0 : ℕ) := small <| near_of_mem fun k l => ⟨Pi.single w (.single k l 1), by
      dsimp only
      rw [Finset.sum_eq_single_of_mem w hw (by simp +contextual)]
      ext ⟨a, b⟩ ⟨a', b'⟩
      simp [X, T, Matrix.sum_apply, Matrix.single_apply, ite_and]⟩
    have z : φ (image (tau X)) ≤ ⊥ := excess_eq_zero₂.1 <| (exc_nonneg ..).antisymm' <| by
      rw [excess_bot₂, e]; exact div_nonpos_of_nonpos_of_nonneg (mod_cast z) hc.le
    suffices ((image (tau S)).map (Subquot.mat _ (letter w))).map partialTraceMat ≤ image (tau X) from le_trans (by simpa using φ.mono this) z
    refine map_le_iff.2 <| map_le_iff.2 fun y hy => ?_
    obtain ⟨v, rfl⟩ := mem_image.1 hy
    refine mem_image.2 ⟨v, funext fun k => ?_⟩
    simp only [partialTraceMat, letter, Mat.of_app, Subquot.mat_app, act_apply, tau, X, S, Matrix.map_apply, Matrix.of_apply, TrivSqZeroExt.inr_sum,
      TrivSqZeroExt.inr_smul, Finset.sum_smul, Finset.smul_sum, smul_assoc]
    exact Finset.sum_comm.trans (Finset.sum_congr rfl fun _ _ => Finset.sum_comm)
  · suffices image (tau (swap ι K)) ≤ ((image (tau S)).right ι).map evalBoth by simpa using φ.mono this
    intro y hy
    obtain ⟨v, rfl⟩ := mem_image.1 hy
    refine mem_map.2 ⟨fun a => act (tau S) (Pi.single a.1 (v ())) a.2, mem_right.2 fun k => mem_image.2 ⟨Pi.single k (v ()), rfl⟩, funext fun _ => ?_⟩
    simp [evalBoth, act_apply, tau, swap, S, T, Pi.single_apply, TrivSqZeroExt.inr_sum, Finset.sum_smul]
  · have : r (tau T) ≤ (1 : ℕ) := small <| near_of_rank <| by
      let u (a : (ι × ι) × ι × ι) : K := if a.1 = a.2 then 1 else 0
      refine le_of_eq_of_le (congrArg Matrix.rank ?_) (Matrix.rank_vecMulVec_le u u)
      ext a b
      simp only [T, u, Matrix.comp_apply, Matrix.of_apply, Matrix.single_apply, Matrix.vecMulVec_apply, ite_zero_mul_ite_zero, mul_one]
    rw [e, e, ← mul_div_assoc]
    gcongr
    exact (mul_le_of_le_one_right δ.le (mod_cast this)).trans big

end RamanujanBound.HardFields

open RamanujanBound.HardFields
#print axioms Witness.exists_additive_le
#print axioms Witness.exists_rankFun
#print axioms Witness.IsRankFun.exists_space
#print axioms Witness.hasWitness_of
#print axioms Witness.le_of_near
#print axioms IsFar.hasWitness
