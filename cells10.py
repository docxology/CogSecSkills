"""Partial-cell and permutation checks for the GLN matching argument."""
from models10 import *
from random import Random
from collections import Counter
rng=Random(13519)
def parts(n,t=()):
    if len(t)==n:
        yield t
    else:
        for c in range(max(t,default=0)+2):
            yield from parts(n,t+(c,))
def degrees(a,p):
    edges={(a[i],a[j]) for i,j in enumerate(p) if a[i] and a[j]}
    return [max(Counter(e[k] for e in edges).values(),default=0) for k in (0,1)]
rows=[]
for n in range(1,7):
    total=need=empty=joint=0
    S=list(parts(n))
    assert len(S)==[1,2,5,15,52,203,877][n]
    for p in permutations(range(n)):
        inv=[p.index(i) for i in range(n)]
        for a in S:
            d,e=degrees(a,p)
            assert degrees(a,inv)==[e,d]
            total+=1;need+=e>d;empty+=not(d or e)
            if n<=4:
                for b in S:
                    # Correlated factors on the SAME probability space.
                    w=[(x,y) if x*y else 0 for x,y in zip(a,b)]
                    u,v=degrees(w,p)
                    r,s=degrees(b,p)
                    assert u<=r*d and v<=e*s and w.count(0)<=a.count(0)+b.count(0)
                    joint+=1
    rows.append((n,total,need,empty,joint))
emit('entropy','size partial_partitions_times_perms inverse_needed empty paired_factors',rows)
# Two point-mass means at different input indices. Column i of f goes to p(i).
def mul(a,b,n):
    return sum(((act(a,act(b,1<<j,n),n)>>i)&1)<<(n*i+j) for i,j in product(range(n),repeat=2))
rows=[]
for n in range(1,7):
    perms=list(permutations(range(n)))
    S=list(parts(n)); tests=nonzero=proper=bad=cap=0
    def diag(t):return sum(1<<(n*i+i) for i in range(n) if t>>i&1)
    def D(u,v,x,y):return rank(mul(y,u,n)^mul(v,x,n),n)
    for _ in range(180):
        a=rng.choice(S); p=rng.choice(perms)
        C=[sum(1<<i for i in range(n) if a[i]==j) for j in range(1,max(a)+1)]
        def glue():
            return sum(rng.randrange(2)<<(n*i+j) for i,j in product(range(n),repeat=2) if a[i]==a[j]!=0)
        x,y=glue(),glue()
        def arrow():return sum(rng.randrange(2)<<(n*pi+i) for i,pi in enumerate(p))
        u,v=arrow(),arrow()
        total=0
        for j,k in product(C,repeat=2):
            def block(f):return mul(diag(k),mul(f,diag(j),n),n)
            d=D(block(u),block(v),x,y)
            if not any(j>>i&1 and k>>p[i]&1 for i in range(n)):assert d==0
            total+=d
        d=D(u,v,x,y)
        assert d<=total+4*a.count(0)
        nonzero+=d>0;proper+=d>total
        assert 2*(n-rank(x,n))==2*a.count(0)+sum(2*(j.bit_count()-rank(mul(diag(j),x,n),n)) for j in C)
        for B in range(1<<n):
            delta=sum(min((B&j).bit_count(),(j&~B).bit_count()) for j in C)
            value=D(diag(B),diag(B),x,x)
            assert value<=2*delta
            cap+=value==2*delta and delta>0
            bad+=value>delta
            tests+=1
    rows.append((n,180,nonzero,proper,tests,cap,bad))
emit('glue','size diagrams nonzero edge_needs_remainder indicators sharp non_doubled_fails',rows)
rows=[]
for n in range(1,6):
    N=2*n*n
    cases=prodcount=noisy=dependent=0
    for code in range(1<<N) if n<=2 else (rng.randrange(1<<N) for _ in range(10)):
        # q=1 for binary tables and 2 for half-integral entries.
        q=1 if n<=2 else 2
        f=[(code>>i)&1 if q==1 else rng.randrange(3) for i in range(N)]
        def W(i,j,v):return f[2*(i*n+j)+v]
        first=[0]*n;cross=[[0]*n for _ in range(n)]
        count=s=sq=noise=0
        for p in permutations(range(n)):
            for v in product((0,1),repeat=n):
                t=[W(i,p[i],v[p[i]]) for i in range(n)]
                for i,u in enumerate(t):
                    noise+=u*(q-u)
                    first[i]+=u
                    for j,x in enumerate(t):cross[i][j]+=u*x
                count+=1;s+=sum(t);sq+=sum(t)**2
        assert count==factorial(n)*2**n
        assert (noise+sq)*count-s*s<=n*count**2*q**2
        dep=False
        for i,j in permutations(range(n),2):
            assert (n-1)*count*cross[i][j]<=n*first[i]*first[j]
            dep |= count*cross[i][j]!=first[i]*first[j]
        dependent+=dep;cases+=1;prodcount+=count;noisy+=noise>0
    rows.append((n,cases,prodcount,noisy,dependent))
emit('slots','slots tables outcomes fractional dependent',rows)
