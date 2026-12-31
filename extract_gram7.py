"""Generate an isolated module from pinned GLN excerpts and a new proof of esym_succ."""
from pathlib import Path
from hashlib import sha256
base=Path('../gln/GaussianModel/Ramanujan')
def block(f,i,j):
    b=''.join((base/(f+'.lean')).read_text().splitlines(True)[i-1:j])
    print(f,i,j,sha256(b.encode()).hexdigest())
    return b
p='GramIntersectionMatrix/HermiteSchurForm'
out="""import Mathlib.Analysis.Complex.Exponential
import Mathlib.Data.Finset.Powerset
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring
-- Selected GLN declarations under Apache 2.0. New context and esym_succ proof.
noncomputable section
namespace GramExcerpt
open Finset
variable {n : ℕ}
"""
out+=block('Automorphic/Lattice/Eigenform',10,10)
out+=block('Primitive/Hecke',10,10)
out+=block(p,10,22)
out+="""
  have avoid {j : ℕ} {s : Finset (Fin n)} (h : s ∈ (univ.erase k).powersetCard j) : k ∉ s :=
    fun m => (notMem_erase k univ) ((mem_powersetCard.mp h).1 m)
  unfold esym rest
  conv_lhs => rw [← insert_erase (mem_univ k), powersetCard_succ_insert (notMem_erase _ _)]
  rw [sum_union, sum_image, mul_sum]
  · congr 1
    exact sum_congr rfl (fun s hs => prod_insert (avoid hs))
  · intro a ha b hb e
    simpa [avoid ha, avoid hb] using congrArg (fun s : Finset (Fin n) => s.erase k) e
  · refine disjoint_left.mpr ?_
    intro s hs m
    obtain ⟨t, _, rfl⟩ := mem_image.mp m
    exact avoid hs (mem_insert_self _ _)
"""
out+=block(p,29,53)
out+="""
#print axioms esym_zero
#print axioms rest_zero
#print axioms rest_of_le
#print axioms esym_succ
#print axioms sum_rest
#print axioms form_eq
end GramExcerpt
"""
Path('home/seventh/GramExcerpt.lean').write_text(out)
print('generated module',sha256(out.encode()).hexdigest())
