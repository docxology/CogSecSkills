"""Exact tests of the geometric averaging construction. Python standard library only."""
from pathlib import Path
from itertools import product, permutations, combinations_with_replacement
from math import prod,comb,factorial
from fractions import Fraction as F
from functools import lru_cache
from random import Random
import csv
D=Path('logs/ninth')
def emit(name,cols,rows):
    with (D/(name+'.csv')).open('w',newline='') as f:
        w=csv.writer(f)
        w.writerow(cols.split())
        w.writerows(rows)
    print(name,len(rows),[sum(c) for c in zip(*rows)])

def mul(a,b,p):
    t=[0]*(len(a)+len(b)-1)
    for i,u in enumerate(a):
        for j,v in enumerate(b):t[i+j]=(t[i+j]+u*v)%p
    return t
def form(l,p):
    f=[1]
    for a in l:f=mul(f,a,p)
    return f
def shift(f,c,p):
    return [sum(f[k]*comb(k,j)*pow(c,k-j,p) for k in range(j,len(f)))%p for j in range(len(f))]
rows=[]
for p in [2,3,5,7]:
    # Representatives of nonzero projective linear forms, with constants.
    xs=[(1,0)]+[(a,1) for a in range(p)]
    for n in range(1,7):
        samples=ok=repeats=blocked=drops=signbad=0
        for factors in combinations_with_replacement(xs,n):
            samples+=1
            f=form(factors,p)
            assert len(f)==n+1
            good=0
            for c in range(p):
                v=[(a+b*c)%p for a,b in factors]
                if 0 in v:continue
                good+=1
                ok+=1
                t=[-b*pow(u,-1,p)%p for (a,b),u in zip(factors,v)]
                assert all((u*(1+c*ti)%p,-u*ti%p)==(a,b) for (a,b),u,ti in zip(factors,v,t))
                g=shift(f,c,p)[::-1]
                assert g==[prod(v)*x%p for x in form([(-z,1) for z in t],p)]
                repeats+=len(set(t))<n
                signbad+=g!=[prod(v)*x%p for x in form([(z,1) for z in t],p)]
                if not f[-1]:
                    drops+=1
                    assert g[-1]!=0 and not g[0]
            assert good==p-len({-a%p for a,b in factors if b})
            blocked+=not good
        if n<p:assert blocked==0
        rows.append((p,n,samples,ok,repeats,blocked,drops,signbad))
emit('charts','prime degree forms charts repeated no_shift degree_drop wrong_sign',rows)

# Verify the ordered splitting algebra on the affine monic chart by computing
# its homogeneous quotient at elementary-symmetric values zero over F_p.
# Relations are all monomial multiples of e1,...,en; rank computed from scratch.
@lru_cache(None)
def mon(n,d):
    if n==1:return [(d,)]
    return [(k,)+t for k in range(d+1) for t in mon(n-1,d-k)]
def rank_mod(rows,p):
    piv={}
    for row in rows:
        while row:
            j=max(row)
            if j not in piv:
                inv=pow(row[j],-1,p)
                piv[j]={i:(a*inv)%p for i,a in row.items()}
                break
            x=row[j]
            for i,v in piv[j].items():
                a=(row.get(i,0)-x*v)%p
                if a:row[i]=a
                else:row.pop(i,None)
    return len(piv)
from itertools import combinations
def relations(n,d,m):
    for r in range(1,min(d,n)+1):
        for b in mon(n,d-r):
            yield {m[tuple(a+(i in J) for i,a in enumerate(b))]:1 for J in combinations(range(n),r)}
rows=[]
for n in range(1,6):
    for p in (2,3,5,7):
        expected=form([],p)
        for k in range(1,n+1):expected=mul(expected,[1]*k,10**10)
        got=[]
        for d in range(1+len(expected)):
            m={t:i for i,t in enumerate(mon(n,d))}
            got.append(len(m)-rank_mod(relations(n,d,m),p))
        assert got==expected+[0] and sum(got)==factorial(n)
        rows.append((p,n,len(got),sum(got),int(p<=n)))
emit('collision','prime degree graded_parts dimension characteristic_divides_factorial',rows)

# Compute the product of (1-product(1-u_i)) for a row family in the square-zero ring.
# Compare with a separate permutation count and direct alternating finite differences.
def subsets(s):
    t=s
    while t:
        yield t
        t=(t-1)&s
def sqzero(J):
    r={0:1}
    for s in J:
        v={}
        for i,c in r.items():
            for t in subsets(s&~i):
                v[i|t]=v.get(i|t,0)+c*(-1)**(t.bit_count()+1)
        r={i:c for i,c in v.items() if c}
    return r
def perm(J):
    return sum(all(j>>k&1 for j,k in zip(J,a)) for a in permutations(range(len(J))))
def mixed(J):
    n=len(J)
    val=0
    for a in range(1<<n):
        v=[sum((j>>k)&1 for i,j in enumerate(J) if (a>>i)&1) for k in range(n)]
        val+=(-1)**a.bit_count()*(prod(x+2 for x in v)+sum(v))
    return val
rng=Random(381276)
rows=[]
for n in range(8):
    good=multi=no_diag=fail=trials=0
    if n<=3:cases=product(range(1<<n),repeat=n)
    elif n==4:cases=product(*[[x for x in range(16) if x>>i&1] for i in range(n)])
    else:cases=[tuple(rng.randrange(1<<n)|1<<j for j in range(n)) for _ in range(65)]
    base=mixed([1<<i for i in range(n)])
    for J in cases:
        trials+=1
        diag=all(x>>j&1 for j,x in enumerate(J))
        N=perm(J)
        assert sqzero(J)==({(1<<n)-1:N} if N else {})
        assert mixed(J)==N*base
        if diag:
            good+=1
            assert N>=1
            multi+=N>1
        else:
            no_diag+=1
            fail+=N==0
    rows.append((n,trials,good,multi,no_diag,fail))
emit('blocks','s families covered excess_multiplicity outside_hypothesis missing_matching',rows)
# Dropping affine second differences breaks the conclusion even with diagonal.
# Use phi=1 at (1,0), zero elsewhere and both blocks equal to {0,1}.
def alt(J):
    return sum((-1)**i.bit_count() for i in range(4) if tuple(sum((J[j]>>k)&1 for j in range(2) if i>>j&1) for k in range(2))==(1,0))
assert alt((1,2))==-1 and alt((3,3))==0
print('Non-affine control gives 1 <= 0, false as required.')

