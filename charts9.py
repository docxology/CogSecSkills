from pathlib import Path
from hashlib import sha256
def lines(f,i,j):
    src=Path('../gln/GaussianModel/Ramanujan')/(f+'.lean')
    b=b''.join(src.read_bytes().splitlines(keepends=True)[i-1:j])
    print(f,i,j,sha256(b).hexdigest())
    return b.decode()
text="""import Mathlib.Algebra.Polynomial.Taylor
import Mathlib.Algebra.Polynomial.Reverse
import Mathlib.Algebra.Polynomial.BigOperators
import Mathlib.Algebra.Polynomial.Degree.SmallDegree
import Mathlib.Analysis.Complex.Exponential
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.LinearCombination
-- Original proofs from constantterm/gln under Apache 2.0.
-- Local imports and namespace. The common shift and recovery proofs are independent.
noncomputable section
namespace Charts
open Polynomial Finset Function
"""
text+=lines("Averaging/DescentVariety/BinaryFormSplittingFactor",9,31)
text+="""
theorem recover (a b c t : A) (e : (a+b*c)*t = -b) :
    (a+b*c)*(1+c*t) = a ∧ -(a+b*c)*t = b := by
  constructor
  · linear_combination c*e
  · linear_combination -e

theorem shift {k : Type} [Field k] [Infinite k] [Fintype ι]
    (a b : ι → k) (h : ∀ i, a i ≠ 0 ∨ b i ≠ 0) :
    ∃ c : k, ∀ i, a i + b i * c ≠ 0 := by
  obtain ⟨c,out⟩ := (Set.finite_range fun i => -a i/b i).exists_notMem
  refine ⟨c,fun i e => ?_⟩
  by_cases z : b i = 0
  · exact ((h i).resolve_right (not_not.mpr z)) (by simpa [z] using e)
  · exact out ⟨i, (div_eq_iff z).mpr (by linear_combination -e)⟩

#print axioms map_lin
#print axioms natDegree_twistedLinearizations
#print axioms coeff_lin_zero
#print axioms coeff_lin_succ
#print axioms reflect_twistedLinearizations
#print axioms recover
#print axioms shift
end Charts
"""
Path('home/ninth/Charts.lean').write_text(text)
print('generated',sha256(text.encode()).hexdigest())
