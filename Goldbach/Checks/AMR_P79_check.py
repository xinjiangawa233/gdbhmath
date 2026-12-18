from fractions import Fraction as F
from math import gcd,prod
from collections import Counter
def primes(n):
    return [p for p in range(2,n+1) if all(p%d for d in range(2,p))]
def lam(n):
    s=1
    for p in primes(n):
        while n%p==0:n//=p;s=-s
    return s
def pieces(n,P):
    t={1:F(2)}
    for p in P:
        for d,v in list(t.items()):
            t[d*p]=-v*F(p*(n%p==0)-1,p-1)
    assert sum(t.values())==2*prod(F(p,p-1)*(n%p!=0) for p in P)
    return t
for p in [17,31,47,79]:
    H=2*p
    R=[Counter() for _ in range(3)]
    for m in range(1,p,2):
        n=H-m
        t=pieces(n,[3,5,7] if 2*n<H+H//2 else [3,5,7,11])
        lo=sum(v for d,v in t.items() if d<=7)
        for r,v in zip(R,[sum(t.values()),lo,sum(t.values())-lo]):
            r[n]=lam(m)*v
    for g in range(1,H):
        if gcd(g,H)>1:continue
        def corr(r,reflect):
            x={(H-n if reflect else n):v for n,v in r.items()}
            return sum(v*(x.get(g*n%H,0)-x.get(-g*n%H,0)) for n,v in x.items())
        for r in R:assert corr(r,True)==corr(r,False)
    print('PASS mask, reflection',H)
for N in [16,32,64,128]:
    D=1
    while D<=N:
        E=0
        for i in range(0,N,D):
            c=Counter(a*b for a in range(i+1,i+D+1) for b in range(i+1,i+D+1))
            E+=sum(v*v for v in c.values())
        assert E<=N*D+4*N*D*sum(F(1,k) for k in range(1,N+1))
        D*=2
    print('PASS dyadic energy',N)
