from pathlib import Path
import hashlib
root=Path('../gln/GaussianModel/Ramanujan/HodgeSign')
def block(stem,i,j=None):
    lines=(root/(stem+'.lean')).read_text().splitlines(True)
    j=j or len(lines)
    val=''.join(lines[i-1:j])
    print(stem,i,j,hashlib.sha256(val.encode()).hexdigest())
    return val

body="""import LoopCheck
import Mathlib.Tactic.Module
import Mathlib.Tactic.Rify
-- Apache 2.0 excerpts, constantterm/gln 9924a353b78b.
namespace OperatorCheck
open Function Topology Filter
"""
body+=block('PrimitiveEigenvector',9,41)
body+="variable {ι : Type} [Fintype ι]\n"
body+=block('StringOfEigenvector',135,139)
body+="""
theorem rational_params {q : ℚ} (h : 2 ≤ q) :
    ∃ a : ℕ, (q / 2 - 1).den * q = 2 * (a + (q / 2 - 1).den) := by
"""
body+=block('StringNumbers',68,71)
body+="  exact ⟨a,this⟩\n"
body+="""
section
variable {k : Type} (IsNumber : Type → ℝ → Prop)
  (plus : ∀ {r s}, IsNumber k r → IsNumber k s → IsNumber k (r+s))
  (excluded : ∀ {q : ℚ}, 2 ≤ q → ¬ IsNumber k q)
include plus excluded in
"""
body+=block('StringNumbers',74,82).replace('IsNumber.nonpos','nonpos').replace('ih.add h','plus ih h').replace('not_isNumber (k := k)','excluded')
body+="""
end
-- Independent verification of the parity change and rational multiplicity normalization.
theorem normalize (a j : ℕ) (D R n μ l ν N : ℂ)
    (hd : D ≠ 0) (hr : R ≠ 0) (hn : n ≠ 0) (hv : ν ≠ 0) (hN : N = D*ν)
    (hl : l*(μ - (-1)^j*((a+1)*R^a/(D*n^a))) = μ) :
    let t := (-1)^a * (n^a * μ) * D / ((a+1)*R^a)
    l * (t - (-1)^(j+a)) = t ∧ (t*ν)*((a+1)*R^a/N) = (-1)^a*n^a*μ := by
  have ha : (a+1:ℂ) ≠ 0 := by norm_cast
  dsimp
  constructor
  · rw [pow_add]
    field_simp at hl ⊢
    linear_combination hl
  · rw [hN]
    field_simp

#print axioms map_pow_apply
#print axioms map_quotient
#print axioms quotient_zero
#print axioms quotient_spec
#print axioms exists_denominator
#print axioms rational_params
#print axioms nonpos
#print axioms normalize
end OperatorCheck
"""
Path('home/eighth/OperatorCheck.lean').write_text(body)
print("generated",hashlib.sha256(body.encode()).hexdigest())
