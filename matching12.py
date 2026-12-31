"""Parameterize two dependencies of the original matching argument."""
from pathlib import Path as P
import subprocess as sp,hashlib
head='9924a353b78b2920c20fdf585ae0e302d6206451'
def piece(m,a,b=None):
    path='GaussianModel/Ramanujan/Pigeonhole/'+m+'.lean'
    raw=(P('../gln')/path).read_bytes()
    assert raw==sp.check_output(['git','-C','../gln','show',head+':'+path])
    s='\n'.join(raw.decode().splitlines()[a-1:b])+'\n'
    print(m,a,b,hashlib.sha256(s.encode()).hexdigest())
    return s
s="""-- GLN 9924a353b78b Apache 2.0. Parameterized field condition and finite matching input.
import GaussianModel.Ramanujan.Pigeonhole.EntropyOfProducts
import GaussianModel.Ramanujan.Pigeonhole.MatchingError
import GaussianModel.Ramanujan.LengthCategory.Ultraproduct
namespace RamanujanBound
structure Fld (_p : ℕ) where
  accepts : ∀ {K : Type} [Field K], LenCat K → Prop
  closed : ∀ {K : Type} [Field K] {I : Type} (u : Ultrafilter I) {C : I → LenCat K},
    (∀ i, accepts (C i)) → accepts (LenCat.ultra u C)
def LenCat.Over {K : Type} [Field K] (C : LenCat K) {p : ℕ} (F : Fld p) := F.accepts C
theorem LenCat.Over.ultra {K : Type} [Field K] {p : ℕ} {F : Fld p} {I : Type} (u : Ultrafilter I) {C : I → LenCat K}
    (h : ∀ i, (C i).Over F) : (LenCat.ultra u C).Over F := F.closed u h
end RamanujanBound
"""
s+=piece('DisjointMeans',5,130)
s+=piece('EqualRanks',19,19)
s+='variable {d : ℕ} {s : X → V}\n'+piece('GeneralRanks',44,49)+'end RamanujanBound.Pigeon\nend\n'
s+=piece('Cells',4)+'end\n'
s+=piece('Main',4,44)
if 'end Pigeon.Means' not in s:s+='end Pigeon.Means\n'
t=piece('Main',58)
rel=piece('GeneralRanks',163,166)
arg='(related : ∀ (d : ℕ) (c : ℝ) {η : ℝ}, 0 < η → ∃ R : ℕ, '+rel[rel.index('∀ {K :'):].split(' := by')[0]+')'
t=t.replace('[IsHard F.L]',arg).replace('  obtain ⟨k, hard⟩ := IsHard.out (L := F.L)\n','').replace('related k (Fintype','related (Fintype').replace('h hard o big','h o big')
s+=t+"""
#print axioms RamanujanBound.Pigeon.Means.exists_mean
#print axioms RamanujanBound.Pigeon.Means.exists_means
#print axioms RamanujanBound.Pigeon.Means.exists_limit
#print axioms RamanujanBound.Pigeon.of_cells
#print axioms RamanujanBound.Pigeon.degree_blocks
#print axioms RamanujanBound.pigeonhole
"""
P('Matching12.lean').write_text(s)
