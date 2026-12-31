"""Cross-check Gram.sum_meet directly, without the proof's path regrouping.
Uses the independent finite quotient enumerator from lattices7.py."""
from fractions import Fraction as F
from functools import lru_cache
from math import prod
import csv
@lru_cache(None)
def number(q,a,b):
    t=b+1-a
    return sum((t-2*(d-a))*F(q)**((d-a)*(d-a-t))*gaussian(a+b+1,d,q) for d in range(a+1))
def esym(a):
    E=[F(1)]
    for t in a:
        E.append(0)
        for j in range(len(E)-1,0,-1):E[j]+=t*E[j-1]
    return E
outputs=[]
def check(q,n,V,rank,scaled,A):
    assert rank[A]==n
    flags=[sum(1<<j for j,v in enumerate(V) if not any(v[i:])) for i in range(n+1)]
    weights={}
    for B in rank:
        profile=[rank[B&W] for W in flags]
        weights[B]=[v-u-1 for u,v in zip(profile,profile[1:])]
        assert sum(weights[B])==rank[B]-n
        assert rank[scaled[B]]+rank[B&A]==rank[B]
    for case,beta in enumerate(([F(1)]*n,[F((-1)**j*(j+2),j+1) for j in range(n)],[F(3+j) for j in range(n)])):
        f={B:prod(z**d for z,d in zip(beta,w)) for B,w in weights.items()}
        a=[b*q**j for j,b in enumerate(beta)]
        E=esym(a); I=esym([1/z for z in a])
        # Verify every one-step up and down identity at the center separately.
        for d in range(n+1):
            assert sum(v for B,v in f.items() if subset(A,B) and rank[B]==n+d)==F(q)**(-d*(d-1)//2)*E[d]
            assert sum(v for B,v in f.items() if subset(B,A) and rank[B]==n-d)==F(q)**(d*(2*n-d-1)//2)*I[d]
        for r in [F(2),F(5,3)]:
            for y in range(n):
                for x in range(n):
                    z=0
                    for B,v in f.items():
                        if rank[B]!=n+x-y:continue
                        lo=y+1-n+rank[scaled[B]]
                        hi=y+1-n+rank[B&A]
                        if lo<=0<hi:z+=number(q,-lo,hi-1)*v
                    left=(-r)**(x+y+1-n)*z
                    exp=(x+1)*(n-x-1)+(y+1)*(n-y-1)-(n-1)*(x-y)
                    assert exp%2==0
                    def gram(truncate):
                        return sum(((max(n-x-y,0) if truncate else n-x-y)+2*l)*E[x-l]*I[y-l] for l in range(min(x,y)+1))
                    scale=(-r)**(x+y+1-n)*F(q)**(exp//2)
                    assert left==scale*gram(False),(q,n,x,y,left,scale*gram(False))
                    outputs.append((q,n,case,str(r),x,y,str(left),int(left!=scale*gram(True))))
from lattices7 import enumerate_lattices,subset,gaussian
for q,n in [(2,2),(2,3),(2,4),(3,2),(3,3),(5,2)]:
    V,rank,scaled,top,_=enumerate_lattices(q,n)
    check(q,n,V,rank,scaled,scaled[top])
with open('logs/seventh/meet.csv','w') as f:
    w=csv.writer(f);w.writerow('q n case r x y exact_value truncated_subtraction_fails'.split()); w.writerows(outputs)
print('entries, nonzero, truncated-subtraction failures',len(outputs),sum(a[-2]!='0' for a in outputs),sum(a[-1] for a in outputs))

