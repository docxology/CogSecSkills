"""Numerical diagnostics for exact triangles in the derived A2 model, using Decimal."""
from models10 import *
from decimal import Decimal as D, getcontext
from functools import lru_cache
getcontext().prec=62
pi=D('3.141592653589793238462643383279502884197169399375105820974944592307816')
tol=D('1e-52')
def run(m):
    # All angle indices are multiples of pi/m, so endpoints are handled exactly.
    @lru_cache(None)
    def cos(k):
        k=(k+m)%(2*m)-m
        x=k*pi/m
        z=t=D(1)
        for j in range(1,80):
            t*= -x*x/(2*j*(2*j-1))
            z+=t
            if abs(t)<D('1e-68'):break
        return z
    def sin(k):return cos(m//2-k)
    def rank(t):return cos(t) if 2*abs(t)<m else D(0)
    def ine(x,y):assert x<=y+tol,(x,y)
    def eq(x,y):assert abs(x-y)<tol,(x,y)
    rows=[]
    for a in range(2,m):
        nums=points=attain=wrong=reverse=excess=long=0
        for b in range(1,a):
            # S -> E -> Q -> S[1], with phases a >= b >= 0. Shift [1] subtracts pi.
            A,B,C=sin(b),sin(a),sin(a-b)
            assert min(A,B,C)>0
            eq(B*cos(b),A*cos(a)+C);eq(B*sin(b),A*sin(a))
            nums+=1
            area=B*(a-b)*pi/m+C*(m-a)*pi/m
            ine(area,pi*C)
            reverse+=area>2*C+tol
            sumArea=D(0)
            for t in range(-m,2*m+1):
                # Truncating the actual map gives zero, a map with one term, or the full triangle.
                lo=0 if t<b else B if t<a else C
                hi=C if t<b else A if t<a else 0
                defect=0 if t<b else B if t<a else C if t<m else 0
                lowpart=C if t>=m else 0
                eq(lo,lowpart+defect)
                ine(hi,defect+C-lowpart)
                k=(B*cos(b-t) if t>=b else 0)-(A*cos(a-t) if t>=a else 0)+(C*cos(m-t) if t>=m else 0)
                if t<0 or t>m:eq(k,0)
                major=k+C*(rank(t-m//2)+2*rank(t-m))
                ine(defect,major)
                ine(B*rank(b-t),A*rank(a-t)+C*rank(t))
                ine(A*rank(a-t),B*rank(b-t)+C*rank(t-m))
                ine(C*rank(t),A*rank(a-t-m)+B*rank(b-t))
                attain+=abs(major-defect)<tol and defect>tol
                wrong+=defect>k+C*(rank(t-m//2)+rank(t-m))+tol
                excess+=defect>C+tol
                sumArea+=defect*pi/m
                points+=1
            eq(area,sumArea)
            # Integral of k on the support of its nonzero pieces.
            eq(B*sin(m-b)-A*sin(m-a),0)
            # All windows on a coarser grid including endpoints.
            for t in range(-m,2*m+1,max(1,m//8)):
                for u in range(t,2*m+1,max(1,m//8)):
                    x=t<a<=u; y=t<b<=u
                    cost=C if x and y else A if x else B if y else 0
                    def d(z):return 0 if z<b else B if z<a else C if z<m else 0
                    ine(cost,d(t)+d(u)+C*int(t<m<=u))
                    long+=1
        rows.append((m,a,nums,points,long,attain,wrong,reverse,excess))
    return rows
emit('stability','denominator phase triangles cuts windows equality reduced_coefficient_fails area_exceeds_2_mass defect_exceeds_mass',run(12)+run(36)+run(64))
