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
a=part('Descent/DiagramMassCost').replace('import GaussianModel.Ramanujan.Descent.GenericCuts','import ContinuousCut')
s=a+'\nend\n'+part('Descent/LineDescent',2)+'\nend\n'+part('Descent/RoofCube',2)
s=s.replace('13 *','11 *').replace('39 *','33 *').replace('96 / δ','84 / δ').replace('12 / ','(21 / 2) / ')
s=s.replace('a + 1 / 2','a + π / 6').replace(':= exists_grid σ f p one_half_pos a 1',':= ContinuousCut.exists_grid σ f p (show 0 < π / 6 by positivity) a 1')
s=s.replace('  norm_num at l','''  norm_num at l
  have factor : (2+π) / (π/6) ≤ (10:ℝ) := (div_le_iff₀ (by positivity)).2 (by linarith [pi_gt_three])
  have better := mul_le_mul_of_nonneg_right factor (show 0 ≤ ∑ i, c i * σ.mass (cone (f i)) from Finset.sum_nonneg fun i _ => mul_nonneg (p i) (σ.mass_nonneg _))''')
s=s.replace(':= exists_slices σ',':= ContinuousCut.exists_slices σ').replace('  let F (k : ℕ)', '''  replace k := k.trans (mul_le_mul_of_nonneg_right (add_le_add le_rfl
    (div_le_div_of_nonneg_right (show 2*(2+π) ≤ (21:ℝ)/2 by linarith [pi_lt_d2]) hw.le))
    (Finset.sum_nonneg fun i _ => mul_nonneg (p i) (σ.mass_nonneg _)))
  let F (k : ℕ)''')
s+='''\nopen RamanujanBound.Descent
#print axioms RamanujanBound.Descent.exists_cut
#print axioms IsWeightedConeMassSumCost.of_narrow
#print axioms Bounds.iterate
#print axioms Bounds.roof
#print axioms RamanujanBound.Descent.descent
'''
P('Roof13.lean').write_text(s)
