"""Exact Hermite-Schur certificate tests over Gaussian rationals.
Independently solve the restricted linear system instead of interpolating."""
from fractions import Fraction as F
from itertools import combinations_with_replacement
from math import gcd,prod
import csv
class G:
    def __init__(self,a,b=0):self.a,self.b=F(a),F(b)
    def __add__(self,z):
        z=g(z);return G(self.a+z.a,self.b+z.b)
    __radd__=__add__
    def __mul__(self,z):
        z=g(z);return G(self.a*z.a-self.b*z.b,self.a*z.b+self.b*z.a)
    __rmul__=__mul__
    def __neg__(self):return G(-self.a,-self.b)
    def __sub__(self,z):return self+-z
    def star(self):return G(self.a,-self.b)
    def norm2(self):return self.a**2+self.b**2
    def inv(self):return self.star()*(1/self.norm2())
    def __pow__(self,k):return prod([self]*k,start=G(1))
    def __eq__(self,z):return (self.a,self.b)==(g(z).a,g(z).b)
    def __bool__(self):return bool(self.a or self.b)
    def __hash__(self):return hash((self.a,self.b))
    def __repr__(self):return f'({self.a},{self.b})'
def g(z):return z if isinstance(z,G) else G(z)
def elementary(a):
    v=[G(1)]
    for z in a:
        v.append(G(0))
        for j in range(len(v)-1,0,-1):v[j]=v[j]+z*v[j-1]
    return v
def solve(A,b):
    M=[row+[v] for row,v in zip(A,b)]
    cols=len(M[0])-1
    piv=[]
    for j in range(cols):
        k=len(piv)
        h=next((i for i in range(k,len(M)) if M[i][j]),None)
        if h is None:continue
        M[k],M[h]=M[h],M[k]
        inv=M[k][j].inv()
        M[k]=[u*inv for u in M[k]]
        for i,row in enumerate(M):
            if i!=k and row[j]:
                M[i]=[x-row[j]*y for x,y in zip(row,M[k])]
        piv.append(j)
    c=[G(0)]*cols
    for j,row in zip(piv,M):c[j]=row[-1]
    assert [sum(x*y for x,y in zip(r,c)) for r in A]==b
    return c
def square(E):
    n=len(E)-1
    return [sum((-1)**(i+j)*E[i]*E[2*j-i] for i in range(max(0,2*j-n),min(n,2*j)+1)) for j in range(n+1)]
def adj(E):
    n=len(E)-1
    return [G(1)]+[E[n-j]*E[n]**(j-1) for j in range(1,n+1)]
def test(a):
    n=len(a)
    E=elementary(a)
    I=elementary([x.inv() for x in a])
    assert I==[x.star() for x in E] and E[n].norm2()==1
    assert square(E)==elementary([x*x for x in a])
    assert adj(E)==[E[n]**j*I[j] for j in range(n+1)]
    assert square(adj(E))==adj(square(E))
    # Independent form via the sum after deleting each individual root.
    U=[elementary(a[:k]+a[k+1:]) for k in range(n)]
    V=[elementary([x.inv() for x in a[:k]+a[k+1:]]) for k in range(n)]
    H=[[sum((n-x-y+2*l)*E[x-l]*I[y-l] for l in range(min(x,y)+1)) for x in range(n)] for y in range(n)]
    for y in range(n):
        for x in range(n):
            assert H[y][x]==H[x][y].star()==sum(v[y]*u[x] for v,u in zip(V,U))
    bad=next((x for x in a if x.norm2()!=1),None)
    if not bad:assert V==[[v.star() for v in u] for u in U] # Gram factorization
    step=gcd(*(j for j in range(1,n+1) if E[j]))
    nodes=[x**n for x in a]
    if bad:
        plus=bad**n
        minus=plus.inv().star()
        assert plus!=minus
        D=[(x==plus)-(x==minus) for x in nodes]
    for r in range(step):
        T=range(r,n,step)
        if bad:
            c=solve([[u[x] for x in T] for u in U],[(-x)**r*d for x,d in zip(a,D)])
            value=sum(c[i].star()*H[y][x]*c[j] for i,y in enumerate(T) for j,x in enumerate(T))
            assert value==-sum(d*d for d in D) and value.a<0
            for x,v,d in zip(a,V,D):
                assert sum(t.star()*v[j] for t,j in zip(c,T))==(-x.inv())**r*(-d)
        yield [n,' '.join(map(str,a)),step,r,int(bool(bad)),int(len(set(nodes))<n),int(E[1].norm2()<=n*n),str(value.a) if bad else 'Gram']
units=[G(1),G(-1),G(0,1),G(0,-1),G(F(3,5),F(4,5))]
blocks=[[z] for z in units]+[[z*2,z*F(1,2)] for z in units]+[[G(3),G(F(1,3))]]
rows=[]
for k in range(1,4):
    for fs in combinations_with_replacement(blocks,k):
        rows+=list(test(sum(fs,[])))
for b in [blocks[5:9],blocks[5:9]*2,[blocks[5],blocks[6]]*2]:
    rows+=list(test(sum(b,[])))
with open('logs/seventh/gram.csv','w') as f:
    w=csv.writer(f);w.writerow('rank list period residue negative collision trace_pass value'.split());w.writerows(rows)
print('spectra / blocks / strict subblocks / negative certificates / collisions / trace missed among negative')
print(sum(r[3]==0 for r in rows),len(rows),sum(r[2]>1 for r in rows),sum(r[4] for r in rows),sum(r[5] for r in rows),sum(r[4]*r[6] for r in rows))
print('max rank',max(r[0] for r in rows))
print('trace countercontrol',next(r for r in rows if r[4] and r[2]==2 and r[0]==4))

