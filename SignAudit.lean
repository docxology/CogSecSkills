import Mathlib.Algebra.Order.Field.Basic
import Mathlib.Algebra.Order.Archimedean.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring
namespace SignAudit
variable {R : Type} [Field R] [LinearOrder R] [IsStrictOrderedRing R]

-- A forbidden point in every open interval beyond B suffices.
theorem nonpos [Archimedean R] (N : R → Prop) (a b B : R)
    (ab : a < b) (band : ∀ x, a < x → x < b → N x)
    (closed : ∀ x y, N x → N y → N (x+y))
    (excluded : ∀ u v, B < u → u < v → ∃ z, u < z ∧ z < v ∧ ¬ N z)
    (t : R) (ht : N t) : t ≤ 0 := by
  by_contra! p
  obtain ⟨n,hn⟩ := exists_nat_gt ((B-a)/t)
  have far := (div_lt_iff₀ p).mp hn
  obtain ⟨z,l,h,bad⟩ := excluded (a+n*t) (b+n*t) (by linarith) (by linarith)
  have q (m : ℕ) : N ((z-n*t)+m*t) := by
    induction m with
    | zero => simpa using band (z-n*t) (by linarith) (by linarith)
    | succ m ih =>
      rw [Nat.cast_succ,add_mul,one_mul,← add_assoc]
      exact closed _ _ ih ht
  exact bad (by simpa using q n)

theorem param (c u : R) (nz : c ≠ 0) (ok : u+c ≠ 0) :
    1-u/(u+c) ≠ 0 ∧ c*(u/(u+c))/(1-u/(u+c)) = u := by
  have h : 1-u/(u+c) ≠ 0 := by
    intro e
    have := (div_eq_iff ok).mp (sub_eq_zero.mp e).symm
    exact nz (by linarith)
  refine ⟨h,(div_eq_iff h).mpr ?_⟩
  field_simp
  ring

theorem signed (c u e : R) (pc : 0<c) (eps : e*e=1)
    (bound : ∀ l, u ≠ 0 → l*(u-e*c)=u → l ≤ 0) : 0 ≤ e*u := by
  by_contra! neg
  have d : e*u-c < 0 := by linarith
  have b := bound (e*u/(e*u-c)) (fun h => by simp [h] at neg) (by
    rw [div_mul_eq_mul_div,div_eq_iff d.ne]
    calc
      _ = u*(e*u) - e*e*(u*c) := by ring
      _ = _ := by rw [eps]; ring)
  exact (div_pos_of_neg_of_neg neg d).not_ge b
#print axioms nonpos
#print axioms param
#print axioms signed
end SignAudit
