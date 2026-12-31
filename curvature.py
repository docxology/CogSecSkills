"""Two independent exact tests over F_p[x]. q, A affine in x. Integer arrays only."""
import numpy as np
import csv,itertools,random,hashlib,collections
from pathlib import Path
src=Path('../gln/Challenge.lean').read_text()
assert 'q • (higher q A n).map derivative - ((n : R[X]) * derivative q) • higher q A n + higher q A n * A' in src
assert 'Y.det ≠ 0 ∧' in src and 'q.map (Ideal.Quotient.mk P) • Y.map derivative' in src
# H_k has degree <= k. Keep coefficient axis second.
def recurrence(p,A,B,c,d,mutant=0):
 b,r,_=A.shape
 h=np.broadcast_to(np.eye(r,dtype=np.int64),(b,1,r,r)).copy()
 for k in range(p):
  j=np.arange(k+1).reshape(1,-1,1,1)
  t=np.zeros((b,k+2,r,r),dtype=np.int64)
  t[:,:-1]+=d*(j-(0 if mutant==1 else k))*h
  t[:,:k]+=c*(j*h)[:,1:]
  for index,X in enumerate([A,B]):
   t[:,index:index+k+1]+= X[:,None]@h if mutant==2 else h@X[:,None]
  h=t%p
 return np.all(h==0,axis=(1,2,3))
# Matrix of q*d/dx-A over F_p(t), t=x^p, basis 1,...,x^(p-1).
# Only the final r columns can involve t. Each minor has degree <= r.
# Its generic rank is the maximum over r+1 distinct specializations.
def rank_mod(M,p):
 m=M.copy()%p; b,n,_=m.shape
 row=np.zeros(b,dtype=int); batch=np.arange(b)
 inv=np.array([0]+[pow(i,-1,p) for i in range(1,p)])
 for j in range(n):
  valid=(np.arange(n)[None,:]>=row[:,None]) & (m[:,:,j]!=0)
  sel=valid.argmax(axis=1); use=valid.any(axis=1)
  if not use.any():continue
  u=batch[use]; v=row[use]; w=sel[use]
  m[u,v],m[u,w]=m[u,w].copy(),m[u,v].copy()
  pivot=m[u,v]*inv[m[u,v,j],None]%p
  coeff=m[u,:,j].copy(); coeff[np.arange(len(v)),v]=0
  m[u]=(m[u]-coeff[:,:,None]*pivot[:,None,:])%p
  row[use]+=1
 return row
def nullities(p,A,B,c,d):
 b,r,_=A.shape
 assert p>r
 M=np.zeros((b,r*p,r*p),dtype=np.int64)
 I=np.eye(r,dtype=np.int64)
 for j in range(p):
  i=j*r
  M[:,i:i+r,i:i+r]=d*j*I-A
  if j:M[:,i-r:i,i:i+r]+=c*j*I
  if j+1<p:M[:,i+r:i+2*r,i:i+r]-=B
 ranks=[]
 for t in range(r+1):
  M[:,:r,-r:]=(c*I if p==2 else 0)-t*B
  ranks.append(rank_mod(M,p))
 return p*r-np.max(ranks,axis=0)
def run(p,r,c,d,V):
 Z=np.array(V,dtype=np.int64).reshape(-1,2,r,r)
 A,B=Z[:,0],Z[:,1]
 h=recurrence(p,A,B,c,d)
 null=nullities(p,A,B,c,d);ok=null==r
 assert np.all(null<=r),(p,r,c,d,null.max())
 assert np.array_equal(ok,h),(p,r,c,d,Z[np.flatnonzero(ok!=h)[0]])
 mutants=[]
 for m in [1,2]:
  bad=recurrence(p,A,B,c,d,m)!=ok
  mutants.append(int(bad.sum()))
  if bad.any() and m not in counter:
   i=np.flatnonzero(bad)[0]
   counter[m]=[p,r,c,d,Z[i].tolist(),int(null[i]),bool(h[i])]
 return [p,r,c,d,len(V),int(h.sum()),int((~h).sum()),int(np.any((A@B-B@A)%p!=0,axis=(1,2)).sum()),*mutants]
counter={};data=[];rng=random.Random(20261230)
for p,r in [(2,1),(3,1),(5,1),(7,1),(11,1),(13,1),(3,2),(5,2),(7,2),(11,2),(13,2),(5,3),(7,3),(11,3)]:
 full=r==1 or p==3
 values=list(itertools.product(range(p),repeat=2*r*r)) if full else [[rng.randrange(p) for _ in range(2*r*r)] for _ in range(144)]
 for c,d in ([(1,0)]+[(i,1) for i in range(p)] if full else [(1,0),(0,1),(1,1),(p-1,1)]):
  rec=run(p,r,c,d,values)
  data.append(rec+['exhaustive' if full else 'sample'])
# Analytic controls: y'=y has no horizontal basis, 2xy'=y does in odd characteristic,
# nilpotent log system xY'=N Y has only one horizontal direction.
for p in [3,5,7,11,13]:
 for c,d,a,b,target in [(1,0,1,0,0),(0,2,1,0,1)]:
  assert nullities(p,np.array([[[a]]]),np.array([[[b]]]),c,d)[0]==target
 N=np.array([[[0,1],[0,0]]]);assert nullities(p,N,N*0,0,1)[0]==1
with open('logs/curvature.csv','w') as f:
 w=csv.writer(f);w.writerow('p rank q0 q1 systems vanishing nonvanishing noncommuting missing_denom_detected reversed_product_detected scope'.split());w.writerows(data)
print('NumPy',np.__version__,'seed 20261230')
for mode in ['exhaustive','sample','all']:
 rows=[r[4:10] for r in data if r[-1]==mode or mode=='all']
 print(mode,'systems vanishing nonvanishing noncommuting omission reverse',np.sum(rows,axis=0))
print('mutant first counterexamples',counter)
print('15 analytic sanity checks passed')
