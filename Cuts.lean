import Mathlib.Analysis.Complex.Exponential
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.FieldSimp
namespace Cuts
open Finset
-- Split the middle cone into the two quadrants. Projection at θ-π
-- is minus the one at θ. Rank comparison on the lower part is enough.
theorem majorize {m l h left mid₁ mid₂ right proj r s : ℝ}
    (split : m=l+h) (q₁ : l ≤ left+mid₁) (q₂ : h ≤ mid₂+right)
    (add : proj=right-left) (first : left ≤ r) (second : mid₁+mid₂ ≤ s) :
    m ≤ proj + (s+2*r) := by linarith

theorem correction {pA pB pD endA endB endD : ℝ}
    (ac : pA=endA) (bc : pB=endB) (dc : pD= -endD)
    (tri : endB=endA+endD) : pB-pA+pD = 0 := by linarith

-- No pointwise cone bound on a slice is assumed.
theorem telescope (N : ℕ) (d M c : ℕ → ℝ) (w m : ℝ)
    (pd : ∀ k, 0 ≤ d k) (pm : 0 ≤ M 0) (cap : M N ≤ m)
    (one : ∀ k < N, c k ≤ d k + d (k+1) + (M (k+1) - M k))
    (cost : ∑ k ∈ range (N+1), d k ≤ 6/w*m) :
    ∑ k ∈ range N, c k ≤ (1+12/w)*m := by
  refine (sum_le_sum fun k hk => one k (mem_range.mp hk)).trans ?_
  rw [sum_add_distrib,sum_add_distrib,sum_range_sub,show 12/w=2*(6/w) by ring]
  linarith [sum_range_succ d N,sum_range_succ' d N,pd 0,pd N]

theorem both {f g low high defect m : ℝ}
    (x : f=low+defect) (y : g≤defect+high) (a : low≤m)
    (b : high≤m) (c : defect≤6/(1/2)*m) :
    f≤13*m ∧ g≤13*m := by constructor <;> linarith

theorem continuity {C η K U lines M : ℝ}
    (p : 0 ≤ C) (h : M ≤ C*K) (e : K ≤ C*U) (n : U ≤ C*lines)
    (a : lines ≤ 4*(4*(C*(C*η)))) :
    M ≤ 16*C^5*η := by
  calc
   _ ≤ C*(C*(C*(4*(4*(C*(C*η)))))) := by grw [h,e,n,a]
   _ = _ := by ring

-- The original numerical window uses the weak inequalities at both cut endpoints.
theorem window {π ε : ℝ} (hp : π ≤ 22/7) (he : ε ≤ 1/2) :
    3/4 + ε/8 + π/3 ≤ 3 - ε/8 - π/3 := by linarith

#print axioms majorize
#print axioms correction
#print axioms telescope
#print axioms both
#print axioms continuity
#print axioms window
end Cuts
