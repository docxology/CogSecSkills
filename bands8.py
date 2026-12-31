"""Independent small-period determinants, phase orientation and averaging controls."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import product,permutations
from math import prod
from pathlib import Path
import csv, random
out=Path("logs/eighth")
rng=random.Random(370102)
def save(name,header,rows):
    with (out/(name+".csv")).open('w',newline='') as f:
        wr=csv.writer(f)
        wr.writerow(header.split())
        wr.writerows(rows)
    print(name,len(rows),list(map(sum,zip(*rows))))
def tidy(z):return {k:v for k,v in z.items() if v}

# Coefficients of x^i z^j, z invertible. Expand det(xI-J) by subsets of used columns.
def det(w,d,drop=False):
    n=len(w)
    r={0:{(0,0):1}}
    for i in range(n):
        s=defaultdict(lambda:defaultdict(int))
        terms=[(i,1,1,0),(i,-d[i],0,0),((i-1)%n,-w[i-1],0,-int(i==0)),
            ((i+1)%n,-w[i],0,int(i==n-1))]
        if drop and i==n-1:terms.pop()
        for mask,p in r.items():
            for j,c,a,b in terms:
                if mask>>j & 1:continue
                sign=(-1)**((mask>>(j+1)).bit_count())
                t=s[mask|1<<j]
                for (u,v),coef in p.items(): t[u+a,v+b]+=sign*c*coef
        r={m:tidy(p) for m,p in s.items() if tidy(p)}
    return r[(1<<n)-1]

# Numerator of tr of the ordered product acting on (u_j, u_{j-1}).
def transfer(w,d,wrong=False):
    n=len(w)
    trace=defaultdict(int)
    for seed in (0,1):
        a,b=({0:1},{}) if seed==0 else ({},{0:1})
        for j in range(1,n+1):
            c=defaultdict(int)
            for k,v in a.items():
                c[k+1]+=v
                c[k]-=d[j%n]*v
            for k,v in b.items():c[k]-=w[(j-int(not wrong))%n]*v
            a,b=tidy(c),{k:w[j%n]*v for k,v in a.items()}
        for k,v in (a,b)[seed].items():trace[k,0]+=v
    trace[0,1]=trace[0,-1]=-prod(w)
    return tidy(trace)
rows=[]
for n in range(1,13):
    cases=set()
    if n<=4:
        cases.update(product(product((-2,-1,1,2),repeat=n),product((-1,1),repeat=n)))
    for _ in range(64):
        cases.add((tuple(rng.choice((-5,-3,-2,-1,1,2,3,5)) for _ in range(n)),tuple(rng.randint(-6,6) for _ in range(n))))
    cases.add(((1,)*n,(0,)*n))
    signed=bad=zero=lost=0
    for w,d in sorted(cases):
        a=det(w,d)
        assert a==transfer(w,d) and a[n,0]==1
        signed+=int(min(w)<0)
        bad+=a!=transfer(w,d,True)
        lost+=a!=det(w,d,True)
        cut=w[:-1]+(0,)
        c=det(cut,d)
        assert c==transfer(cut,d) and all(y==0 for x,y in c)
        zero+=1
    rows.append((n,len(cases),signed,bad,lost,zero))
save("bands","period tested signed wrong_index_detected dropped_edge_detected cut_phase_independent",rows)

# Exact phase coordinates in R/Z. Enumerate every left orbit in S4 and S5.
def compose(a,b):return tuple(a[i] for i in b)
rows=[]
for n in [4,5]:
    group=list(permutations(range(n)))
    for h in group:
        k={}
        for x in group:
            if x in k:continue
            i=0
            while x not in k:
                k[x]=i
                x=compose(h,x)
                i+=1
            assert k[x]==0
        for t in [F(0),F(1,2),F(2,7),F(-4,15),F(11,13),F(8,5)]:
            r=F((t*i)//1,i)
            assert 0<=t-r<F(1,i)
            phase=lambda x:(r*k[x])%1
            wrong=rev=0
            for x in group:
                assert (phase(compose(h,x))-phase(x)-r)%1==0
                wrong+=(phase(compose(x,h))-phase(x)-r)%1!=0
                rev+=(phase(compose(h,x))-phase(x)+r)%1!=0
            rows.append((n,i,len(group),wrong,rev))
save("phases","degree order tested wrong_side_detected inverse_detected",rows)

# Infinite family: Rademacher sign in bit n. Every fixed cylinder on earlier bits
# has exact zero mean pairing, while the moving test and square remain visible.
rows=[]
for n in range(1,16):
    samples=1<<n
    f=[(-1)**(x>>(n-1)) for x in range(samples)]
    for k in range(n):
        assert all(sum(f[j::1<<k])==0 for j in range(1<<k))
    assert 2*sum(x for x in f if x>0)==samples and sum(x*x for x in f)==samples
    rows.append((n,samples,samples-1,1,1))
save('moving','bits points fixed_cylinders twice_moving square',rows)
rows=[]
for a,c in product(range(32),range(1,33)):
    l=F(2*(a+c),c)
    V,S=F(-3,7),F(2,11)
    def residual(x,s):return c*V+c*S-F(c,a+c)*((a+c)*(V-s*S)+c*x*S)
    assert residual(l,1)==0 and residual(l+F(1,997),1)!=0 and residual(l,-1)!=0
    rows.append((a,c,int(l==2),1,1))
save('string','a c endpoint shifted_failed wrong_sign_failed',rows)
