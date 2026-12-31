"""Nonlinear systems. Symbolic fraction-free elimination, including p <= rank."""
from sympy import GF,__version__
from sympy.polys.matrices import DomainMatrix as DM
from random import Random
import csv, collections
rng=Random(20261231)
out=[]
for p,r in [(2,1),(2,2),(2,3),(3,1),(3,2),(3,3),(5,1),(5,2),(5,3),(7,2)]:
 R=GF(p).poly_ring("x");x,=R.gens
 T=GF(p).poly_ring("t");t,=T.gens
 def poly(deg=3):
  return sum((x**j*rng.randrange(p) for j in range(deg+1)),R.zero)
 def mat(deg):
  return DM.from_list([[poly(deg) for j in range(r)] for i in range(r)],R)
 def deriv(M):
  return DM.from_list([[a.diff(0) for a in row] for row in M.to_list()],R)
 def check(q,A,k):
  assert q
  H=DM.eye(r,R).to_dense()
  for j in range(p):
   H=deriv(H).scalarmul(q)-H.scalarmul(q.diff(0)*j)+H.matmul(A)
  van=H.is_zero_matrix
  # compute the image of each monomial vector under q d/dx - A, reducing x^p = t
  M=[[T.zero for i in range(p*r)] for j in range(p*r)]
  for i,row in enumerate(A.to_list()):
   for j,a in enumerate(row):
    for h in range(p):
     f=x**h
     y=(q*f.diff(0) if i==j else R.zero)-a*f
     for (power,),coeff in y.items():
      v,e=divmod(power,p)
      M[i*p+e][j*p+h]+=t**v*int(coeff)
  rank=len(DM.from_list(M,T).rref_den(method="FF")[2])
  z=p*r-rank
  assert z<=r and (z==r)==van and (k!='constructed' or van),(p,r,q,A,z,van,k)
  out.append((p,r,k,q.degree(),z,int(van)))
 for i in range(12):
  q=poly()+x**4;A=mat(4)
  check(q,A,'random')
  Y=mat(2)
  while not Y.det():Y=mat(2)
  # q Y' = A Y, with an added common factor at the origin.
  q=Y.det()*x**2
  adj=DM.from_list([[((-1)**(i+j))*Y.extract([k for k in range(r) if k!=j],[k for k in range(r) if k!=i]).det() for j in range(r)] for i in range(r)],R) if r>1 else DM.eye(r,R).to_dense()
  A=deriv(Y).matmul(adj).scalarmul(x**2)
  assert deriv(Y).scalarmul(q)==A.matmul(Y)
  check(q,A,'constructed')
  check(q,A+DM.eye(r,R).to_dense(),'shifted')
with open('logs/nonlinear.csv','w') as f:
 w=csv.writer(f);w.writerow(['p','rank','mode','q_degree','nullity','vanishing']);w.writerows(out)
print('SymPy',__version__,'seed 20261231',len(out),'systems',sum(m[0]<=m[1] for m in out),'with p <= rank')
print(collections.Counter((m[2],m[5]) for m in out))
