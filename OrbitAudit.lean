import Mathlib.Algebra.Group.Subgroup.ZPowers.Basic
import Mathlib.Algebra.Order.Field.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Data.Finset.Card

namespace OrbitAudit
variable {G P O F : Type} [Group G] [Field F] [LinearOrder F] [IsStrictOrderedRing F]

-- Use only a length law, with no assumption on prime sums or commutativity.
theorem positiveWitness (len : G → F)
    (law : ∀ x : G, ∀ z : ℤ, len (x ^ z) = (z : F)*len x)
    (x y : G) (px : 0 < len x) (py : 0 < len y) (mem : x ∈ Subgroup.zpowers y) :
    ∃ k : ℕ, 0 < k ∧ x = y^k := by
  obtain ⟨z, hz⟩ := mem
  rw [← hz, law] at px
  have hp : (0 : F) < (z : F) := pos_of_mul_pos_left px py.le
  have hz' : (0 : ℤ) < z := by exact_mod_cast hp
  refine ⟨z.toNat, by omega, ?_⟩
  calc
    x = y ^ (z.toNat : ℤ) := by rw [Int.toNat_of_nonneg hz'.le]; exact hz.symm
    _ = _ := by exact zpow_natCast y z.toNat

-- All prime witnesses share an orbit length budget. No upper bound on k.
theorem properPowers (len : G → F) (p : P → G) (o : O → G)
    (law : ∀ x : G, ∀ k : ℕ, len (x ^ k) = (k : F) * len x)
    (ind : ∀ u v (m n : ℕ), 0 < m → p u ^ m = p v ^ n → u = v)
    (s : Finset P) (w : P → O) (k : P → ℕ) (L A : F)
    (rep : ∀ u ∈ s, p u = o (w u) ^ k u)
    (two : ∀ u ∈ s, 2 ≤ k u) (long : ∀ u ∈ s, 1 ≤ len (o (w u)))
    (cap : ∀ u ∈ s, len (p u) ≤ L)
    (budget : ∀ t : Finset O, (∀ v ∈ t, 1 ≤ len (o v) ∧ len (o v) ≤ L/2) →
        (t.card : F) * (L/2) ≤ A) :
    (s.card : F) * L ≤ 2*A := by
  classical
  have inj : Set.InjOn w s := by
    intro u hu v hv e
    have hv' := two v hv
    apply ind u v (k v) (k u) (by omega)
    rw [rep u hu, rep v hv, e, ← pow_mul, ← pow_mul, Nat.mul_comm]
  have h := budget (s.image w) (by
    intro v hv
    obtain ⟨u, hu, rfl⟩ := Finset.mem_image.mp hv
    have a := cap u hu
    rw [rep u hu, law] at a
    have b : (2 : F) ≤ k u := by exact_mod_cast two u hu
    have c := long u hu
    have d := mul_le_mul_of_nonneg_right b (zero_le_one.trans c)
    exact ⟨c, by linarith⟩)
  rw [Finset.card_image_of_injOn inj] at h
  linarith

-- A separate derivation of the two branches of the graph height bound.
theorem wide (w a b μ R S H : F) (pa : 0 ≤ a) (pb : 0 ≤ b) (pm : 0 ≤ μ)
    (width : 30*a ≤ w) (rk : R ≤ w) (dual : 30*b-μ ≤ S)
    (bound : H ≤ 30*b*R - (w-15*a)*S) : H ≤ μ*w + 450*a*b := by
  have h := mul_le_mul_of_nonneg_left dual (show 0 ≤ w-15*a by linarith)
  have j := mul_le_mul_of_nonneg_left rk pb
  have l := mul_nonneg pa pm
  linarith

theorem narrow (w a b μ R H : F) (pw : 0 ≤ w) (pb : 0 ≤ b) (pm : 0 ≤ μ)
    (rk : R ≤ 30*a) (bound : H ≤ 15*b*R) : H ≤ μ*w + 450*a*b := by
  have h := mul_le_mul_of_nonneg_left rk pb
  have j := mul_nonneg pm pw
  linarith

#print axioms positiveWitness
#print axioms properPowers
#print axioms wide
#print axioms narrow
end OrbitAudit
