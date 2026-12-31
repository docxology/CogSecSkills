import GammaCheck
import Member
import Normalization
noncomputable section
open MainClauses.ArithmeticGeometry MainClauses.IntegralRep
open MainClauses.IntegralRep.GammaFactorDivisors
open Filter Topology
namespace Guards

-- Independent of the Selberg membership proof. Only the completion relation
-- on the positive half-plane and the zero-line hypothesis are used here.
theorem withoutExtraZero {μ : Multiset ℂ} {T : Multiset ℝ} {C : ℝ} {η : ℂ}
    {Λ f : ℂ → ℂ} (D : Growth.Data μ T C η Λ f)
    (hz : ∀ s, Λ s = 0 → s.re = 1/2) : f 1 ≠ 0 := by
  intro h
  have e := D.eq 1 (by simp)
  rw [h,zero_mul,zero_mul,zero_mul] at e
  have l := hz 1 e
  norm_num at l

-- Two presentations having identical meromorphic orders everywhere.
def canceled (p : Nat.Primes) : FiniteProduct := ⟨{(p,1)}, {(p,1)}⟩
def emptyR : FiniteProduct := ⟨0,0⟩
theorem value (p : Nat.Primes) : (canceled p).eval 0 = 0 ∧ emptyR.eval 0 = 1 := by
  simp [FiniteProduct.eval,canceled,emptyR]

theorem orders (p : Nat.Primes) (s : ℂ) :
    meromorphicOrderAt (canceled p).eval s = meromorphicOrderAt emptyR.eval s := by
  have a := (hasOrder_total 0 (canceled p) s).2
  have b := (hasOrder_total 0 emptyR s).2
  simp [canceled,emptyR] at a b ⊢
  exact a.trans b.symm

theorem agree (p : Nat.Primes) :
    (∀ᶠ z in codiscrete ℂ, (canceled p).eval z = emptyR.eval z) ∧
    (canceled p).eval ≠ emptyR.eval := by
  constructor
  · exact (divisors 0 0 (canceled p) emptyR (fun s => by simpa using orders p s)).2
  · intro h
    have e := congrFun h 0
    rw [(value p).1,(value p).2] at e
    exact zero_ne_one e

theorem right (p : Nat.Primes) (s : ℂ) (h : 0 < s.re) :
    (canceled p).eval s = 1 := by
  have a : (1:ℂ) - (p:ℂ) ^ (-s) ≠ 0 := by
    intro e
    have u := congrArg norm (sub_eq_zero.mp e)
    rw [norm_one, Complex.norm_natCast_cpow_of_pos p.2.pos,Complex.neg_re] at u
    have v := Real.rpow_lt_rpow_of_exponent_lt (Nat.one_lt_cast.mpr p.2.one_lt : (1:ℝ) < p)
      (neg_lt_zero.mpr h)
    rw [Real.rpow_zero] at v
    exact v.ne u.symm
  simp [FiniteProduct.eval,canceled,a]

-- Exactly at the excluded boundary one complex pair and two real factors agree.
def twoReal : CompletionData := ⟨1,1,0,1,1,emptyR⟩
def onePair (k : ℕ) : CompletionData := ⟨0,0,{k},1,1,emptyR⟩

theorem shiftCollision (k : ℕ) :
    twoReal.a ≠ (onePair k).a ∧ twoReal.shifts (2*k) = (onePair k).shifts (2*k) := by
  simp [twoReal,onePair,CompletionData.shifts]

theorem gammaCollision (k : ℕ) (s : ℂ) :
    twoReal.gamma (2*k) s = (onePair k).gamma (2*k) s := by
  rw [GammaShifts.gamma_eq,GammaShifts.gamma_eq,(shiftCollision k).2]

#print axioms shiftCollision
#print axioms gammaCollision

#print axioms withoutExtraZero
#print axioms value
#print axioms orders
#print axioms agree
#print axioms right
end Guards
