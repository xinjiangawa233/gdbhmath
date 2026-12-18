from collections import Counter
from math import gcd,isqrt
from cmath import exp,pi
def prime(n):
    return n>1 and all(n%i for i in range(2,isqrt(n)+1))
def check(Q):
    N=4*Q
    v={n:1+n%7 for n in range(1,N+1,2) if n%3}
    def energy(B):
        c=Counter()
        for a in B:
            for b in B:c[a*b]+=v[a]*v[b]
        return sum(t*t for t in c.values())
    def blocks(d):
        return [[n for n in v if i<=n<i+d] for i in range(1,N+1,d)]
    def off(B):
        return energy(B)-2*sum(v[n]**2 for n in B)**2+sum(v[n]**4 for n in B)
    levels=[blocks(2**i) for i in range(N.bit_length())]
    assert all(sum(map(off,L))<=off(v) for L in levels)
    totals=[0.]*len(levels)
    for p in range(Q,2*Q):
        if not prime(p):continue
        g=next(g for g in range(2,p) if len({pow(g,i,p) for i in range(p-1)})==p-1)
        log={pow(g,i,p):i for i in range(p-1)}
        H=2*p
        c=Counter()
        for a in v:
            for b in v:
                if a<H and b<H and gcd(a*b,H)==1:c[a*b%H]+=v[a]*v[b]
        E=sum(t*(t-c[-r%H]) for r,t in c.items())
        m=0
        for j in range(1,p-1,2):
            x={n:v[n]*exp(2j*pi*(j*log[n%p]%(p-1))/(p-1)) if n%p else 0 for n in v}
            m+=abs(sum(x[n] for n in x if n<H))**4
            pref=[0]
            for n in range(1,N+1):pref.append(pref[-1]+x.get(n,0))
            bound=0
            for i,L in enumerate(levels):
                z=[abs(sum(x[n] for n in B)) for B in L]
                totals[i]+=sum(t**4 for t in z)
                bound+=max(z)
            assert max(map(abs,pref))<=bound+1e-7
        assert abs(2*m/(p-1)-E)<1e-7*max(E,1)
    for t,L in zip(totals,levels):assert t<=(4*Q*Q+N*N)*sum(map(energy,L))+1e-5
    print('PASS Q',Q,'levels',len(levels),'offdiag',off(v))
for Q in [8,16,32,64]:check(Q)
