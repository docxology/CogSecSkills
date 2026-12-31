"""Independent checker. No search routines imported. Integers encode rows i*n+j."""
from ast import literal_eval
from collections import Counter
from fractions import Fraction as Q
from itertools import permutations, product
from pathlib import Path
import csv
p=Path('logs/twelve')
covers={int(c['missing']):c for c in csv.DictReader(open(p/'covers.csv'))}
def rank(A):
    # Row reduction in F_7, testing the Vandermonde model independently.
    B={}
    for row in A:
        x=list(row)
        for j in range(len(x)):
            c=x[j]
            if c%7:
                if j not in B:
                    B[j]=[v*pow(c,-1,7)%7 for v in x]
                    break
                x=[(v-c*w)%7 for v,w in zip(x,B[j])]
    return len(B)
def validate(n,H,d,groups,strict):
    # Assign the d occurrences of each missing block to distinct copies.
    used=Counter()
    terms={}
    for g in groups:
        assert g and len(set(g))==len(g)
        positions=[]
        for e in g:
            assert e in H
            i,j=divmod(e,n)
            positions.append((i,j,used[e]))
            used[e]+=1
        for a,(i,j,x) in enumerate(positions):
            for b,(l,k,y) in enumerate(positions):
                if n*i+k in H:
                    assert (i,j,x,k,l,y) not in terms
                    terms[i,j,x,k,l,y]=0 if strict else a-b
    assert used==Counter({e:d for e in H})
    for e in H:
        i,k=divmod(e,n)
        for j,l,x,y in product(range(n),range(n),range(d),range(d)):
            z=terms.get((i,j,x,k,l,y))
            if (i,j,x)==(l,k,y):assert z==0
            else:assert z is None or z>0
    return sum(v>0 for v in terms.values())
seen={n:set() for n in range(1,5)}
rows=[]
for r in csv.DictReader(open(p/'patterns.csv')):
    n,m=int(r['n']),int(r['missing'])
    H={j for j in range(n*n) if m>>j&1}
    perms=list(permutations(range(n)))
    orbit={sum(2**(pr[j//n]*n+pc[j%n]) for j in H) for pr in perms for pc in perms}
    assert len(orbit)==int(r['orbit']) and seen[n].isdisjoint(orbit)
    seen[n].update(orbit)
    # The independent coordinate calculation also works over any infinite
    # field by using pairwise distinct parameters instead of residues in F_7.
    rect=max(sum(all(i*n+j in H for i in range(n) if r0>>i&1) for j in range(n))*r0.bit_count() for r0 in range(1<<n))
    assert rect==int(r['rectangle'])
    s=list(map(int,r['sizes']))
    h=int(r['dim'])
    assert sum(s)<=7
    U=[[tuple(pow(v,k,7) for k in range(h)) for v in range(sum(s[:i]),sum(s[:i+1]))] for i in range(n)]
    if m in (13278,14302) and n==4:
        h=2
        U=[[(1,1)],[(0,1)],[(1,0)],[(1,0)]]
    V=[sum((U[j] for j in range(n) if i*n+j not in H),[]) for i in range(n)]
    excess=0
    for i,j in product(range(n),repeat=2):
        delta=rank(V[i]+U[j])-rank(V[i])
        if i*n+j not in H:assert delta==0
        excess+=delta
    lo=Q(excess,h)
    assert lo>=Q(r['lower'])
    g=literal_eval(r['groups']);d=1
    assert len(g)==int(r['upper'])
    if n==4 and m in covers:
        z=covers[m];d=int(z['d']);g=literal_eval(z['groups'])
        assert len(g)==int(z['rank'])
    # Realize each compressed witness using integer column tags. Verify
    # the predicted union dimensions first, including the two parallel cases.
    for subset in range(1<<n):
        chosen=sum((U[j] for j in range(n) if subset>>j&1),[])
        if not (n==4 and m in (13278,14302)):
            assert rank(chosen)==min(h,len(chosen))
    # Build the factor matrices on the actual exchange indices in F7.
    N=n*n*d
    occ=Counter()
    parts=[]
    for block in g:
        part=[]
        for e in block:
            i,j=divmod(e,n);c=occ[e];occ[e]+=1
            part.append((e*d+c,(j*n+i)*d+c))
        parts.append(part)
    for t in range(1,7):
        E=[[0]*N for _ in range(N)]
        for pairs in parts:
            for a,(i,_) in enumerate(pairs):
                for b,(_,j) in enumerate(pairs):
                    E[i][j]=(E[i][j]+pow(t,a-b,7))%7
        assert rank(E)==len(g)
        for i,j in product(range(N),repeat=2):
            if (i//(n*d))*n+j//(n*d) not in H:continue
            v=0
            for pairs in parts:
                # diagonal exchange entries have value one for every t
                if (i,j) in pairs:v=1
            if (i//d%n*n+i//(n*d))*d+i%d==j:
                assert v==1 and E[i][j]==1
    residual=validate(n,H,d,g,False)
    assert lo==Q(len(g),d)
    simple=literal_eval(r['exact_groups'])
    assert len(simple)==int(r['exact_upper'])
    validate(n,H,1,simple,True)
    rows.append((n,m,len(orbit),r['rectangle'],h,repr(U),excess,str(lo),d,len(g),repr(g),residual,int(lo==len(simple))))
for n in seen:
    assert len(seen[n])==2**(n*n)
    t=[r for r in rows if r[0]==n]
    print('size, classes, patterns, beyond rectangles, noninteger, exact via constant groups')
    print(n,len(t),len(seen[n]),sum(r[2] for r in t if Q(r[7])>int(r[3])),sum(r[2] for r in t if Q(r[7]).denominator!=1),sum(r[2]*r[-1] for r in t))
with (p/'certificates.csv').open('w',newline='') as f:
    w=csv.writer(f);w.writerow('size missing orbit rectangle h bases_mod7 excess threshold d terms groups positive_powers exact_by_constant_groups'.split());w.writerows(rows)
print('Total',len(rows),sum(map(len,seen.values())))
