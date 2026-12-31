import Lean
/- Logic and linear identities extracted from GLN. The mathematical objects are abstract.
   This file deliberately does not assume any Results theorem or import GLN. -/
namespace Audit
-- C8081–83. plus is addition in the receiving vector space. Bilinearity
-- of the flipped map is a separate elementary observation.
variable {A B C W : Type}
def intertwines (N : A → A) (M : B → B) (P : C → C)
    (R : W → A → A) (S : W → B → B) (T : W → C → C)
    (plus : C → C → C) (t : A → B → C) : Prop :=
  ∀ a b, P (t a b) = plus (t (N a) b) (t a (M b)) ∧
    ∀ w, T w (t a b) = t (R w a) (S w b)

theorem flip_tensor {N : A → A} {M : B → B} {P : C → C}
    {R : W → A → A} {S : W → B → B} {T : W → C → C}
    {plus : C → C → C} (comm : ∀ c d, plus c d = plus d c)
    (t : A → B → C) (h : intertwines N M P R S T plus t) :
    intertwines M N P S R T plus (fun b a => t a b) ∧
      (fun c => ∃ b a, c = t a b) = (fun c => ∃ a b, c = t a b) := by
  constructor
  · intro b a
    exact ⟨(h a b).1.trans (comm _ _), (h a b).2⟩
  · funext c
    apply propext
    constructor
    · rintro ⟨b,a,hc⟩; exact ⟨a,b,hc⟩
    · rintro ⟨a,b,hc⟩; exact ⟨b,a,hc⟩

-- C8225 and C8251. Two branch conclusions are arbitrary predicates indexed by
-- the SAME output u and the order of inputs. The smaller rank must be positive.
variable {U : Nat → Type} {χ : Type}
def gate (n m : Nat) (u : U (n*m)) (central : Nat → χ → Prop)
    (lower equal : ∀ a b, U (a*b) → χ → Prop) : Prop :=
  ∀ w, central m w → (m < n → lower n m u w) ∧
    ∀ k : Nat, n = k+1 → m = k+1 → equal n m u w

theorem ordered_pair (central : Nat → χ → Prop) (cc : ∀ n, ∃ w, central n w)
    (lower equal : ∀ a b, U (a*b) → χ → Prop)
    (valid : ∀ a b, U (a*b) → Prop)
    (symm : ∀ a b (u : U (a*b)), valid a b u →
      valid b a (cast (congrArg U (Nat.mul_comm a b)) u))
    (pair : ∀ a b (u : U (a*b)), 0 < b → valid a b u → gate a b u central lower equal)
    (n m : Nat) (hn : 0 < n) (hm : 0 < m) (u : U (n*m)) (h : valid n m u) :
    (m < n ∧ ∃ w, central m w ∧ lower n m u w) ∨
    (n < m ∧ ∃ w, central n w ∧ lower m n (cast (congrArg U (Nat.mul_comm n m)) u) w) ∨
    (n = m ∧ ∃ w, central m w ∧ equal n m u w) := by
  obtain ⟨w,c⟩ := cc m
  by_cases lt : m < n
  · exact .inl ⟨lt,w,c,(pair n m u hm h w c).1 lt⟩
  by_cases rev : n < m
  · obtain ⟨v,d⟩ := cc n
    exact .inr (.inl ⟨rev,v,d,(pair m n _ hn (symm n m u h) v d).1 rev⟩)
  exact .inr (.inr ⟨by omega,w,c,(pair n m u hm h w c).2 (n-1) (by omega) (by omega)⟩)

-- C24175–79 and C9833–36. A nonzero right-half-plane product cannot
-- also be zero. State explicitly the ingredients that specialize to HasProd.
theorem nonzero_completed {K : Type} [Zero K]
    (prod : K → Prop) (unique : ∀ x y, prod x → prod y → x = y)
    (rhs : K → K) (zero_rhs : rhs 0 = 0)
    (L f : K) (complete : prod (rhs L)) (finite : prod f) (nz : f ≠ 0) :
    L ≠ 0 := by
  intro e
  exact nz ((unique _ _ finite complete).trans ((congrArg rhs e).trans zero_rhs))

#print axioms flip_tensor
#print axioms ordered_pair
#print axioms nonzero_completed
end Audit
