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
s="""import Mathlib.RingTheory.Algebraic.Cardinality
import Mathlib.RingTheory.AlgebraicIndependent.Transcendental
import Mathlib.RingTheory.AlgebraicIndependent.TranscendenceBasis
import Mathlib.Algebra.MvPolynomial.Cardinal
import Mathlib.RingTheory.PowerSeries.NoZeroDivisors
namespace Grid13
open Polynomial in
"""+part('Averaging/DescentVariety/Kronecker',82,95)+"""
open MvPolynomial

theorem universal (k : Type) [Field k] [Countable k] :
    ∃ t : ℕ × ℕ → PowerSeries k, (∀ i, (t i).constantCoeff = 0) ∧
    (∀ (I : Type) (p : I → MvPolynomial (ℕ × ℕ) k) (f g : MvPolynomial I k),
       aeval (fun i => aeval t (p i)) f = aeval (fun i => aeval t (p i)) g ↔
       aeval p f = aeval p g) ∧
    ∀ (I : Type) (u : I → ℕ × ℕ), AlgebraicIndependent k (t ∘ u) ↔ Function.Injective u := by
  obtain ⟨a,free,z⟩ := exists_arcs k
  let t (i : ℕ × ℕ) := a (Nat.pair i.1 i.2)
  have T : AlgebraicIndependent k t := free.comp (fun i : ℕ × ℕ => Nat.pair i.1 i.2) fun i j e =>
    Prod.ext (Nat.pair_eq_pair.mp e).1 (Nat.pair_eq_pair.mp e).2
  refine ⟨t,fun _ => z _,?_,fun I u => ⟨fun h => Function.Injective.of_comp h.injective, T.comp u⟩⟩
  intro I p f g
  have iden : (aeval t).comp (aeval p) = aeval (fun i => aeval t (p i)) := by ext; simp
  rw [← iden]
  exact (show Function.Injective (aeval t : MvPolynomial (ℕ × ℕ) k →ₐ[k] PowerSeries k) from T).eq_iff

theorem rectangle (k : Type) [Field k] (a b : Bool → PowerSeries k) :
    ¬ AlgebraicIndependent k (fun v : Bool × Bool => a v.1 + b v.2) := by
  intro h
  let f : MvPolynomial (Bool × Bool) k := X (false,false) + X (true,true)
  let g : MvPolynomial (Bool × Bool) k := X (false,true) + X (true,false)
  have e : f = g := (show Function.Injective (aeval (fun v : Bool × Bool => a v.1 + b v.2) :
      MvPolynomial (Bool × Bool) k →ₐ[k] PowerSeries k) from h) (by simp [f,g]; ring)
  have c := congrArg (aeval (fun v : Bool × Bool => if v = (false,false) then (1 : k) else 0)) e
  simp [f,g] at c

#print axioms universal
#print axioms rectangle
end Grid13
"""
P("Grid13.lean").write_text(s)
