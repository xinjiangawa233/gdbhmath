from math import gcd, prod, log, exp
from fractions import Fraction
from itertools import product
from sympy import primerange, mobius

primes=list(primerange(2,30))
crt=0
for H in range(20,121,2):
    for p,q in [(11,13),(13,17),(17,19)]:
        if gcd(p*q,H)>1: continue
        for mods in [(2,), (3,), (2,3), (2,5,7), (3,5,7)]:
            d=prod(mods)
            if gcd(p*q,d)>1: continue
            count=sum((j*(H-p*q*j))%d==0 for j in range(d))
            assert count==prod(1 if H%l==0 else 2 for l in mods)
            crt+=1
print('CRT root-count checks:',crt)
rows=0; signs=0
for H in range(20,401,2):
    for z in (2,3,5,7):
        def rough(n): return all(n%r for r in primes if r<=z)
        P=[p for p in (5,7,11) if p>z and gcd(H,p)==1]
        Q=[q for q in (13,17,19) if q>z and gcd(H,q)==1]
        plus=minus=signed=absolute=0
        for m in range(2,H-1):
            t=H-m
            if gcd(m,H)!=1 or not rough(m) or not rough(t): continue
            a=sum(m%(p*q)==0 for p in P for q in Q)
            mu=int(mobius(t))
            signed+=a*mu; absolute+=a*abs(mu)
            plus+=a*(mu==1); minus+=a*(mu==-1)
            rows+=1
        assert signed==plus-minus and absolute==plus+minus
        if absolute:
            assert Fraction(signed,absolute)==2*Fraction(plus,absolute)-1
            signs+=1
print('Actual small rough-row checks:',rows,'nonempty balance identities:',signs)
# For intervals [0,h), count all contained cubes; verify the anchored upper bound
# and a uniform (very conservative) lower bound for all h tested.
cubes=0
for s in (2,3):
    for h in range(1,20):
        by_base=[0]*h
        for steps in product(range(1-h,h),repeat=s):
            lo=sum(min(t,0) for t in steps); hi=sum(max(t,0) for t in steps)
            for x in range(-lo,h-hi): by_base[x]+=1
        total=sum(by_base)
        assert total>=Fraction(h**(s+1),(8*s)**(s+1))
        assert max(by_base)<=(2*h+1)**s
        for r in range(h+1):
            assert sum(by_base[:r])<=r*(2*h+1)**s
            cubes+=1
print('Cube-count checks:',cubes)
c0=exp(-2*0.5772156649015329)*log(31/30)*log(34/33)
print('c0 numerical illustration:',format(c0,'.12g'))
print('PASS: finite diagnostics only; no asymptotic or cancellation verified.')
