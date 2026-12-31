from pathlib import Path as P
import hashlib,subprocess
pin='9924a353b78b2920c20fdf585ae0e302d6206451'
def part(m,a=1,b=None):
    f='GaussianModel/Ramanujan/'+m+'.lean'
    raw=(P('../gln')/f).read_bytes()
    assert raw==subprocess.check_output(['git','-C','../gln','show',pin+':'+f])
    s='\n'.join(raw.decode().splitlines()[a-1:b])+'\n'
    print(m,a,b,hashlib.sha256(s.encode()).hexdigest())
    return s
m='Field/Brackets/Main'
s="""-- GLN 9924a353b78b Apache 2.0. Reduce assembly to the local action problem.
import GaussianModel.Ramanujan.Field.Brackets.Cokernels
import Matching12
import GaussianModel.Ramanujan.Lifting.DepthLimit
import Mathlib.CategoryTheory.Abelian.FunctorCategory
noncomputable section
namespace RamanujanBound
open CategoryTheory Limits Filter
variable {p : ℕ} {F : Fld p} {Λ K : Type} [CommRing Λ] [Field K] [Algebra Λ K] {𝓛 : Type} [SmallCategory 𝓛] [Preadditive 𝓛] [Linear Λ 𝓛]
  [HasFiniteBiproducts 𝓛] {ν : 𝓛 → ℝ} {S : Set (ShortComplex 𝓛)}
namespace Brackets
local instance : HasBinaryBiproducts 𝓛 := hasBinaryBiproducts_of_finite_biproducts _
def LocalActions (F : Fld p) (Λ K : Type) [CommRing Λ] [Field K] [Algebra Λ K] [Linear Λ 𝓛]
    (ν : 𝓛 → ℝ) (S : Set (ShortComplex 𝓛)) : Prop :=
    ∀ X : 𝓛, ∃ (D : LenCat K) (Y : D) (φ : End X →+* End Y), D.Over F ∧
      (∀ a : Λ, φ (a • 𝟙 X) = algebraMap Λ K a • 𝟙 Y) ∧
      ∀ (a b : X ⟶ X) w, Pair K ν S a b w → rank (φ a) = w
variable [M : HasModel K ν S] (action : LocalActions F Λ K ν S)
include action
"""
s+=part(m,39,65).replace("exists_action h H B","action B")
s+="""
open Brackets
theorem realize [M : HasModel K ν S] (action : LocalActions F Λ K ν S) :
"""
s+=part(m,70,96).replace('  have M : HasModel K ν S := let ⟨_, _, b, _⟩ := H 1; b.hasModel\n','').replace('exists_stage h H','exists_stage action')
s+="""
end RamanujanBound
end
"""
t=P('Package12.lean').read_text()
t=t[t.index('noncomputable section'):]
u=t.index('    (over : LenCat K')
v=t.index('    [IsLocalization.Away',u)
a=t[u:v].replace('(over : LenCat K → Prop)','{p : ℕ} (F : Fld p)').replace('(pack :','(localModel :')
a=a[:a.index('    ∃ (D : LenCat K) (T :')]+'    Brackets.LocalActions F Λ K ν S)\n'
t=t[:u]+a+t[v:].replace('over D','D.Over F')
t=t.replace('  obtain ⟨D, Φ, _, hD, smul, hl, hs⟩ := pack w S fun r => by','''  have family : ∀ r, ∃ (D : LenCat K) (B : (Fin r → P.FullSubcategory) ⥤ C₀ ⥤ D),
      (∀ E, (B.obj E).Additive) ∧ ∀ W, RamanujanBound.IsBracket Λ K w S (B.flip.obj W) (len W) := fun r => by''')
t=t.replace('  let J : L ⥤ P.FullSubcategory','''  have model : Brackets.HasModel K w S := by
    obtain ⟨D,B,_,b⟩ := family 1
    obtain ⟨W,l⟩ := unit
    have a := b W
    rw [l] at a
    exact a.hasModel
  obtain ⟨D, Φ, _, hD, smul, hl, hs⟩ := realize (localModel w S family)
  let J : L ⥤ P.FullSubcategory''')
s+=t+"""
#print axioms RamanujanBound.Brackets.exists_stage
#print axioms RamanujanBound.realize
#print axioms RamanujanBound.IsBracket.rank_le
#print axioms RamanujanBound.Brackets.pair_diff
"""
P('Actions13.lean').write_text(s)
