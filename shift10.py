from pathlib import Path
from hashlib import sha256
import re
root=Path('../gln/GaussianModel/Ramanujan')
def part(stem,a,b):
    s=(root/(stem+'.lean')).read_text().splitlines(True)
    b=b or len(s)
    t=''.join(s[a-1:b])
    print(stem,a,b,sha256(t.encode()).hexdigest())
    return t
src="""import Mathlib.Analysis.Complex.Exponential
import Mathlib.Topology.Order.IntermediateValue
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.LinearCombination
-- From GLN 9924a353b78b, Apache-2.0. Extract a theorem and two local claims.
namespace Shift
open Finset
"""
src+=part('Pigeonhole/SlotInequality',10,20)
src+="""
theorem split {V : Type} (m : V → ℝ) (pos : ∀ v, 0 < m v) (l : V → ℕ)
    (lo : ∀ v, (2 : ℝ) ^ l v ≤ (m v)⁻¹) (hi : ∀ v, (m v)⁻¹ < 2 ^ (l v + 1)) (n : ℕ) (n0 : 0 < n) :
    ∀ v w, ∑ u ∈ range n, (if (l w + u) / n ≠ (l v + u) / n then min (m v) (m w) else 0) ≤ 2 * (m v + m w) := by
"""
src+=part('Pigeonhole/GeneralRanks',123,142)
src+="""  exact cut

theorem global_cut {V X : Type} [Fintype X] (m : V → ℝ) (pos : ∀ v, 0 < m v) (l : V → ℕ)
    (lo : ∀ v, (2 : ℝ) ^ l v ≤ (m v)⁻¹) (hi : ∀ v, (m v)⁻¹ < 2 ^ (l v + 1)) (n : ℕ) (n0 : 0 < n)
    (s t : X → V) (d : ℝ) (left : ∑ x, m (s x) ≤ d) (right : ∑ x, m (t x) ≤ d) :
    ∃ u ∈ range n, ∑ x with (l (t x) + u) / n ≠ (l (s x) + u) / n, min (m (s x)) (m (t x)) ≤ 4*d/n := by
  refine exists_le_of_sum_le (by simp; omega) ?_
  simp only [sum_filter]
  rw [sum_comm]
  refine (sum_le_sum fun x _ => split m pos l lo hi n n0 (s x) (t x)).trans ?_
  rw [← mul_sum, sum_add_distrib, sum_const, card_range, nsmul_eq_mul,
    mul_div_cancel₀ _ (by positivity)]
  linarith
#print axioms exists_shares
#print axioms split
#print axioms global_cut
end Shift
"""
Path('home/tenth/Shift.lean').write_text(src)
print('generated',sha256(src.encode()).hexdigest())
