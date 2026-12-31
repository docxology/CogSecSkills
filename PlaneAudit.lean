import Mathlib.Algebra.Order.Field.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith

namespace PlaneAudit
variable {K : Type} [Field K]

-- Coefficients in K[s,t]/(s²,t²). The mixed coefficient has no factorial.
structure J (K : Type) where
  c : K
  s : K
  t : K
  st : K
def add (u v : J K) : J K :=
  ⟨u.c+v.c,u.s+v.s,u.t+v.t,u.st+v.st⟩
def mul (u v : J K) : J K :=
  ⟨u.c*v.c,u.c*v.s+u.s*v.c,u.c*v.t+u.t*v.c,
   u.c*v.st+u.s*v.t+u.t*v.s+u.st*v.c⟩
def inv1 (z : J K) : J K := ⟨1,-z.s,-z.t,2*z.s*z.t-z.st⟩
def one : J K := ⟨1,0,0,0⟩
def zero : J K := ⟨0,0,0,0⟩
def S : J K := ⟨0,1,0,0⟩
def T : J K := ⟨0,0,1,0⟩
theorem inverse (z : J K) (h : z.c=1) : mul z (inv1 z) = one := by
  simp only [mul,inv1,one,h,J.mk.injEq]
  refine ⟨?_,?_,?_,?_⟩ <;> ring

-- M.i has real coordinate (ac+bd)/(c²+d²), height det(M)/(c²+d²).
-- All matrices here have constant identity, so the denominator starts at 1.
def xy (a b c d : J K) : J K × J K :=
  let w := inv1 (add (mul c c) (mul d d))
  let bc := mul b c
  (mul (add (mul a c) (mul b d)) w,
   mul (add (mul a d) ⟨-bc.c,-bc.s,-bc.t,-bc.st⟩) w)
def diag : J K := mul (add one S) (add one T)
theorem coordinates :
    xy (diag : J K) zero zero one = (zero,⟨1,1,1,1⟩) ∧
    xy (one : J K) zero zero diag = (zero,⟨1,-1,-1,1⟩) ∧
    xy (add one (mul S T) : J K) S T one = (⟨0,1,1,0⟩,one) ∧
    xy (one : J K) T S (add one (mul S T)) = (⟨0,1,1,0⟩,⟨1,0,0,-2⟩) := by
  simp [xy,diag,mul,add,inv1,S,T,zero,one]
  all_goals repeat' first | constructor | ring

-- Arbitrary first and second derivatives at (x,y), after left translation.
def mixed (y fx fy xx yy xt tx : K) (u v : J K) : K :=
  y*(fx*u.st+fy*v.st)+y^2*(xx*u.s*u.t+yy*v.s*v.t+xt*u.s*v.t+tx*v.s*u.t)
theorem laplace [CharZero K] (y fx fy xx yy xt tx : K) :
    let f := mixed y fx fy xx yy xt tx;
    -(f zero ⟨1,1,1,1⟩ + f zero ⟨1,-1,-1,1⟩ +
      f ⟨0,1,1,0⟩ one + f ⟨0,1,1,0⟩ ⟨1,0,0,-2⟩)/2 =
      -y^2*(xx+yy) := by
  dsimp [mixed,zero,one]
  ring

theorem strip {R : Type} [Field R] [LinearOrder R] [IsStrictOrderedRing R]
    (z : R) (m : ℤ) (half : 2*z=m) (lo : -1/2<z) (hi : z<1/2) : z=0 := by
  have a : (-1 : ℤ) < m := by exact_mod_cast (show (-1 : R) < (m:R) by linarith)
  have b : m < (1 : ℤ) := by exact_mod_cast (show (m:R) < (1:R) by linarith)
  rw [show m=0 by omega,Int.cast_zero] at half
  linarith
#print axioms inverse
#print axioms coordinates
#print axioms laplace
#print axioms strip
end PlaneAudit
