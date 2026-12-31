"""Analytic normalization checks. Not a test for the truth of RH."""
from pathlib import Path
from fractions import Fraction as Q
from itertools import product
from collections import Counter
import csv,mpmath as mp
F=Path('../gln/GaussianModel/Foundations')
assert 'Z.exp σ * ψ σ * ψ (σ * u)' in (F/'Theta/WeilInequality.lean').read_text()
assert '∫ σ, Z.exp σ * ψ σ = ∫ σ, ψ σ' in (F/'Defs/Code.lean').read_text()
assert '(1 - 2 * exp (-s * Real.log 2)) * riemannZeta s' in (F/'Hecke/Zeta.lean').read_text()
# Additive group Z with weight E(x)=2^x and counting measure.
# Solve balance Eψ=ψ after integration by choosing ψ(-1).
c=Counter()
def calc(psi,misweight=False):
 val=Q(0)
 for u in range(-4,5):
  for a,x in psi.items():
   val+=Q(2)**(u+(0 if misweight else a))*x*psi.get(a+u,0)
 return val
for b,z,r,t in product(range(4),repeat=4):
 a=2*r+6*t-Q(3,2)*b
 if a<0 or a+b+z+r+t==0:continue
 psi={-2:Q(b),-1:a,0:Q(z),1:Q(r),2:Q(t)}
 mass=sum(psi.values());weighted=sum(Q(2)**k*y for k,y in psi.items())
 assert mass==weighted and calc(psi)==mass**2
 c['balanced']+=1
 c['missing_weight_detected']+=calc(psi,True)!=mass**2
 psi[1]+=1
 assert calc(psi)==(mass+1)*(mass+2) and calc(psi)!=(mass+1)**2
 c['unbalanced_detected']+=1
print('weighted mass',dict(c))
# Compare finite interval integral with analytic continuation. The exact
# omitted absolute tail is at most |s|/Re(s) * (2N+1)^(-Re(s)).
mp.mp.dps=60
rows=[];N=1024
for a in ('0.5001','0.57','0.75','0.95','0.999999','1','1.000001','1.1','1.75','2','3'):
 for y in ('0','0.25','4','14.134725','37'):
  s=mp.mpc(a,y)
  direct=mp.fsum(mp.exp(-s*mp.log(2*i+1))-mp.exp(-s*mp.log(2*i+2)) for i in range(N))
  goal=mp.log(2) if s==1 else (1-2*mp.exp(-s*mp.log(2)))*mp.zeta(s)
  bound=abs(s)/s.real*(2*N+1)**(-s.real)
  err=abs(goal-direct)
  assert err<=bound+mp.mpf('1e-48')
  if y=='0':
   assert direct.real>0 and 0<goal.real-direct.real<(2*N+1)**(-s.real)
  rows.append([a,y,N,mp.nstr(err,18),mp.nstr(bound,18),float(err/bound)])
with open('logs/fourth/eta.csv','w') as f:
 w=csv.writer(f);w.writerow(['sigma','imag','pairs','difference','tail_bound','ratio']);w.writerows(rows)
print('mpmath',mp.__version__,'points',len(rows),'outside_bound',0,'max_ratio',max(r[-1] for r in rows))
