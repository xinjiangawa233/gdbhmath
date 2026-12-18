from math import prod,gcd
from fractions import Fraction as F
from collections import Counter
from itertools import combinations
def fac(n):
    p=2
    while p*p<=n:
        while n%p==0:yield p;n//=p
        p+=1
    if n>1:yield n
def primeset(n):return set(fac(n))
def pmax(n):return max(fac(n),default=1)
def pmin(n):return min(fac(n),default=10**9)
def blocks(m):
    return [p**e for p,e in sorted(Counter(fac(m)).items())]
def good(m,Y):
    return all(b<=Y or len(list(fac(b)))==1 for b in blocks(m))
for Y in (3,7,11):
    N=5200
    got=Counter()
    for u in range(Y,N//Y+1):
        if u//blocks(u)[-1]>=Y or not good(u,Y): continue
        for v in range(Y,N//u+1):
            if pmin(v)>pmax(u) and good(v,Y):
                assert gcd(u,v)==1
                got[u*v]+=1
    for m in range(Y,N+1):
        t=1
        for b in blocks(m):
            t*=b
            if t>=Y:break
        assert got[m]==int(good(m,Y) and m//t>=Y)
        if m>Y**3 and good(m,Y) and not got[m]:
            assert len(list(fac(b)))==1 and m//b<Y**2
    print('prime power partition',Y,len(got))
def subsets(P):
    for i in range(len(P)+1):yield from combinations(P,i)
for a,h in [(1,2),(2,-3),(4,6),(6,-12)]:
    P=[p for p in [2,3,5,7,11,13] if a*h%p]
    S=[p for p in P if p<=5]; T=[p for p in P if p>5]
    for n in range(1,201):
        m=a*n+h
        if m<=0:continue
        for U in (S,T):
            assert all((n%p==0)==((m-h)%p==0) for p in U)
        c=prod(F(p,p-1) for p in T)
        assert c*sum(F((-1)**len(R),prod(R)) for R in subsets(T))==1
        main=c*sum(F((-1)**len(R),prod(p-1 for p in R)) for R in subsets(T) if gcd(prod(R),m)==1)
        assert abs(main-1)<=c*sum(abs(F(int(gcd(prod(R),m)==1),prod(p-1 for p in R))-F(1,prod(R))) for R in subsets(T))
    print('CRT and principal projection',a,h)
