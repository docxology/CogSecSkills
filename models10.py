"""Exact finite models for the tenth GLN review, standard library only."""
from itertools import product, combinations, permutations
from math import factorial, comb
from fractions import Fraction as Q
from pathlib import Path
import csv
out=Path('logs/tenth')
def emit(name,labels,rows):
    with (out/(name+'.csv')).open('w',newline='') as f:
        w=csv.writer(f); w.writerow(labels.split()); w.writerows(rows)
    print(name,len(rows),[sum(col) for col in zip(*rows)])
def basis(vs):
    d={}
    for v in vs:
        while v:
            j=v.bit_length()-1
            if j not in d:
                d[j]=v
                break
            v^=d[j]
    return tuple(d.values())
def span(vs):
    s={0}
    for v in vs:s |= {v^a for a in s}
    return frozenset(s)
def rank(m,n):return len(basis((m>>(n*i))&((1<<n)-1) for i in range(n)))
def subs(n):
    t={frozenset({0})}
    for i in range(n):t.update({span([*s,x]) for s in t for x in range(1,1<<n)})
    return sorted(t,key=lambda s:(len(s),sorted(s)))
def act(m,x,n):
    return sum((((m>>(i*n))&x).bit_count()%2)<<i for i in range(n))
def kron(w,a):
    return sum(((w>>(i*2+j))&1)*((a>>(k*2+l))&1) << (4*(2*i+k)+2*j+l)
               for i,k,j,l in product(range(2),repeat=4))
def swap(n,d):
    return sum(1<<(((i*n+j)*d+k)*(n*n*d)+(j*n+i)*d+k) for i,j,k in product(range(n),range(n),range(d)))
def hard():
    # Every subspace of M2(F2), every perturbing coefficient in its tensor space.
    letters=subs(4); assert len(letters)==67
    spaces=subs(2); assert len(spaces)==5
    X=swap(2,1)
    rr=[rank(x,4) for x in range(65536)]
    rows=[]
    for idx,L in enumerate(letters):
        B=basis(sorted(L))
        T=span(kron(w,1<<i) for w in B for i in range(4))
        assert len(T)==16**len(B)
        dist=min(rr[X^x] for x in T)
        b=co=bad=0
        for S in spaces:
            U=span(act(w,x,2) for w in L for x in S)
            # Right means independent rows, left means independent columns.
            r=basis(y<<(i*2) for y in S for i in range(2))
            l=basis(sum(((y>>j)&1)<<(2*j+i) for j in range(2)) for y in U for i in range(2))
            excess=len(basis(r+l))-len(l)
            assert excess==len(basis(S))*(2-len(basis(U)))
            b=max(b,excess)
            if all(i.bit_count()<=1 for i in S) or len(S)==4:co=max(co,excess)
            # A transposition error changes the right/left intersection.
            wrong=len(basis(r+tuple(y<<(i*2) for y in U for i in range(2))))-2*len(basis(U))
            bad+=wrong!=excess
        assert b<=dist
        # Allow a two-dimensional coefficient space and all its subspaces.
        best=0
        for S in letters:
            Z=basis(S)
            U=basis(act(kron(w,9),x,4) for w in B for x in Z)
            right=tuple(y<<(i*4) for y in Z for i in range(2))
            left=tuple(((y&3)|((y>>2)<<4))<<(2*i) for y in U for i in range(2))
            excess=len(basis(right+left))-len(left)
            # Verify the alternative description via the swap operator.
            dom=tuple(((y&3)|((y>>2)<<4))<<(2*i) for y in Z for i in range(2))
            image=tuple(act(swap(2,2),x,8) for x in dom)
            assert span(image)==span(right)
            for w in B:
                for a in (1,2,4,8):
                    # Apply (w tensor a) with an extra identity on the coefficient coordinate.
                    M=kron(w,a)
                    for x in dom:
                        y=0
                        for j in range(4):
                            for k in range(4):
                                if M>>(4*j+k)&1:y^=((x>>(2*k))&3)<<(2*j)
                        assert len(basis((*left,y)))==len(left)
            best=max(best,excess)
        assert 2*b<=best<=2*dist
        rows.append((idx,len(B),len(T),dist,b,int(co<b),int(dist>b),bad,best,int(best>2*b),int(best<2*dist)))
    emit('witness','id dim matrices rank_distance best_scalar nonaxis_improves gap wrong_orientation twice_best_vector improved remaining_gap',rows)
    # Full coordinate rectangles of omitted matrix units. Build an attaining approximation.
    rows=[]
    for n in range(1,6):
        for d in range(1,4):
            N=n*n*d
            ops={(i,j):sum(1<<(((i*n+j)*d+k)*N+(j*n+i)*d+k) for k in range(d))
                 for i,j in product(range(n),repeat=2)}
            X=swap(n,d)
            assert X==sum(ops.values())
            tests=total=0
            for R,C in product(range(1,1<<n),repeat=2):
                approx=sum(y for (i,j),y in ops.items() if not (R>>i&1 and C>>j&1))
                target=R.bit_count()*C.bit_count()*d
                assert rank(X^approx,N)==target
                tests+=1; total+=target
            rows.append((n,d,tests,total))
    emit('rectangles','n amplification cases rank_sum',rows)
    # Exact corner arithmetic in shortWords, including the tiny constant.
    rows=[]
    for j in (1,2,5,17,43,877,1200):
        r=Q(1,2**j)
        for e in [r*r, r,2*r]:
            n=-(-7//e)
            assert 7<=n*e<=8
            for q in (n,2*n):
                assert 7<=q*e<=16
                assert Q(1,2**1728)*n*r*r<=1
        rows.append((j,6,int(n).bit_length()))
    emit('strip','exponent endpoint_cases bits_final_n',rows)
if __name__=='__main__':hard()
