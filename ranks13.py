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
m='Pigeonhole/GeneralRanks'
s="""-- GLN 9924a353b78b, Apache 2.0. Equal-length matching and target rescaling are parameters.
import Matching12
import Mathlib.Analysis.SpecialFunctions.Pow.Real
namespace RamanujanBound
open CategoryTheory Limits Filter Pigeon
class Rescale {p : ℕ} (F : Fld p) : Prop where
  out : ∀ {K : Type} [Field K] {C : LenCat K} {c : ℝ}, C.Over F → 0 ≤ c →
    ∃ D : LenCat K, D.Over F ∧ Nonempty (LenFunctor K C D c)
theorem LenCat.Over.exists_scale {p : ℕ} {F : Fld p} [Rescale F] {K : Type} [Field K] {C : LenCat K} {c : ℝ}
    (o : C.Over F) (h : 0 ≤ c) : ∃ D : LenCat K, D.Over F ∧ Nonempty (LenFunctor K C D c) := Rescale.out o h
namespace Pigeon
variable {p : ℕ} {F : Fld p} {K : Type} [Field K] {A : Type} [Fintype A] {C : LenCat K} {σ : ℝ}
"""
s+=part('Pigeonhole/DisjointMeans',128,128)+part('Pigeonhole/DisjointMeans',132,134)+'variable [Rescale F]\n'+part('Pigeonhole/DisjointMeans',136,140)
s+=part(m,3,43).replace('variable {p : ℕ} {F : Fld p}','variable {p : ℕ} {F : Fld p} [Rescale F]')
s+=part('Pigeonhole/EqualRanks',22,28)
s+="""
def EqualInput {p : ℕ} (F : Fld p) (k : ℝ) : Prop :=
  ∀ {K : Type} [Field K] {A V X : Type} [Fintype A] [Fintype V] [Fintype X] {η : ℝ} {C : LenCat K},
    C.Over F → [Nonempty V] → ∀ {d : ℕ}, Enough (Fintype.card A) k ((d * d + 1) * 2 + 1) η →
    ∀ {s t : X → V}, Degree s d → Degree t d → ∀ (E : V → A → C) (f : ∀ x, E (s x) ⟶ E (t x)),
      (∀ v a, len (E v a) ≤ 1) → Related F s t E f ((6 * d * d + 14) * η * Fintype.card V)
"""
s+=part(m,51,185).replace('HardWith F.L k','EqualInput F k').replace('related_equal o hard big','hard o big').replace('related_equal (A := A) (s := fun _ : X => ()) (t := fun _ => ()) o hard','hard (A := A) (s := fun _ : X => ()) (t := fun _ => ()) o').replace('theorem related (k : ℝ)','theorem related {p : ℕ} {F : Fld p} [Rescale F] {k : ℝ} (hard : EqualInput F k)').replace('∀ {p : ℕ} {F : Fld p}, EqualInput F k →','').replace('fun {p F} hard K _ C o A V X','fun {K _ C} o A V X')
s+='namespace RamanujanBound\nopen CategoryTheory Pigeon\n'
s+=part('Pigeonhole/Main',59,65).replace('theorem pigeonhole','theorem from_equal').replace('[IsHard F.L]','[Rescale F] {k : ℝ} (hard : EqualInput F k)')
s+='''  exact pigeonhole F (related hard) 𝒞 s t γ c pos
end RamanujanBound
#print axioms RamanujanBound.Pigeon.related_general
#print axioms RamanujanBound.Pigeon.related_classes
#print axioms RamanujanBound.Pigeon.related
#print axioms RamanujanBound.from_equal
'''
s=s.replace('by have := m0 v; positivity','by have := m0 v; have pc : 0 < Fintype.card V := Fintype.card_pos; positivity')
P('Ranks13.lean').write_text(s)
