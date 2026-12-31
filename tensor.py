"""Checks of C19907-13 for diagonal unramified data. Integer arithmetic."""
from pathlib import Path
from itertools import product,combinations,combinations_with_replacement
from math import gcd,prod
from collections import Counter
import csv,random
S=Path('../gln/Challenge.lean').read_text().splitlines()
assert 'powerSum (j / j.gcd' in S[19908]
assert 'Polynomial.nthRoots 2' in S[19911] and 'exterior 2 a' in S[19912]
rng=random.Random(12401)
def partitions(n,lo=1):
 if not n: yield ()
 for k in range(lo,n+1):
  for tail in partitions(n-k,k):yield (k,)+tail
# Trace by direct matrix action on each elementary tensor, with one weighted
# wrap in each cycle. No gcd or cycle-count shortcut in the oracle.
def trace(fs,alph,s=1):
 r=len(alph[0]);res=[0]*13
 moves=[]
 for i,f in enumerate(fs):
  offset=len(moves)
  for j in range(f):moves.append((offset+(j+1)%f,i if j==f-1 else None))
 for v in product(range(r),repeat=len(moves)):
  a=v;k=1
  for j in range(13):
   if a==v: res[j]+=k
   b=[0]*len(a);k*=s
   for h,(l,idx) in enumerate(moves):
    b[l]=a[h]
    if idx is not None:k*=alph[idx][a[h]]
   a=tuple(b)
 return res
def ps(a,j):return sum(x**j for x in a)
def formula(fs,alph,j):
 return prod(ps(a,j//gcd(j,f))**gcd(j,f) for f,a in zip(fs,alph))
def ext(a):return [x*y for x,y in combinations(a,2)]
def asai(a,s,j):
 return ps([s*x for x in a],j)+(2*ps(ext(a),j//2) if j%2==0 else 0)
counts=Counter();rows=[]
for n in range(1,7):
 for fs in partitions(n):
  for r in range(4):
   for rep in range(2):
    xs=[[1 if not rep else rng.choice([-3,-2,-1,1,2,3]) for _ in range(r)] for _ in fs]
    for j,t in enumerate(trace(fs,xs)):
     z=formula(fs,xs,j)
     assert z==t,(fs,xs,j,z,t)
     counts['tensor']+=1
     counts['omit_gcd_detected']+=int(t!=prod(ps(a,j) for a in xs))
    rows.append((fs,r,rep,13))
# Inert quadratic action: s times the weighted factor swap.
# Split: use the two factor cycles. Ramified: the diagonal Frobenius
# action on the inertia-fixed symmetric or alternating square.
for r in range(5):
 for a in product((-2,1,2),repeat=r):
  for s in (-1,1):
   for j,t in enumerate(trace((2,),[a],s)):
    assert asai(a,s,j)==t
    counts['inert']+=1
    counts['wrong_sign_detected']+=int(asai(a,-s,j)!=t)
   expected=Counter(x*y for x,y in (combinations_with_replacement(a,2) if s==1 else combinations(a,2)))
   actual=Counter(ext(a)+([x*x for x in a] if s==1 else []))
   assert actual==expected
   counts['ramified']+=1
   # Independent trace of (1+s swap)/2 times the j-th diagonal action.
   for j in range(13):
    lhs=sum((u*v)**j*(1+s*(i==l)) for i,u in enumerate(a) for l,v in enumerate(a))
    assert lhs==2*ps(actual.elements(),j)
    counts['ramified_projector']+=1
   counts['drop_multiplicity_detected']+=int(Counter(set(actual))!=expected)
  b=tuple(reversed([-x for x in a]))
  for j,t in enumerate(trace((1,1),[a,b])):
   assert ps([u*v for u in a for v in b],j)==t
   counts['split']+=1
with open('logs/third/tensor.csv','w') as f:
 w=csv.writer(f);w.writerow(['cycle_lengths','rank','sample','powers']);w.writerows(rows)
print('seed 12401, profiles',len(rows),'including repeated roots, powers 0..12')
print(dict(counts))
print('comparisons',sum(v for k,v in counts.items() if not k.endswith('detected')),'disagreements 0')
assert all(counts[k] for k in ('omit_gcd_detected','wrong_sign_detected','drop_multiplicity_detected'))
