"""Rebuild GLN loop argument under one explicit finite-dimensional input."""
from pathlib import Path
import hashlib
root=Path('../gln/GaussianModel/Ramanujan/HodgeSign')
def block(stem,i,j=None):
    lines=(root/(stem+'.lean')).read_text().splitlines(True)
    j=j or len(lines)
    val=''.join(lines[i-1:j])
    print(stem,i,j,hashlib.sha256(val.encode()).hexdigest())
    return val
pre="""import Mathlib.Analysis.Complex.Exponential
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.FieldSimp
import Mathlib.Algebra.Ring.Periodic
import Mathlib.Algebra.BigOperators.Finprod
import Mathlib.GroupTheory.OrderOfElement
-- Apache 2.0 excerpts, constantterm/gln 9924a353b78b.
-- Modified imports and explicit eigenpair premise. No axiom declarations.
"""
extra="""
def FiniteInput : Prop := ∀ (k : ℕ) (W D : ℤ → ℝ), 0 < k →
    Periodic W (k:ℤ) → Periodic D (k:ℤ) →
    ∃ (μ : ℂ) (v : ℤ → ℂ), v ≠ 0 ∧ Bloch k .I v ∧ ∀ j, jacobi W D v j = μ * v j
variable (aux : FiniteInput)
include aux in
"""
out=pre+block('Bloch',4,41)+extra+block('Bloch',42,43)
out+="  obtain ⟨μ,v,ne,hv,e⟩ := aux b w d hb pw pd\n"
out+=block('Bloch',57,115)+'include aux in\n'+block('Bloch',116).replace(':= exists_real_eigen hb',':= exists_real_eigen aux hb')
out+=block('ChordlessLoop',2,134)
out+='variable (aux : FiniteInput)\ninclude aux in\n'+block('ChordlessLoop',135).replace(':= Sign.exists_band (d',':= Sign.exists_band aux (d')
out+="""
namespace RamanujanBound.Sign
#print axioms Bloch.add_mul
#print axioms Bloch.eq_mod
#print axioms Bloch.eq_zero
#print axioms Bloch.jacobi
#print axioms exists_bloch_eq
#print axioms exists_real_eigen
#print axioms continuous_wave
#print axioms hodge_solves_wave
#print axioms Solves.ext
#print axioms wronskian
#print axioms exists_unit_root
#print axioms exists_band
#print axioms Steps.trans
#print axioms Steps.one
#print axioms exists_steps
#print axioms Steps.exists_walk
#print axioms steps_path
#print axioms exists_loop
#print axioms Loop.periodic_one
#print axioms Loop.sum_eq
#print axioms Loop.exists_eigenvector_of_mem_interval
#check Loop.exists_eigenvector_of_mem_interval
end RamanujanBound.Sign
"""
Path('home/eighth/LoopCheck.lean').write_text(out)
print('generated',hashlib.sha256(out.encode()).hexdigest())
