"""Exact finite checks for N228; not a verification of GRH or asymptotics."""
from fractions import Fraction as F
from collections import Counter
from itertools import product
from random import Random
from math import gcd, isqrt

def conv(a,b):
    c=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b): c[i+j]+=x*y
    return c

def energy(a): return sum(x*x for x in conv(a,a))

def mu(n):
    if n==1: return 1
    ans=1
    p=2
    while p*p<=n:
        if n%p==0:
            n//=p; ans=-ans
            if n%p==0: return 0
        p+=1
    return -ans if n>1 else ans

def primes(n): return [p for p in range(2,n+1) if all(p%d for d in range(2,isqrt(p)+1))]

rng=Random(228); count=Counter()
# Additive energy and mixed convolution by independent enumeration of equal sums.
for N in range(2,9):
    for _ in range(20):
        a=[rng.randrange(-2,3) for i in range(N)]
        b=[rng.randrange(-2,3) for i in range(N)]
        assert energy(a)==sum(a[i]*a[j]*a[k]*a[l] for i,j,k,l in product(range(N),repeat=4) if i+j==k+l)
        assert sum(x*x for x in conv(a,b))==sum(a[i]*b[j]*a[k]*b[l] for i,j,k,l in product(range(N),repeat=4) if i+j==k+l)
        count['energy and mixed convolution']+=2
# Actual small rough supports, exact prime-mark counts and reflected modification.
for H in range(100,802,2):
    ps=primes(H); z=3
    rough=lambda n: all(n%p for p in ps if p<=z)
    I=[p for p in ps if 5<=p<=11]; J=[p for p in ps if 13<=p<=19]
    a=[int(2<=n<=H-2 and gcd(n,H)==1 and rough(n))*sum(n%(p*q)==0 for p in I for q in J) for n in range(1,H)]
    b=[mu(n) if 2<=n<=H-2 and gcd(n,H)==1 and rough(n) else 0 for n in range(1,H)]
    g=list(map(abs,b)); T=[i for i in range(H-1) if g[i] and a[H-2-i]>0]
    Tset=set(T); unsigned=sum(a[H-2-i]*g[i] for i in range(H-1))
    for sign in [-1,1]:
        bp=[sign if i in Tset else val for i,val in enumerate(b)]
        assert list(map(abs,bp))==g
        assert sum(a[H-2-i]*bp[i] for i in range(H-1))==sign*unsigned
        d=[x-y for x,y in zip(bp,b)]
        # Integer additive energy bound; use sparse convolution for speed.
        nz=[(i,x) for i,x in enumerate(d) if x]; cc=Counter()
        for i,x in nz:
            for j,y in nz: cc[i+j]+=x*y
        assert sum(x*x for x in cc.values())<=16*len(T)**3
        count['real support and sign modification']+=3
# Triangle integral via exact discrete additive energy of full interval.
for N in range(1,101):
    assert energy([1]*N)==F(2*N**3+N,3)
    count['interval energy identity']+=1
# Fixed positive exponent margins; major and minor errors.
for rho in [F(1,1000),F(1,500),F(1,200),F(9,1000)]:
    delta=rho/20; c=delta/10
    assert 3*delta<1 and rho/2-F(3,2)*delta>c and delta/4>c
    count['exponent margins']+=3
for name,n in count.items(): print(f'{name}: {n} passed')
print('Total exact checks:',sum(count.values()))
