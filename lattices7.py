"""All subgroups of (Z/p^2 Z)^n as finite lattice quotients.
Represent a subgroup by a bit set of its elements. Every finite-index
sublattice between p^2 A and A occurs; no Gaussian binomials used to enumerate."""
from itertools import product
from collections import defaultdict,Counter
from math import prod,comb
import csv
def bits(mask):
    while mask:
        j=mask&-mask
        yield j.bit_length()-1
        mask^=j
def gaussian(n,r,p):
    return prod(p**n-p**i for i in range(r))//prod(p**r-p**i for i in range(r))
def subset(x,y):return x&y==x
def enumerate_lattices(p,n):
    q=p*p
    V=list(product(range(q),repeat=n))
    ix={v:i for i,v in enumerate(V)}
    times=[ix[tuple((p*x)%q for x in v)] for v in V]
    add=[[ix[tuple((a+b)%q for a,b in zip(v,w))] for w in V] for v in V]
    def lift(x):
        m=0
        for i in bits(x):m |= 1<<times[i]
        return m
    def join(x,y):
        m=0
        for i in bits(x):
            for j in bits(y):m |= 1<<add[i][j]
        return m
    levels=[{1}]
    # Adjoin one cyclic quotient of order p. Enumerate one vector
    # per extension, skipping every element of previous extensions.
    for r in range(2*n):
        layer=set()
        for A in levels[-1]:
            done=A
            for i,t in enumerate(times):
                if (done>>i)&1 or not (A>>t)&1:continue
                B=A
                j=i
                for _ in range(p-1):
                    B|=sum(1<<add[j][a] for a in bits(A))
                    j=add[i][j]
                assert B.bit_count()==p**(r+1)
                layer.add(B)
                done|=B
        levels.append(layer)
    assert len(levels[-1])==1
    top=next(iter(levels[-1]))
    rank={a:i for i,s in enumerate(levels) for a in s}
    # For quotient type (p^2)^r + (p)^s the reduction and intersection
    # give the two subspaces. Lifts contribute p^(r*(n-r-s)).
    for k in range(2*n+1):
        expected=sum(gaussian(n,k-r,p)*gaussian(k-r,r,p)*p**(r*(n-k+r))
                     for r in range(k//2+1) if k-r<=n)
        assert expected==len(levels[k])
    scaled={a:lift(a) for a in rank}
    return V,rank,scaled,top,join
def test(p,n):
    V,rank,scaled,top,join=enumerate_lattices(p,n)
    down={a:[b for b in rank if subset(b,a) and subset(scaled[a],b)] for a in rank}
    checks=chains=removed=0
    for A,steps in down.items():
        # No paths omitted: the first step is always inside A.
        paths=Counter((rank[A]-rank[B],rank[B]-rank[C],C) for B in steps for C in down[B])
        chains+=sum(paths.values())
        for (i,j,C),v in paths.items():
            assert v==paths[j,i,C]
            # An intermediate B lies between C+pA and {x in A:px in C}.
            hi=rank[A]+rank[scaled[A]&C]-rank[scaled[A]]
            lo=rank[C]+rank[scaled[A]]-rank[scaled[A]&C]
            assert v==gaussian(hi-lo,rank[A]-i-lo,p)
            checks+=1
    bottom=down[scaled[top]]
    assert all(scaled[b]==1 for b in bottom)
    assert all(sum(rank[x]==j for x in bottom)==gaussian(n,j,p) for j in range(n+1))
    for C in bottom:
        if C==1:continue
        sums=Counter()
        wrong=Counter()
        for B in bottom:
            j=rank[B]
            assert (n-1)*j-j*(n-j)==2*comb(j,2)
            T=join(B,C)
            sums[T]+=(-1)**j*p**comb(j,2)
            wrong[T]+=(-1)**j
        assert all(x==0 for x in sums.values())
        removed+=sum(x!=0 for x in wrong.values())
    # If one drops the one-step restriction, the full cyclic p^2 interval
    # already gives 1 - 1 + p, not 0.
    cyc=next(x for x in rank if rank[x]==2 and scaled[x]!=1)
    assert sum((-1)**rank[B]*p**comb(rank[B],2) for B in rank if subset(B,cyc))==p
    return (p,n,len(rank),sum(map(len,down.values())),chains,checks,
            sum(sum(subset(c,t) for t in bottom) for c in bottom if c!=1),removed)
if __name__=='__main__':
    rows=[]
    for p,n in [(2,2),(2,3),(2,4),(3,2),(3,3),(5,2)]:
        rows.append(test(p,n))
        print(rows[-1],flush=True)
    with open('logs/seventh/lattices.csv','w') as f:
        w=csv.writer(f);w.writerow('p n groups steps chains comparisons fibers missing_power_fails'.split());w.writerows(rows)
    print('totals',*[sum(x) for x in list(zip(*rows))[2:]])

