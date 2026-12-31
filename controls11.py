"""Complete small grids. Gamma shifts are doubled to avoid floating point."""
from collections import Counter
from itertools import product, combinations_with_replacement as multisets
from pathlib import Path
from fractions import Fraction
import csv
out=Path('logs/eleven')
def write(stem,columns,rows):
    with open(out/(stem+'.csv'),'w',newline='') as f:
        w=csv.writer(f);w.writerow(columns.split());w.writerows(rows)
    print(stem,len(rows),[sum(x) for x in zip(*rows)])
def shifts(w,a,b,H):
    return tuple(sorted([0]*a+[2]*b+[s for h in H for s in (w-2*h,w-2*h+2)]))
def inverse(w,s):
    # Recover pairs from their high end, leaving real shifts 0, 2.
    c=Counter(s); recovered=[]
    for h in range((w+1)//2):
        high=w-2*h+2
        count=c[high]
        assert count>=0 and c[high-2]>=count
        recovered.extend([h]*count)
        c[high]=0;c[high-2]-=count
    assert sum(c.values())==c[0]+c[2]
    return c[0],c[2],tuple(recovered)
rows=[]
for w in range(21):
    seen={};bad=weak=valid=0
    for n in range(6):
        for H in multisets(range(w//2+1),n):
            for a in range(11-2*n):
                for b in range(11-2*n-a):
                    s=shifts(w,a,b,H)
                    if all(2*h<w for h in H):
                        assert inverse(w,s)==(a,b,H)
                        assert s not in seen
                        seen[s]=(a,b,H)
                        valid+=int(w%2==0 or a+b==0)
                    else:
                        weak+=1
                        assert w%2==0
                        extra=H.count(w//2)
                        t=(a+extra,b+extra,H[:-extra])
                        assert inverse(w,s)==t and shifts(w,*t)==s
                        bad+=t!=(a,b,H)
    assert bad==weak and ((bad>0)==(w%2==0))
    rows.append((w,len(seen),valid,weak,bad))
write('shifts','weight strict physically_restricted relaxed_only collisions',rows)

# Retain only pole centers in the open half-plane Re(s)>W/2.
rows=[]
for W in range(33):
    cases=on=interior=boundary=below=lost=0
    for w in range(W+1):
        for m in range(5):
            if m and w%2:continue
            c=Fraction(w,2)+1
            edge=Fraction(W,2)
            target=m if w==2*(W//2) else 0
            assert target==(m if c>edge else 0)
            cases+=1
            if not m:continue
            on+=c==edge+Fraction(1,2)
            interior+=c>edge
            boundary+=c==edge
            below+=c<edge
            lost+=target!=(m if w==W else 0)
    assert lost==on
    rows.append((W,cases,on,interior,boundary,below,lost))
write('weights','weight cases on_center retained boundary below wrong_equal_weight',rows)

# Constant Dirichlet series, meromorphic quotient considered away from 1.
rows=[]
for m in range(21):
    right=strip=boundary=0
    for r in range(-12,25):
        z=Fraction(r,8)
        if z==1:continue
        def phi(x):
            t=(x-1)**m
            return t/t
        if z>1:
            assert phi(z)==1;right+=1
        if 0<z<1:
            assert phi(z)==phi(1-z)==1;strip+=1
        boundary+=int(z==0)
    rows.append((m,right,strip,boundary,int((1-1)**m==0)))
write('padding','m right strip zero_endpoint spurious_root',rows)

