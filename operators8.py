"""Test primitive-vector and scalar normalization in exact arithmetic."""
from fractions import Fraction as F
from math import prod
from itertools import product
from pathlib import Path
import csv
out=Path('logs/eighth')
def emit(file,cols,rows):
    with (out/file).open('w',newline='') as f:
        w=csv.writer(f)
        w.writerow(cols.split())
        w.writerows(rows)
    print(file,len(rows),list(map(sum,zip(*rows))))
# On Z[U,V]/(U^(a+1),V^(a+1)) the element x=1 is a universal test.
# Compare the recurrence with coefficient extraction by solving the annihilator.
rows=[]
for a in list(range(33))+[64,127,256]:
    q=[1]
    for i in range(a):
        q=[1]+[-c for c in q]
    assert all(q[i]+q[i+1]==0 for i in range(a))
    assert q[-1]==(-1)**a
    assert sum((-1)**i*c for i,c in enumerate(q))==a+1
    # Lift to free polynomial ring and divide the difference by U+V.
    target=[a+1]+[0]*a
    dif=[t-v for t,v in zip(target,q)]
    prev=0
    for c in dif:prev=c-prev
    assert prev==0
    rows.append((a,len(q),int(q[-1]!=1),a))
emit('operator.csv','a coefficients lost_sign_detected interior_terms',rows)
# At a=1 dropping commutation leaves UV - VU. U=e12 V=e21 have squares zero.
def U(x):return (x[1],0)
def V(x):return (0,x[0])
x=(1,0)
assert U(U(x))==V(V(x))==(0,0) and U(V(x))!=V(U(x))
rows=[]
for a,j,n,nu in product(range(1,10),range(7),(1,2,5),[
    [F(1)],[F(5,3),F(7,2)],[F(5,11),F(7,13),F(2,7)],[F(1,3)]*4]):
    D=prod(v.denominator for v in nu)
    N=[int(D*v) for v in nu]
    assert all(N[i]==D*v>0 for i,v in enumerate(nu))
    R=sum(N)
    A=(a+1)*R**a
    c=F(A,D*n**a)
    assert c>0
    tested=flipped=omitted=0
    for mu in [F(-4),F(-1,7),F(0),F(3,11),F(3),(-1)**j*c]:
        t=(-1)**a*n**a*mu*D/A
        for v,k in zip(nu,N):
            assert t*v*F(A,k)==(-1)**a*n**a*mu
        if mu==(-1)**j*c:
            assert mu and t==(-1)**(j+a)
            continue
        l=mu/(mu-(-1)**j*c)
        assert l*(t-(-1)**(j+a))==t
        tested+=1
        flipped+=l*(t+(-1)**(j+a))!=t
        omitted+=l*(t-(-1)**j)!=t
    rows.append((a,j,n,len(N),tested,flipped,omitted))
emit('normal.csv','a j n indices tests flip_detected parity_omission_detected',rows)
