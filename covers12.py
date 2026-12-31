# Integer covers on an amplification of size equal to the denominator.
from collections import Counter
from functools import lru_cache
from pathlib import Path
from fractions import Fraction as Q
import csv
p=Path("logs/twelve")
def cover(n,H,d,b):
    targets=tuple(i for i in range(n*n) if H>>i&1)
    sub={}
    def visit(seq,left):
        if seq:sub[tuple(sorted(seq))]=tuple(targets[j] for j in seq)
        for j in left:
            visit(seq+[j],[k for k in left if not H>>(targets[j]//n*n+targets[k]%n)&1])
    visit([],list(range(len(targets))))
    choices=[sorted((k for k in sub if j in k),key=len,reverse=True) for j in range(len(targets))]
    @lru_cache(None)
    def solve(cnt,B):
        if sum(cnt)==0:return ()
        if B==0 or max(cnt)>B or sum(cnt)>B*max(map(len,sub)):return
        j=max(range(len(cnt)),key=lambda i:cnt[i])
        for k in choices[j]:
            if all(cnt[l] for l in k):
                t=solve(tuple(a-int(i in k) for i,a in enumerate(cnt)),B-1)
                if t is not None:return (sub[k],)+t
    return solve((d,)*len(targets),b)
with (p/'covers.csv').open('w',newline='') as o:
    w=csv.writer(o);w.writerow('missing d rank groups'.split())
    for x in csv.DictReader(open(p/'patterns.csv')):
        b=Q(x['lower'])
        if b==int(x['upper']):continue
        H=int(x['missing'])
        t=cover(4,H,b.denominator,b.numerator)
        print(H,b,t)
        if t:w.writerow((H,b.denominator,b.numerator,repr(t)))
