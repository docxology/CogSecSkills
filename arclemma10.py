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
src="""import Mathlib.RingTheory.Algebraic.Cardinality
import Mathlib.RingTheory.AlgebraicIndependent.Transcendental
import Mathlib.RingTheory.AlgebraicIndependent.TranscendenceBasis
import Mathlib.Algebra.MvPolynomial.Cardinal
import Mathlib.RingTheory.PowerSeries.NoZeroDivisors
-- GLN 9924a353b78b Apache-2.0, narrow imports, local namespace.
namespace Arcs
open Polynomial
"""
src+=part('Averaging/DescentVariety/Kronecker',82,95)
src+="""

-- This is a stronger simultaneous indexing conclusion for an arbitrary
-- finite grid, including zero dimensions and zero columns.
theorem whole (k : Type) [Field k] [Countable k] (s n : ℕ) :
    ∃ t : Fin s → Fin n → PowerSeries k, (∀ i j, (t i j).constantCoeff = 0) ∧
      Function.Injective (fun p : Fin s × Fin n => t p.1 p.2) ∧
      ∀ u : Fin s → Fin n, AlgebraicIndependent k (fun i => t i (u i)) := by
  obtain ⟨a,free,z⟩ := exists_arcs k
  refine ⟨fun i j => a (Nat.pair i j),fun _ _ => z _,?_,?_⟩
  · intro p q e
    obtain ⟨h,r⟩ := Nat.pair_eq_pair.mp (free.injective e)
    exact Prod.ext (Fin.ext h) (Fin.ext r)
  · intro u
    exact free.comp (fun i : Fin s => Nat.pair i (u i)) fun i j e => Fin.ext (Nat.pair_eq_pair.mp e).1

#print axioms exists_arcs
#print axioms whole
end Arcs
"""
Path('home/tenth/Arcs.lean').write_text(src)
print('generated',sha256(src.encode()).hexdigest())
