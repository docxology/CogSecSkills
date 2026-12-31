"""Exact independent finite checks. No external data or packages."""
from fractions import Fraction as Q
from itertools import product
from functools import cache
from math import prod,ceil
@cache
def W(c,s,t,R,A,B,C):
    if s==0:return 1/t
    return max(terms(c,s,t,R,A,B,C))
def terms(c,s,t,R,A,B,C):
    return [(1+A/t)*max(20,B*(1+C*c)**r*(1+c)*W(c,s-1,t/(4*(1+c)*(r+1)),R,A,B,C)) for r in range(R+1)]
def closed(c,s,t,R,A,B,C):
    D=4*(1+c)*(R+1)
    U=B*(1+C*c)**R*(1+c)
    return (D*U)**s/t*prod(1+A*D**j/t for j in range(s))
old=(96,39,13);new=(84,33,11)
n=0
for c,s,t,R in product([Q(0),Q(1,10),Q(1),Q(2)],range(7),[Q(1),Q(1,2),Q(1,64)],range(6)):
    for spec in [old,new]:
        assert W(c,s,t,R,*spec)==closed(c,s,t,R,*spec)
        n+=1
    if s>0:assert W(c,s,t,R,*old)>W(c,s,t,R,*new)
print('exact recursion comparisons',n)
for s in [1,3,6]:
    args=Q(1),s,Q(1,2),3
    a=W(*args,*old);b=W(*args,*new)
    print('depth',s,'old',a,'new',b,'old/new',round(float(a/b),6))
assert W(Q(0),1,Q(20),0,*old)>closed(Q(0),1,Q(20),0,*old)
assert max(terms(Q(-1,2),1,Q(1),1,*old))>terms(Q(-1,2),1,Q(1),1,*old)[-1]
print('out-of-domain controls detected')
def rank(rows):
    basis={}
    for x in rows:
        while x:
            i=x.bit_length()
            if i in basis:x^=basis[i]
            else:basis[i]=x;break
    return len(basis)
tests=tight=0
for a,b in product(range(4),repeat=2):
    for M in product(range(2**b), repeat=a):
        err=a+b-2*rank(M)
        for i,j in product(range(a+1),range(b+1)):
            mask=(1<<j)-1
            corner=i+j-2*rank(x&mask for x in M[:i])
            defect=rank([x&~mask for x in M[:i]]+[x&mask for x in M[i:]])
            assert corner<=err+defect
            tests+=1;tight+=int(defect>0 and corner==err+defect)
print('binary rectangular maps with coordinate cuts',tests,'sharp positive defect cases',tight)
for d in [1,2,4,8]:
    small=Q(1,8)
    m=ceil(4*d/small)
    bounds=[]
    for colours,cost in [(d*d,14),(d*d,8),(d,8)]:
        j=2*(colours+1)+1
        eta=small/2**(m+1)/(6*colours+cost)
        b=ceil((1600*j**2/eta)**2)
        assert (b-1)*eta**2<(1600*j**2)**2<=b*eta**2
        bounds.append(b)
    print('degree',d,'shifts',m,'exponents',*bounds,'original / linear',round(float(Q(bounds[0],bounds[-1])),5))
