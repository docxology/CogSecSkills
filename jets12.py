"""Joint jet stress tests. Truncated coefficient maps versus determinantal divisors."""
from itertools import product
from pathlib import Path
from collections import Counter
import csv
p=Path('logs/twelve')
def rank(A,q):
    rows=[list(x) for x in A];i=0
    for j in range(len(rows[0])):
        pivot=next((k for k in range(i,len(rows)) if rows[k][j]),None)
        if pivot is None:continue
        rows[pivot],rows[i]=rows[i],rows[pivot]
        for k in range(i+1,len(rows)):
            if rows[k][j]:
                c=rows[k][j]*pow(rows[i][j],-1,q)%q
                rows[k]=[(x-c*y)%q for x,y in zip(rows[k],rows[i])]
        i+=1
    return i
def val(f):
    return next((k for k,v in enumerate(f) if v),None)
def mul(f,g,q):
    y=[0]*(len(f)+len(g)-1)
    for i,x in enumerate(f):
        for j,v in enumerate(g):y[i+j]=(y[i+j]+x*v)%q
    return y
def model(q,m):
    pol=list(product(range(q),repeat=m))
    def jet(t,i,j):return t[i-j] if 0<=i-j<m else 0
    counts=Counter()
    maxloss=[0]*8
    for M in product(pol,repeat=4):
        a,b,c,d=M
        v=val([(x-y)%q for x,y in zip(mul(a,d,q),mul(b,c,q))])
        w=min((val(f) for f in M if any(f)),default=None)
        orders=[] if w is None else [w] if v is None else [w,v-w]
        assert orders==sorted(orders)
        counts['rank'+str(len(orders))]+=1
        counts['cancel']+=int(v is None and any(mul(a,d,q)))
        for N in range(1,9):
            matrix=[[jet(M[2*(i%2)+j%2],i//2,j//2) for j in range(2*N)] for i in range(2*N)]
            r=rank(matrix,q)
            assert r==sum(max(0,N-e) for e in orders)
            loss=N*len(orders)-r
            assert loss<=2*(m-1)
            maxloss[N-1]=max(maxloss[N-1],loss)
            counts['tests']+=1
            counts['lost']+=int(loss>0)
            counts['constant_rank_wrong']+=int(r!=N*rank([row[:2] for row in matrix[:2]],q))
    assert maxloss[-1]==2*(m-1)
    return [q,m-1,len(pol)**4]+[counts[k] for k in ('rank0','rank1','rank2','cancel','tests','lost','constant_rank_wrong')]+maxloss
with (p/'jets.csv').open('w',newline='') as f:
    w=csv.writer(f)
    w.writerow('p degree matrices r0 r1 r2 exact_cancel tests deficit constant_wrong N1 N2 N3 N4 N5 N6 N7 N8'.split())
    for q,m in [(2,3),(3,2)]:
        row=model(q,m)
        w.writerow(row);print(row)
# If the test varies with N, multiplication by X^N is zero in every N-jet.
for N in range(1,101):
    assert rank([[int(i==j+N) for j in range(N)] for i in range(N)],2)==0
print('moving test failure',100)
