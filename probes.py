"""Independent arithmetic boundary probes, not an elaboration of GLN or a proof of its theorems."""
from fractions import Fraction as F
from itertools import product
from pathlib import Path
from collections import Counter
import re
s=Path('../gln/Challenge.lean').read_text().splitlines()
def anchor(n,term):assert term in s[n-1],(n,s[n-1])
anchor(924,'def toGL');anchor(938,'toGL (of fun');anchor(943,'partialLongWeylElement₂')
anchor(981,'m < n');anchor(17905,'def factor');anchor(17911,"∏' v");anchor(30937,'x : ℝ')
def det2(A):return A[0][0]*A[1][1]-A[0][1]*A[1][0]
def block(n,h,x):
 m=len(h)
 return [[(h[a][b] if a<m else x[a-m][b] if a-m<len(x) else 0) if b<m else int(a==b) for b in range(n)] for a in range(n)]
def invertible_mod(A,p):
 A=[r[:] for r in A]
 for i in range(len(A)):
  j=next((j for j in range(i,len(A)) if A[j][i]%p),None)
  if j==None:return False
  A[i],A[j]=A[j],A[i]
  for k in range(i+1,len(A)):
   q=A[k][i]*pow(A[i][i],-1,p)
   A[k]=[(v-q*w)%p for v,w in zip(A[k],A[i])]
 return True
swap=[[0,1],[1,0]]
assert det2(swap)==-1 and block(1,swap,[])==[[0]]
print("blk(1,swap_2,[]): singular as expected when m>n. Outside guarded calls.")
for p in [2,3]:
 count=0
 for n in range(2,5):
  for m in range(1,min(n,3)):
   for r in product(range(p),repeat=m*m):
    h=[list(r[k:k+m]) for k in range(0,m*m,m)]
    if not invertible_mod(h,p):continue
    for j in {0,n-m-1}:
     for xx in product(range(p),repeat=m*j):
      X=[list(xx[k:k+m]) for k in range(0,m*j,m)]
      assert invertible_mod(block(n,h,X),p)
      count+=1
 print('guarded nonsingular blocks over F_'+str(p),count)
for n in range(65):
 for m in range(n+1):
  P=[i if i<m else n+m-1-i for i in range(n)]
  assert sorted(P)==list(range(n)) and all(P[P[i]]==i for i in range(n))
print('partial Weyl permutations through n=64: 2145 involutions')
# Quantities in the two single-place Selberg bounds, before specializing an eigenfunction
print('Selberg n, real, complex',[(n,str(F(n**3-n,24)),str(F(n**3-n,6))) for n in (1,2,3,4)])
assert F(2**3-2,24)==F(1,4)
# Isolated Euler-product issue: beta_p=p^3/2, s=3. Not a compatible Theorem52 parameter family.
for p in (2,3,5,7,11,13,17):
 assert 1/(1-F(p**3,2)*F(1,p**3))==2
print('isolated Euler factors all 2, partial products',[2**n for n in (1,2,4,8,16,32)])
# With z the rational function t, use normalized additive order, negative at infinity.
D={'zero':1,'infinity':0};ord_z={'zero':1,'infinity':-1}
assert all(ord_z[k]>=D[k] for k in D if D[k]>0) and not all(ord_z[k]>=D[k] for k in D)
print('z=t, D=[0], ord_inf(z)=-1: restricted premise holds, all-place premise fails')
# Look for bare references to the two zero counting definitions and count guards and aliases.
hits=[]
for line in open('logs/files.txt'):
 p=line.strip()
 for i,l in enumerate((Path('../gln')/p).read_bytes().splitlines(),1):
  if b'ZeroCountLeDegree' in l:hits.append((p,i,l.strip().decode()))
for p,i,l in hits:print('reference',p,i,l[:115])
print('exact word ZeroCountLeDegree',sum(bool(re.search(r'\bZeroCountLeDegree\b',l)) for p,i,l in hits))
