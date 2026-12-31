import Mathlib.Order.Filter.Basic
import Mathlib.Algebra.Order.Field.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

open Filter
namespace HeightAudit
variable {I F : Type} [Field F] [LinearOrder F] [IsStrictOrderedRing F]
variable {L : Filter I} {f g u v : I → F} {a b : F}

def Lower (L : Filter I) (f : I → F) (a : F) :=
  ∀ ε : F, 0 < ε → ∀ᶠ i in L, a - ε ≤ f i
def Upper (L : Filter I) (f : I → F) (a : F) :=
  ∀ ε : F, 0 < ε → ∀ᶠ i in L, f i ≤ a + ε

-- f,g are the two initial heights. u,v are the join and meet.
-- Asymptotically small defects in submodularity are allowed.
theorem pair (fu : Upper L f a) (gu : Upper L g b)
    (low : Lower L v b) (sub : Upper L (fun i => u i + v i - f i - g i) 0) :
    Upper L u a := by
  intro e he
  have p : 0 < e/4 := by linarith
  refine (((fu _ p).and (gu _ p)).and ((low _ p).and (sub _ p))).mono ?_
  rintro i ⟨⟨h,j⟩,k,m⟩
  dsimp at m
  linarith

-- D and H are competitor distance and normalized height.
variable {X : I → Type} (D H : ∀ i, X i → F)
def Stable (L : Filter I) (f : I → F) :=
  ∀ ε : F, 0 < ε → ∃ A : F, 0 ≤ A ∧ ∀ᶠ i in L, ∀ x : X i, f i ≤ H i x + A * D i x + ε

theorem stableUpper (st : Stable D H L f)
    (recover : ∀ δ : F, 0 < δ → ∀ᶠ i in L, ∃ x : X i, D i x ≤ δ ∧ H i x ≤ a + δ) :
    Upper L f a := by
  intro e he
  obtain ⟨A,p,h⟩ := st (e/2) (by linarith)
  have q : 0 < A+1 := by linarith
  let d := (e/2)/(A+1)
  have pd : 0 < d := div_pos (by linarith) q
  have eq : d*(A+1) = e/2 := div_mul_cancel₀ _ q.ne'
  refine (h.and (recover d pd)).mono ?_
  rintro i ⟨hi,x,l,r⟩
  linarith [hi x,mul_le_mul_of_nonneg_left l p]

theorem upperStable (ha : 0 ≤ a) (up : Upper L f a)
    (nn : ∀ i (x : X i), 0 ≤ D i x ∧ 0 ≤ H i x)
    (localLow : ∀ ε : F, 0 < ε → ∃ δ : F, 0 < δ ∧
        ∀ᶠ i in L, ∀ x : X i, D i x ≤ δ → a - ε ≤ H i x) :
    Stable D H L f := by
  intro e he
  have p : 0 < e/2 := by linarith
  obtain ⟨d,pd,h⟩ := localLow _ p
  have q := div_nonneg ha pd.le
  refine ⟨a/d,q,((up _ p).and h).mono ?_⟩
  rintro i ⟨b,k⟩ x
  rcases le_total (D i x) d with l|l
  · linarith [k x l,mul_nonneg q (nn i x).1]
  · have z := mul_le_mul_of_nonneg_left l q
    rw [div_mul_cancel₀ _ pd.ne'] at z
    linarith [(nn i x).2]

-- Counterexample to inferring height convergence from approximate
-- realizability alone. Domain points have distance d and heights 0,1.
theorem steep (A : F) (p : 0 ≤ A) :
    ∃ d : F, 0 < d ∧ A*d + 1/2 < 1 := by
  have q : 0 < 2*(A+1) := by linarith
  let d := 1/(2*(A+1))
  have pd : 0 < d := div_pos one_pos q
  have h : d*(2*(A+1)) = 1 := div_mul_cancel₀ _ q.ne'
  exact ⟨d,pd,by linarith⟩

#print axioms pair
#print axioms stableUpper
#print axioms upperStable
#print axioms steep
end HeightAudit
