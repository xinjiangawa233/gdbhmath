from fractions import Fraction as F
from collections import defaultdict
from math import factorial,isqrt
J={F(-75,8):F(1000,81),F(-213,40):F(-1000,81),F(-3,5):F(-2100),F(-1,10):F(2100),F(1,10):F(2100),F(3,5):F(-2100),F(213,40):F(-1000,81),F(75,8):F(1000,81)}
f={(x,2):c for x,c in J.items()}
def val(f,x):return sum(c*max(x-k,0)**p/factorial(p) for (k,p),c in f.items())
assert val(f,F(0))==0
# sign: left half nonnegative from piecewise Bernstein controls
knots=sorted(J);knots.insert(4,F(0))
for a,b in zip(knots,knots[1:]):
    v,w,z=val(f,a),val(f,(a+b)/2),val(f,b);mid=2*w-(v+z)/2
    assert min(v,mid,z)>=0 if b<=0 else max(v,mid,z)<=0
# positive part on left, zero on right
fp={(x,2):c for x,c in J.items() if x<0};fp[(F(0),1)]=F(1000)
assert val(fp,F(1))==0 and val(fp,F(20))==0
# |f|=2fp-f
absf=defaultdict(F)
for k,c in fp.items():absf[k]+=2*c
for k,c in f.items():absf[k]-=c

def conv(a,b):
    d=defaultdict(F)
    for (x,p),c in a.items():
      for (y,q),v in b.items():d[(x+y,p+q+1)]+=c*v
    return {k:c for k,c in d.items() if c}
corr=conv(f,{k:-c for k,c in f.items()});acorr=conv(absf,absf)
assert val(corr,0)==val(acorr,0)>0
norm=val(corr,0)
for x in [F(-20),F(20),F(19)]:assert val(corr,x)==val(acorr,x)==0
C={(x,p+1):c for (x,p),c in corr.items()};A={(x,p+1):c for (x,p),c in acorr.items()}
# precompute exact antiderivative grid with integer coefficient common denominator
from math import lcm

def grid(poly,Q,end):
    den=lcm(Q,40,8,10,5);D=lcm(*( (c/F(factorial(p)*den**p)).denominator for (x,p),c in poly.items()))
    terms=[(int(x*den),p,int(c*D/F(factorial(p)*den**p))) for (x,p),c in poly.items()]
    assert all(F(x,den)==k for (k,p),c in poly.items() for x in [int(k*den)])
    return [F(sum(c*max(i*(den//Q)-k,0)**p for k,p,c in terms),D) for i in range(end+1)]
def hx(s):return F.from_float(float.fromhex(s))
def ceil9(x):return F(-(-x.numerator*10**12//x.denominator),10**12)
def sqrtup(x):
    assert x>=0
    z=-(-x.numerator*10**30//x.denominator);r=isqrt(z);return F(r+(r*r<z),10**15)
dens={int(n):(F(l),F(h),F(m)) for n,l,h,m in (l.split() for l in open('integer256.log'))}
with open('primary.kernel') as k:
    G,Q,H=map(int,k.readline().split());end=int(F(75,4)*Q)
    ci=grid(C,Q,end);ai=grid(A,Q,end)
    total={n:F(0) for n in dens};err={n:F(0) for n in dens}
    for i in range(end):
      row=list(map(hx,k.readline().split()));c=ci[i+1]-ci[i];a=ai[i+1]-ai[i];assert a>=abs(c)
      for n in dens:
        l,h=row[2*(n-6):2*(n-6)+2];assert l<=h
        total[n]+=h*(a+c)/2-l*(a-c)/2;err[n]+=(h-l)*a/2
for n,(lo,hi,m) in dens.items():
    # E(f)=2[Bnorm + 2 signed cross integral], V(g)=delta sqrt(M E(f))
    e=2*(hi*norm+2*total[n]); assert e>=0
    v=sqrtup(m*e)/1000
    u=ceil9(v); d=int(u*10**12); assert F(d,10**12)==u and u>=v; text=f'{d//10**12}.{d%10**12:012d}'; assert F(text)==u
    print(n,'norm',float(norm),'energy',float(e),'radius part',float(err[n]),'mass',float(m),'UP',text)
