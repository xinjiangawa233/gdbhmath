from fractions import Fraction as F
from math import gcd
from random import Random
from sympy import factorint, divisors
rng=Random(224)
checks=0
for H in [12,18,24,30,36,48,64,72,90,96,108,120,128,162,192]:
    G=[m for m in range(1,H) if gcd(m,H)==1]
    a={m:rng.randrange(4) for m in G}
    b={m:rng.randrange(-2,3) for m in G}
    A,B=sum(a.values()),sum(b.values()); phi=len(G)
    q0=F(A*B,phi)
    for D in divisors(H):
        U=[r for r in range(D) if gcd(r,D)==1]; f=len(U)
        ad={r:sum(a[m] for m in G if m%D==r) for r in U}
        bd={r:sum(b[t] for t in G if t%D==r) for r in U}
        ea={r:ad[r]-F(A,f) for r in U}; eb={r:bd[r]-F(B,f) for r in U}
        assert sum(ea.values())==sum(eb.values())==0; checks+=1
        assert all(sum(m%D==r for m in G)==phi//f for r in U); checks+=1
        for s in range(D):
            R=[r for r in U if (s-r)%D in bd]; K=len(R)
            rat=F(1)
            for p in factorint(D):
                if s%p: rat*=F(p-2,p-1)
            assert F(K,f)==rat; checks+=1
            left=sum(a[m]*b[t] for m in G for t in G if (m+t)%D==s)
            crossa=F(B,f)*sum(ea[r] for r in R)
            crossb=F(A,f)*sum(eb[(s-r)%D] for r in R)
            residual=sum(ea[r]*eb[(s-r)%D] for r in R)
            assert left==F(K*A*B,f*f)+crossa+crossb+residual; checks+=1
            if all(s%p==0 for p in factorint(D)):
                assert crossa==crossb==0; checks+=1
            if s==0:
                ker=[u for u in G if (u-1)%D==0]
                qsum=sum(a[m]*b[(-u*m)%H] for u in ker for m in G)
                assert F(qsum,len(ker))==F(f,phi)*left; checks+=1
            # ordinary additive targets, weights frozen at H
            ordinary={r:0 for r in range(2,2*H-1)}
            for m in G:
                for t in G:
                    ordinary[m+t]+=a[m]*b[t]
            assert left==sum(v for r,v in ordinary.items() if r%D==s); checks+=1
    avg=F(A,phi); V=sum((a[m]-avg)**2 for m in G)
    if V:
        for sign in [-1,1]:
            proxy={t:F(B,phi)+sign*(a[(-t)%H]-avg)/V for t in G}
            assert sum(proxy.values())==B; checks+=1
            assert sum(a[m]*proxy[(-m)%H] for m in G)==q0+sign; checks+=1
    
for n in [2,3,4,5,6,7,10,12,15,18,24,30]:
    H=2*n**6
    def ph(x):
        y=x
        for p in factorint(x): y=y//p*(p-1)
        return y
    for k in range(1,6):
        D=2*n**k
        assert F(ph(D),ph(H))==F(D,H)==F(1,n**(6-k)); checks+=1
print(f'{checks} exact finite checks passed; no analytic theorem verified.')
