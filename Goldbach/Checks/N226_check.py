"""Finite tests of the N226 algebra; no analytic theorem is verified here."""
from itertools import combinations
from math import gcd, prod
from fractions import Fraction

N=200**2
mu=[1]*(N+1); mu[0]=0
prime=[True]*(N+1); prime[0]=prime[1]=False
for p in range(2,N+1):
    if prime[p]:
        for n in range(p,N+1,p):
            mu[n]*=-1
            if n>p: prime[n]=False
        for n in range(p*p,N+1,p*p): mu[n]=0
small=(2,3,5); Z=prod(small)
moduli=[prod(c) for k in range(4) for c in combinations(small,k)]
counts=dict(root_counts=0, forced_zeros=0, unit_removal=0, factor_and_determinant=0, signed_sieve=0)
for H in range(40,201,2):
    ps=[p for p in (7,11,13,17,19,23,29) if gcd(p,H)==1]
    for p,p2 in combinations(ps,2):
        V=(H-2)//max(p,p2)
        F=lambda v:v*(H-p*v)*(H-p2*v)
        T=lambda v:(H-p*v)*(H-p2*v)
        for ell in small:
            roots=[a for a in range(ell) if F(a)%ell==0]
            nu=1 if H%ell==0 else (2 if (p-p2)%ell==0 else 3)
            assert len(roots)==nu
            counts['root_counts']+=1
        for v in range(1,V+1):
            assert gcd(H-p*v,H)==gcd(v,H)==gcd(H-p2*v,H)
            if gcd(v,H)>1: assert mu[T(v)]==0
            counts['unit_removal']+=1
        for s in moduli:
            for a in range(s):
                if F(a)%s: continue
                vs=[v for v in range(1,V+1) if v%s==a]
                cells=[1,1,1]; vanish=False
                for ell in small:
                    if s%ell: continue
                    d1=(H-p*a)%ell==0; d2=(H-p2*a)%ell==0
                    if d1 and d2:
                        vanish=True; break
                    k=0 if a%ell==0 else 1 if d1 else 2
                    assert k==0 or d1 or d2
                    cells[k]*=ell
                if vanish:
                    assert all(mu[T(v)]==0 for v in vs)
                    counts['forced_zeros']+=len(vs)
                    continue
                s0,s1,s2=cells
                assert s==s0*s1*s2
                if not vs: continue
                end=vs[-1]
                b1=(H-p*end)//s1; b2=(H-p2*end)//s2
                A1=p*s//s1; A2=p2*s//s2
                assert A1*b2-A2*b1==H*(p-p2)*s0
                for v in vs:
                    w=(end-v)//s
                    l1=A1*w+b1; l2=A2*w+b2
                    assert s1*l1==H-p*v and s2*l2==H-p2*v
                    assert mu[T(v)]==mu[s1*s2]*mu[l1*l2]*(gcd(l1*l2,s1*s2)==1)
                    counts['factor_and_determinant']+=1
        # Exact Legendre expansion and finite Bonferroni envelopes, with signs.
        target=expanded=upper=lower=gap=0
        for v in range(1,V+1):
            f=F(v); b=mu[T(v)]; r=int(gcd(f,Z)==1)
            up=sum(mu[s] for s in moduli if f%s==0 and s!=Z)
            lo=1-sum(f%ell==0 for ell in small)
            assert lo<=r<=up
            target+=b*r; upper+=b*up; lower+=b*lo; gap+=up-lo
            expanded+=b*sum(mu[s] for s in moduli if f%s==0)
        assert target==expanded and abs(target-upper)<=gap and abs(target-lower)<=gap
        counts['signed_sieve']+=1
assert Fraction(31,100)+Fraction(1,10)<1
assert Fraction(69,100)-Fraction(1,10)==Fraction(59,100)
print('N226 exact finite checks:', counts)
print('Two rational exponent checks passed.')
print('No finite check verifies the analytic sieve fundamental lemma, GRH, or signed cancellation.')
