from fractions import Fraction as F
from itertools import combinations
from collections import defaultdict

def marks(x):
    out=defaultdict(int)
    for k in range(len(x)+1):
        for a in combinations(x,k):
            u=sum(a,F(0))
            if u<F(1,2): out[u]+=1
    return out

def laws(x):
    return [(F(1,3),x),(F(2,3),(F(1),))], [(F(1,3),(v,1-v)) for v in x]

def avgmarks(law):
    d=defaultdict(F)
    for p,x in law:
        for u,v in marks(x).items(): d[u]+=p*v
    return dict(d)

def divdiff(g,x):
    return sum(((-1)**k*g(sum(a,F(0))) for k in range(len(x)+1) for a in combinations(x,k)),F(0))

def f(x):
    assert x<=F(157,320) or x>=F(1,2)
    return max(F(0),F(1,2)-x)

def bump(x,e):
    r=abs(x-F(1,2))
    if r<=e/2:return F(1)
    if r>=e:return F(0)
    z=(e-r)/(e/2)
    return 3*z*z-2*z*z*z

n=0
for i in range(1,10):
    u=F(300+i,1000)
    for j in range(1,10):
        v=F(330+j,1000); x=(u,v,1-u-v)
        O,E=laws(x); assert avgmarks(O)==avgmarks(E)
        val=lambda law:sum((p*(-1)**len(y)*divdiff(f,y) for p,y in law),F(0))
        assert val(E)-val(O)==F(2,3); n+=2
for i in range(1,40):
    a=F(460+i,1000)
    for j in range(1,20):
        b=F(180+j,1000); y=(b,1-a-b,a)
        O,E=laws(y); assert avgmarks(O)==avgmarks(E); n+=1
        for e in [F(1,25),F(1,50),F(1,100)]:
            val=lambda law:sum((p*divdiff(lambda t:bump(t,e),x) for p,x in law),F(0))
            assert val(O)==0 and val(E)==-F(2,3)*bump(a,e);n+=2
# Exact polynomial antiderivative of 3z²-2z³ at 1 and 0.
assert F(3,3)-F(2,4)==F(1,2)
for e in [F(1,25),F(1,50),F(1,100),F(1,10000)]:
    mean=(e/2+e/2*F(1,2))/F(1,25)
    assert mean==F(75,4)*e
    kappa=F(1,25000000)
    assert 2*kappa*F(2,3)*(-F(2,3))*mean==-F(50,3)*kappa*e
    n+=2
assert F(1,25000000)*10000*1250==F(1,2)
assert F(7,10)+F(1,10)<1
assert F(1,2)-F(1,25)+F(18,100)==F(64,100)>F(1,2)
print(f'{n+4} exact rational checks passed; finite identities only.')
