import Matching12
import Mathlib.Logic.Equiv.Fintype
import Mathlib.Combinatorics.Hall.Finite

namespace RamanujanBound.Pigeon
open Finset

theorem commonColour13 {V X : Type} [Fintype V] [Fintype X] {s t : X → V} {d : ℕ}
    (ds : Degree s d) (dt : Degree t d) :
    ∃ k : X → Fin d, (∀ x y, s x = s y → k x = k y → x = y) ∧
                     (∀ x y, t x = t y → k x = k y → x = y) := by
  classical
  induction d generalizing X with
  | zero =>
    obtain ⟨k,h⟩ := ds
    exact ⟨k,h,fun x => Fin.elim0 (k x)⟩
  | succ d ih =>
    obtain ⟨a,ha⟩ := ds
    obtain ⟨b,hb⟩ := dt
    obtain ⟨e,he⟩ := Equiv.Perm.exists_extending_pair (fun x => (s x,a x)) (fun x => (t x,b x))
      (fun x y h => ha x y (congrArg Prod.fst h) (congrArg Prod.snd h))
      (fun x y h => hb x y (congrArg Prod.fst h) (congrArg Prod.snd h))
    let N (v : V) := univ.image fun i : Fin (d+1) => (e (v,i)).1
    have hall (S : Finset V) : S.card ≤ (S.biUnion N).card := by
      have sub : (S ×ˢ (univ : Finset (Fin (d+1)))).image e ⊆ (S.biUnion N) ×ˢ univ := by
        intro x hx
        obtain ⟨⟨v,i⟩,m,rfl⟩ := mem_image.mp hx
        exact mem_product.mpr ⟨mem_biUnion.mpr ⟨v,(mem_product.mp m).1,mem_image.mpr ⟨i,mem_univ _,rfl⟩⟩,mem_univ _⟩
      have h := card_le_card sub
      rw [card_image_of_injective _ e.injective,card_product,card_product,card_univ,Fintype.card_fin] at h
      exact Nat.le_of_mul_le_mul_right h (by omega)
    obtain ⟨p,hp,H⟩ := (all_card_le_biUnion_card_iff_existsInjective' N).mp hall
    choose u _ hu using fun v => mem_image.mp (H v)
    let q := Equiv.ofBijective p ⟨hp, Finite.surjective_of_injective hp⟩
    let w (v : V) := (e (v,u v)).2
    let z (v : V) := w (q.symm v)
    have sel (v : V) : e (v,u v) = (q v,z (q v)) := Prod.ext (hu v) (by simp [z,w])
    have mark (x : X) : a x = u (s x) ↔ b x = z (t x) := by
      constructor
      · intro m
        have h := he x
        rw [m,sel,Prod.mk.injEq] at h
        rw [← h.1, h.2.symm]
      · intro m
        have h := sel (q.symm (t x))
        rw [Equiv.apply_symm_apply,← m,← he] at h
        have g := Prod.mk.inj (e.injective h)
        exact g.2.symm.trans (congrArg u g.1)
    let Y := {x : X // a x ≠ u (s x)}
    have drop (g : Y → V) (k : Y → Fin (d+1)) (j : V → Fin (d+1)) (m : ∀ y, k y ≠ j (g y))
        (inj : ∀ x y, g x = g y → k x = k y → x = y) : Degree g d := by
      let h (y : Y) := Equiv.swap (j (g y)) 0 (k y)
      have nz (y : Y) : h y ≠ 0 := by
        intro hy
        exact m y ((Equiv.swap (j (g y)) 0).injective (hy.trans (Equiv.swap_apply_left ..).symm))
      refine ⟨fun y => (h y).pred (nz y), fun x y hg hk => inj x y hg ?_⟩
      have heq : h x = h y := by simpa using congrArg Fin.succ hk
      dsimp [h] at heq
      rw [hg] at heq
      exact (Equiv.swap _ _).injective heq
    obtain ⟨k,ks,kt⟩ := ih
      (drop (fun y => s y) (fun y => a y) u (fun y => y.property) (fun _ _ h l => Subtype.ext (ha _ _ h l)))
      (drop (fun y => t y) (fun y => b y) z (fun y h => y.property ((mark y).mpr h)) (fun _ _ h l => Subtype.ext (hb _ _ h l)))
    refine ⟨fun x => if h : a x = u (s x) then 0 else (k ⟨x,h⟩).succ, ?_, ?_⟩
    · intro x y h l
      dsimp only at l
      split at l <;> split at l
      · apply ha x y h; grind
      · exact False.elim (Fin.succ_ne_zero _ l.symm)
      · exact False.elim (Fin.succ_ne_zero _ l)
      · exact congrArg Subtype.val (ks _ _ h (Fin.succ_injective _ l))
    · intro x y h l
      dsimp only at l
      split at l <;> split at l
      · apply hb x y h; grind
      · exact False.elim (Fin.succ_ne_zero _ l.symm)
      · exact False.elim (Fin.succ_ne_zero _ l)
      · exact congrArg Subtype.val (kt _ _ h (Fin.succ_injective _ l))

#print axioms commonColour13
end RamanujanBound.Pigeon
