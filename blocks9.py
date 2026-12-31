from pathlib import Path
from hashlib import sha256
def lines(f,i,j):
    src=Path('../gln/GaussianModel/Ramanujan')/(f+'.lean')
    b=b''.join(src.read_bytes().splitlines(keepends=True)[i-1:j])
    print(f,i,j,sha256(b).hexdigest())
    return b.decode()
text="""import Mathlib.Algebra.MonoidAlgebra.Basic
import Mathlib.RingTheory.Ideal.Quotient.Defs
import Mathlib.GroupTheory.GroupAction.Defs
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Polynomial.Eval.Defs
import Mathlib.Analysis.Complex.Exponential
import Mathlib.Tactic.LinearCombination
-- Apache 2.0, constantterm/gln 9924a353b78b. Minimal imports and local namespace.
namespace Blocks
open Finset
"""
text+=lines('Descent/FibreMultiple',9,44)
text+="""open Polynomial
variable {K : Type} [Field K]
"""
text+=lines('Averaging/RoofCube',92,93)
text+="""
#print axioms prod_blocks
#print axioms sum_blocks
#print axioms eval_prod_eq_zero
end Blocks
"""
Path('home/ninth/Blocks.lean').write_text(text)
print('generated',sha256(text.encode()).hexdigest())
