"""Bounded-degree grid test and DVR jet checks. The formal arcs in GLN are stronger."""
from models10 import *
def parts(n,v=()):
    if len(v)==n:yield v
    else:
        for j in range(2+max(v,default=-1)):yield from parts(n,v+(j,))
def pair(a,b):return b*b+a if a<b else a*a+a+b
def mul(x,y,p):
    z={}
    for i,a in x.items():
        for j,b in y.items():z[i+j]=(z.get(i+j,0)+a*b)%p
    return {i:a for i,a in z.items() if a}
def sym(v,a,p):
    values=[]
    for j in sorted(set(v)):
        g=[x for x,i in zip(a,v) if i==j]
        for k in range(1,len(g)+1):
            q={}
            for t in combinations(g,k):q[sum(t)]=(q.get(sum(t),0)+1)%p
            values.append({i:a for i,a in q.items() if a})
    return values
def jet(s,D,p):
    vals=[]
    for k in s:
        g={0:1}
        for _ in range(k):g=mul(g,D[len(vals)],p)
        vals.append(g)
    h={0:1}
    for g in vals:h=mul(h,g,p)
    return h
def degree(n,d):
    if not n:yield ()
    else:
        for k in range(d+1):
            for r in degree(n-1,d-k):yield (k,)+r
rows=[]
for n,p in product(range(5),(2,3,5)):
    D=3
    a=[pair(i,x) for i,x in product(range(n),range(2))]
    assert len(set(a))==2*n
    tests=grids=terms=short=alias=0
    for v in parts(n):
        for x in product(range(2),repeat=n):
            t=[(D+1)**pair(i,j) for i,j in enumerate(x)]
            q=sym(v,t,p); grids+=1
            assert all(0 not in h for h in q)
            # Substitute the elementary coefficients, retaining all terms.
            images=[jet(y,q,p) for y in degree(n,D)]
            assert len(images)==comb(n+D,D)
            piv=[min(h) for h in images]
            assert len(set(piv))==len(images)
            tests+=len(piv);terms+=sum(map(len,images))
            # Visibility in truncation modulo t^m.
            m=max(piv)+1
            assert all(any(j<m for j in h) for h in images)
            short+=sum(not any(j<m-1 for j in h) for h in images)
            # Reusing only column labels destroys joint independence.
            b=sym(v,[(D+1)**j for j in x],p)
            # Compute actual rank of BAD substitution, not just leading collisions.
            echelon={}
            for y in degree(n,D):
                h=jet(y,b,p)
                while h:
                    z=min(h)
                    if z not in echelon:
                        echelon[z]={i:(a*pow(h[z],-1,p))%p for i,a in h.items()}
                        break
                    f=h[z]
                    for i,w in echelon[z].items():
                        j=(h.get(i,0)-f*w)%p
                        if j:h[i]=j
                        else:h.pop(i,None)
            alias+=len(echelon)<len(piv)
    rows.append((n,p,grids,tests,terms,short,alias))
emit('arcs','roots prime grids monomials terms lost_one_order_earlier column_reuse_fails',rows)
# Smith normal form over F2[[t]]. For L=diag(t^a_i) the saturated subspace
# is the coordinate span. Compare F2 rank after truncation with its length.
rows=[]
for r in range(1,5):
    tests=holes=deaths=nonflat=0
    for ex in product(range(5),repeat=r):
        for m in range(1,9):
            actual=basis(1<<(i*m+j+a) for i,a in enumerate(ex) for j in range(m) if j+a<m)
            loss=r*m-len(actual)
            assert loss==sum(min(m,a) for a in ex)
            # Saturate first, then quotient: one section in each degree and coordinate.
            assert len(basis(1<<i for i in range(r*m)))==r*m
            tests+=1;holes+=loss>0;deaths+=not actual;nonflat+=sum(a>0 for a in ex)
    rows.append((r,tests,holes,deaths,nonflat))
emit('jets','rank cases unsaturated_loss zero_image torsion_summands',rows)
