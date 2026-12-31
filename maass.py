"""Exact formal sum identities for C24892–94, C24954–55, C24963.
Index by integer triples before applying any Dirichlet character.
"""
from collections import Counter
from math import gcd,isqrt
from functools import cache
from pathlib import Path
import csv
s=Path('../gln/Challenge.lean').read_text().splitlines()
assert 'n.divisorsAntidiagonal' in s[24892] and 'χ ad.1' in s[24892]
assert 'maassHecke χ (p * n)' in s[24954] and 'χ p' in s[24954]
assert '(m.gcd n).divisors' in s[24962]
@cache
def divs(n):
 return [a for a in range(1,n+1) if n%a==0]
@cache
def op(n):
 return [(a,n//a,b) for a in divs(n) for b in range(n//a)]
# T_m T_n f. After multiplication by sqrt(mn) each key (u,v)
# represents chi(u) f((u*z+v)/(mn/u)); v reduced by periodicity.
def compose(m,n):
 return Counter((a*c,(c*b+d*t)%(d*e)) for a,d,b in op(m) for c,e,t in op(n))
def predicted(m,n,broken=False):
 terms=Counter()
 for k in divs(gcd(m,n)):
  for a,d,b in op(m*n//(k*k)):
   terms[k*a,k*b]+=1 if broken else k
 return terms
# Character modulo 5 of order four and imprimitive lift modulo 20.
# (1,i,-i,-1) in the order 1,2,3,4 mod 5.
def chi(u,N):
 return 0 if gcd(u,N)>1 else (0,1,1j,-1j,-1)[u%5]
def evaluate(terms,N):
 out={}
 for (u,v),multiplicity in terms.items():
  if gcd(u,N)>1:continue
  phase= [0,1,1j,-1j,-1]
  out[u,v]=multiplicity*phase[u%5]
 return out
tests=Counter();cases=[]
for m in range(1,49):
 for n in range(1,49):
  left=compose(m,n)
  r=predicted(m,n)
  assert left==r,(m,n)
  tests['all']+=1
  tests['terms']+=sum(left.values())
  tests['repeated_divisor']+=gcd(m,n)>1
  tests['bad_scaling_detected']+=left!=predicted(m,n,True)
  if m>1 and len(divs(m))==2:
   t=Counter((a,b) for a,d,b in op(m*n))
   extra=Counter({(m*a,m*b):m for a,d,b in op(n//m)}) if n%m==0 else Counter()
   assert left==t+extra
   tests['prime_relation']+=1
   for level in (5,20):
    value=evaluate(left,level)
    rhs=evaluate(t,level)
    if not n%m:
     for a,d,b in op(n//m):
      weight=m*chi(m,level)*chi(a,level)
      if weight:rhs[m*a,m*b]=rhs.get((m*a,m*b),0)+weight
    assert value==rhs
    if not n%m and chi(m,level)!=1:
     mutant=evaluate(t,level)
     for a,d,b in op(n//m):
      weight=m*chi(a,level)
      if weight:mutant[m*a,m*b]=mutant.get((m*a,m*b),0)+weight
     assert value!=mutant
     tests['missing_character_detected']+=1
    if not level%m and not n%m:
     assert value==evaluate(t,level)
     tests['ramified_repeated']+=1
    if level%m and not n%m:
     assert value!=evaluate(t,level)
     tests['unramified_repeated']+=1
    tests['character_cases']+=1
  cases.append([m,n,gcd(m,n),len(left),sum(left.values())])
# One mixed translation at the first nontrivial composite pair.
assert compose(2,4)[2,2]==3
with open('logs/fourth/hecke.csv','w') as f:
 w=csv.writer(f);w.writerow(['m','n','gcd','distinct_keys','composed_terms']);w.writerows(cases)
print(dict(tests))
print('m=n=2',sorted(compose(2,2).items()))
print('all exact comparisons passed')
