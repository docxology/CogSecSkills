from pathlib import Path as P
import subprocess as sp,hashlib
head='9924a353b78b2920c20fdf585ae0e302d6206451'
def read(m):
    path='GaussianModel/Ramanujan/'+m+'.lean'
    a=(P('../gln')/path).read_bytes()
    assert a==sp.check_output(['git','-C','../gln','show',head+':'+path])
    print(path,hashlib.sha256(a).hexdigest())
    return a.decode()
s=read('Lifting/DeFinetti')
b=read('Field/Brackets/Defs')
t=read('Field/Brackets/Main')
imports="""-- GLN 9924a353b78b Apache 2.0. Bracket realization and a unit object are parameters.
import GaussianModel.Ramanujan.Lifting.DepthLimit
import Mathlib.CategoryTheory.Abelian.FunctorCategory
"""
pre=s[s.index('noncomputable section'):s.index('theorem exists_functor')]
tail=s[s.index('[IsLocalization.Away ϖ K] {ν'):]
tail=tail.replace('F.spaces k','C₀').replace('D.Over F','over D')
tail=tail.replace('F.exists_functor (Λ := Λ) (K := K) (ν := w) (S := S) k','pack w S')
tail=tail.replace('by unfold Fld.spaces; exact ⟨_, @Space.len_W ..⟩','unit')
z=t[t.index('(H : ∀ r',t.index('theorem Fld.exists_functor')):t.index(' := by',t.index('theorem Fld.exists_functor'))].replace('F.spaces k','C₀').replace('D.Over F','over D').replace('(H : ∀ r','(∀ r').replace('(len W)) :','(len W)) →')
z=z.replace('IsBracket Λ K','RamanujanBound.IsBracket Λ K')
mid="""theorem exists_functor {C₀ : Type} [SmallCategory C₀] [Abelian C₀] [Length C₀]
    (unit : ∃ W : C₀, len W = 1) {ϖ : Λ} (K : Type) [Field K] [Algebra Λ K]
    (over : LenCat K → Prop)
    (pack : ∀ {𝓛 : Type} [SmallCategory 𝓛] [Preadditive 𝓛] [Linear Λ 𝓛] [HasFiniteBiproducts 𝓛]
      (ν : 𝓛 → ℝ) (S : Set (ShortComplex 𝓛)), """+z+")\n    "
s=imports+b[b.index('namespace RamanujanBound'):]+pre+mid+tail+"""
#print axioms RamanujanBound.Lift.exists_functor
#print axioms RamanujanBound.Lift.resolves_of_short
#print axioms RamanujanBound.Lift.resolves_of_ev
#print axioms RamanujanBound.Lift.short_of_ev
"""
P('Package12.lean').write_text(s)
