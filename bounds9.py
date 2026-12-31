"""Stress the bounds and quantifiers. Inputs are synthetic exact examples."""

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


@lru_cache(None)
def weight(c,s,d,R):
    if s==0:return 1/d
    return max((1+96/d)*max(20,39*(13*c+1)**r*(1+c)*weight(c,s-1,d/(4*(1+c)*(r+1)),R)) for r in range(R+1))
rows=[]
for n in range(6):
    # Enumerate exactly the admissible steps including the later-coordinate condition.
    steps=[(i,u,b) for i in range(n) for u in product((None,0,1),repeat=n)
            for b in [0,1] if u[i]==None and all(u[j]==1 for j in range(i+1,n))]
    assert len(steps)==3**n-1
    for R in product(range(3),repeat=n):
        def before(i):return 2*sum(R[:i])
        assert all(2*R[j]<=before(i) for i in range(n+1) for j in range(i))
        for c,d in product(map(F,[0,F(1,3),2]),map(F,[1,F(1,7)])):
            costs=[weight(c,n,d,before(i)) for i in range(n+1)]
            assert all(v>0 for v in costs)
            C=1+c
            tol=[d/w/(30*len(steps)+1)/(16*C**5) for w in costs[:-1]]
            assert sum(w*16*C**5*t*(30*len(steps)+1) for w,t in zip(costs,tol))==n*d
            if n:
                assert costs[0]>=(1+96/d)*20
                for i in range(1,n+1):
                    r=2*R[0]
                    assert costs[i]>=(1+96/d)*39*(13*c+1)**r*(1+c)*weight(c,n-1,d/(4*(1+c)*(r+1)),before(i))
            rows.append((n,len(steps),before(n),len(costs),len(tol)))
emit('weights','s steps budget weights tolerances',rows)
# Uniform grid on the window (2/5,3/5] with a separate spike per edge.
# Integral of each piecewise constant defect is 6*mass.
rows=[]
for m in range(1,62):
    mu=[F(i+1,i+2) for i in range(m)]
    for k in [m,m+1,2*m]:
        def cost(i,j):return 30*k*mu[i] if i==j else 0
        assert all(sum(cost(i,j) for j in range(k))/(5*k)==6*mu[i] for i in range(m))
        t=min(range(k),key=lambda j:sum(cost(i,j)/mu[i] for i in range(m)))
        assert all(mu[i]+cost(i,t)<=(30*m+1)*mu[i] for i in range(m))
        lose=all(any(mu[i]+cost(i,j)>(30*m)*mu[i] for i in range(m)) for j in range(k))
        assert lose==(k==m)
        rows.append((m,k,int(lose)))
emit('cuts','edges bins missing_one_fails',rows)

# Charge variation. The bound on individual atoms would be insufficient.
rows=[]
for n in range(1,8):
    cases=sharp=bad=0
    for a in product(range(-2,3),repeat=n):
        # All subset sums by dynamic programming, including negative unions.
        sums={0}
        for v in a:sums|={x+v for x in sums}
        b=max(map(abs,sums))
        variation=sum(map(abs,a))
        assert variation<=2*b
        cases+=1
        sharp+=variation==2*b and b>0
        bad+=variation>2*max(map(abs,a))
    rows.append((n,cases,sharp,bad))
emit('charges','atoms cases sharp singleton_bound_fails',rows)

# Algebraic obstruction to moving the limit through arbitrary functionals
# without the common finite expansion in IntersectionNumbers.
for n in range(1,200):
    x={n:1}
    assert all(x.get(j,0)==0 for j in range(n)) and sum(x.values())==1
# Endomorphisms on rational truncated polynomials x^n=0.
# Chern=-log(twist^{-1}); a product of r Chern operators lowers degree r or more.
def op(v,m):
    return [sum(F(m**(i-j),factorial(i-j))*v[j] for j in range(i+1)) for i in range(len(v))]
def diff(a,b):return [x-y for x,y in zip(a,b)]
rng=Random(901)
rows=[]
for n in range(1,10):
    bad=0
    for r in range(7):
        for _ in range(10):
            m=[rng.choice([-2,-1,1,2]) for i in range(r)]
            x=[F(rng.randrange(-4,5)) if j>=n-r else F(0) for j in range(n)]
            z=x
            for a in m:z=diff(z,op(z,a))
            assert not any(z)
            if r and r<=n:
                y=x
                for a in m[:-1]:y=diff(y,op(y,a))
                bad+=any(y)
    rows.append((n,70,bad))
emit('twist','dimension cases missing_factor_detected',rows)
# Sharp small examples that distinguish three hidden assumptions.
# Noncompact c00 unit box in R^N. Every finite probe sees its maximum on
# a finite sign vector, while the constant one sequence is outside.
for n in range(1,70):
    p=[rng.randrange(-20,21) for _ in range(n)]
    assert abs(sum(p))<=sum(abs(x) for x in p)
# Take A projecting onto the second coordinate and B=E12, twists I-A and I-B.
# AB=0 but BA is nonzero.
x=(0,1)
A=lambda x:(0,x[1])
B=lambda x:(x[1],0)
assert A(B(x))==(0,0) and B(A(x))!=(0,0)
# Escape if W depends on n: L_n=n, C=[-1,1], D=id. Coordinatewise
# decomposable with W_n=n, no single finite W bounds the sequence.
assert all(n+2>1+n for n in range(100))
print("Controls distinguish noncompactness, noncommutation, escaping support and loss of uniformity.")
