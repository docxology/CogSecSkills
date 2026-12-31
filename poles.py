"""One-place RealParameterPoleCombinatorics. All real coordinates in eighths."""
import csv
from collections import Counter
from itertools import product
E=[(0,0),(1,4),(-1,4)]
def tensor(a,b):return [(i+j,x+y) for i,x in a for j,y in b]
def orb(i,x):return [(i,x),(-i,x)] if i else [(0,x)]
def sym(i,x):return orb(i,x)+orb(i,-x)
def pc(a,s,dual=False):
    # w=(i,x), pole iff s+x+|i|/2 is a nonpositive integer.
    return sum(u<=0 and u%8==0 for i,x in a for u in [(8-s-x if dual else s+x)+4*abs(i)])
def proj(a):return sorted(x+4*i for i,x in a)
def narrow(a):
    # Input symmetric under each sign separately. Pair opposite projections
    # for summands at or beyond the edge of the strip.
    out=[w for w in a if abs(w[1])<4]
    high=Counter(proj([w for w in a if abs(w[1])>=4]))
    while high:
        u=min(high)
        high[u]-=1
        if high[u]==0:del high[u]
        v=next((v for v in sorted(high,reverse=True) if (u-v)%8==0 and abs(u+v)<8),None)
        if v is None:return
        high[v]-=1
        if high[v]==0:del high[v]
        out+=[((u-v)//8,(u+v)//2),((v-u)//8,(u+v)//2)]
    assert proj(out)==proj(a) and all(abs(x)<4 for i,x in out)
    assert sorted(out)==sorted((-i,x) for i,x in out)
    return out
# Isolate the boundary corrections, including points outside the strip.
point=delta=0
for i,t in product(range(-9,10),range(-80,81)):
    w=[(i,t)]
    for dual in [False,True]:
        l=pc(tensor(w,[(0,0),(0,8)]),0,dual)
        r=pc(tensor(w,E[1:]),0,dual)
        assert l==r+int(i==t==0)
        delta+=l!=r
        point+=1
rows=[]
for m,u,v in product(range(5),range(1,4),range(1,4)):
    s0=u+v
    if s0<4:continue
    C,D=sym(m,u),sym(m,v)
    A=narrow(tensor(C,D))
    if A is None:continue
    x=(m,-u)
    assert x in C and (-m,-v) in D
    tail=[w for w in tensor(tensor([x],D),[(-i,-t-8) for i,t in E]) if s0+w[1]>-8]
    assert all(-8<s0+t<0 for i,t in tail)
    base=tensor(A,E)
    Y=base+tail
    assert all(-16<t<8 for i,t in Y)
    W=[p for i,t in Y for p in orb(i,t)]
    W0=[p for i,t in base for p in orb(i,t)]
    assert pc(tensor(W,[(0,0),(0,8)]),s0)<=tensor(W,E[1:]).count((0,-s0))
    for n,z in product(range(5),range(4)):
        p=sym(n,z)
        X=narrow(tensor(D,p))
        if X is None:continue
        a,b=tensor(A,p),tensor(C,X)
        assert proj(a)==proj(b)
        h=Counter(tensor(W,p))
        h0=Counter(tensor(W0,p))
        # Potentially nonzero left sides have 0 < s < 1 in eighths.
        for dual,s in [(False,s) for s in range(4,8)]+[(True,s) for s in range(1,5)]:
            target=(0,-s)
            bonus=p.count((0,s0-s))
            left=pc(a,s,dual)+bonus
            right=pc(b,s,dual)+h[target]
            assert left<=right
            assert pc(a,s)-pc(a,s,True)==pc(b,s)-pc(b,s,True)
            rows.append((m,u,v,n,z,s,int(dual),bonus,left,right,int(left>pc(b,s,dual)+h0[target])))
assert rows
with open('logs/sixth/poles.csv','w') as f:
    w=csv.writer(f)
    w.writerow('m u v n z s dual bonus lhs rhs tail_omitted_fails'.split())
    w.writerows(rows)
print('point checks, missing delta failures',point,delta)
print('parameter sets, comparisons, midpoint, positive left, positive bonus, omitted tail failures',len(rows)//8,len(rows),sum(r[5]==4 for r in rows),sum(r[8]>0 for r in rows),sum(r[7]>0 for r in rows),sum(r[-1] for r in rows))
print('first omission failure',next((r for r in rows if r[-1]),None))

