"""Endpoint control for planar crossing seed, Defs.lean 20–39."""
from itertools import product
from collections import Counter
from pathlib import Path
s=Path('../gln/GaussianModel/Foundations/PlanarCrossing/Defs.lean').read_text()
assert 'x 0 = x 2 ∧ x 1 = x 3' in s and '∀ δ : ℝ, 0 < δ' in s
for k in range(2,5):
 h=2**(k//2);r=2**(k%2);n=2**k
 edges=list(product(range(h),repeat=2))
 assert h*h<=n and r*r<=n
 points=list(product(range(h),range(h),range(r)))
 assert len(points)==n
 count=Counter();bad=Counter()
 for i,j,c,l in product(edges,repeat=4):
  if i[0]!=j[0] or j[1]!=c[1] or c[0]!=l[0]:continue
  for p,q in product(range(r),repeat=2):
   # For given internal wires these are the unique accepted vertex labels.
   x=((i[0],l[0],p),(i[1],j[1],q),(j[0],c[0],p),(l[1],c[1],q))
   bad[x]+=1
   if i[1]==l[1]:count[x]+=1
 assert len(count)==n*n
 assert all(count[x]==(x[0]==x[2] and x[1]==x[3]) for x in product(points,repeat=4))
 wrong=sum(bad[x]!=(x[0]==x[2] and x[1]==x[3]) for x in product(points,repeat=4))
 assert wrong>0
 print('k',k,'side',h*h,'diagonal',r,'entries',n**4,'matching ones',len(count),'missing constraint detected',wrong)

