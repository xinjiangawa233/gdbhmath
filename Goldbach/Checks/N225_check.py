from math import gcd, isqrt
from fractions import Fraction
from collections import defaultdict


def sieve(n):
    spf=list(range(n+1)); mu=[1]*(n+1); mu[0]=0
    for p in range(2,n+1):
        if spf[p]==p:
            for a in range(p,n+1,p):
                if spf[a]==a: spf[a]=p
                mu[a]*=-1
            for a in range(p*p,n+1,p*p): mu[a]=0
    return spf,mu,[p for p in range(2,n+1) if spf[p]==p]

N=2*9**6
spf,mu,primes=sieve(N)
checks=defaultdict(int)
for H in [2*3**6,2*4**6,2*5**6,2*6**6,2*7**6,2*8**6,2*9**6]:
    I=[p for p in primes if p**100>=H**30 and p**100<=H**31 and gcd(p,H)==1]
    J=[q for q in primes if q**100>=H**33 and q**100<=H**34 and gcd(q,H)==1]
    if not I or not J: continue
    for z in [2,3,5]:
        if min(I+J)<=z: continue
        def R(a): return a==1 or (a>1 and spf[a]>z)
        def W(v): return int(R(v) and gcd(v,H)==1)
        def b(t): return mu[t] if 2<=t<=H-2 and W(t) else 0
        direct=0
        for p in I:
            for q in J:
                for j in range(1,H//(p*q)+1):
                    m=p*q*j
                    if m<=H-2 and W(m): direct+=b(H-m)
        boxes=defaultdict(list)
        for p in I: boxes[1<<(p.bit_length()-1)].append(p)
        merged=0; F=0; full=Fraction(0); prim=Fraction(0); bad=Fraction(0)
        for P,ps in boxes.items():
            V=H//P
            c=[0]*(V+1)
            for q in J:
                for v in range(q,V+1,q):
                    if W(v): c[v]+=1
            near=max(1,P//20)  # arbitrary finite threshold
            for v in range(1,V+1):
                if not W(v): continue
                vals=[b(H-p*v) for p in ps]
                U=sum(vals)
                merged+=c[v]*U; F+=P*c[v]**2; full+=Fraction(U**2,P)
                expanded=0
                for i,p in enumerate(ps):
                    for j,p2 in enumerate(ps):
                        a1,a2=vals[i],vals[j]
                        prod=a1*a2; expanded+=prod
                        if p==p2 or abs(p-p2)<=near:
                            bad+=Fraction(prod,P); continue
                        if not prod: continue
                        t1,t2=H-p*v,H-p2*v
                        g=gcd(t1,t2)
                        if g==1:
                            # mu multiplicativity on disjoint squarefree factors
                            fact=set(); n=t1
                            while n>1:
                                r=spf[n]; assert r not in fact; fact.add(r); n//=r
                            n=t2
                            while n>1:
                                r=spf[n]; assert r not in fact; fact.add(r); n//=r
                            beta=(-1)**len(fact)
                            assert beta==prod
                            prim+=Fraction(beta,P); checks['primitive signs']+=1
                        else:
                            assert (p-p2)%g==0 and g>z
                            bad+=Fraction(prod,P); checks['common factor removal']+=1
                assert expanded==U**2
                checks['Gram expansion']+=1
            for p in ps:
                for p2 in ps:
                    if p==p2: continue
                    for ell in primes:
                        if ell>z: break
                        roots=sum((v*(H-p*v)*(H-p2*v))%ell==0 for v in range(ell))
                        expect=1 if H%ell==0 else (2 if (p-p2)%ell==0 else 3)
                        assert roots==expect
                        checks['CRT roots']+=1
        assert direct==merged
        assert merged**2<=F*full
        assert full==prim+bad
        checks['regrouping']+=1; checks['pooled Cauchy']+=1; checks['primitive decomposition']+=1
print('N225 finite verification (actual prime bands, fixed small z; finite identities only)')
for key,val in sorted(checks.items()): print(f'{key}: {val}')
assert checks['regrouping']>0 and checks['primitive signs']>0
print('ALL CHECKS PASSED')
