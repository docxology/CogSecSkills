import ClosedProduct
import Endpoint13
namespace RamanujanBound.Descent

theorem exact_formula (c : ℝ) (R n : ℕ) (t : ℝ) (hc : 0 ≤ c) (ht : t ∈ Set.Ioc (0:ℝ) 1) :
    let D := 4*(1+c)*(R+1)
    let U := 39*(13*c+1)^R*(1+c)
    weight c n t R = (D*U)^n/t * ∏ j ∈ Finset.range n, (1 + 96*D^j/t) := by
  have b : 1 ≤ 1+c := by linarith
  have l : (1:ℝ) ≤ R+1 := by simp
  exact AuditGLN.closed_product 96 (4*(1+c)*(R+1)) (39*(13*c+1)^R*(1+c))
    (fun m u => weight c m u R) (by nlinarith [one_le_mul_of_one_le_of_one_le b l])
    (fun _ => by rw [weight]) (fun m _ h => weight_endpoint13 hc R m h) n t ht

#print axioms exact_formula
end RamanujanBound.Descent
