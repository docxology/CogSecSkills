"""Coefficient checks for the nine rank-one lines over F2."""
from models10 import *
def tr(a,n):return sum(((a>>(n*i+j))&1)<<(n*j+i) for i,j in product(range(n),repeat=2))
def mul(a,b,n):
    t=0
    for j in range(n):
        v=act(a,act(b,1<<j,n),n)
        for i in range(n):t |= ((v>>i)&1)<<(i*n+j)
    return t
def outer(u,v):return sum(v<<(4*i) for i in range(4) if u>>i&1)
I=9
G=[g for g in range(16) if rank(g,2)==2]
def inv(a):return next(b for b in G if mul(a,b,2)==I)
rows=[]
for idx,L in enumerate(subs(4)):
    if len(L)!=2:continue
    w=max(L)
    if rank(w,2)!=1:continue
    B,A=next((b,a) for b,a in product(G,repeat=2) if mul(mul(b,1,2),tr(a,2),2)==w)
    P=kron(B,tr(inv(A),2))
    Qr=kron(tr(A,2),inv(B))
    def transform(x):return mul(mul(P,x,4),Qr,4)
    X=swap(2,1)
    # Coefficients of t^-1, 1, t. Error is e3 e3^T plus
    # t^-1 (e1+t e2)(e1+t e2)^T after indexing from zero.
    pole=transform(outer(2,2))
    direction=transform(outer(4,4))
    const=transform(outer(2,4)^outer(4,2)^outer(8,8))
    a=mul(mul(tr(inv(A),2),8,2),inv(B),2)
    assert pole==kron(w,a) and rank(pole,4)==rank(direction,4)==1
    correction=mul(mul(tr(inv(A),2),1,2),inv(B),2)
    assert X==transform(X)==const^kron(w,correction)
    assert min(rank(X^kron(w,u),4) for u in range(16))==3
    assert rank(X^kron(w,correction)^pole^direction,4)==2
    # Matching lower bound: use S=ker w, S'=0.
    assert len([v for v in range(4) if act(w,v,2)==0])==2
    rows.append((idx,w,A,B,a,correction,direction,3,2))
assert len(rows)==9
emit('border','space letter A B pole constant direction exact border',rows)
