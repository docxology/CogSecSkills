"""Finite slope law on F2^4 and exact split spectrum product checks."""
import csv, random
from fractions import Fraction as F
from itertools import product
from functools import reduce
from operator import or_,and_
def vectors(a):
    return [i for i in range(a.bit_length()) if a>>i & 1]
def join(a,b):
    return sum(1<<v for v in {x^y for x in vectors(a) for y in vectors(b)})
def lattice(n):
    s={1}
    for v in range(1,1<<n):
        s|={join(a,1|(1<<v)) for a in s}
    return sorted(s)
def dim(a):
    n=a.bit_count()
    assert n and n&(n-1)==0
    return n.bit_length()-1
def inside(a,b):return a&b==a
def pos(x):return max(x,0)
V=lattice(4)
assert len(V)==67
pairs=[(x,y,join(x,y),x&y) for x,y in product(V,repeat=2)]
intervals=[(a,b) for a,b,_,_ in pairs if inside(a,b) and a!=b]
r=random.Random(48531)
spectra=[]
rows=[]
for i in range(160):
    flags=[(r.choice(V[1:-1]),r.randint(1,8)) for _ in range(1+i%7)]
    d={x:sum(c*(dim(x&u)-dim(x)) for u,c in flags) for x in V}
    assert all(d[x]+d[y]<=d[j]+d[m] for x,y,j,m in pairs)
    a,b=(V[0],V[-1]) if i%2==0 else r.choice(intervals)
    domain=[x for x in V if inside(a,x) and inside(x,b)]
    rank={x:dim(x)-dim(a) for x in domain}
    deg={x:d[x]-d[a] for x in domain}
    cuts=sorted({F(d[x]-d[y],rank[x]-rank[y]) for x,y in product(domain,repeat=2) if rank[x]>rank[y]})
    grid=sorted([cuts[0]-1,cuts[-1]+1]+cuts+[(t+u)/2 for t,u in zip(cuts,cuts[1:])])
    last=b
    mass={}
    ties=0
    observed={}
    for j,t in enumerate(grid):
        obj={x:deg[x]-t*rank[x] for x in domain}
        best=max(obj.values())
        winners=[x for x in domain if obj[x]==best]
        step=reduce(or_,winners)
        least=reduce(and_,winners)
        assert step in winners and least in winners and inside(step,last)
        if j%2:
            assert step==last
            ties+=least!=last
        elif last!=step:
            assert j>0
            mass[grid[j-1]]=rank[last]-rank[step]
        observed[t]=best,rank[step]
        last=step
    assert last==a and sum(mass.values())==rank[b] and sum(t*k for t,k in mass.items())==deg[b]
    assert ties==len(mass)
    for t,(h0,s) in observed.items():
        assert h0==sum(pos(u-t)*k for u,k in mass.items())
        assert s==sum(k for u,k in mass.items() if u>=t)
        h1=h0-deg[b]+t*rank[b]
        assert h1==sum(pos(t-u)*k for u,k in mass.items())
    rows.append((i,a,b,len(domain),rank[b],deg[b],len(grid),ties,' '.join(f'{u}:{k}' for u,k in mass.items()),' '.join(f'{x}:{c}' for x,c in flags)))
    spectra.append([u for u,k in mass.items() for _ in range(k)])
with open('logs/sixth/slopes.csv','w') as f:
    w=csv.writer(f)
    w.writerow('case lower upper domain rank degree thresholds least_fails spectrum flags'.split())
    w.writerows(rows)
print('models / supermodularity comparisons / thresholds / least fails',len(rows),len(pairs)*len(rows),sum(z[6] for z in rows),sum(z[7] for z in rows))
checks=bad=sharp=0
for x,y in product(spectra,repeat=2):
    a,b=r.choice(x)+F(r.randint(-2,2),2),r.choice(y)+F(r.randint(-2,2),2)
    lhs=sum(pos(u+v-a-b) for u,v in product(x,y))
    p=sum(pos(u-a) for u in x)
    q=sum(pos(v-b) for v in y)
    rhs=len(y)*p+len(x)*q
    assert lhs<=rhs
    bad+=lhs>p+q
    sharp+=lhs==rhs
    checks+=1
print('tensor tests / equalities / missing factors fail',checks,sharp,bad)
lines=[x for x in lattice(2) if dim(x)==1]
assert len(lines)==3 and reduce(or_,lines) not in lines
print('non-supermodular degree, 1 on lines and zero otherwise, t=0: winners',lines,'no greatest')

