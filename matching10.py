"""Further exact controls for the matching-to-diagram step."""
from models10 import *
from random import Random
rng=Random(101405)
def mul(a,b,n):
    y=0
    for k in range(n):
        v=act(a,act(b,1<<k,n),n)
        for i in range(n):y|=((v>>i)&1)<<(n*i+k)
    return y
def mask(n,x):return sum(1<<(n*i+i) for i in range(n) if x>>i&1)
def err(m,n,u,v):return u+v-2*rank(m,n)
rows=[]
for n in range(1,5):
    I=mask(n,(1<<n)-1)
    # All coordinate corners in dimension <=3. Also oblique idempotents via conjugation.
    def init():
        z=I;r=I
        for _ in range(n+1):
            a=rng.randrange(n);b=rng.randrange(n)
            if a==b:continue
            t=I^(1<<(a*n+b))
            z=mul(z,t,n);r=mul(t,r,n)
        assert mul(z,r,n)==I
        return z,r
    def project(z,r,k):return mul(z,mul(mask(n,k),r,n),n)
    count=changes=high=cornerbad=oblique=0
    for f in range(1<<(n*n)) if n<=3 else [rng.randrange(1<<16) for _ in range(2000)]:
        for i in range(2**n) if n<=3 else [rng.randrange(16)]:
            for j in range(2**n) if n<=3 else [rng.randrange(16)]:
                if n==4:
                    P=project(*init(),i);Qm=project(*init(),j)
                    oblique+=P!=mask(n,i) or Qm!=mask(n,j)
                else:P=mask(n,i);Qm=mask(n,j)
                fp=mul(f,P,n);qf=mul(Qm,f,n)
                corner=mul(Qm,fp,n)
                bad=rank(fp^qf,n)
                loss=err(corner,n,i.bit_count(),j.bit_count())-err(f,n,n,n)
                assert loss<=2*bad
                cornerbad+=loss>bad
                # Project onto the two matching blocks; in char 2 subtraction is XOR.
                g=corner^mul(I^Qm,mul(f,I^P,n),n)
                assert mul(g,P,n)==mul(Qm,g,n)
                assert rank(g^f,n)<=2*bad
                assert err(g,n,n,n)<=err(f,n,n,n)+2*rank(g^f,n)
                changes+=g!=f;high+=err(g,n,n,n)>err(f,n,n,n)+rank(g^f,n)
                count+=1
    rows.append((n,count,changes,cornerbad,high,oblique))
emit('correction','n corners changed single_corner_cost_fails single_iso_cost_fails oblique',rows)
# Fixed common shift, including zero weights before padding and near powers of two.
rows=[]
for n in range(1,11):
    total=good=bad=zero=0
    for v in range(1,11):
        for trial in range(25):
            M=[Q(rng.randrange(7),2**rng.randrange(11)) for _ in range(v)]
            zero+=0 in M
            c=sum(M)
            m=[(t+Q(1,v))/(c+1) for t in M]
            assert sum(m)==1 and min(m)>0
            l=[(x.denominator//x.numerator).bit_length()-1 for x in m]
            assert all(2**k<=1/x<2**(k+1) for k,x in zip(l,m))
            assert all(sum((k+u)//n for u in range(n))==k for k in l)
            d=rng.randrange(6)
            edges=[]
            for _ in range(d):
                t=list(range(v));rng.shuffle(t)
                edges.extend(enumerate(t))
            costs=[]
            for u in range(n):
                J=[(a+u)//n for a in l]
                N=[2**max(0,j*n-u) for j in J]
                assert all(a*x<=1 for a,x in zip(N,m))
                assert sum(Q(1,a) for a in N)<=2**(n+1)
                costs.append(sum(min(m[i],m[j]) for i,j in edges if J[i]!=J[j]))
            assert sum(costs)<=4*d and min(costs)<=Q(4*d,n)
            total+=1;good+=min(costs)<max(costs);bad+=costs[0]>Q(4*d,n)
    rows.append((n,total,good,bad,zero))
emit('shifts','width diagrams shift_matters fixed_zero_exceeds padded',rows)
# Deliberately straddle a dyadic boundary, normalizing to unit mass.
rows=[]
for n in range(5,19):
    N=2**n
    a,b=Q(15,16*N),Q(17,16*N)
    assert 1/a>=N and 1/b<N and (a+b)*(N//2)==1
    # N vertices, disjoint pairs with two arrows, d=1. Every arrow has cost a.
    costs=[a*N*int((n+u)//n != (n-1+u)//n) for u in range(n)]
    assert costs[0]>Q(4,n) and all(c==0 for c in costs[1:])
    rows.append((n,N,len(costs)-1))
emit('boundary','width vertices passing_shifts',rows)
