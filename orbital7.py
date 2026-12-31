"""Rank two orbital matching. No analytic quadrature or complex rounding.
A table key is (trace,norm) modulo p^k. Use all target norms including
nonunits, since descent at a singular root can introduce nonunits.
"""
from collections import Counter
from itertools import product
import csv
def direct(q,c):
    return Counter(((a+b)%q,(a*b-c*(a-b)**2)%q)
                   for a,b in product(range(q),repeat=2))
def count(p,k,c,prior):
    # Independent recursive count by solving a(s-a)-c(2a-s)^2=h.
    if k==0:return {(0,0):1}
    q=p**k
    base={}
    for s,h in product(range(p),repeat=2):
        roots=[a for a in range(p) if (a*(s-a)-c*(2*a-s)**2-h)%p==0]
        base[s,h]=(sum((s-2*a)%p!=0 for a in roots),[a for a in roots if (s-2*a)%p==0])
    out=Counter()
    for s,h in product(range(q),repeat=2):
        total,sing=base[s%p,h%p]
        for r in sing:
            if k==1:
                total+=1
                continue
            z=h-r*(s-r)
            if z%(p*p)==0:
                m=p**(k-2)
                total+=p*prior.get((((s-2*r)//p)%m,(z//(p*p))%m),0)
        if total:out[s,h]=total
    return out
def constant(seq,step):
    return all(v==seq[j%step] for j,v in enumerate(seq))
rows=[]
for p,K in [(2,8),(3,5),(5,3),(7,3),(11,2),(13,2),(17,2),(19,2)]:
    candidates=[c for c in range(1,p) if all((a*a-a-c)%p for a in range(p))]
    for c in sorted(set([candidates[0],candidates[-1]])):
        prev={0:[],c:[]}
        for k in range(K+1):
            q=p**k
            for b in [0,c]:
                tab=direct(q,b)
                assert tab==count(p,k,b,prev[b][-2] if k>=2 else {})
                prev[b].append(tab)
            if k==0:continue
            split,inert=prev[0][-1],prev[c][-1]
            unit=wrong=nonsimple=detected=0
            e=(-1)**k
            step=q//p
            # Verify local constancy in both arguments, stronger than required.
            def defect(s,h):return inert[s,h]-e*split[s,h]
            for h in range(q):
                ds=[defect(s,h) for s in range(q)]
                assert constant(ds,step)
                assert ds==[defect(s,h%step) for s in range(q)]
                if h%p==0: continue
                unit+=1
                wrong+=not constant([inert[s,h]+e*split[s,h] for s in range(q)],step)
                # Imprimitive character: reduce to modulus q/p and sum fibers.
                if k>=2:
                    nonsimple+=1
                    detected+=not constant([sum(ds[i::step]) for i in range(step)],step//p)
            rows.append([p,k,c,q,q*q,unit,wrong,nonsimple,detected])
            if k>=2:
                for hist in prev.values():hist[-3]=None
with open('logs/seventh/orbits.csv','w') as f:
    w=csv.writer(f)
    w.writerow('p k c modulus cells unit_norms wrong_sign_fails reduced_tests reduced_fails'.split())
    w.writerows(rows)
print('rows / cells per side / units / wrong sign detected / reduced character tests / reduced failures')
print(len(rows),*[sum(v) for v in list(zip(*rows))[4:]])
for c in (0,1):
    d=direct(2,c)
    print('p=2 k=1 c=',c,'trace counts for h=1',[d[s,1] for s in range(2)])

