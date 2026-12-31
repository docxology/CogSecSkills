"""Certificate search for matrix-unit letter spaces up to size four.
Masks mark forbidden blocks. Row and column symmetries are independent."""
from itertools import product, permutations
from fractions import Fraction as Q
from functools import lru_cache
from collections import Counter
from pathlib import Path
import csv
out=Path("logs/twelve")
def flags(n):
    # generic subspaces over an infinite field by disjoint Vandermonde columns
    for h in range(1,5):
        for u in product(range(h+1),repeat=n):
            cost=tuple(sum(max(0,min(d,h-sum(u[j] for j in range(n) if not x>>j&1))) for k,d in enumerate(u) if x>>k&1) for x in range(1<<n))
            yield h,u,cost

def split(n,H,strict):
    # A tuple in ascending order of potentials. For each earlier e, later f,
    # the block row(e), col(f) must be allowed.
    choices={}
    def visit(seq,mask,available):
        if mask:
            if mask in choices:return
            choices[mask]=seq
        while available:
            bit=available&-available
            e=bit.bit_length()-1
            available-=bit
            r,c=divmod(e,n)
            ok=sum(1<<f for f in range(n*n) if not (H>>(r*n+f%n)&1) and
                     (not strict or not (H>>(f//n*n+c)&1)))
            visit(seq+(e,),mask|bit,(H^mask)&ok&compatible(seq))
    @lru_cache(None)
    def compatible(seq):
        mask=H
        for e in seq:
            mask &= sum(1<<f for f in range(n*n) if not (H>>(e//n*n+f%n)&1) and
                     (not strict or not (H>>(f//n*n+e%n)&1)))
        return mask
    visit((),0,H)
    bybit={1<<e:sorted([m for m in choices if m>>e&1],key=int.bit_count,reverse=True) for e in range(n*n)}
    @lru_cache(None)
    def dp(mask):
        if not mask:return ()
        return min(((choices[m],)+dp(mask^m) for m in bybit[mask&-mask] if mask&m==m),key=len)
    return dp(H)
def solve(n):
    a=list(flags(n));limit=(1<<n)-1
    perms=list(permutations(range(n)))
    remap=[[sum(1<<p[j] for j in range(n) if x>>j&1) for x in range(limit+1)] for p in perms]
    seen=set()
    for H in range(1<<(n*n)):
        if H in seen:continue
        rows=[H>>(i*n)&limit for i in range(n)]
        orbit={sum(m[rows[pr[i]]]<<(n*i) for i in range(n)) for m in remap for pr in perms}
        seen.update(orbit)
        raw=max(sum(t[x] for x in rows) for h,u,t in a if h==1)
        value,h,u=max((Q(sum(t[x] for x in rows),h),-h,u) for h,u,t in a)
        b=split(n,H,False)
        c=split(n,H,True)
        assert raw<=value<=len(b)<=len(c)
        yield [n,H,len(orbit),raw,-h,''.join(map(str,u)),str(value),len(b),len(c),repr(b),repr(c)]
    assert len(seen)==1<<(n*n)
with (out/'patterns.csv').open('w',newline='') as f:
    w=csv.writer(f)
    w.writerow('n missing orbit rectangle dim sizes lower upper exact_upper groups exact_groups'.split())
    for n in range(1,5):
        rows=list(solve(n))
        w.writerows(rows)
        print(n,len(rows),sum(x[2] for x in rows),sum(x[2] for x in rows if Q(x[6])>x[3]),sum(x[2] for x in rows if Q(x[6])<x[7]),sum(x[2] for x in rows if x[7]<x[8]))
        print(Counter((x[6],x[7]) for x in rows if Q(x[6])<x[7]))
