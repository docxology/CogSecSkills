"""Concrete rank tests for GLN Orbits/LinearAlgebra, over binary vector spaces.
A subspace is the bitmask of ALL its vectors. Meet is bitwise intersection.
No GLN code or external packages required.
"""
from itertools import product
from collections import Counter

def vectors(a):
    return [i for i in range(a.bit_length()) if a >> i & 1]

def join(a,b):
    return sum(1<<v for v in {x^y for x in vectors(a) for y in vectors(b)})

def lattice(n):
    s={1}
    for v in range(1,1<<n):
        s |= {join(a,1 | (1<<v)) for a in s}
    return sorted(s)

def dim(a):
    n=a.bit_count()
    assert n and n & (n-1)==0
    return n.bit_length()-1

A=lattice(2)
V=lattice(4)
assert len(A)==5 and len(V)==67
ix={a:i for i,a in enumerate(V)}
T=ix[65535]
J=[[ix[join(a,b)] for b in V] for a in V]
E=[[dim(a)-dim(a&b) for b in V] for a in V]
I=range(len(V))
for i,j in product(I,repeat=2):
    assert E[i][j]==dim(V[J[i][j]])-dim(V[j])
def left(a):
    return ix[sum(1<<(x+4*y) for x,y in product(vectors(a),repeat=2))]
def right(a):
    return ix[sum(1<<((x&1)+2*(y&1)+2*(x&2)+4*(y&2)) for x,y in product(vectors(a),repeat=2))]
for a,b in product(A,repeat=2):
    assert E[T][J[left(a)][right(b)]]==(2-dim(a))*(2-dim(b))

# L18. Exhaustive, no assumed nesting for e,n,l,l'.
count=hits=mut=0
for e,n,l in product(I,repeat=3):
    gap=E[T][n]-E[l][n]-E[T][J[e][n]]
    for r in I:
        g=gap+E[l][J[e][r]]
        assert g+E[r][n]>=0
        hits+=g+E[r][n]==0
        mut+=g<0
        count+=1
assert count==67**4 and mut
print('chain step',count,'equalities',hits,'failed without final correction',mut)

# L68. All ordered triples, incl. repetitions, and all permissible lower subspaces.
count=hits=mut=0
for a,b,c in product(A,repeat=3):
    meet=a&b&c
    penalty=sum(2-dim(x) for x in (a,b,c))-(2-dim(meet))
    for n in A:
        if n&meet!=n: continue
        for e in I:
            delta=sum(E[T][J[e][left(x)]] for x in (a,b,c))-E[T][J[e][left(n)]]
            assert delta<=2*penalty
            count+=1
            hits+=delta==2*penalty
            mut+=delta>penalty
assert mut
print('jet corank',count,'equalities',hits,'failed with factor 1 instead of 2',mut)

# L86. Identity specialization, K'=K, two boxes, no restrictions on D,D'.
count=hits=0
bad=Counter()
for a,b,k,l in product(A,repeat=4):
    if a&b not in (a,b): continue
    if 2-dim(k&l)!=(2-dim(k))+(2-dim(l)): continue
    x,y=J[left(a)][right(k)],J[left(b)][right(l)]
    target=(2-dim(a))*(2-dim(k))+(2-dim(b))*(2-dim(l))
    cost=[E[d][x]+E[d][y] for d in I]
    for n in A:
        if n&a&b!=n: continue
        floor=left(n)
        for d,r in product(I,repeat=2):
            rhs=E[T][J[J[d][r]][floor]]
            slack=rhs+cost[d]+cost[r]-target
            assert slack>=0
            count+=1
            hits+=slack==0
            bad['drop first']+=slack<cost[d]
            bad['drop second']+=slack<cost[r]
assert all(bad.values())
print('staircase',count,'equalities',hits,'mutation failures',dict(bad))
# Replace two independent codim-one constraints by the same line.
k=3
d=right(k)
assert E[T][d]==2
target=2*(2-dim(k))*2
assert target==4 and E[d][d]==0 and target>E[T][d]
print('missing additivity gives',target,'>',E[T][d])
# A single box, A=N=0, distinct K and K'. Both penalties vanish.
r=right(5)
assert E[T][J[d][r]]==0 and E[r][r]==0
print('missing matching gives',2*(2-dim(k)),'>',E[T][J[d][r]])

