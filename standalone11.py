"""Produce the self-contained reproducer using only pinned Mathlib imports."""
from pathlib import Path
s = Path('home/eleven/OriginalSelberg.lean').read_text()
s = '''-- Audit note GLN-06. Standalone with Lean 4.34.1 and Mathlib d13f23b723b8.
-- The declarations before namespace Pole are from constantterm/gln 9924a353b78b.
-- Source Results/Clauses/LFunctions/Growth/SelbergClassDefs.lean, Apache 2.0.
-- The two records in Pole.different agree on every Dirichlet coefficient.
import Mathlib.Analysis.Complex.CauchyIntegral
''' + s + '\nend\n'
for f in ['Padding','Normalization']:
    s+='\n'.join(l for l in Path(f+'.lean').read_text().splitlines() if not l.startswith('import '))+'\nend\n'
s+="""
namespace Pole
open MainClauses.ArithmeticGeometry

-- A possible interface for users asking a question about the underlying series
-- with a fixed gamma multiset. No extra axiom of normalization is assumed.
def intrinsic (F : Selberg) : Prop :=
  ∃ G : Selberg, same F G ∧ F.gamma = G.gamma ∧ G.RiemannHypothesis

theorem invariant {F G : Selberg} (h : same F G) (g : F.gamma = G.gamma) :
    intrinsic F ↔ intrinsic G := by
  constructor
  · rintro ⟨S,a,b,c⟩
    exact ⟨S,fun z p => (h z p).symm.trans (a z p),g.symm.trans b,c⟩
  · rintro ⟨S,a,b,c⟩
    exact ⟨S,fun z p => (h z p).trans (a z p),g.trans b,c⟩

theorem characterize (F : Selberg) :
    F.RiemannHypothesis ↔ intrinsic F ∧ F.entire 1 ≠ 0 := by
  constructor
  · exact fun h => ⟨⟨F,fun _ _ => rfl,rfl,h⟩,regular F h⟩
  · rintro ⟨⟨G,h,b,c⟩,f⟩
    exact (normalized h f (regular G c) b).mpr c

#print axioms invariant
#print axioms characterize
end Pole
"""
Path('GLN06.lean').write_text(s)
