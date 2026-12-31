import Init
namespace ReturnAudit
-- B is the 0/1 indicator of failure. No periodicity is assumed.
def tally (B : Nat → Nat) : Nat → Nat
| 0 => 0
| n+1 => tally B n + B n

theorem mono (B : Nat → Nat) {a b : Nat} (ab : a ≤ b) :
    tally B a ≤ tally B b := by
  induction ab with
  | refl => exact Nat.le_refl _
  | step _ ih => rw [tally]; omega

-- Direct two-block estimate, including overlap and k = 0.
theorem pairs (B : Nat → Nat) (k n : Nat) (cover : ∀ j < n, 1 ≤ B j + B (k+j)) :
    n + tally B k ≤ tally B n + tally B (k+n) := by
  induction n with
  | zero => simp [tally]
  | succ n ih =>
    have h := ih (fun j hj => cover j (by omega))
    have h' := cover n (by omega)
    change n+1 + tally B k ≤ (tally B n + B n) + (tally B (k+n) + B (k+n))
    omega

-- N may be arbitrarily larger than K, giving a limiting factor of 2.
theorem truncated (B : Nat → Nat) (N K k : Nat) (hk : k ≤ K) (hn : K ≤ N)
    (cover : ∀ j < N-K, 1 ≤ B j + B (k+j)) :
    N-K ≤ 2 * tally B N := by
  have h := pairs B k (N-K) cover
  have a := mono B (a := N-K) (b := N) (by omega)
  have b := mono B (a := k+(N-K)) (b := N) (by omega)
  omega

theorem sourceConstant (B : Nat → Nat) (K k : Nat) (hk : k ≤ K)
    (cover : ∀ j, 1 ≤ B j + B (k+j)) :
    K+1 ≤ 2 * tally B (2*(K+1)) := by
  have h := truncated B (2*(K+1)) K k hk (by omega) (fun j _ => cover j)
  omega
#print axioms sourceConstant
end ReturnAudit
