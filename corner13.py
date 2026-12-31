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
pre="""section
variable {V X : Type} [Fintype V] [Fintype X] {η k : ℝ}
"""
corner=part("Pigeonhole/EqualRanks",60,67).replace('2 * rank','rank').replace('le_of_eq_of_le (by simp [reassoc_of% a]) (rank_comp_le_right i ((r ≫ i) ≫ φ - φ ≫ s ≫ j))','le_of_eq_of_le (by simp [reassoc_of% a]) (le_refl (rank (i ≫ ((r ≫ i) ≫ φ - φ ≫ s ≫ j))))').replace('le_of_eq_of_le (by simp [b]) (rank_comp_le_left ((r ≫ i) ≫ φ - φ ≫ s ≫ j) s)','le_of_eq_of_le (by simp [b]) (le_refl (rank (((r ≫ i) ≫ φ - φ ≫ s ≫ j) ≫ s)))').replace('  rw [isoError_eq','''  have f := rank_frobenius i ((r ≫ i) ≫ φ - φ ≫ s ≫ j) s
  have z : i ≫ ((r ≫ i) ≫ φ - φ ≫ s ≫ j) ≫ s = 0 := by simp [reassoc_of% a, b]
  rw [z, rank_zero, add_zero] at f
  rw [isoError_eq''')
perm="""def PermInput {p : ℕ} (F : Fld p) (k : ℝ) : Prop :=
  ∀ {K : Type} [Field K] {C : LenCat K}, C.Over F →
    ∃ (B : LenCat K) (T : LenFunctor K C B 1) (U : B),
      (∀ Z : C, len Z ≤ 1 → ∃ (i : T.obj Z ⟶ U) (r : U ⟶ T.obj Z), i ≫ r = 𝟙 _) ∧
      ∀ {A V J : Type} [Fintype A] [Fintype V] [Fintype J] [Nonempty V] {η : ℝ},
      Enough (Fintype.card A) k (Fintype.card J * 2 + 1) η → ∀ (π : J → Equiv.Perm V)
      (x : J → V → ((fun _ : A => U) ⟶ fun _ => U)), ∃ (P : Means F A B 1) (φ : ∀ _ : V, (P.Φ true).obj (fun _ => U) ⟶ (P.Φ false).obj (fun _ => U)),
      ∑ v, isoError (φ v) ≤ 2 * η * Fintype.card V ∧ ∀ l, ∑ v, rank (defect P.Φ (x l v) (φ v) (φ (π l v))) ≤ 6 * η * Fintype.card V
"""
equ=part("Pigeonhole/EqualRanks",68,98).replace('HardWith F.L k','PermInput F k').replace('⟨L, _, _, -, _, _, ⟨j⟩, ⟨T⟩⟩ := o.exists_lin','⟨B,T,U,ret,pr⟩ := hard o').replace('Space K (Op L)','B').replace('W K (Op L)','U').replace('exists_retract (X := T.obj (E v a)) (Y := U) (by simpa [len_obj T.toFunctor] using le v a)','ret (E v a) (le v a)').replace('means_of_perms','pr').replace('(Fld.embeds_op j).over (hard.map j.toEmb) ','').replace('sum_add_distrib, ← mul_sum','sum_add_distrib')
equ+="""
end
theorem equal_of_perm {k : ℝ} (h : PermInput F k) : EqualInput F k := by
  intro K _ A V X _ _ _ η C o _ d big s t ds dt E f le
  exact related_equal o h big ds dt E f le
"""
s="import Mathlib.Logic.Equiv.Fintype\n"+P('Ranks13.lean').read_text()
i=s.index('variable (E : V → A → C)',s.index('def EqualInput'))
s=(s[:i]+pre+corner+perm+equ+s[i:]).replace('14','8').replace('from_equal','from_perms').replace(' (hard : EqualInput F k) {Ω',' (hard : PermInput F k) {Ω').replace('pigeonhole F (related hard)','pigeonhole F (related (equal_of_perm hard))')
s+='\n#print axioms RamanujanBound.Pigeon.isoError_corner\n#print axioms RamanujanBound.Pigeon.equal_of_perm\n'
P('Corner13.lean').write_text(s)
