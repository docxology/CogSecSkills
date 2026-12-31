"""Noncommutative Capelli column determinant on tensor powers, exact integers."""
from itertools import product,permutations
from collections import Counter
import csv
def unit(x,a,b):
    for j,y in enumerate(x):
        if y==b:
            yield x[:j]+(a,)+x[j+1:]
def act(v,a,b):
    w=Counter()
    for x,c in v.items():
        for y in unit(x,a,b): w[y]+=c
    return w
def clean(v):return {x:c for x,c in v.items() if c}
def scaled(v,s):return clean({x:c*s for x,c in v.items()})
def plus(u,v):
    w=Counter(u)
    w.update(v)
    return clean(w)
def cas(n,x):
    w=Counter()
    for a,b in product(range(n),repeat=2):
        w.update(act(act({x:1},b,a),a,b))
    return clean(w)
def swaps(n,x):
    w=Counter({x:n*len(x)})
    for a in range(len(x)):
        for b in range(a):
            y=list(x)
            y[a],y[b]=y[b],y[a]
            w[tuple(y)]+=2
    return clean(w)
def column(n,x,rev=False):
    # det_col(t I + 2D + 2rho); highest power is t^n.
    total=Counter()
    for s in permutations(range(n)):
        sign=(-1)**sum(s[a]>s[b] for a in range(n) for b in range(a+1,n))
        v={(x,0):sign}
        for b in (range(n) if rev else reversed(range(n))):
            a=s[b]
            w=Counter()
            for (y,k),c in v.items():
                for z in unit(y,a,b): w[z,k]+=2*c
                if a==b:
                    w[y,k]+=c*(n-1-2*b)
                    w[y,k+1]+=c
            v=clean(w)
            if not v:break
        total.update(v)
    return [clean({y:c for (y,k),c in total.items() if k==n-i}) for i in range(n+1)]
def expected(n,x,omega):
    # e1=degree, 4*sum rho^2 = (n^3-n)/3
    twice=[n-1-2*i for i in range(n)]
    shift=sum(a*a for a in twice)
    assert sum(twice)==0 and 3*shift==n**3-n
    return plus({x:(4*len(x)**2-shift)//2},scaled(omega,-2))
out=[]
for n in range(1,6):
    for d in range(4):
        allc={}
        mism=0
        for x in product(range(n),repeat=d):
            w=cas(n,x)
            assert w==swaps(n,x)
            c=column(n,x)
            assert c[0]=={x:1} and c[1]==scaled({x:1},2*d)
            goal=expected(n,x,w)
            assert (c[2] if n>=2 else {})==goal
            if n>=2:mism+=column(n,x,True)[2]!=goal
            allc[x]=c
        # Check centrality for EVERY coefficient against every generator.
        checks=0
        for x,c in allc.items():
            for a,b in product(range(n),repeat=2):
                for k,t in enumerate(c):
                    z=Counter()
                    for y in unit(x,a,b):z.update(allc[y][k])
                    assert clean(act(t,a,b))==clean(z)
                    checks+=1
        out.append((n,d,len(allc),len(allc)**2,checks,mism))
with open('logs/sixth/casimir.csv','w') as f:
    w=csv.writer(f)
    w.writerow(('rank','tensor_degree','basis_vectors','matrix_entries','centrality_checks','reversal_fails'))
    w.writerows(out)
print('blocks',len(out),'vectors, matrix entries per operator, commutator tests, reversals detected:',[sum(z) for z in list(zip(*out))[2:]])
assert all(r[-1]>0 for r in out if r[0]>1 and r[1]>0)
print('minimal example',column(2,(0,))[2],column(2,(0,),True)[2])
