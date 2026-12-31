"""Independent lower and upper certificates for every binary letter space.
Ordinary tuple matrices, row-major little-endian encoding in the output.
An integer in 'inputs' encodes one vector in F2^2 tensor F2^2.
A row of 'annihilator' kills every word image of these vectors.
'minor_rows' and 'minor_cols' are zero-based indices of a nonsingular minor.
"""
import csv
from itertools import product, combinations
from pathlib import Path
out=Path('logs/tenth')
def decode(x,n):return tuple(x//(2**i)%2 for i in range(n))
def enc(v):return sum(x*2**i for i,x in enumerate(v))
def mat(x):
    a=decode(x,4)
    return (a[:2],a[2:])
def tr(M):return tuple(zip(*M))
def dot(v,w):return sum(i*j for i,j in zip(v,w,strict=True))%2
def mul(A,B):return tuple(tuple(dot(v,w) for w in tr(B)) for v in A)
def tensor(A,B):
    return tuple(tuple(a*b for a in u for b in v) for u in A for v in B)
def add(A,B):
    return tuple(tuple((a+b)%2 for a,b in zip(u,v,strict=True)) for u,v in zip(A,B,strict=True))
def deterministic_basis(V):
    chosen=[]; span={0}
    for v in V:
        if v not in span:
            chosen.append(v); span|={x^v for x in span}
    return tuple(chosen)
def rank(A):return len(deterministic_basis(map(enc,A)))
def minor(A,k):
    if not k:return (),()
    for rows in combinations(range(len(A)),k):
        for cols in combinations(range(len(A[0])),k):
            if rank([[A[i][j] for j in cols] for i in rows])==k:return rows,cols
    raise ValueError('no attaining minor')
def spaces():
    for d in range(5):
        for B in combinations(range(1,16),d):
            if deterministic_basis(B)!=B:continue
            L={0}
            for v in B:L|={x^v for x in L}
            if deterministic_basis(sorted(L))==B:yield B
I=mat(9)
X=tuple(tuple(int((i,j)==(l,k)) for k,l in product(range(2),repeat=2)) for i,j in product(range(2),repeat=2))
def certify(L,low):
    for S in spaces():
        if not S and low:continue
        E=tr(tuple(decode(v,4) for v in S))
        WS=[mul(tensor(mat(w),I),E) for w in L]
        ann=deterministic_basis(v for v in range(16) if all(dot(decode(v,4),u)==0 for T in WS for u in tr(T)))
        Q=tuple(decode(v,4) for v in ann)
        if low==0:return (),(),(),(),0
        if len(ann)*2<low or len(S)*2<low:continue
        # E acts on axes 0 and 2 with axis 1 free. Likewise for Q.
        inc=tuple(tuple(E[2*i+k][z]*int(j==b) for b,z in product(range(2),range(len(S))))
                  for i,j,k in product(range(2),repeat=3))
        proj=tuple(tuple(Q[z][2*i+k]*int(j==b) for i,j,k in product(range(2),repeat=3))
                   for b,z in product(range(2),range(len(ann))))
        def compressed(M):return mul(proj,mul(tensor(M,I),inc))
        Z=compressed(X)
        if rank(Z)!=low:continue
        for w in L:
            for a in (1,2,4,8):
                assert not any(map(any,compressed(tensor(mat(w),mat(a)))))
        r,c=minor(Z,low)
        return S,ann,r,c,4*len(L)
    raise ValueError(L)
def correction(L,k):
    for A in product(range(16),repeat=len(L)):
        M=X
        for w,a in zip(L,A):M=add(M,tensor(mat(w),mat(a)))
        if rank(M)==k:return A
    raise ValueError(L)
def code(B):return ' '.join(str(v) for v in B)
rows=[]
borders={int(r['space']):r for r in csv.DictReader(open(out/'border.csv'))}
test=list(csv.DictReader(open(out/'witness.csv')))
allspaces=list(spaces())
assert len(test)==len(allspaces)==67
for i,L in enumerate(allspaces):
    d=int(test[i]['rank_distance'])
    b=2 if i in borders else d
    assert 2*b==int(test[i]['twice_best_vector'])
    if i in borders:assert L==(int(borders[i]['letter']),)
    S,ann,r,c,count=certify(L,2*b)
    A=correction(L,d)
    rows.append((i,code(L),code(S),code(ann),code(r),code(c),code(A),count,d,b))
with open(out/'certificates.csv','w',newline='') as f:
    w=csv.writer(f)
    w.writerow('id letters inputs annihilator minor_rows minor_cols exact_coefficients checked_terms exact closure'.split())
    w.writerows(rows)
print('spaces, annihilated generator terms, exact and closure totals',len(rows),*[sum(t[j] for t in rows) for j in (-3,-2,-1)])
