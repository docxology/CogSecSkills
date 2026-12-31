"""Continuum analogue of the proof integrals on the real line. Does not assume a GLN curve."""
import mpmath as m
import csv
m.mp.dps=55
rows=[]
def profile(w,x):
    return m.exp(-x/2)*max(0,1-abs(x)/w)
def spline(w,u):
    t=abs(u)/w
    a=(m.mpf(2)/3-t*t+t**3/2 if t<=1 else (2-t)**3/6 if t<=2 else 0)
    return w*m.exp(-u/2)*a
def quad(f,w,u=0):
    knots=sorted(set([-w,0,w]+[v for v in (-u-w,-u,-u+w) if -w<v<w]))
    return m.quad(f,knots)
def check(a,b):
    diff=abs(a-b)
    assert diff<m.mpf("1e-44")*max(1,abs(b)),(a,b)
    return diff
for sw in ['0.001','0.125','1','3']:
    w=m.mpf(sw)
    f=lambda x:profile(w,x)
    mu=quad(f,w)
    check(mu,quad(lambda x:m.exp(x)*f(x),w))
    check(mu,8*(m.cosh(w/2)-1)/w)
    check(mu**2,m.quad(lambda u:m.exp(u)*spline(w,u),[-2*w,-w,0,w,2*w]))
    for t in ('-2.01','-2','-1.5','-1','-0.25','0','0.25','1','1.5','2','2.01'):
        u=m.mpf(t)*w
        corr=quad(lambda x:m.exp(x)*f(x)*f(x+u),w,u)
        diff=check(corr,spline(w,u))
        for z in [2*w,2*w+5]:
            r=m.exp(z/2)
            h=1/r
            pi=z+u
            C=m.mpf(3)/7
            # Direct LHS and integral on the original support, not all of R.
            def cross(x):
                a=f(x)
                b=h*f(x+pi-z)
                return m.exp(x)*(a*b-C*b*b-C*m.exp(-pi)*a*a)
            rhs=quad(cross,w,u)
            loss=C*(h*h*m.exp(-u)+m.exp(-pi))*spline(w,0)
            check(loss,2*C*m.exp(-u)*spline(w,0)/r**2)
            slack=rhs-(h*corr-loss)
            assert slack>=-m.mpf("1e-44")
            # Missing the second loss would be a genuine failure at u=0.
            bad=rhs<h*corr-loss/2-m.mpf("1e-44")
            if not u:
                check(slack,0)
                assert bad
            rows.append((sw,t,m.nstr(z,8),m.nstr(diff,12),m.nstr(slack,12),bad))
with open("logs/fifth/bumps.csv","w") as f:
    out=csv.writer(f)
    out.writerow(['w','u_over_w','z','correlation_absolute_difference','inequality_slack','one_loss_fails'])
    out.writerows(rows)
print('mpmath',m.__version__,'dps',m.mp.dps,'cases',len(rows),'max abs corr error',max(float(r[3]) for r in rows),
      'min slack',min(float(r[4]) for r in rows),'one-loss failures',sum(r[5] for r in rows))
